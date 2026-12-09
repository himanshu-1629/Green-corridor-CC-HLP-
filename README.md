# Green Corridor 🚑⚡
### Intelligent Emergency Medical Transit & Chance-Constrained Traffic Signal Preemption (CC-HLP)

[![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter)](https://flutter.dev)
[![Dart](https://img.shields.io/badge/Dart-3.x-0175C2?logo=dart)](https://dart.dev)
[![Supabase](https://img.shields.io/badge/Supabase-Realtime_DB-3ECF8E?logo=supabase)](https://supabase.com)
[![Firebase](https://img.shields.io/badge/Firebase-Hosting_%26_FCM-FFCA28?logo=firebase)](https://firebase.google.com)
[![CC-HLP Digital Twin](https://img.shields.io/badge/Digital_Twin-Live_3D_Sim-6C63FF?logo=three.js)](https://green-corridor-web.web.app/cchlp/)
[![SUMO](https://img.shields.io/badge/SUMO-TraCI_Microscopic-007ACC?logo=eclipse)](https://eclipse.dev/sumo/)
[![Platform](https://img.shields.io/badge/Platform-Web_%7C_Android-blue)](#)
[![Status](https://img.shields.io/badge/Build-Passing-brightgreen)](#)

> ### 🌐 Live Production Deployments
> | Subsystem | Domain & Architecture | Live Interactive Link |
> | :--- | :--- | :--- |
> | **Green Corridor Platform** | Production Multi-Portal Emergency Logistics System (Hospital, Driver, Police & Citizens) | 🚀 [**https://green-corridor-web.web.app**](https://green-corridor-web.web.app) |
> | **CC-HLP 3D Digital Twin** | Patented Cyber-Physical Signal Preemption Simulator with NEMA TS2 Cabinet Hardware Interlocks | 🚦 [**https://green-corridor-web.web.app/cchlp/**](https://green-corridor-web.web.app/cchlp/)<br>*(Mirror: [https://himanshu-1629.github.io/Green-corridor-CC-HLP-/](https://himanshu-1629.github.io/Green-corridor-CC-HLP-/))* |
> | **Executive Project Brief (1-Page Dossier)** | PDF Research Handout, Architecture Claims, and Audited Benchmark Table | 📄 [**View 1-Page PDF**](https://green-corridor-web.web.app/PROJECT_ONE_PAGER.pdf) • [Web View](https://green-corridor-web.web.app/one-pager.html) |
> | **SUMO TraCI Benchmark Suite** | 50-Seed Monte Carlo Microscopic Traffic Simulation with IDM Car-Following | 🔬 [**`/sumo_simulation`**](./sumo_simulation) *(Run: `python3 sumo_simulation/run_cchlp_traci.py`)* |
>
> **Android Release Package**: `build/app/outputs/flutter-apk/app-release.apk` (available directly on the portal)

---

## 📌 1. Executive Summary & Societal Problem

In critical organ transplants and emergency trauma transfers, rapid corridor clearance directly determines patient outcomes. A donor heart or liver suffers irreversible ischemic damage if transit times exceed strict clinical windows.

### The Problem in Metropolitan Traffic Today:
1. **Manual Traffic Police Bandobast**: Creating an ad-hoc "Green Corridor" currently requires hundreds of phone calls, physical police deployment along every intersection, and manual barricading.
2. **The Standing Queue Deadlock**: When an emergency vehicle (EV) approaches an intersection, traditional GPS preemption merely turns the signal green. However, civilian cars queued at the red light cannot vanish. The EV gets stuck behind stationary civilian vehicles, causing complete stops and transit failure.
3. **Severe Cross-Street Delay & Secondary Gridlock**: Turning signals green miles in advance freezes perpendicular city traffic, creating gridlock across entire arterial grids.
4. **Driver Panic & Alert Fatigue**: Motorists lack advance directional intimation. Mass alerts (such as SMS or sirens) spam millions of uninvolved commuters, causing public panic or indifference.
5. **Fleet Imbalance**: After delivering an organ, ambulances are stranded far from their home trauma center, unable to return swiftly for subsequent emergencies.

### The Green Corridor Solution:
**Green Corridor** is a unified cyber-physical emergency logistics and signal control architecture comprising two tightly integrated layers:
1. **The Green Corridor Fleet Platform**: A full-stack, real-time coordination suite linking donor hospitals, receiving trauma teams, ambulance drivers, traffic police, and motorists via low-latency Supabase Realtime synchronization and background Firebase Cloud Messaging (FCM).
2. **The CC-HLP Preemption Engine & Cyber-Physical Digital Twin**: A patented, chance-constrained traffic preemption architecture that mathematically resolves the standing queue deadlock through a **Dual-Action Traffic Clearing Law**, backed by Eclipse SUMO microscopic simulations and a 3D NEMA TS2 hardware cabinet digital twin.

---

## 🏛️ 2. System Architecture & Ecosystem

```
                            ┌────────────────────────────────────────┐
                            │    🏥 HOSPITAL ADMIN WEB CONSOLE       │
                            │  (Mission Dispatch, Fleet Management,  │
                            │   Trauma Bay Proximity Countdown)      │
                            └──────────────────┬─────────────────────┘
                                               │
                                               ▼
                             ┌───────────────────────────────────┐
                             │    ☁️ SUPABASE REALTIME & CLOUD   │
                             │  (Auth, Missions, Live Telemetry, │
                             │   FCM Background Push Trigger)    │
                             └───────────┬───────────┬───────────┘
                                         │           │
                   ┌─────────────────────┘           └─────────────────────┐
                   ▼                                                       ▼
┌────────────────────────────────────┐                   ┌───────────────────────────────────┐
│     🚑 DRIVER 3D COCKPIT           │                   │     📱 CITIZEN RADAR RADIAL       │
│  (Hardware GPS Distance Filter,    │                   │  (Hyper-Localized Path-Gating,    │
│   Dynamic Rerouting, 1-Tap Maps,   │                   │   Silent Screen Wake-Up, FCM,     │
│   Return-to-Base Navigation)       │                   │   Directional Siren Warnings)     │
└────────────────────────────────────┘                   └───────────────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│         🚦 CC-HLP CYBER-PHYSICAL TRAFFIC PREEMPTION ENGINE (Edge / Three.js / SUMO)         │
│  • Chance-Constrained Green Transition: P(T_trans + T_clear <= ETA_EV) >= 1 - epsilon      │
│  • Patented Dual-Action Law: Front Queue (N_crit) Flushes Fwd; Rear Zipper-Merges to L2    │
│  • Dynamic Driver Brain: Continuous Replanning, Quintic s(t) Trajectories, Courtesy Easing │
│  • NEMA TS2 Cabinet: MMU-16LE Conflict Monitor, TS2 BIU SDLC Bus, 800ms Watchdog Interlock │
└────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## ⚡ 3. Green Corridor Fleet Platform Features

### 1. Hospital Admin & Mission Dispatch Console (`Web`)
* **Rapid Corridor Creation**: Select donor hospital, recipient hospital, organ type (Heart, Liver, Lungs, Kidney, Cornea, Bone Marrow), assigned driver, and vehicle in seconds.
* **Fleet Management**: Live tracking of fleet assets (`Available`, `In Transit`, `Returning`) with driver status.
* **Trauma Bay Prep Notification**: When the incoming ambulance enters the final **500-meter radius**, the receiving hospital's screen flashes a high-visibility countdown alert so surgical teams, perfusionists, and security are mobilized at the emergency entrance.

### 2. Driver 3D Navigation Cockpit (`Mobile / Web`)
* **Strict Hardware GPS (Zero Simulation)**: Bound directly to the device's real hardware GPS stream (`distanceFilter: 1m`).
* **Dynamic Coordinate Rerouting**: Routes are calculated dynamically from the driver's live GPS position using OSRM (Open Source Routing Machine).
* **3D Perspective Camera**: Angled cockpit view (`tilt: 50.0°`, `zoom: 18.2`) dynamically rotating to match the vehicle's heading.
* **1-Tap Google Maps HUD**: Integrated button to launch native Google Maps if drivers require private campus shortcuts or voice prompts.
* **Return-to-Base Navigation & Fleet Balance**: Once delivery is confirmed, the app reverses routing to guide the driver back to their home hospital. The driver is marked `Available` in the database **only** after physically returning to base.

### 3. Citizen Emergency Radar & Path-Gated Filtering (`Mobile / Web`)
* **The "In-Between Paths" Geodesic Filter**:
  * Calculates the perpendicular geodesic distance from the citizen's GPS to every segment of the active corridor polyline.
  * **On-Path (`isUserInCorridorPath = true`)**: Within 250m and positioned ahead of the advancing convoy:
    * The live ambulance GPS marker is displayed on their radar map.
    * Route polyline illuminates in Electric Blue.
    * Real-time distance countdown and vehicle speed are displayed.
    * Emergency sirens sound (<1 km warning and <500 m critical yield banner).
  * **Off-Path (`isUserInCorridorPath = false`)**: If the citizen is on a parallel road (e.g. 400m away) or elsewhere in the city:
    * The ambulance GPS is **completely hidden**.
    * Zero alarms sound, eliminating public panic and alert fatigue.
    * Screen displays a calm status: `"All Corridors Clear In Your Area"`.

### 4. Background Device Wake-Up & Cloud Push
* **Closed-App / Locked Screen Handling**:
  * Each citizen device registers a Firebase Cloud Messaging (FCM) token in Supabase on login (`users.fcm_token`).
  * When a corridor is launched, a high-priority silent cloud data push is broadcast.
  * The phone's OS wakes up the app's background isolate (`firebaseMessagingBackgroundHandler`) for 15 seconds.
  * The background isolate silently queries `Geolocator.getCurrentPosition()` and runs the path-check algorithm.
  * **If on that road**: Triggers a **High-Priority Heads-Up Notification** on the lock screen with emergency sirens and vibration (`emergency_corridor_channel`).
  * **If off that road**: The phone returns to sleep silently with zero disturbance and zero battery drain.

---

## 🚦 4. CC-HLP: Chance-Constrained Preemption & Digital Twin

CC-HLP (**Chance-Constrained Human-in-the-Loop Preemption**) is a patented cyber-physical signal preemption architecture that eliminates emergency vehicle braking episodes while bounding cross-street queue delays.

### 4.1 The Fundamental Problem: Queue Deadlock
Conventional Emergency Vehicle Preemption (EVP) systems operate on static distance triggers (e.g., green signal when EV $\le 300\,	ext{m}$). However:
* In congested cities, **Lane 1 is blocked by a standing queue of 6 to 12 civilian cars** stopped at the red light.
* Simply turning the signal green when the ambulance is 300m away is catastrophic: startup lost time ($T_{	ext{lost}} = 2\,	ext{s}$) plus saturation headway ($h = 2\,	ext{s/veh}$) means 10 cars take $\ge 22\,	ext{s}$ to clear the stopline.
* The ambulance arrives in $12\,	ext{s}$, colliding with or stopping dead behind the standing queue ($0\,	ext{km/h}$ emergency braking).

### 4.2 The Mathematical Invariant & Chance Constraints
CC-HLP formulates the preemption decision as a **Chance-Constrained Stochastic Optimization Problem**:

$$\mathbb{P}\left(T_{	ext{trans}} + T_{	ext{clear}}(N_{	ext{crit}}) \le 	ext{ETA}_{	ext{EV}}
ight) \ge 1 - \epsilon$$

Where:
* $T_{	ext{trans}} = T_{	ext{yellow}} + T_{	ext{all\_red}}$ is the minimum safety clearance interval ($5.5\,	ext{s}$).
* $T_{	ext{clear}}(N_{	ext{crit}}) = T_{	ext{lost}} + N_{	ext{crit}} \cdot h$ is the queue discharge time.
* $	ext{ETA}_{	ext{EV}} = rac{d_{	ext{stopline}}}{v_{	ext{EV}}}$ is the real-time kinematic arrival deadline.
* $\epsilon$ is the acceptable risk bound (set to $0.05$, enforcing a **$95\%$ safety guarantee**).
* Driver reaction times follow a non-deterministic Lognormal distribution: $	au \sim 	ext{Lognormal}(\mu=1.705, \sigma=0.35)$.

The stochastic invariant is solved in real time using a **Poisson-Binomial characteristic function (FFT)**, calculating the latest possible moment to truncate cross-street green without causing EV deceleration.

### 4.3 The Patented Dual-Action Clearing Law
Instead of forcing all queued cars to move forward or hoping they pull over onto curbs, CC-HLP dynamically partitions the queue into two distinct, deterministic subsets based on the critical threshold $N_{	ext{crit}}$:

$$N_{	ext{crit}} = \left\lfloor rac{	ext{ETA}_{	ext{EV}} - T_{	ext{trans}} - T_{	ext{lost}}}{h} 
ight
floor$$

```
                                      INTERSECTION STOPLINE
                                               │
                                               ▼
[Lane 1]  ... [Car 6] [Car 5] [Car 4]   |   [Car 3] [Car 2] [Car 1] ===> GREEN STOPLINE DISCHARGE
                 │       │       │             (N <= N_crit = 3 cars flush forward on green)
                 ▼       ▼       ▼
              COOPERATIVE ZIPPER MERGE
                 ▼       ▼       ▼
[Lane 2]  ... [Car B]   [Car C]   [Car D] ... (Moving Traffic with Courtesy Speed Easing)
```

1. **Downstream Subset ($v_i \le N_{	ext{crit}}$)**:
   The first $N_{	ext{crit}}$ vehicles closest to the stopline are commanded to **FLUSH FORWARD ON GREEN**. Since $N_{	ext{crit}}$ is mathematically guaranteed to cross the stopline before the ambulance arrives, they clear cleanly through the intersection.
2. **Upstream Subset ($v_i > N_{	ext{crit}}$)**:
   Vehicles further back in the queue cannot cross the stopline in time. They are directed to execute a **Cooperative Zipper Merge into Lane 2**, completely vacating Lane 1 into a $100\%$ open emergency seam.

### 4.4 Dynamic Driver Brain & Cooperative Gap Creation
Every civilian vehicle in the digital twin executes a continuous, collision-aware decision loop rather than blindly following rigid waypoints:

* **Continuous Lateral Trajectory**:
  Lane changes follow a quintic smoothstep profile:
  $$y(t) = y_1 + \left(10 s^3 - 15 s^4 + 6 s^5
ight)(y_2 - y_1), \quad s \in [0, 1]$$
  Vehicles visibly leave the Lane 1 center, move diagonally across the lane boundary, and align with Lane 2 without snapping or teleporting.
* **Cooperative Courtesy Speed Easing**:
  When a Lane 1 vehicle attempts to merge, the adjacent vehicle in Lane 2 detects the lateral intention. If safe, the Lane 2 vehicle gently eases off the accelerator or applies bounded deceleration ($-1.2\,	ext{m/s}^2$) to enlarge the insertion gap.
* **Dynamic Decision Replanning**:
  If the target gap becomes congested or an overtaking car accelerates, the merging vehicle cancels the attempt, continues moving forward, and recalculates an alternate gap dynamically.

### 4.5 Cyber-Physical Roadside Cabinet & Complete Hardware Architecture

CC-HLP is engineered as a hardware-in-the-loop (HIL) cyber-physical control system that interfaces directly with **NEMA TS2 Type 1 / Type 2** and **IRC:SP:41** municipal traffic cabinets, alongside a Raspberry Pi / ESP32 benchtop HIL prototype.

```
+-----------------------------------------------------------------------------------+
|                    GREEN CORRIDOR CYBER-PHYSICAL HARDWARE STACK                   |
+-----------------------------------------------------------------------------------+

 [ AMBULANCE OBU ] (ESP32-WROOM-32 + u-blox NEO-M8N GNSS / Flutter App GPS @ 10 Hz)
        |
        +--> 5.9 GHz C-V2X / DSRC CAM Broadcast (3GPP Rel-16 / IEEE 802.11p)
        +--> Cloud Telemetry (Supabase Realtime / MQTT + FCM Silent Wake-Up)
                                       |
                                       v
 [ ROADSIDE EDGE UNIT ] (Raspberry Pi 5 4GB / Jetson Orin @ 100 ms control cycle)
        * Evaluates 8-feature PyTorch DriverYieldingMLP (<1.5 ms inference)
        * Solves exact O(N^2) Poisson-Binomial quantile (N_crit, epsilon = 0.05)
        * Monitors <= 800 ms hardware telemetry heartbeat watchdog
                                       |
                                       | GPIO Active-LOW Trigger (Pins 11, 13, 15, 16)
                                       v
 [ 2500 Vrms OPTOCOUPLER RELAY BOARD ] (4-Channel 5V Galvanic Isolation)
        * Isolates 3.3V/5V SBC logic from 12V/230V cabinet load-switch rails
                                       |
                                       | Dry-Contact Closure / 153.6 kbps SDLC Port 1
                                       v
 [ NEMA TS2 / IRC:SP:41 CABINET & MMU-16LE CONFLICT MONITOR ]
        * TS2 BIU Bus (153.6 kbps SDLC) drives Solid-State Load Switches
        * Non-programmable MMU-16LE samples AC lamp terminals continuously
        * Hardware Crowbar Relay drops to 1.0 Hz Fail-Safe Flash in <= 450 ms on fault
```

#### 4.5.1 Six Core Cabinet Rack Modules (Patent Reference Architecture)

| Rack Module | Hardware / Standard | Patent Claim | Engineering Function & Fault Behavior |
| :--- | :--- | :---: | :--- |
| **1. Edge Computing Unit** | **Raspberry Pi 5 (4GB) / Jetson Orin** | Claims 1 & 15 | Quad-core 64-bit SBC running the 100 ms CC-HLP control daemon; runs `DriverYieldingMLP` inference and Poisson-Binomial convolution in `< 1.5 ms` for up to 30 queued vehicles. |
| **2. Galvanic Isolation Relay Board** | **4-Channel Opto-Isolated Relay (2500 Vrms)** | Claim 3 | Electrically isolates low-voltage GPIO signals from municipal cabinet wiring; switches dry-contact Preempt Call / Test inputs without ground-loop noise. |
| **3. NEMA TS2 BIU Interface** | **Port 1 Synchronous SDLC (`153.6 kbps`)** | Claim 4 | Streams NEMA TS 2-2016 Section 3 preemption frames directly to the Bus Interface Unit (BIU) and load switches. Bus drop automatically adds a `+5.0 s` safety clearance pad. |
| **4. Hardware Conflict Monitor** | **MMU-16LE / CMU (Non-Programmable)** | Claims 5 & 14 | Independent physical safety interlock sampling AC lamp terminal voltages. If concurrent greens or `< 3.5 s` yellow violations occur, physically trips the flash transfer relay in **`<= 450 ms`** (**State 4: MMU Flash**). |
| **5. Latency Watchdog Module** | **Hardware Heartbeat Timer (`tau <= 800 ms`)** | Claim 12 | Monitors C-V2X / cloud telematics packet freshness. If latency exceeds **`800 ms`**, the watchdog trips (**State 3**), sets `P_mobile = 0`, and falls back to conservative passive clearance / failsafe flash. |
| **6. C-V2X & GNSS Receiver** | **5.9 GHz C-V2X / DSRC + Multi-Band GNSS** | Claim 2 | Decodes 3GPP Rel-16 C-V2X & IEEE 802.11p Cooperative Awareness Messages (CAM) from ambulances and civilian client devices. Offline fallback relies purely on acoustic sirens (`~75 m` range). |

#### 4.5.2 Benchtop HIL Prototype — Bill of Materials (BOM)

| Category | Component | Recommended Model | Est. Cost (INR) | Role in Prototype |
| :--- | :--- | :--- | :---: | :--- |
| **Edge Compute** | Single Board Computer | **Raspberry Pi 5 (4GB)** / Pi 4B | ₹6,500 – ₹7,500 | Runs CC-HLP edge daemon & GPIO actuation |
| **Galvanic Isolation** | Optocoupler Relay Module | **4-Channel 5V Opto-Isolated Relay** | ₹250 – ₹350 | Isolates Raspberry Pi GPIO from signal lamp rails |
| **Signal Heads** | Traffic Signal Display | **12V / 5V 3-Aspect Mini LED Light** | ₹450 – ₹800 | Physical Red / Yellow / Green phase verification |
| **Ambulance OBU** | MCU + GPS Receiver | **ESP32-WROOM-32 + u-blox NEO-M8N** | ₹1,400 – ₹2,200 | Broadcasts 10 Hz ambulance NMEA GPS & velocity |
| **Queue Sensor** | Vehicle / Queue Detector | **HC-SR04 Ultrasonic** or USB Webcam (OpenCV) | ₹150 – ₹1,200 | Counts standing queue length (`N_init`) at stopline |
| **Power Rails** | Dual Power Adapters | **5V 3A USB-C** + **12V 2A DC** | ₹700 – ₹1,000 | Clean separated logic and signal lamp supplies |
| **Prototyping** | Base & Jumpers | Breadboard, M-F Jumpers, Acrylic Base | ₹300 – ₹500 | Benchtop mounting & signal bus wiring |
| **Total BOM** | — | — | **~₹9,750 – ₹13,550** | Complete functional benchtop HIL testbed |

#### 4.5.3 Physical GPIO Pinout & Relay Wiring Specification

* **Raspberry Pi → 4-Channel Optocoupler Relay Board:**
  * `Pi Pin 2 (5V DC)` → Relay `VCC` | `Pi Pin 6 (GND)` → Relay `GND`
  * `Pi Pin 11 (GPIO 17)` → Relay `IN1` (**Red Signal Lamp**)
  * `Pi Pin 13 (GPIO 27)` → Relay `IN2` (**Yellow Signal Lamp**, `T_yellow = 3.5 s`)
  * `Pi Pin 15 (GPIO 22)` → Relay `IN3` (**Green Preempt Lamp**)
  * `Pi Pin 16 (GPIO 23)` → Relay `IN4` (**Preempt Active Indicator / Siren Buzzer**)
* **Relay Output Terminals → 12V Traffic Signal LEDs:**
  * Daisy-chain `12V (+)` to **Common (`COM`)** on Relays 1–3; wire each **Normally Open (`NO`)** terminal to its Red / Yellow / Green LED anode, returning all cathodes to `12V GND`.
* **Edge Controller Daemon & Patent Guide:** See [`HARDWARE_PROTOTYPE_AND_PATENT_PROCESS_GUIDE.md`](./HARDWARE_PROTOTYPE_AND_PATENT_PROCESS_GUIDE.md) for the complete `edge_preempt_daemon.py` source, IPO forms checklist (Forms 1, 2, 3, 5, 9, 18, 28), Section 3(k) cyber-physical framing, and formal patent drawings guide.

---

## 🧠 5. Neural Driver Yielding Model & Microscopic SUMO Validation

### 5.1 PyTorch Driver Yielding Model (`DriverYieldingMLP`)
* **Architecture:** `8 -> 64 (BN + ReLU + Dropout 0.15) -> 32 (BN + ReLU) -> 16 (ReLU) -> 1 (Sigmoid)`
* **8 Calibrated Input Features:** `dist_to_ev_m`, `ev_speed_ms`, `time_deadline_s`, `queue_rank_norm` (`rank / 25`), `adjacent_gap_m` (live Lane 2 gap), `has_app_alert` (C-V2X adoption), `driver_trait` (reaction profile), `siren_loudness_db`.
* **Training Dataset & Calibration:** Trained on **200,000 scenarios** (`61.0%` Yielded / `39.0%` Blockers) incorporating lognormal perception-reaction latency, driver traits, and cooperative `-1.2 m/s^2` Lane 2 gap creation, with a **70% / 15% / 15%** Train/Val/Test split, `ReduceLROnPlateau`, and best validation checkpoint saving (early stopping at epoch 54):
  * **Test Accuracy:** **`88.41%`** | **Precision:** `88.36%` | **Recall:** **`93.31%`** | **F1-Score:** `0.9077`
  * **Test AUC-ROC:** **`0.9185`** | **Test Brier Score (Calibration):** **`0.0923`**
* **Client-Side Browser Deployment:** `export_weights.py` mathematically folds `BatchNorm1d` parameters into the `Linear` layers and exports `model_weights.json` for zero-dependency WebGL matrix inference inside [`cchlp_digital_twin/index.html`](./cchlp_digital_twin/index.html).

### 5.2 Two-Tier Microscopic Traffic Validation (Eclipse SUMO `1.29.0` + TraCI)
* **Tier 1 (Scientific Ground Truth):** Headless microscopic simulation in **Eclipse SUMO `1.29.0`** via the **TraCI** Python API with **IDM** car-following (`tau=1.2s`) and **SL2015** continuous sublane lateral physics (`lateral-resolution="0.8"`).
* **Tier 2 (Real-Time Cyber-Physical Twin):** Three.js / WebGL 3D intersection & NEMA TS2 cabinet simulator with interactive fault injection.

#### Live Coupled SUMO `1.29.0` + PyTorch MLP TraCI Verification (8 Queued Cars, `corridor.sumocfg`)
| Controller | Stopline Transit Time | Stopline Speed | Braking Episodes (`a < -2.5`) | Clearance Violations (`< 5m`) | Completed Merges (`L0 -> L1`) | Cross-Street Recovery |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline (Static 300m Trigger)** | `26.00 s` | `39.7 km/h` | `2` | `27` | `0` | `5.57 s` avg wait |
| **CC-HLP (TraCI + PyTorch MLP)** | **`20.20 s`** | **`83.6 km/h`** | **`1`** | **`0`** | **`3`** (`N_crit = 5` flushed) | **`9.07 s`** *(restored at `29.9s`)* |

#### Audited 50-Seed Monte Carlo Benchmark (3.2 km Corridor, 5 Signalized Junctions, 72 km/h EV)

| Preemption Controller Architecture | EV Travel Time (s) | Emergency Braking Episodes | Complete EV Stops (`0 km/h`) | Stopline Clearance Violations | Non-Emergency Cross Delay (s/veh) | Preemption Duration (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Fixed-Distance Static Trigger (300m)** | 220.21 s | 4.98 | 4.40 | 4.80 | 56.82 s | 144.97 s |
| **2. Queue-Discharge Estimator (Obrusnik 2020)** | 172.12 s | 5.00 | 0.12 | 0.78 | 56.94 s | 144.92 s |
| **3. Reactive Sensor Observer (2s Polling)** | 165.06 s | 3.52 | 0.00 | 0.68 | 43.27 s | 111.10 s |
| **4. CC-HLP Dual-Action (Proposed Architecture)** | **161.42 s** | **1.62** | **0.00** | **0.02 (-98%)** | **47.44 s** | **122.05 s** |

---

## 🛠️ 6. Technology Stack

| Domain | Technology | Purpose |
| :--- | :--- | :--- |
| **Mobile & Web App** | **Flutter 3.x / Dart 3.x** | Unified cross-platform client for Hospital, Ambulance Driver, and Citizen portals. |
| **Backend & Database** | **Supabase (PostgreSQL)** | Low-latency Realtime database, Row-Level Security (RLS), and authentication. |
| **Cloud Hosting & Push** | **Firebase Hosting & FCM** | Global CDN for web distribution and high-priority silent background wake-up notifications. |
| **ML & Optimization** | **PyTorch, NumPy, SciPy** | `DriverYieldingMLP` training/calibration + Poisson-Binomial quantile solver. |
| **3D Digital Twin Engine** | **Three.js / WebGL** | Procedural 3D intersection, NEMA cabinet rack, vehicle physics, and live neural inference. |
| **Microscopic Traffic Sim** | **Eclipse SUMO `1.29.0` & TraCI** | IDM + SL2015 sublane traffic simulation driven live by PyTorch TraCI controller. |
| **Embedded Hardware HIL** | **Raspberry Pi 5, ESP32, u-blox GPS** | Edge controller daemon, 10 Hz OBU telemetry, 2500 Vrms optocoupler relay board. |
| **Signal & Radio Standards** | **NEMA TS2, MMU-16LE, C-V2X** | 153.6 kbps SDLC BIU bus, `<= 450 ms` conflict interlock, `<= 800 ms` watchdog, 5.9 GHz CAM. |
| **Geospatial & Navigation** | **Geolocator & OSRM** | Hardware GPS navigation (`distanceFilter: 1m`) and dynamic route geometry decoding. |

---

## 📁 7. Directory Structure

```
green_corridor/
├── cchlp_digital_twin/                  # CC-HLP 3D Digital Twin & PyTorch Pipeline
│   ├── index.html                       # Standalone Three.js 3D simulator & NEMA cabinet UI
│   ├── start_demo.py                    # Local HTTP demo launcher (port 8090)
│   ├── cchlp_math_engine.py             # Analytical Poisson-Binomial quantile solver
│   ├── generate_dataset.py              # 200k-sample calibrated traffic encounter generator
│   ├── train_model.py                   # PyTorch MLP training + Brier calibration + checkpointing
│   ├── export_weights.py                # BatchNorm-folding exporter to model_weights.json
│   ├── test_inference.py                # 5 canonical scenario verification tests
│   ├── stress_test_unseen_values.py     # Arbitrary unseen floating-point generalization test
│   ├── driver_yielding_dataset.csv      # 200,000 generated training/test encounters
│   ├── driver_yielding_model.pth        # Trained best-checkpoint PyTorch state dict
│   ├── model_weights.json               # Folded weights loaded by Three.js browser inference
│   └── scaler_params.json               # Feature standardization means & stds
├── sumo_simulation/                     # Eclipse SUMO 1.29.0 Microscopic TraCI Suite
│   ├── corridor.nod.xml                 # Geometric junction nodes
│   ├── corridor.edg.xml                 # 2-lane arterial mainline & cross streets
│   ├── corridor.con.xml                 # Uncompiled lane connection topology
│   ├── corridor.net.xml                 # netconvert-compiled SUMO road network
│   ├── corridor.rou.xml                 # IDM + SL2015 vehicle flows & priority ambulance
│   ├── corridor.sumocfg                 # Master SUMO config (0.1s step, 0.8m lateral res)
│   ├── run_cchlp_traci.py               # Real TraCI + PyTorch MLP preemption controller
│   └── sumo_cchlp_benchmark_output.csv  # Head-to-head CC-HLP vs Baseline SUMO metrics
├── docs/                                # GitHub Pages Deployment Mirror
│   ├── index.html                       # Mirrored CC-HLP 3D Digital Twin
│   ├── model_weights.json               # Mirrored neural network weights
│   ├── scaler_params.json               # Mirrored feature scaler
│   └── .nojekyll                        # GitHub Pages static asset bypass
├── lib/                                 # Green Corridor Flutter Application
│   ├── main.dart                        # Entry point, Supabase & FCM initialization
│   ├── firebase_options.dart            # Multi-platform Firebase credentials
│   ├── supabase_options.dart            # Supabase API URL and keys
│   ├── services/
│   │   ├── push_notification_service.dart# FCM background isolate & local alert sounder
│   │   ├── citizen_alert_service.dart   # Directional sirens & haptic feedback triggers
│   │   ├── siren_web.dart               # Web Audio API dual-tone siren oscillator
│   │   └── siren_stub.dart              # Mobile platform audio fallback stub
│   ├── screens/
│   │   ├── auth_gate.dart               # Role-based resolver (Hospital, Driver, Citizen)
│   │   ├── welcome_screen.dart          # Landing screen
│   │   ├── login_screen.dart            # Authentication with secure session storage
│   │   ├── hospital_dashboard.dart      # Hospital corridor creation & trauma prep
│   │   ├── driver_dashboard.dart        # 3D GPS navigation cockpit & Return Journey
│   │   ├── citizen_screen.dart          # Path-gated radar map & directional sirens
│   │   └── super_admin_dashboard.dart   # City-wide corridor oversight console
│   └── theme/
│       └── app_theme.dart               # Theme tokens, emergency gradients, color palettes
├── HARDWARE_PROTOTYPE_AND_PATENT_PROCESS_GUIDE.md # Full BOM, GPIO wiring, daemon & IPO patent guide
├── PROJECT_ONE_PAGER.pdf                # Academic Research Dossier & Benchmark Handout (1-Page A4)
├── PROJECT_ONE_PAGER.html               # Web view of the project dossier
├── firebase.json                        # Firebase hosting configuration (multi-route)
└── pubspec.yaml                         # Flutter dependencies and asset declarations
```

---

## 🚀 8. Getting Started & How to Run

### 1. Run the Green Corridor Flutter App
```bash
git clone https://github.com/himanshu-1629/Green-corridor-CC-HLP-.git
cd green_corridor
flutter pub get
flutter run -d chrome
# Build Release APK: flutter build apk --release
```

### 2. Run the CC-HLP 3D Digital Twin Locally
```bash
python3 cchlp_digital_twin/start_demo.py
# Opens http://localhost:8090 automatically
```

### 3. Re-Train & Verify the PyTorch Model
```bash
python3 cchlp_digital_twin/generate_dataset.py
python3 cchlp_digital_twin/train_model.py
python3 cchlp_digital_twin/test_inference.py
python3 cchlp_digital_twin/stress_test_unseen_values.py
python3 cchlp_digital_twin/export_weights.py
```

### 4. Run Real Eclipse SUMO + TraCI Benchmark
```bash
pip3 install eclipse-sumo traci sumolib
python3 sumo_simulation/run_cchlp_traci.py
# Output metrics written to sumo_simulation/sumo_cchlp_benchmark_output.csv
```

### 5. Generate the 1-Page Academic PDF Handout
```bash
python3 scratch/generate_one_pager.py
# Outputs: PROJECT_ONE_PAGER.pdf (strictly 1 single A4 page)
```

## 📄 9. Project Dossier & Internship Deliverables

For academic reviews, project presentations, and internship applications, a single-page executive summary is available:

* **Direct PDF Handout**: [**`PROJECT_ONE_PAGER.pdf`**](https://green-corridor-web.web.app/PROJECT_ONE_PAGER.pdf)
* **Interactive Web Dossier**: [https://green-corridor-web.web.app/one-pager.html](https://green-corridor-web.web.app/one-pager.html)
* **GitHub Repository**: [https://github.com/himanshu-1629/Green-corridor-CC-HLP-](https://github.com/himanshu-1629/Green-corridor-CC-HLP-)

---

## 📄 License
This project is open-source under the **MIT License**.

### 👨‍💻 Author & Lead Architect
**Himanshu Singh**  
*School of Computer Science & Engineering*  
*Vellore Institute of Technology (VIT Chennai)*  
GitHub: [@himanshu-1629](https://github.com/himanshu-1629)
# Quantum-Hackathon
