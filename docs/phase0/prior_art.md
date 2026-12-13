# Prior Art and Novelty Summary

**Document:** P0-05 Prior Art · **Version:** 0.1 · **Date:** 13 December 2026

This is a summary of the literature and patent search done before Phase 0. Full citations will be completed and checked in Phase A.

## 1. Handover before failure (M3)

| Work | What it does | What it does not do |
|---|---|---|
| Digital-twin satellite network paper (arXiv 2608.12865, 2026) | Predicts satellite problems with a digital twin and re-plans the network | Simulation only; prediction on the ground; no store-and-forward data or user handover; battery is not the target |
| Pre-rerouting for satellite networks (OSPF-based) | Re-routes before predictable link changes caused by orbit motion | Handles orbit geometry, not satellite health |
| ITU predictive handover architecture | Predicts handovers for moving satellites | Not driven by satellite health |
| Patent US11742934 | Predicts satellite failure | Response is telemetry or safe mode only, not moving users or data |
| Patent US9602580B2 | Moves stored data because of a radiation threat | Closest prior art; trigger is an external threat, not predicted internal failure; no user handover |
| Patent US10250319B2 | Transfers tasks between satellites | Reactive, after a problem |
| Energy-aware DTN routing (for example E-CGR) and DTN failure-probability models | Route data with energy or failure probability in mind | Not onboard health prediction; no proactive user handover |

**Gap:** onboard prediction of the satellite's own power and health state that triggers a proactive handover of stored messages and served users in a small store-and-forward satellite, demonstrated on hardware.

**Note:** strong enough for a research paper; weak for a patent because of US9602580B2.

## 2. Satellite doctor with cameras (M2)

| Work | What it does | What it does not do |
|---|---|---|
| Survey on satellite fault diagnosis (KJRS, 2025) | Reviews fault diagnosis methods | Reports no implemented fusion of images and telemetry and no thermal-infrared work for satellite faults; lists it as a future direction |
| HEO Robotics and inspector satellites | Photograph other satellites from outside | External inspection, not self-monitoring |
| Wang et al. (2021) | Uses Earth images to judge satellite health | On the ground; not onboard; not predictive |
| Cordoni et al. (2022) | Thermal images + power signals with an autoencoder for industrial refrigerators | Closest method, but on Earth and not for satellites |

**Gap:** a satellite that watches its own internals with a visible camera and a thermal camera, fuses this with telemetry, and predicts onboard which part will fail, shown on CubeSat hardware.

## 3. Connectivity (M1)

Store-and-forward IoT from small satellites (for example Lacuna Space with LoRa) and NB-IoT over NTN (for example Sateliot, 3GPP Release 17) already exist. M1 is therefore **not** claimed as novel. It is the service that M2 and M3 protect.
