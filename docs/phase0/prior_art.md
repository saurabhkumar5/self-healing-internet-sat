# Prior Art and Novelty Summary

**Document:** P0-05 Prior Art · **Version:** 0.2 · **Date:** 13 December 2026

**Change from version 0.1 (closes OI-04):** the closest sources were re-read and their full citations checked. Two corrections were made: patent US9602580B2 does not move stored data because of a radiation threat (it re-routes new data during intense radiation and moves stored data when the inter-satellite link is lost), and US10250319B2 also transfers state at fixed intervals, not only after a failure. New close prior art was found and added: PHOENIX (2026), Horne et al. (2023), Goetze et al. (2026) and Maununen (2023). Wang et al. (2021) was removed because its citation could not be confirmed.

## 1. Handover before failure (M3)

| Work | What it does | What it does not do |
|---|---|---|
| M. Alhassan, P. Hu, "Digital Twin Satellite Networks: A Paradigm for Intelligent, Efficient, and Resilient Operations", arXiv:2608.12865, Aug 2026 | Pairs a LEO constellation with a digital twin; in a 600 s co-simulation it predicts hardware failures and jamming, isolates bad nodes and reconfigures the network | Simulation only; not onboard; no store-and-forward data or user handover |
| US 11742934 B2, "Method for predictive maintenance of satellites", Resilient Solutions 21, filed Dec 2022 | Predicts the probability of failure in a short and a long time window from telemetry; raises downlink rate or puts the satellite in an investigation mode | Response is more telemetry or a special mode; nothing is moved to another satellite |
| US 9602580 B2, "Space-based electronic data storage and transfer network system", Cloud Constellation, priority Feb 2015 | Data storage across LEO satellites; during intense radiation, new incoming data goes to another satellite; if a satellite's inter-satellite link is fully lost, it sends its stored data to a communications satellite; failed satellites are bypassed | Not triggered by a predicted internal failure; no handover of users |
| US 10250319 B2, "Task transfer among satellite devices", Vector Launch (now Lockheed Martin), filed Jun 2018 | Satellites pass application state to peers at fixed intervals, after a satellite fails, or when it leaves a target area | No health prediction; transfer on failure is after the fact |
| Pre-rerouting and predictive handover work for satellite networks (for example OSPF-based pre-rerouting; ITU work on predictive handover) | Re-route or hand over before predictable link changes caused by orbit motion | Driven by geometry, not satellite health (background only, not re-checked in detail) |

**Gap:** a small store-and-forward satellite that predicts its **own** failure onboard and, before the failure, moves its stored messages **and its served users** to another satellite, shown on hardware and compared with the reactive method.

**Note on patents:** US9602580B2 already moves stored data on link loss, and US10250319B2 moves state on failure. Any patent claim would need to centre on the health-prediction trigger plus user handover. The idea is better suited to a research paper.

## 2. Satellite doctor with cameras (M2)

| Work | What it does | What it does not do |
|---|---|---|
| S. Islam, H. K. Moraliyage, "PHOENIX: Fine-Tuned SLM-Powered Autonomous Satellite Lifetime Extension via Predictive Self-Healing and Multi-Agent AI Recovery", arXiv:2608.07126, 2026 | Onboard small language model watches telemetry (battery voltage, solar current, temperatures, wheels, radio), flags early degradation with a failure timeline, sends a short health report per pass | No cameras or thermal images; no inter-satellite handover; simulation and proof of concept only; no accuracy figures for prediction |
| R. Horne, S. Mauw, A. Mizera, A. Stemper, J. Thoemel, "Anomaly Detection Using Deep Learning Respecting the Resources on Board a CubeSat", J. Aerospace Information Systems 20, 2023 | Neural network anomaly detection on temperature sensors of a lab CubeSat engineering model (EduSat), sized for a microcontroller | Temperature sensors only; detection, not prediction; no images |
| C. Goetze, T. Schlippe, D. Lakey, "Deep Learning-Based Anomaly Detection in Spacecraft Telemetry on Edge Devices", arXiv:2603.29375, 2026 | Optimises telemetry anomaly detection models for edge hardware using the ESA anomaly dataset | Telemetry only |
| R. Maununen, "Neural Network for Temperature Monitoring Deployed on a Low-power CubeSat Onboard Computer", MSc thesis, TU Delft, 2023 | Small neural network for temperature anomalies on a low-power microcontroller (about 30 kB RAM) | Temperature only |
| H. Lee, J.-W. Kim, "AI-Based Satellite Anomaly Detection Using Fused Multi-View Remote Sensing Data: Technologies and Prospects", Korean J. Remote Sensing 41(5), 2025 | Reviews anomaly detection that fuses external observations of a satellite with telemetry; names multimodal fusion as a key future direction | Looks at the satellite from outside; does not cover thermal imaging of the satellite's own internals |
| F. Cordoni et al., "A multi-modal unsupervised fault detection system based on power signals and thermal imaging via deep AutoEncoder neural network", Eng. Applications of AI 110, 2022 | Fuses thermal images with power, current and temperature data to detect faults in industrial refrigerators | Closest method, but on Earth and not for satellites |
| HEO Robotics and inspector satellites | Photograph other satellites from outside | External inspection, not self-monitoring |

**Gap:** a satellite that watches its **own internal boards** with a visible camera and a thermal camera, **fuses this with telemetry**, and **predicts onboard** which part will fail, shown on CubeSat hardware. Onboard telemetry-based prediction itself is not new (PHOENIX, Horne et al.), so the novelty is the image and thermal fusion, the link to handover, and the hardware demonstration.

## 3. Connectivity (M1)

Store-and-forward IoT from small satellites (for example Lacuna Space with LoRa) and NB-IoT over NTN (for example Sateliot, 3GPP Release 17) already exist. M1 is therefore **not** claimed as novel. It is the service that M2 and M3 protect.
