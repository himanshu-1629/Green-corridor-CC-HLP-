#!/usr/bin/env python3
"""
CC-HLP Real Eclipse SUMO + TraCI Microscopic Simulation Controller
Chance-Constrained Human-in-the-Loop Emergency Vehicle Preemption

Connects Eclipse SUMO (IDM car-following + SL2015 sublane physics) via TraCI
to the trained PyTorch DriverYieldingMLP and Poisson-Binomial Quantile Engine:
1. Reads live vehicle positions, speeds, and Lane 1 insertion gaps from SUMO every 0.1s.
2. Runs DriverYieldingMLP inference to obtain calibrated p_i for each Lane 0 vehicle.
3. Computes N_crit via O(N^2) discrete Poisson-Binomial inversion (epsilon = 0.05).
4. Switches node_center through Grr -> yrr (3.5s) -> rrr (2.0s) -> rGG (Preempt Green).
5. Executes Patented Dual-Action Law:
   - Downstream N_crit vehicles flush straight forward on green.
   - Upstream vehicles (rank > N_crit) + post-intersection straight vehicles yield into Lane 1
     via traci.vehicle.changeLane(..., 1, ...), while adjacent Lane 1 vehicles apply
     cooperative courtesy slowing via traci.vehicle.slowDown(...).
"""

import argparse
import csv
import json
import math
import os
import sys

import numpy as np
import torch
import traci
import sumolib

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
TWIN_DIR = os.path.join(REPO_ROOT, "cchlp_digital_twin")
if TWIN_DIR not in sys.path:
    sys.path.insert(0, TWIN_DIR)

from cchlp_math_engine import DriverYieldingMLP, evaluate_poisson_binomial_quantile

CFG_PATH = os.path.join(SCRIPT_DIR, "corridor.sumocfg")
STOPLINE_POS = 496.0          # Compiled edge_west_in length from corridor.net.xml
T_YELLOW = 3.5
T_ALL_RED = 2.0
T_TRANS = T_YELLOW + T_ALL_RED
T_LOST = 2.0
SAT_HEADWAY = 2.0


def load_trained_mlp():
    """Load newly trained DriverYieldingMLP and scaler parameters."""
    model_path = os.path.join(TWIN_DIR, "driver_yielding_model.pth")
    scaler_path = os.path.join(TWIN_DIR, "scaler_params.json")

    with open(scaler_path, "r", encoding="utf-8") as f:
        scaler = json.load(f)
    means = np.array(scaler["means"], dtype=np.float32)
    stds = np.array(scaler["stds"], dtype=np.float32)

    model = DriverYieldingMLP(input_dim=8)
    model.load_state_dict(torch.load(model_path, map_location="cpu", weights_only=True))
    model.eval()
    return model, means, stds


def compute_adjacent_lane1_gap(veh_pos, lane1_positions, veh_len=4.8):
    """Compute longitudinal gap available in adjacent Lane 1 near veh_pos."""
    if not lane1_positions:
        return 18.0
    min_gap = 18.0
    for p1 in lane1_positions:
        gap = abs(p1 - veh_pos) - veh_len
        if gap < min_gap:
            min_gap = gap
    return float(max(1.5, min(18.0, min_gap)))


def run_sumo_traci(use_cchlp=True, gui=False):
    label = "Proposed CC-HLP (SUMO TraCI + PyTorch MLP)" if use_cchlp else "Baseline Static 300m (SUMO TraCI)"
    print("=" * 72)
    print(f"SUMO TraCI Simulation: {label}")
    print("=" * 72)

    model, means, stds = load_trained_mlp() if use_cchlp else (None, None, None)

    binary = sumolib.checkBinary("sumo-gui" if gui else "sumo")
    sumo_cmd = [binary, "-c", CFG_PATH]
    traci.start(sumo_cmd)

    # Start traffic signal on Cross-Street Green / Main Corridor Red
    traci.trafficlight.setRedYellowGreenState("node_center", "Grr")
    traci.trafficlight.setPhaseDuration("node_center", 999.0)

    dt = 0.1
    ev_id = "ambulance_01"
    ev_entered_time = None
    ev_passed_stopline = False
    ev_travel_time = 0.0
    ev_braking_episodes = 0
    ev_complete_stops = 0
    clearance_violations = 0
    was_ev_braking = False
    has_ev_accelerated = False

    phase_state = "CROSS_GREEN"   # CROSS_GREEN -> TRANS_YELLOW -> ALL_RED -> PREEMPT_GREEN -> RECOVER_YELLOW -> RECOVER_RED -> RESTORED
    phase_timer = 0.0
    preempt_triggered = False
    restore_triggered = False

    n_crit = 0
    assigned_roles = False
    merge_targets = set()
    merged_completed = set()
    forward_cleared = set()
    eased_lane1_cars = set()

    cross_wait_totals = {}

    try:
        while traci.simulation.getMinExpectedNumber() > 0:
            traci.simulationStep()
            sim_time = traci.simulation.getTime()
            active_ids = set(traci.vehicle.getIDList())

            # Track cumulative waiting time of cross-street vehicles
            for cid in ("cross_1", "cross_2", "cross_3"):
                if cid in active_ids:
                    cross_wait_totals[cid] = traci.vehicle.getAccumulatedWaitingTime(cid)

            # Signal state machine countdown (preempt & post-EV cross-street recovery)
            if phase_state == "TRANS_YELLOW":
                phase_timer -= dt
                if phase_timer <= 0.0:
                    phase_state = "ALL_RED"
                    phase_timer = T_ALL_RED
                    traci.trafficlight.setRedYellowGreenState("node_center", "rrr")
                    traci.trafficlight.setPhaseDuration("node_center", 999.0)
                    print(f"[{sim_time:5.1f}s] [SIGNAL] ALL_RED safety interlock (2.0s)")
            elif phase_state == "ALL_RED":
                phase_timer -= dt
                if phase_timer <= 0.0:
                    phase_state = "PREEMPT_GREEN"
                    traci.trafficlight.setRedYellowGreenState("node_center", "rGG")
                    traci.trafficlight.setPhaseDuration("node_center", 999.0)
                    print(f"[{sim_time:5.1f}s] [SIGNAL] PREEMPT_GREEN active (Main Corridor Open)")
            elif phase_state == "RECOVER_YELLOW":
                phase_timer -= dt
                if phase_timer <= 0.0:
                    phase_state = "RECOVER_RED"
                    phase_timer = 1.5
                    traci.trafficlight.setRedYellowGreenState("node_center", "rrr")
                    traci.trafficlight.setPhaseDuration("node_center", 999.0)
            elif phase_state == "RECOVER_RED":
                phase_timer -= dt
                if phase_timer <= 0.0:
                    phase_state = "RESTORED"
                    traci.trafficlight.setRedYellowGreenState("node_center", "Grr")
                    traci.trafficlight.setPhaseDuration("node_center", 999.0)
                    print(f"[{sim_time:5.1f}s] [SIGNAL] Cross-Street Green RESTORED (Normal Cycle)")

            if ev_id not in active_ids:
                if sim_time > 80.0:
                    break
                continue

            if ev_entered_time is None:
                ev_entered_time = sim_time
                traci.vehicle.setSpeedMode(ev_id, 31)
                print(f"[{sim_time:5.1f}s] [DISPATCH] {ev_id} entered corridor (v={traci.vehicle.getSpeed(ev_id)*3.6:.1f} km/h)")

            ev_road = traci.vehicle.getRoadID(ev_id)
            ev_pos = traci.vehicle.getLanePosition(ev_id)
            ev_speed = traci.vehicle.getSpeed(ev_id)
            ev_accel = traci.vehicle.getAcceleration(ev_id)

            if ev_speed > 10.0:
                has_ev_accelerated = True

            # Detect stopline crossing (entering edge_east_out)
            if not ev_passed_stopline and ev_road == "edge_east_out":
                ev_passed_stopline = True
                ev_travel_time = sim_time - ev_entered_time
                print(f"[{sim_time:5.1f}s] [STOPLINE PASS] {ev_id} cleared junction in {ev_travel_time:.2f}s (v={ev_speed*3.6:.1f} km/h)")

            # Restore Cross-Street Green once EV is 25m past junction
            if ev_passed_stopline and not restore_triggered and ev_road == "edge_east_out" and ev_pos >= 25.0:
                if phase_state == "PREEMPT_GREEN":
                    restore_triggered = True
                    phase_state = "RECOVER_YELLOW"
                    phase_timer = 3.0
                    traci.trafficlight.setRedYellowGreenState("node_center", "ryy")
                    traci.trafficlight.setPhaseDuration("node_center", 999.0)
                    print(f"[{sim_time:5.1f}s] [SIGNAL] Ambulance exited junction -> Restoring Cross-Street Green")

            # Monitor EV braking, stops, and safety buffer on approach & exit
            if ev_road in ("edge_west_in", "edge_east_out"):
                is_braking_now = (ev_accel < -2.5)
                if is_braking_now and not was_ev_braking:
                    ev_braking_episodes += 1
                was_ev_braking = is_braking_now

                if has_ev_accelerated and ev_speed < 0.5 and not ev_passed_stopline:
                    ev_complete_stops += 1

                leader = traci.vehicle.getLeader(ev_id, dist=40.0)
                if leader is not None:
                    _, leader_gap = leader
                    if leader_gap < 5.0:
                        clearance_violations += 1

            # Inspect queued/moving civilian vehicles on edge_west_in
            l0_vehs = []
            l1_positions = []
            l1_vehs = []
            for vid in active_ids:
                if vid == ev_id or vid.startswith("cross"):
                    continue
                if traci.vehicle.getRoadID(vid) == "edge_west_in":
                    lane_idx = traci.vehicle.getLaneIndex(vid)
                    pos = traci.vehicle.getLanePosition(vid)
                    spd = traci.vehicle.getSpeed(vid)
                    if lane_idx == 0:
                        l0_vehs.append((vid, pos, spd))
                    elif lane_idx == 1:
                        l1_positions.append(pos)
                        l1_vehs.append((vid, pos, spd))

            # Sort front-to-back from stopline (largest pos = Rank 1)
            l0_vehs.sort(key=lambda x: x[1], reverse=True)

            # Check merge completions on approach or departure edge
            for vid in list(merge_targets):
                if vid in active_ids and traci.vehicle.getLaneIndex(vid) == 1 and vid not in merged_completed:
                    merged_completed.add(vid)
                    print(f"[{sim_time:5.1f}s] [MERGE COMPLETE] {vid} established in Lane 1")

            if ev_road == "edge_west_in":
                dist_to_stop = max(0.0, STOPLINE_POS - ev_pos)
                eta_ev = dist_to_stop / max(5.0, ev_speed)

                if use_cchlp:
                    # Run PyTorch DriverYieldingMLP + Poisson-Binomial Quantile on queued L0 vehicles
                    if not preempt_triggered and len(l0_vehs) > 0:
                        p_list = []
                        for rank_idx, (vid, pos, spd) in enumerate(l0_vehs, start=1):
                            d_ev_car = max(5.0, pos - ev_pos)
                            t_dead = max(0.5, d_ev_car / max(5.0, ev_speed))
                            q_norm = rank_idx / 25.0
                            adj_gap = compute_adjacent_lane1_gap(pos, l1_positions)
                            has_app = 1.0
                            trait = 0.35
                            siren_db = min(95.0, max(55.0, 110.0 - 20.0 * math.log10(max(10.0, d_ev_car))))
                            feat = np.array([[d_ev_car, ev_speed, t_dead, q_norm, adj_gap, has_app, trait, siren_db]], dtype=np.float32)
                            feat_norm = (feat - means) / stds
                            with torch.no_grad():
                                p_i = float(model(torch.from_numpy(feat_norm)).item())
                            p_list.append(p_i)

                        # Invert 95% quantile for non-yielding residual blockers
                        n_crit_pb, _, e_rem = evaluate_poisson_binomial_quantile(p_list, epsilon=0.05)
                        n_crit = max(1, min(len(l0_vehs), max(2, n_crit_pb)))
                        t_clear = T_LOST + n_crit * SAT_HEADWAY
                        t_lead = T_TRANS + t_clear
                        # Account for EV acceleration up to 27.78 m/s
                        eta_eff = dist_to_stop / 26.5

                        if eta_eff <= t_lead + 3.5:
                            preempt_triggered = True
                            phase_state = "TRANS_YELLOW"
                            phase_timer = T_YELLOW
                            traci.trafficlight.setRedYellowGreenState("node_center", "yrr")
                            traci.trafficlight.setPhaseDuration("node_center", 999.0)
                            print(
                                f"[{sim_time:5.1f}s] [CC-HLP PREEMPT] ETA={eta_eff:.2f}s <= T_lead+3.5={t_lead+3.5:.2f}s | "
                                f"MLP N_crit={n_crit} (E[rem]={e_rem:.2f}) -> TRANS_YELLOW"
                            )

                            # Assign Dual-Action roles right when preemption engages
                            assigned_roles = True
                            for rank_idx, (vid, pos, spd) in enumerate(l0_vehs, start=1):
                                if rank_idx <= n_crit:
                                    forward_cleared.add(vid)
                                else:
                                    merge_targets.add(vid)
                                    # Enable strategic/cooperative lane change into Lane 1
                                    traci.vehicle.changeLane(vid, 1, 8.0)
                                    print(f"[{sim_time:5.1f}s] [ZIPPER MERGE] Rank #{rank_idx} ({vid}) -> Lane 1")

                    # Continuous cooperative courtesy easing for original Lane 1 vehicles while merges are active
                    if assigned_roles and len(merged_completed) < len(merge_targets):
                        for vid, pos, spd in l1_vehs:
                            if vid in merge_targets or vid in eased_lane1_cars:
                                continue
                            if any(abs(pos - p0) < 18.0 and pos < p0 + 4.0 for _, p0, _ in l0_vehs):
                                target_slow = max(4.5, spd - 2.5)
                                traci.vehicle.slowDown(vid, target_slow, 2.0)
                                eased_lane1_cars.add(vid)
                                print(f"[{sim_time:5.1f}s] [COURTESY EASING] {vid} easing speed to {target_slow:.1f} m/s to widen pocket")

                        # Re-assert lane change for any target still in Lane 0
                        for vid, pos, spd in l0_vehs:
                            if vid in merge_targets and vid not in merged_completed:
                                traci.vehicle.changeLane(vid, 1, 5.0)
                else:
                    # Baseline: Static 300m trigger (no Dual-Action lane clearing)
                    if dist_to_stop <= 300.0 and not preempt_triggered:
                        preempt_triggered = True
                        phase_state = "TRANS_YELLOW"
                        phase_timer = T_YELLOW
                        traci.trafficlight.setRedYellowGreenState("node_center", "yrr")
                        traci.trafficlight.setPhaseDuration("node_center", 999.0)
                        print(f"[{sim_time:5.1f}s] [BASELINE PREEMPT] Static 300m trigger actuated (dist={dist_to_stop:.1f}m)")

            # Departure-leg yielding past intersection on edge_east_out (keep EV corridor clear)
            if use_cchlp and ev_passed_stopline:
                for vid in active_ids:
                    if vid == ev_id or vid.startswith("cross"):
                        continue
                    if traci.vehicle.getRoadID(vid) == "edge_east_out" and traci.vehicle.getLaneIndex(vid) == 0:
                        if traci.vehicle.getLanePosition(vid) > ev_pos:
                            traci.vehicle.changeLane(vid, 1, 5.0)

            if sim_time > 90.0:
                break
    finally:
        traci.close()

    avg_cross_wait = float(np.mean(list(cross_wait_totals.values()))) if cross_wait_totals else 0.0

    print("\n" + "-" * 72)
    print(f"SUMO RESULTS ({'CC-HLP' if use_cchlp else 'BASELINE'}):")
    print(f"  * Ambulance Transit Time (to Stopline) : {ev_travel_time:.2f} s")
    print(f"  * Emergency Braking Episodes (a<-2.5)  : {ev_braking_episodes}")
    print(f"  * Complete Stops on Corridor           : {ev_complete_stops}")
    print(f"  * Clearance Violations (< 5m gap)      : {clearance_violations}")
    print(f"  * Lane 0 -> Lane 1 Completed Merges    : {len(merged_completed)}")
    print(f"  * Forward Flushed Cars (N_crit)        : {len(forward_cleared)}")
    print(f"  * Avg Cross-Street Waiting Time        : {avg_cross_wait:.2f} s")
    print("-" * 72 + "\n")

    return {
        "controller": "CC-HLP (TraCI + MLP)" if use_cchlp else "Baseline (Static 300m)",
        "travel_time_s": round(ev_travel_time, 2),
        "braking_episodes": ev_braking_episodes,
        "complete_stops": ev_complete_stops,
        "clearance_violations": clearance_violations,
        "merged_to_lane1": len(merged_completed),
        "forward_flushed": len(forward_cleared),
        "avg_cross_wait_s": round(avg_cross_wait, 2),
    }


def main():
    parser = argparse.ArgumentParser(description="CC-HLP SUMO TraCI Preemption Controller")
    parser.add_argument("--gui", action="store_true", help="Launch sumo-gui instead of headless sumo")
    parser.add_argument("--only-cchlp", action="store_true", help="Run only Proposed CC-HLP")
    args = parser.parse_args()

    results = [run_sumo_traci(use_cchlp=True, gui=args.gui)]
    if not args.only_cchlp:
        results.append(run_sumo_traci(use_cchlp=False, gui=args.gui))

    csv_file = os.path.join(SCRIPT_DIR, "sumo_cchlp_benchmark_output.csv")
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    print(f"[OK] Saved real SUMO TraCI benchmark results to: {csv_file}")


if __name__ == "__main__":
    main()
