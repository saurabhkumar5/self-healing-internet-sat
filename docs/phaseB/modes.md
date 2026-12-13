# Operating Modes

**Document:** PB-02 Modes · **Phase:** B · **Version:** 0.1 · **Date:** 13 December 2026
**Model:** state machine `Behavior::OperatingModes` in `model/system.sysml`

## 1. State machine

The diagram is generated from the SysML model.

![Operating modes](../../results/kg/modes.png)

## 2. What is switched on in each mode

| Mode | OBC | EPS controller | Radio | Payload + cameras | GNSS | Purpose |
|---|---|---|---|---|---|---|
| boot | on | on | off | off | off | Power-up, self-test, load state from FRAM |
| safe | on (low duty) | on | receive only | off | off | Survive: minimum power, wait for the ground or auto-recovery |
| nominal | on | on | receive, short transmit | off | on (duty-cycled) | Store-and-forward service |
| comms | on | on | transmit and receive | off | on | Ground station pass: downlink and commands |
| doctor | on | on | receive | **on about 30 s** | on | Capture images and telemetry, run the model, build the health report |
| handover | on | on | transmit and receive | off | on | Move messages and user list to Sat B, then announce Sat B |

## 3. Transitions

| From | To | Trigger | Condition |
|---|---|---|---|
| boot | safe | BootDone | Self-test finished |
| safe | nominal | RecoverCmd | Ground command, or battery and all checks back in limits |
| nominal | comms | PassStart | Ground station in view (from the pass schedule) |
| comms | nominal | PassEnd | Pass finished |
| nominal | doctor | DoctorTimer | Every 10 minutes (SYS-013) |
| doctor | nominal | DoctorDone | Health report stored |
| nominal, comms, doctor | handover | TtfBelowThreshold | Predicted time to failure below the threshold (SYS-030) |
| handover | safe | TransferConfirmed | Sat B confirmed every block (SYS-033) |
| nominal, comms, doctor, handover | safe | CriticalFault | Battery under-voltage, over-current that does not clear, repeated watchdog resets |

## 4. Checks done on the model (knowledge-graph query Q5)

| Check | Result |
|---|---|
| Every mode can be reached from boot | Yes |
| Every mode has a path to safe | Yes |
| Safe mode has a way out | Yes (to nominal) |

## 5. Design notes

1. A **handover interrupted by a critical fault** ends in safe mode; the transfer resumes from safe mode once the battery allows it, using message IDs so nothing is lost or duplicated (SYS-034).
2. **Doctor and comms do not run at the same time**, to keep the peak power low. A doctor run that falls in a pass is moved to after the pass.
