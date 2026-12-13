# Preliminary FMEA

**Document:** FMEA-01 · **Phase:** A · **Version:** 1 · **Date:** 13 December 2026

## 1. Purpose and method

The FMEA (Failure Modes and Effects Analysis) lists how each part of Sat A can fail, what happens then, and how the failure can be seen early. It follows the idea of the ECSS FMEA/FMECA standard (ECSS-Q-ST-30-02), tailored to a one-person project.

- **Severity (S):** 1 negligible, 2 minor, 3 major (mission degraded), 4 critical (a module lost), 5 catastrophic (mission lost or safety hazard).
- **Probability (P):** 1 very unlikely to 5 likely, judged from CubeSat failure statistics and the part type.
- **Criticality (C) = S x P.** 15 or more is high, 8 to 14 is medium.
- **Detection signals:** E = electrical (voltage, current), Th = thermal camera, V = visible camera, Tp = temperature sensors, R = reset or error counters, L = link quality.

Background: CubeSat failure studies report that the electrical power subsystem causes the largest share of failures (in one survey about 27 %, with command and data handling about 15 %), and that power and communication dominate early losses. This is why the doctor targets power and radio first.

## 2. FMEA table

| ID | Part | Failure mode | Effect | S | P | C | Detection signals | Can it be predicted? | Handling |
|---|---|---|---|---|---|---|---|---|---|
| FM-01 | Battery | Capacity fade, internal resistance rise | Less energy in eclipse; brown-outs; mission loss | 5 | 4 | **20** | E (voltage sag under load), Tp, Th | Yes, slow trend | **Doctor T1** + handover |
| FM-02 | Battery | Abnormal heating or swelling | Battery damage; safety hazard | 5 | 2 | 10 | Th, Tp, V (swelling) | Yes, heating trend | **Doctor T1** + handover + battery disconnect |
| FM-03 | Power regulator board | Overheating, component degradation | Voltage drops; resets; loss of power to subsystems | 4 | 3 | **12** | Th (hot spot), E (efficiency drop) | Yes, trend | **Doctor T2** + handover |
| FM-04 | Solar panels | String degradation or open circuit | Less power | 3 | 3 | 9 | E (current versus sun angle) | Partly | Telemetry baseline (panels are outside the camera view) |
| FM-05 | Radio power amplifier | Overheating, output power drop | Weaker or lost link | 4 | 3 | **12** | Th, E (transmit current), L (ground RSSI) | Yes, trend | **Doctor T3** + handover |
| FM-06 | Connectors and solder joints | High resistance (loose or cracked) | Intermittent power; resets; local heating | 4 | 3 | **12** | Th (local hot spot), E (voltage drop between channels), R | Yes, trend | **Doctor T4** + handover |
| FM-07 | Main computer | Latch-up (radiation) | Over-current; possible burn-out | 4 | 2 | 8 | E (fast current jump) | No, sudden | FDIR: power-cycle within 100 ms (SYS-045) |
| FM-08 | Memory | Bit flips (radiation) | Wrong data or code | 3 | 3 | 9 | CRC / error checks | No, random | FDIR: CRC, redundant copies in FRAM |
| FM-09 | Software | Hang or crash | Function stops | 3 | 3 | 9 | R (watchdog) | No | FDIR: watchdog reset (SYS-041) |
| FM-10 | Temperature sensor | Stuck or wrong reading | Wrong health decision | 2 | 3 | 6 | Cross-check thermal image versus DS18B20 | Yes, by comparison | Doctor sanity check (fusion helps here) |
| FM-11 | Visible or thermal camera | No image or bad image | Doctor degraded | 3 | 2 | 6 | Frame checks | Partly | Telemetry-only mode (SYS-019) |
| FM-12 | CAN bus | Bus errors or bus-off | Computers cannot talk | 4 | 2 | 8 | R (error counters) | Partly | FDIR: bus reset; fall back to direct link |
| FM-13 | Antenna or RF cable | Damage or detuning | Weaker link | 3 | 2 | 6 | L (RSSI trend from ground) | Partly | Ground monitoring |
| FM-14 | Structure, fasteners | Part moves or loosens | Short circuits; blocked camera view | 3 | 1 | 3 | V (position change) | Partly | Visible-camera check (secondary) |

## 3. Doctor target faults (closes OI-02)

FM-01 to FM-06 have medium or high criticality, can be seen before they fail, and include heat or electrical changes that a thermal camera and power sensors can pick up. Four of them, all with criticality 10 or more, are the doctor's targets:

| Target | Failure modes | How it is injected safely on the bench (Phase D) |
|---|---|---|
| T1 Battery | FM-01, FM-02 | Capacity fade: use an older cell or add series resistance to mimic internal resistance rise. Heating: use a small resistor heater on a **dummy battery block** (no real LiPo is heated, MR-12). |
| T2 Power regulator | FM-03 | Raise the load step by step and reduce cooling of the regulator. |
| T3 Radio amplifier | FM-05 | Long continuous transmissions into a dummy load with the heat path blocked. |
| T4 High-resistance connection | FM-06 | Insert a small series resistor or a deliberately loose test connector in one power line. |

FM-07 to FM-09 and FM-12 are sudden or random. They are handled by classic FDIR (watchdog, power-cycling, CRC), not by prediction.

## 4. Next update

The FMEA is updated in Phase B (after the architecture) and in Phase C (after the detailed design), and is linked to the knowledge graph in Phase B.
