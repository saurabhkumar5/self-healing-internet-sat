# Mission Concept Options

**Document:** P0-04 Concept Options · **Version:** 0.1 · **Date:** 13 December 2026

For each module, possible concepts are listed and one is proposed as the baseline. The final trade-off with numbers is done in Phase A.

## 1. M1 - Connectivity concept

| Option | Description | Pros | Cons | Proposal |
|---|---|---|---|---|
| C1-a | LoRa store-and-forward (as used by companies such as Lacuna Space for IoT from orbit) | Cheap modules; licence-free 868 MHz band in Europe for the ground demo; long range at low power | Low data rate (about 5 kbps at the fastest common setting); messages only, not real-time | **Baseline for hardware** |
| C1-b | Direct-to-device NB-IoT over 5G NTN (3GPP Release 17, as used by companies such as Sateliot) | Real standard; works with normal IoT modules | Needs licensed spectrum and expensive hardware | **Simulation only** |
| C1-c | Amateur UHF band (435 MHz) with AX.25 | Common on student CubeSats | Needs an amateur radio licence; no commercial use | Rejected |
| C1-d | Wi-Fi or ESP-NOW | Very cheap | Range far too short for any space link | Rejected |

## 2. M2 - Health monitoring concept

| Option | Description | Pros | Cons | Proposal |
|---|---|---|---|---|
| C2-a | Telemetry only (current, voltage, temperature) with fixed limits | Simple; standard practice | Sees problems late; cannot see where heat or damage is | Baseline to compare against |
| C2-b | Telemetry + visible camera | Can see physical damage, loose parts, smoke marks | Cannot see heat; lighting dependent | Part of chosen concept |
| C2-c | **Telemetry + visible camera + thermal camera, fused onboard** | Sees hot spots before they fail; physical and electrical views together | More power, mass and data processing | **Baseline** |
| C2-d | Send short videos to the ground for analysis | Rich data | A 10 s video (about 0.5 to 1 MB) needs about 25 minutes at about 5 kbps, but a pass lasts about 10 minutes | Rejected |

## 3. M3 - Handover concept

| Option | Description | Pros | Cons | Proposal |
|---|---|---|---|---|
| C3-a | Reactive: the network re-routes after a satellite has failed | Simple; current normal practice | Stored messages on the failed satellite are lost; users drop until re-routing | Baseline to compare against |
| C3-b | Ground-predicted: the ground predicts the failure from downlinked telemetry and orders a handover | Uses ground computing power | Slow: depends on the next pass; may be too late | Alternative |
| C3-c | **Onboard-predicted proactive handover**: the satellite predicts its own failure and starts the handover | Fast; works between ground passes; uses M2 directly | Needs onboard prediction and a satellite-to-satellite or relay path | **Baseline** |

## 4. Platform concept

| Item | Proposal | Reason |
|---|---|---|
| Form factor | 3U CubeSat (100 x 100 x 340.5 mm) | Room for cameras, radio, power and payload computer |
| Structure | 3D-printed open-source 3U frame (LibreCube LC2103) | Flight-grade aluminium structures cost several thousand dollars |
| Main computer | Raspberry Pi Pico 2 (RP2350) | Low cost, low power, available |
| Payload computer | XIAO ESP32-S3 Sense (camera + AI inference) | Built-in camera and enough memory for a small model |
| Thermal camera | MLX90640 (55 degree field of view) | Low-cost thermal array |
| Second satellite | Sat B: Pico 2 + LoRa + power board | Needed to show handover |
| FPGA | Not in the baseline; added later as a learning module | Not needed for the core mission |
