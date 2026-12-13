# Mission Objectives and Success Criteria

**Document:** P0-03 Objectives and Success Criteria · **Version:** 0.1 · **Date:** 13 December 2026

Exact numbers (message counts, accuracy, lead time) are preliminary targets. They will be fixed in Phase A, after the budgets and the FMEA are done.

## 1. Mission objectives

| ID | Objective | Needs |
|---|---|---|
| OBJ-1 | Provide store-and-forward message connectivity between ground user nodes and a ground station through the satellite. | N-1, N-2 |
| OBJ-2 | Show in simulation how the same service scales to a 5G/6G NTN constellation with beams and satellite-to-satellite handover. | N-1, N-6 |
| OBJ-3 | Predict onboard which part of the satellite is going to fail, using visible images, thermal images and telemetry together. | N-3, N-4 |
| OBJ-4 | Downlink only small health results instead of raw images or video. | N-4 |
| OBJ-5 | Hand over stored messages and served users to another satellite before a predicted failure. | N-2, N-5 |
| OBJ-6 | Measure the proactive handover against the normal reactive method. | N-6 |
| OBJ-7 | Follow an ECSS-tailored process with documents, reviews and traceability, using low-cost parts. | N-7 |

## 2. Success criteria

### Minimum success (the mission is a success if all of these are met)

| ID | Criterion | Objective |
|---|---|---|
| MS-1 | Messages from at least two ground user nodes are stored on Sat A and delivered to the ground station during a later simulated pass, with acknowledgement. | OBJ-1 |
| MS-2 | The doctor runs onboard and detects and predicts at least 3 fault types (to be chosen from the Phase A FMEA) on the bench. | OBJ-3 |
| MS-3 | Each health report fits in one small radio packet (target: under 256 bytes, to be fixed in Phase A). | OBJ-4 |
| MS-4 | On a predicted failure, Sat A transfers its stored messages and user list to Sat B, and Sat B continues the service, with no message lost in the demo. | OBJ-5 |
| MS-5 | All phase documents and reviews are in the repository. | OBJ-7 |

### Full success (in addition to minimum success)

| ID | Criterion | Objective |
|---|---|---|
| FS-1 | A constellation simulation shows NTN beams and satellite handover, with measured coverage and delay. | OBJ-2 |
| FS-2 | Fusion (image + thermal + telemetry) predicts faults better or earlier than a telemetry-only baseline, with measured precision, recall and warning lead time. | OBJ-3 |
| FS-3 | The doctor gives a remaining-useful-life estimate for at least one part (for example the battery). | OBJ-3 |
| FS-4 | A simulation with many satellites compares proactive and reactive handover on messages lost, delivery delay and users dropped. | OBJ-6 |
| FS-5 | Every requirement is linked to a test or analysis in a closed verification matrix. | OBJ-7 |

## 3. Baseline used for comparison

| Module | Normal method (baseline) | Our method |
|---|---|---|
| M2 | Fixed limit checks on telemetry, decided on the ground after downlink. | Onboard fusion of image, thermal and telemetry data with prediction. |
| M3 | Reactive: the network notices the failure and re-routes afterwards; stored data on the failed satellite is lost. | Proactive: data and users are moved before the predicted failure. |
