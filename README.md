# Self-Healing Internet Satellite

**A low-cost 3U CubeSat that gives internet to people without a network, predicts its own failures onboard, and hands over its users and stored messages to another satellite *before* it fails.**

![Phase](https://img.shields.io/badge/current%20phase-0%20Mission%20analysis-1F3A5F)
![Process](https://img.shields.io/badge/process-ECSS%20phases%200%E2%80%93F-2E7D32)
![Model](https://img.shields.io/badge/build-engineering%20model-D35400)
![License](https://img.shields.io/badge/license-MIT-555555)

![System overview](docs/images/system_overview.svg)

---

## In 30 seconds

- **What:** a 3U CubeSat engineering model (Sat A), a second satellite board set (Sat B), a ground station, ground user nodes, and a laptop simulation of a full constellation.
- **Why:** small satellites often fail without warning. When a store-and-forward satellite dies, the messages on board are lost and its users lose service until the network reacts.
- **New idea:** the satellite watches its own boards with a **visible camera + thermal camera + telemetry**, predicts onboard **which part will fail**, and **moves its users and data to another satellite before the failure**.
- **How it is built:** step by step, like a real ESA/DLR mission: ECSS phases 0 to F, with a review at the end of each phase. Software and simulation come first; hardware comes after the design reviews.
- **Status:** Phase 0 (mission analysis) is complete and its review (MDR) has passed. Phase A (feasibility) is next.

## The three core modules

| | Module | What it does | Novel? |
|---|---|---|---|
| **M1** | Internet provision | Store-and-forward messaging over LoRa 868 MHz on hardware. 5G/6G NTN (Non-Terrestrial Network) constellation, beams and handover in simulation. | No, this already exists. It is the service that M2 and M3 protect. |
| **M2** | Satellite doctor | Fuses a visible image, a thermal image and current/voltage/temperature telemetry to predict onboard which part will fail. Only small health reports are downlinked, never video. | **Yes.** No implemented image + thermal + telemetry fusion for satellite self-diagnosis was found in the literature. |
| **M3** | Handover before death | When the doctor predicts a failure, stored messages and served users move to another satellite before the failure. Compared with the normal reactive method. | **Yes.** Closest prior art moves data because of an external radiation threat, not a predicted internal failure, and does not move users. |

Details: [prior art and novelty summary](docs/phase0/prior_art.md).

## One day in the mission

1. Villagers and remote sensors send short messages when Sat A passes overhead. Sat A stores them.
2. On a later pass, Sat A delivers them to the ground station and picks up replies.
3. All the time, the satellite doctor watches the boards with the cameras and sensors.
4. The doctor predicts that a part (for example the battery) will fail soon.
5. Sat A sends its stored messages and its user list to Sat B and tells users to switch.
6. Sat A goes into a safe state. No message is lost and users keep their service.

## What is real, what is simulated, what is not done

| Real hardware | Software simulation | Planned on paper only (budget) |
|---|---|---|
| Sat A in a 3D-printed 3U frame | Orbit and contact windows | Flight model and launch |
| Sat B board set | Constellation of many satellites | Vibration and thermal vacuum tests |
| Ground station and user nodes | 5G/6G NTN beams and handover | Radiation testing |
| LoRa store-and-forward link | Satellite digital twin | Frequency licence and ITU filing |
| Onboard doctor (cameras + sensors + AI) | Handover at constellation scale | 6G hardware |
| Sat A to Sat B handover | Fault data for training | |

## How it is developed: ECSS phases

| Phase | Name | Review | Status |
|---|---|---|---|
| 0 | Mission analysis and needs identification | MDR | ✅ Complete, MDR passed with open items |
| A | Feasibility: requirements, budgets, FMEA | PRR | ⏳ Next |
| B | Preliminary definition: SysML model, interfaces, verification plan | SRR, PDR | Not started |
| C | Detailed definition: flight software in the loop, all simulations | CDR | Not started |
| D | Qualification and production: FlatSat, HIL, 3U engineering model | QR, AR, ORR | Not started |
| E | Operations: ground demonstration of the full mission | FRR, LRR, CRR, ELR | Not started |
| F | Disposal: end-of-life demo with handover | MCR | Not started |

Each review is tagged in Git (for example `v0-MDR`) so every baseline can be checked.

## Start here

| If you want to know... | Read |
|---|---|
| What the mission is | [Mission statement](docs/phase0/mission_statement.md) |
| Who it serves and why | [Users and needs](docs/phase0/users_and_needs.md) |
| What counts as success | [Objectives and success criteria](docs/phase0/objectives_and_success.md) |
| Why these design choices | [Concept options](docs/phase0/concept_options.md) |
| What is new | [Prior art and novelty](docs/phase0/prior_art.md) |
| What could go wrong | [Risk register](docs/risk/risk_register.md) |
| The Phase 0 review | [MDR](docs/reviews/MDR.md) |

## Planned hardware (low cost, off the shelf)

Raspberry Pi Pico 2 (main computer) · XIAO ESP32-S3 Sense (payload computer with camera) · MLX90640 thermal camera · SX1262 LoRa 868 MHz radios · INA3221 current/voltage sensors · DS18B20 temperature sensors · ICM-20948 IMU · GNSS module · FRAM + microSD storage · solar panels + LiPo battery · CAN bus · RTL-SDR for the ground station · open-source 3D-printed 3U frame (LibreCube LC2103).

Estimated hardware cost: about €650 to €700. The final list is fixed at the Preliminary Design Review (Phase B).

## Planned software stack

C/C++ flight software on the microcontrollers (framework chosen in Phase B) · Python simulations (orbit, network, handover) · 6G NTN simulation tools · TinyML for onboard inference (trained on Earth, uploaded over the radio link) · SysML for the system model · GitHub Actions for automated tests.

## Results

Results (plots and numbers for M1, M2 and M3) will appear here from Phase C onwards.

## The bigger vision

A constellation of small satellites that gives direct-to-device connectivity, where every satellite checks its own health and moves its users and data away before it fails. This project builds and demonstrates the core of that idea at engineering-model level. The parts that need large funding are documented, not built.

## Repository layout

```
docs/        phase documents, reviews, requirements, verification, FMEA, risks, ICD
model/       SysML system model
sim/         orbit, digital twin, network, 6G NTN, doctor, handover simulations
flight_sw/   flight software
ground/      ground station and user node software
hardware/    wiring, bill of materials, frame, photos
results/     plots and numbers from simulations and tests
tests/       automated tests
```

## Author

**Saurabh Kumar**, MSc Artificial Intelligence, Berlin. GitHub: [@saurabhkumar5](https://github.com/saurabhkumar5)

## License

[MIT](LICENSE)
