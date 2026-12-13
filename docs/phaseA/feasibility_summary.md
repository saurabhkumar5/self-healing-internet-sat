# Feasibility Summary

**Document:** PA-07 Feasibility Summary · **Phase:** A · **Version:** 0.1 · **Date:** 13 December 2026

## 1. Verdict

The mission is **feasible** as an engineering model with the chosen low-cost parts. For a flight version, the design is feasible on power, mass, memory and compute, and feasible on communication **only with two changes**: user nodes must use the 869.4 to 869.65 MHz sub-band at 22 dBm with high spreading factors, and the ground station needs a tracking antenna of at least 12 dBi.

| Area | Feasible? | Evidence |
|---|---|---|
| Orbit and contact | Yes | About 4 passes per day above 10 deg over Berlin, 24 min contact per day (PA-04) |
| Power | Yes, large margin | 0.65 W load with margin versus about 4.1 W generated; 5 % depth of discharge (PA-05) |
| Mass | Yes, large margin | About 1.14 kg with margins versus 6 kg (PA-05) |
| Downlink | Yes, with a 12 dBi tracking ground antenna | 4.2x the daily demand (PA-05) |
| Uplink from user nodes | Yes, with small margin, at 22 dBm and SF10 to SF12 above about 20 deg | About 18 kB per day versus 12.8 kB needed (PA-05) |
| Onboard doctor | Expected yes; to be confirmed by measurement | Similar networks run in about 30 kB RAM on microcontrollers; our model budget is 500 KB with 8 MB PSRAM (PA-05, P0-05) |
| Handover | Yes in principle; protocol to be proven in simulation | Message IDs, block CRC and acknowledgements (SYS-031 to SYS-034) |

## 2. Critical technologies

| ID | Technology | Why it is critical | Plan |
|---|---|---|---|
| CT-1 | Fusion of thermal image, visible image and telemetry in a small onboard model | Core of M2; not shown before on a satellite | Phase C: train on simulated and bench data, measure size and speed on the ESP32-S3 |
| CT-2 | Realistic fault data for training | Real satellite fault images do not exist | Phase C: physics-based synthetic data; Phase D: safe bench fault injection (FMEA-01 section 3) |
| CT-3 | Handover protocol between two satellites | Must not lose or duplicate messages | Phase C: simulation with packet loss; Phase D: test on FlatSat with Sat B |
| CT-4 | LoRa uplink from small user nodes to LEO | Weakest link in the budget | Phase C: link simulation with fading and Doppler; flight option LR-FHSS noted |
| CT-5 | LoRa at SF11 and SF12 with Doppler drift | Long symbols, frequency drift | Phase D: test with frequency offset and drift (SYS-006) |

## 3. Open items closed in Phase A

| ID | Item | How it was closed |
|---|---|---|
| OI-01 | Numbers for the success criteria | Set in the requirements: 99 % delivery (MR-02), 64-byte reports (MR-05), recall 90 % and false alarms 5 % (SYS-015), warning lead time (SYS-016) |
| OI-02 | Doctor fault types | T1 to T4 chosen from the FMEA (FMEA-01, PA-01 section 4) |
| OI-03 | Reference orbit | 500 km SSO, LTDN 10:30 (TO-05, PA-04) |
| OI-04 | Prior-art citations | Closest sources re-checked, two entries corrected, four new sources added (P0-05 v0.2) |
| OI-05 | Independent read of the review package | **Still open**, carried to Phase B |
