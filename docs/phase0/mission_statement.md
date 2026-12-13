# Mission Statement

**Project:** Self-Healing Internet Satellite
**Document:** P0-01 Mission Statement
**Phase:** 0 (Mission analysis and needs identification)
**Version:** 0.1 (draft for MDR)
**Date:** 13 December 2026
**Author:** Saurabh Kumar

## 1. Mission statement

Build a low-cost 3U CubeSat engineering model, plus a software model of a satellite constellation, that:

1. **gives message-based internet connectivity** to users on the ground who have no reliable network,
2. **checks its own health** by fusing camera images, thermal images and electrical/thermal telemetry, and predicts onboard which part is likely to fail, and
3. **hands over its stored messages and its users to another satellite before it fails**, so that a failing satellite does not take user data and service down with it.

## 2. Problem being solved

| Problem | Why it matters |
|---|---|
| Billions of people and many remote sensors (farms, rivers, pipelines, disaster areas) have no reliable mobile network. | Ground towers do not reach them. Small satellites can, if they are cheap enough. |
| Small satellites fail often, and usually without warning. | Health checks on CubeSats are mostly simple limit checks on telemetry, done on the ground after data is downlinked. A problem is seen only after it has happened. |
| When a store-and-forward satellite fails, the messages stored on board are lost, and its users lose service until the network notices. | The network reacts after the failure instead of before it. |

## 3. Mission vision (beyond this budget)

The full vision is a constellation of small satellites that provide direct-to-device connectivity (5G/6G NTN, Non-Terrestrial Network), where every satellite monitors its own health and moves its users and data away before it fails. This project builds and demonstrates the core of that vision at engineering-model level with a low budget. The parts that need large funding (flight model, launch, licensed spectrum, 6G hardware) are documented but not built.

## 4. Scope of this project

| In scope (built or simulated) | Out of scope (documented only) |
|---|---|
| 3U engineering model in a 3D-printed frame (Sat A) | Flight model and launch |
| Second, simpler satellite board set (Sat B) for handover | Environmental qualification (vibration, thermal vacuum, EMC) |
| Ground station and ground user nodes | Frequency licence, ITU filing, space object registration |
| LoRa 868 MHz store-and-forward link (ground demo) | Licensed 5G/6G NTN hardware |
| Onboard health prediction (camera + thermal camera + telemetry) | Radiation testing |
| Software simulations: orbit, constellation network, 6G NTN, handover | |

## 5. Modules

| ID | Module | One-line description |
|---|---|---|
| M1 | Internet provision | Store-and-forward messaging over LoRa on hardware; 6G NTN constellation, beams and handover in simulation. |
| M2 | Satellite doctor | Onboard fusion of visible image, thermal image and telemetry to predict which part will fail; only small results are downlinked. |
| M3 | Handover before death | On a predicted failure, stored messages and served users move to another satellite before the failure; compared with the normal reactive method. |
| M4+ | Future modules | New ideas are added later as separate modules (for example an FPGA safety co-processor). |
