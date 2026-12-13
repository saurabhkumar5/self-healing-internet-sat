# Mission and System Requirements

**Document:** PA-01 Requirements · **Phase:** A, updated in B · **Version:** 0.2 · **Date:** 13 December 2026

## 0. Changes in version 0.2 (Phase B, before the SRR)

| Requirement | Change | Reason |
|---|---|---|
| SYS-018 | Mission parent MR-04 added | Knowledge graph: no mission-requirement parent |
| SYS-041 | Watchdog done by the independent EPS controller | Architecture: second Pico 2 is the supervisor (OI-A1) |
| SYS-042 | CAN between main computer and EPS controller; payload over UART; parent MR-04 added | Architecture: two Pico-CAN-B modules fit the two Pico 2 boards; knowledge graph: no mission parent |
| SYS-036 | New: handover link | Architecture |
| SYS-037 | New: full service on Sat B after takeover | Knowledge graph: Sat B could not accept commands, adapt the data rate or keep messages across resets |
| SYS-054 | New: switchable power lines | Architecture (load switches) |
| SYS-063 | New: watched bay layout | Camera field of view (OI-A3) |
| SYS-092 | New: cost tracking | Knowledge graph: MR-10 had no system requirement |

## 1. How to read this document

- **MR-xx** are mission requirements: what the mission must achieve.
- **SYS-xxx** are system requirements: what the system must do or be, derived from the MR.
- Every requirement has one verification method: **T** test, **A** analysis, **I** inspection, **R** review of design.
- **Where** says on which model it is verified: SIM (software simulation), SIL (software-in-the-loop), FS (FlatSat), HIL (hardware-in-the-loop), EM (3U engineering model), DOC (documents only).
- "Shall" is mandatory. "Should" is a goal.

## 2. Mission requirements

| ID | Requirement | Source | Method |
|---|---|---|---|
| MR-01 | The mission shall provide store-and-forward messaging between ground user nodes and a ground station through the satellite. | OBJ-1 | T |
| MR-02 | At least 99 % of messages accepted by the satellite shall be delivered in the demonstration, with no message lost while the satellite is healthy. | OBJ-1, N-2 | T |
| MR-03 | The mission shall show in simulation a 5G/6G NTN constellation with beams and satellite-to-satellite handover, with measured coverage and delay. | OBJ-2 | A |
| MR-04 | The satellite shall predict onboard the failure of the target parts T1 to T4 (see section 4) by fusing visible images, thermal images and telemetry. | OBJ-3 | T |
| MR-05 | Health information shall be downlinked as small reports of at most 64 bytes; raw video shall not be downlinked. | OBJ-4 | T |
| MR-06 | On a predicted failure, the satellite shall hand over its stored messages and its user list to another satellite before the failure, with zero message loss in the demonstration. | OBJ-5 | T |
| MR-07 | The mission shall compare (a) proactive with reactive handover and (b) the fusion doctor with a telemetry-only baseline, on the same data. | OBJ-6 | A |
| MR-08 | The satellite shall follow the 3U CubeSat form factor and mass limit of the CubeSat Design Specification Rev. 14.1. | PTS-01, PTS-02 | I |
| MR-09 | Mission analysis shall use a 500 km circular sun-synchronous orbit with the descending node at 10:30 local time. | OI-03, trade-off TO-05 | R |
| MR-10 | The hardware cost of the engineering model, ground station and tools shall not exceed 750 EUR. | N-7 | R |
| MR-11 | The project shall follow the tailored ECSS phases, with every phase document and review stored in the repository. | OBJ-7 | R |
| MR-12 | No test shall put people at risk; in particular, LiPo batteries shall never be heated or damaged on purpose. | Safety | R |

## 3. System requirements

### 3.1 Communication and store-and-forward (M1)

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-001 | The satellite shall communicate with ground nodes using LoRa in the 868 MHz band (SX1262 transceiver). | MR-01 | I | EM |
| SYS-002 | The satellite shall store at least 10,000 messages of up to 64 bytes in non-volatile memory. | MR-01 | T | FS |
| SYS-003 | Every message shall have a unique ID and be acknowledged end to end. | MR-02 | T | SIL, FS |
| SYS-004 | The radio shall select the spreading factor (SF7 to SF12) according to link quality. | MR-01 | T | FS |
| SYS-005 | Ground devices shall respect EU short-range device limits: 25 mW ERP and 1 % duty cycle in 868.0 to 868.6 MHz, or 500 mW ERP and 10 % duty cycle in 869.4 to 869.65 MHz. | MR-01 | R | DOC |
| SYS-006 | The receiver chain shall tolerate a frequency offset of at least plus or minus 25 kHz (orbit Doppler is about plus or minus 20 kHz). | MR-01 | T | FS |
| SYS-007 | Stored messages and their delivery state shall survive a reset or power loss. | MR-02 | T | FS |

### 3.2 Satellite doctor (M2)

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-010 | The thermal camera shall capture 32 x 24 pixel frames at 0.5 Hz or faster during each doctor window. | MR-04 | T | FS |
| SYS-011 | The visible camera shall capture images of the internal boards at 96 x 96 pixels grayscale or better. | MR-04 | T | FS |
| SYS-012 | Telemetry shall include voltage and current of at least 6 power lines at 1 Hz or faster, and temperature at 3 or more points. | MR-04 | T | FS |
| SYS-013 | The doctor shall run at least once every 10 minutes. | MR-04 | T | SIL, FS |
| SYS-014 | One doctor inference shall take at most 2 s on the payload computer, with a model of at most 500 KB (int8). | MR-04 | T | HIL |
| SYS-015 | For T1 to T4, the doctor shall reach a recall of at least 90 % with at most 5 % false alarms on the held-out test set. | MR-04 | T | SIL, EM |
| SYS-016 | The doctor shall warn before the failure threshold is reached: at least 5 minutes ahead in accelerated bench tests and at least one orbit (95 min) ahead in simulation. | MR-04 | T | SIM, EM |
| SYS-017 | Each health report shall be at most 64 bytes and contain: fault class, affected part, confidence and predicted time to failure. | MR-05 | T | SIL |
| SYS-018 | The doctor model shall be updatable from the ground, with a CRC check and automatic rollback to the previous model on failure. | MR-04, PTS-12 | T | FS |
| SYS-019 | If a camera fails, the doctor shall continue in telemetry-only mode and report the degraded state. | MR-04 | T | FS |
| SYS-020 | A telemetry-only baseline model shall be trained and evaluated on the same data as the fusion model. | MR-07 | A | SIM |

### 3.3 Handover before death (M3)

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-030 | The satellite shall start a handover when the predicted time to failure falls below a configurable threshold (default: 2 orbits in simulation, 10 minutes on the bench). | MR-06 | T | SIL, EM |
| SYS-031 | All undelivered messages and the user list shall be transferred to Sat B in blocks, each with a CRC and an acknowledgement. | MR-06 | T | FS, EM |
| SYS-032 | After the transfer, Sat B shall announce itself to the users, and users shall switch within 60 s on the bench. | MR-06 | T | EM |
| SYS-033 | Sat A shall enter safe mode only after Sat B confirms the complete transfer. | MR-06 | T | FS |
| SYS-034 | An interrupted transfer shall resume without losing or duplicating messages (using message IDs). | MR-06 | T | FS |
| SYS-035 | A reactive handover baseline shall be implemented for comparison. | MR-07 | T | SIM, EM |
| SYS-036 | Sat A and Sat B shall exchange handover data over a direct LoRa link in the demonstration; the simulation shall compare a direct inter-satellite link with relay through the ground station. | MR-06 | T, A | FS, EM, SIM |
| SYS-037 | After a takeover, Sat B shall provide the full store-and-forward service: receive, store persistently, deliver and acknowledge messages, accept telecommands and adapt the spreading factor. | MR-06 | T | EM |

### 3.4 Platform: data handling, modes and FDIR

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-040 | The satellite shall have the modes Safe, Nominal, Comms, Doctor and Handover, with defined transitions. | MR-04, MR-06 | R, T | SIL |
| SYS-041 | An independent controller (the EPS controller) shall reset a hung main computer within 5 s, using a heartbeat over CAN. | MR-02 | T | FS |
| SYS-042 | The main computer and the EPS controller shall communicate over CAN bus; the payload computer shall connect to the main computer over UART. | MR-04, PTS-06 | I, T | FS |
| SYS-043 | All telemetry shall carry a time stamp (GNSS time when available). | MR-04 | T | FS |
| SYS-044 | Telecommands shall carry a sequence number and a CRC; invalid commands shall be rejected. | MR-02 | T | SIL |
| SYS-045 | An over-current on a power line shall be detected and the line power-cycled within 100 ms. | MR-12 | T | FS |

### 3.5 Power

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-050 | In the orbit design case, orbit-average generated power shall exceed the orbit-average load by at least 20 %. | MR-01 | A | DOC |
| SYS-051 | Battery depth of discharge per eclipse shall stay below 20 % in the orbit design case. | MR-01 | A | DOC |
| SYS-052 | The battery shall have over-voltage, under-voltage and over-current protection. | MR-12 | I, T | FS |
| SYS-053 | Battery voltage, current and temperature shall be measured. | MR-04 | T | FS |
| SYS-054 | The payload, radio, GNSS and thermal camera power lines shall be switchable by the EPS controller. | MR-12 | T | FS |

### 3.6 Structure and layout

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-060 | The satellite shall fit the 3U envelope of 100 x 100 x 340.5 mm. | MR-08 | I | EM |
| SYS-061 | The total mass shall stay below 6.0 kg including margins. | MR-08 | A, I | EM |
| SYS-062 | The cameras shall have a direct view of the battery, the power board, the radio and the main connectors. | MR-04 | I | EM |
| SYS-063 | The battery, power board, radio and main connector block shall be mounted in one watched bay of at most 90 x 55 mm, 85 to 90 mm from the cameras. | MR-04 | I | EM |

### 3.7 Ground segment

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-070 | The ground station shall receive and transmit LoRa at SF7 to SF12. | MR-01 | T | FS |
| SYS-071 | Mission control software shall log every packet with a time stamp. | MR-02 | T | FS |
| SYS-072 | At least two user nodes shall send and receive messages. | MR-01 | T | EM |
| SYS-073 | For the orbit design case, the ground station antenna shall have a gain of at least 12 dBi with tracking (documented; the engineering model uses a simple antenna). | MR-01 | A | DOC |

### 3.8 Simulation

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-080 | An orbit and contact window simulation shall give passes, durations and eclipses for the reference orbit. | MR-09 | A | SIM |
| SYS-081 | A constellation simulation shall compute NTN coverage, delay and handover events. | MR-03 | A | SIM |
| SYS-082 | A digital twin shall run the flight software against simulated sensors and orbit. | MR-07 | T | SIL |

### 3.9 Process

| ID | Requirement | Parent | Method | Where |
|---|---|---|---|---|
| SYS-090 | Every requirement shall be traced to at least one verification activity in the verification matrix. | MR-11 | R | DOC |
| SYS-091 | Automated tests shall run on every push to the repository. | MR-11 | I | DOC |
| SYS-092 | The bill of materials shall list the cost of every part, and the total shall be checked against the 750 EUR limit at every review. | MR-10 | R | DOC |

## 4. Doctor target faults (closes OI-02)

Chosen from the FMEA (FMEA-01) because they are among the most common CubeSat failure areas (power and communication), they show up as heat or as an electrical change before they fail, and they can be injected safely on the bench.

| ID | Target fault | Signals used | FMEA |
|---|---|---|---|
| T1 | Battery degradation (capacity loss, internal resistance rise) and abnormal battery heating | Voltage and current under load, temperature, thermal image | FM-01, FM-02 |
| T2 | Overheating or degradation of the power regulator board | Thermal hot spot, input versus output power (efficiency) | FM-03 |
| T3 | Radio power amplifier overheating or degradation | Thermal image of the radio, transmit current versus expected | FM-05 |
| T4 | High-resistance connection (loose connector, cracked solder joint) | Local hot spot, voltage drop between sensor channels, reset counter | FM-06 |

## 5. Summary

| Group | Count |
|---|---|
| Mission requirements | 12 |
| System requirements | 51 |
| System requirements verified by test (alone or with another method) | 36 |
| System requirements verified by analysis, inspection or review only | 15 |
