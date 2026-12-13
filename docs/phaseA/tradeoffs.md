# Trade-off Studies

**Document:** PA-03 Trade-offs · **Phase:** A · **Version:** 0.1 · **Date:** 13 December 2026

Scores go from 1 (poor) to 5 (best). The weighted score is the sum of score x weight. Weights are the same for all hardware trade-offs:

| Criterion | Weight | Meaning |
|---|---|---|
| Cost | 25 % | Price, including what else is needed to use it |
| Power | 15 % | Power use in the satellite |
| Performance | 25 % | Speed, memory, resolution or range for this job |
| Availability | 15 % | Can be bought now in Europe, with alternatives |
| Ecosystem and heritage | 20 % | Software support, documentation, use in CubeSats |

## TO-01 Main computer (OBC)

| Option | Cost | Power | Perf. | Avail. | Ecosys. | **Weighted** |
|---|---|---|---|---|---|---|
| **Raspberry Pi Pico 2 (RP2350)** | 5 | 5 | 3 | 5 | 4 | **4.30** |
| ESP32-S3 board | 5 | 3 | 4 | 5 | 4 | 4.25 |
| STM32 Nucleo-L476 | 3 | 5 | 3 | 4 | 5 | 3.85 |
| Raspberry Pi Zero 2 W | 4 | 2 | 5 | 1 | 4 | 3.50 |

**Decision:** Pico 2. Low power, dual core, cheap, in stock, and the RP2350 family is used by the open PROVES CubeSat kit. The ESP32-S3 is almost as good and is used as the payload computer instead. The Pi Zero 2 W was out of stock.

## TO-02 Payload computer (doctor)

| Option | Cost | Power | Perf. | Avail. | Ecosys. | **Weighted** |
|---|---|---|---|---|---|---|
| **XIAO ESP32-S3 Sense** | 5 | 4 | 3 | 5 | 4 | **4.15** |
| Raspberry Pi Zero 2 W + camera | 3 | 2 | 5 | 1 | 5 | 3.45 |
| OpenMV Cam H7 | 2 | 3 | 4 | 4 | 4 | 3.35 |
| NVIDIA Jetson Orin Nano | 1 | 1 | 5 | 4 | 5 | 3.25 |

**Decision:** XIAO ESP32-S3 Sense. Camera built in, 8 MB PSRAM for images and a small model, deep sleep between doctor windows. The Jetson is far too power-hungry for a 3U satellite.

## TO-03 Thermal camera

| Option | Cost | Power | Perf. | Avail. | Ecosys. | **Weighted** |
|---|---|---|---|---|---|---|
| **MLX90640 (32 x 24 pixels)** | 4 | 5 | 3 | 5 | 4 | **4.05** |
| AMG8833 (8 x 8 pixels) | 5 | 5 | 1 | 5 | 4 | 3.80 |
| FLIR Lepton 3.5 (160 x 120 pixels) | 1 | 4 | 5 | 3 | 4 | 3.35 |

**Decision:** MLX90640. 768 pixels are enough to see hot spots on the battery, the power board, the radio and connectors at a distance of a few centimetres. 8 x 8 pixels are too coarse; the Lepton is much more expensive.

## TO-04 Radio band and technology

| Option | Licence | Cost | Range from LEO | Decision |
|---|---|---|---|---|
| **LoRa 868 MHz** | Licence-free on the ground in Europe (SRD rules) | Low | Closes at high elevation with SF10 to SF12 (see budgets) | **Chosen** |
| UHF 435 MHz amateur, AX.25 | Amateur licence needed | Low | Good | Rejected for licence reasons |
| S-band | Licence, expensive hardware | High | Good, high rate | Rejected for cost |

## TO-05 Reference orbit

| Option | Rideshare availability | Lifetime / debris | Link distance | Light and thermal stability | Decision |
|---|---|---|---|---|---|
| **500 km SSO, LTDN 10:30** | Very common | Moderate | Good | Stable sun angle every orbit | **Chosen** |
| 550 km SSO | Common | Longer life, more debris risk | Slightly worse | Stable | Alternative |
| About 420 km, 51.6 deg (ISS-like) | Common | Short life (higher drag) | Best | Changing sun angle | Alternative |

**Decision:** 500 km SSO with the descending node at 10:30. Results in the orbit analysis (PA-04).

## TO-06 Ground station antenna (orbit design case)

| Option | Downlink capacity vs. demand | Cost | Decision |
|---|---|---|---|
| Omni antenna, 3 dBi | 0.5x (does not close) | Very low | Engineering model only |
| Fixed Yagi | Only part of each pass | Low | Rejected |
| **Tracking Yagi, 12 dBi** | 4.2x | Medium (needs a rotator) | **Required for the orbit design case** |

**Decision:** the engineering model uses a simple antenna (short distances on the bench). The orbit design case needs a tracking antenna of at least 12 dBi (SYS-073).

## TO-07 Satellite antenna

| Option | Gain | Needs pointing? | Decision |
|---|---|---|---|
| **Dipole / monopole** | about 0 dBi | No | **Chosen** |
| Nadir patch | about 5 dBi | Yes, needs attitude control | Rejected for now (no attitude control in scope) |

## TO-08 Where the doctor runs

| Option | Reaction time | Downlink needed | Decision |
|---|---|---|---|
| **Onboard** | Seconds, also between passes | Small reports only | **Chosen** |
| On the ground | Only after the next pass (up to about 13 h gap above 10 deg) | Raw data, too much for LoRa | Rejected; used only as the comparison baseline |
