# Ground Segment

**Document:** PB-07 Ground Segment · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026

## 1. Elements

| Element | Hardware | Software | Job |
|---|---|---|---|
| Ground station | Pico 2 + SX1262 LoRa + antenna; RTL-SDR V4 for monitoring | F Prime radio build; SDR software for spectrum checks | Link to the satellites |
| Mission control | Laptop | F Prime Ground Data System, Python tools | Commands, telemetry, events, logs, pass planning |
| Message gateway | Laptop (same as mission control) | Small Python service | Connects satellite messages to the internet (for example e-mail or a web page) |
| User nodes x2 | Pico 2 W + SX1262 LoRa | Pico SDK program with a small Wi-Fi web page | A phone connects to the node over Wi-Fi to write and read messages |
| Model training | Laptop or the team's Jetson | PyTorch -> int8 TensorFlow Lite | Trains the doctor model; upload over the link |
| Simulation | Laptop | `sim/` and `kg/` tools | Orbit, constellation, 6G NTN, digital twin, knowledge graph |

## 2. How a message travels (the "internet" part)

```
Phone --Wi-Fi--> User node --LoRa--> Sat A (stores) --LoRa, next pass--> Ground station
      --> Mission control / message gateway --> Internet (e-mail, web)
Replies travel the same way in reverse.
```

On the bench, the "pass" is created by switching the ground station link on and off according to the pass schedule from `sim/orbit`.

## 3. Pass operations

| Step | When | What |
|---|---|---|
| Plan | Before the pass | Pass times from the orbit analysis; list of commands and uploads |
| Acquire | Start of pass | Ground station sends a beacon request; satellite answers |
| Downlink | During pass | Stored messages, health reports, housekeeping |
| Uplink | During pass | Replies to users, commands, model update chunks |
| Close | End of pass | Log everything; update the message gateway |

## 4. Data stored on the ground

| Data | Format | Where |
|---|---|---|
| All received frames | Raw and decoded, with time stamps | Mission control log (SYS-071) |
| Health reports | Table (CSV) and plots | `results/operations/` |
| Messages | Gateway database | Mission control laptop |
| Model versions | TensorFlow Lite files with CRC | Repository |

## 5. Orbit design case (documented only)

For a real flight, the ground station needs a tracking antenna of at least 12 dBi (SYS-073, TO-06) and a frequency licence. User nodes would use the 869.4 to 869.65 MHz sub-band at up to 22 dBm with SF10 to SF12 (SYS-005, PA-05).
