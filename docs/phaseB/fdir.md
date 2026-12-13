# FDIR Concept (Fault Detection, Isolation and Recovery)

**Document:** PB-06 FDIR · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026

## 1. Idea

The satellite protects itself in two ways:

1. **Classic FDIR (reactive):** detect a fault when it happens, isolate it, recover. Used for sudden faults (latch-up, bit flips, software hangs, bus errors).
2. **Predictive layer (the satellite doctor):** detect slow degradation *before* the failure, and act early, including handing over users and messages to Sat B. Used for the doctor targets T1 to T4.

## 2. FDIR levels

| Level | Where | Reaction time | Examples |
|---|---|---|---|
| 0: unit | Inside one part or component | Milliseconds | CRC checks, duplicated FRAM records, frame checks, retries |
| 1: subsystem | EPS controller, payload | Up to 100 ms (power), seconds (payload) | Over-current power-cycle, camera fallback to telemetry-only |
| 2: system | OBC mode manager and EPS supervisor | Seconds | Safe mode, OBC reset after missing heartbeats |
| 3: ground | Mission control | Next pass (up to about 13 h) | Reconfiguration, model update, recovery command |
| P: predictive | Payload doctor + OBC handover manager | Minutes to hours before failure | Early warning, handover to Sat B, then safe mode |

## 3. FDIR table

| Fault (FMEA) | Detection | Isolation | Recovery | Level |
|---|---|---|---|---|
| FM-01 Battery degradation | Doctor: voltage sag under load, temperature, thermal image trend | Identify battery as the source (doctor part ID) | Lower loads; if time to failure is below threshold: handover, then safe mode | P, 2 |
| FM-02 Battery abnormal heating | Doctor: hot spot on the battery, DS18B20 #1 | Stop charging (power board), switch off non-essential lines | Handover, safe mode; battery disconnect at end of life | P, 1, 2 |
| FM-03 Power board overheating | Doctor: hot spot, falling efficiency (INA #1 ch 2 versus ch 3) | Reduce load on the board | Handover if trend continues | P, 2 |
| FM-04 Solar string degradation | Solar current lower than expected for the sun angle | Telemetry trend | Adjust power budget (fewer doctor runs, lower transmit power) | 2, 3 |
| FM-05 Radio amplifier overheating | Doctor: hot spot on the radio, transmit current higher than expected | Lower transmit power, longer pauses | Handover if output keeps falling | P, 1 |
| FM-06 High-resistance connection | Doctor: voltage drop across the connector block, local hot spot | Identify the line by the INA channels | Handover; reduce current on that line | P, 2 |
| FM-07 OBC latch-up | Fast current rise on the OBC line (INA #2 ch 3) | EPS controller | Power-cycle the OBC within 100 ms | 1 |
| FM-08 Memory bit flips | CRC failure on read | Use the second copy of the record | Rewrite the bad copy | 0 |
| FM-09 Software hang | Missing OBC heartbeat for 5 s | EPS controller | Reset the OBC; after 3 resets in 1 h go to safe mode | 2 |
| FM-10 Temperature sensor wrong | Reading disagrees with the thermal image | Doctor cross-check | Mark sensor bad, use thermal image instead | 0, P |
| FM-11 Camera failure | No frame or frame checks fail | Payload | Telemetry-only model; report degraded state | 1 |
| FM-12 CAN bus errors | MCP2515 error counters, bus-off | Both controllers | Reset the CAN controller; EPS keeps working on its own if CAN stays down | 1, 2 |
| FM-13 Antenna or cable damage | Falling signal strength seen by the ground | Ground analysis | Higher spreading factor; handover if service is lost | 3 |
| FM-14 Structure part loose | Visible image change | Payload | Report to ground | 3 |

## 4. Safe mode rules

| Rule | Value |
|---|---|
| Enter safe mode | Battery under-voltage, over-current that does not clear after 3 power-cycles, 3 OBC resets within 1 hour, end of a confirmed handover |
| In safe mode | OBC and EPS controller on; radio receive only with a beacon every 60 s; payload, GNSS and thermal camera off |
| Leave safe mode | Ground command, or battery and all checks back in limits for 30 minutes |

## 5. Handover as a recovery action

Handover is the predictive recovery for faults that will end the satellite's service:

1. Doctor predicts time to failure below the threshold (SYS-030).
2. OBC enters handover mode and sends HANDOVER_OFFER to Sat B.
3. Messages and the user list go in acknowledged blocks (SYS-031); an interruption resumes from the last acknowledged block (SYS-034).
4. Sat B sends HANDOVER_DONE and starts beaconing as the serving satellite (SYS-032, SYS-037).
5. Sat A enters safe mode (SYS-033) and, at end of life, passivates (disposal plan PB-08).
