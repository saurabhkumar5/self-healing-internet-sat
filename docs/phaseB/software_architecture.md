# Software Architecture

**Document:** PB-05 Software Architecture · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026

## 1. Framework choice (closes OI-A4)

### 1.1 Options for the OBC and the EPS controller (Pico 2, RP2350)

| Option | Space heritage | Runs on RP2350 | Can run on a laptop for SIL | Effort | Score |
|---|---|---|---|---|---|
| **F Prime on Zephyr RTOS** | F Prime is NASA JPL's open-source flight software framework, used on CubeSats and on the Ingenuity Mars helicopter | Yes: the open-source PROVES Core Reference already combines F Prime with Zephyr on RP2350 | Yes (F Prime runs on Linux) | High at the start, lower later (reuse of PROVES components) | **Chosen** |
| Pico SDK + FreeRTOS | Used in many hobby and some CubeSat projects | Yes | Only with extra work | Medium | Alternative |
| CircuitPython (PySquared) | Used on PROVES kit flights | Yes | Partly | Low | Rejected: harder to give hard timing and to show flight-software practice |
| NASA cFS | Wide heritage | No (needs a larger processor and OS) | Yes | High | Rejected for these microcontrollers |

**Decision:** F Prime on Zephyr for the OBC and the EPS controller, starting from the PROVES Core Reference. Reasons: proven framework, reuse of existing RP2350 drivers and components, component models with generated code, built-in commanding, telemetry, events and ground data system, and the same code can run on Linux for software-in-the-loop tests.

### 1.2 Other software

| Part | Software | Reason |
|---|---|---|
| Payload (ESP32-S3) | ESP-IDF + TensorFlow Lite for Microcontrollers (with the ESP-NN optimised kernels) | Standard toolchain for the ESP32-S3; int8 models; camera driver available |
| Ground station controller (Pico 2) | Same F Prime/Zephyr build as the OBC radio part | One radio code base |
| Mission control | F Prime Ground Data System (GDS) + Python tools | Comes with F Prime: commanding, telemetry and event display, logging |
| User nodes (Pico 2 W) | Pico SDK, small C program | Simple; Wi-Fi page so a phone can type messages |
| Simulation and analysis | Python (NumPy, SGP4/Skyfield, NetworkX, PyTorch for training) | Already used in Phases A and B |
| Doctor model training | PyTorch, exported to int8 TensorFlow Lite | Trained on Earth, uploaded over the link (SYS-018) |

## 2. OBC software components (F Prime)

| Component | Job | Requirements |
|---|---|---|
| ModeManager | Runs the mode state machine (PB-02) | SYS-040 |
| Scheduler (rate groups 1 Hz and 10 Hz) | Calls components on time; starts doctor windows | SYS-013 |
| RadioManager | Drives the SX1262; frames, adaptive spreading factor, duty limits | SYS-001, SYS-004, SYS-006 |
| MessageStore | Stores, indexes and delivers user messages; FRAM index, microSD records | SYS-002, SYS-003, SYS-007 |
| UserRegistry | Keeps the list of served users | SYS-031 |
| HandoverManager | Offers, sends, resumes and confirms handover blocks; reactive baseline mode | SYS-030 to SYS-036 |
| PayloadLink | UART protocol with the payload; health reports; model update relay | SYS-017, SYS-018 |
| CanBridge | CAN messages with the EPS controller; heartbeat | SYS-041, SYS-042 |
| TimeSync | GNSS time, distributes time over CAN | SYS-043 |
| Housekeeping | Collects telemetry, builds the 48-byte summary | SYS-012 |
| CommandDispatcher (F Prime) | Checks and runs telecommands (sequence + CRC) | SYS-044 |
| Health / watchdog stroke (F Prime) | Checks component health, strokes the heartbeat | SYS-041 |

## 3. EPS controller software components (F Prime)

| Component | Job | Requirements |
|---|---|---|
| PowerMonitor | Reads INA3221 x2 at 1 Hz; detects over-current within 100 ms using the alert pins and fast polling | SYS-012, SYS-045 |
| ThermalMonitor | Reads DS18B20 x3 | SYS-012 |
| LoadSwitchControl | Switches the four lines; power-cycles a line after over-current | SYS-045, SYS-054 |
| ObcSupervisor | Watches the OBC heartbeat; resets the OBC after 5 s of silence | SYS-041 |
| BatteryEstimator | Estimates charge from voltage and current | SYS-051, SYS-053 |
| CanBridge | Same as on the OBC | SYS-042 |

## 4. Payload software (ESP-IDF tasks)

| Task | Job | Requirements |
|---|---|---|
| LinkTask | UART protocol with the OBC | SYS-017 |
| CaptureTask | Takes a visible image (96 x 96 grayscale) and 15 thermal frames (0.5 Hz or faster) with the LED on | SYS-010, SYS-011 |
| FeatureTask | Hot-spot location, temperature rise, efficiency and voltage-drop features from the telemetry window | SYS-012 |
| InferenceTask | Runs the fusion model (int8); falls back to the telemetry-only model if a camera fails | SYS-014, SYS-015, SYS-019 |
| ReportTask | Builds the 64-byte health report | SYS-017 |
| ModelUpdateTask | Writes a new model to a spare flash slot, checks the CRC-32, switches or rolls back | SYS-018 |

## 5. Data flow during one doctor cycle

```
Scheduler (every 10 min) -> ModeManager: nominal -> doctor
ModeManager -> CanBridge -> EPS: switch on payload and thermal camera lines
PayloadLink -> payload: Doctor start + telemetry window (last 60 s)
payload: capture -> features -> inference -> health report (64 B)
payload -> PayloadLink -> OBC: health report
OBC: store report in FRAM; queue for downlink
  if predicted time to failure < threshold: ModeManager -> handover
  else: ModeManager -> nominal; EPS switches payload lines off
```

## 6. Software-in-the-loop (SIL) plan for Phase C

F Prime components run on Linux. Simulated drivers replace the radio, sensors and cameras:

| Real part | Simulated by |
|---|---|
| SX1262 radio | Network simulator with passes from `sim/orbit` and packet loss |
| INA3221, DS18B20 | Digital twin power and thermal model with fault injection |
| Cameras | Synthetic thermal and visible frames with injected hot spots |
| Sat B | A second F Prime instance |

## 7. Software development rules

From the product assurance plan (PA-06): coding standard inspired by MISRA C, compiler warnings as errors, static analysis (cppcheck, clang-tidy), unit tests for every component, all tests run in GitHub Actions on every push. Software reviews follow the system reviews (SRR, PDR, CDR, QR) as in ECSS-E-ST-40C (tailored).
