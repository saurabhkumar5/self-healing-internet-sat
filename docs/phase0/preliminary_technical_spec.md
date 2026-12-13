# Preliminary Technical Specification (Top Level)

**Document:** P0-06 Preliminary Technical Specification · **Version:** 0.1 · **Date:** 13 December 2026

These are top-level, preliminary statements. In Phase A they become numbered mission and system requirements with verification methods.

| ID | Statement | Source |
|---|---|---|
| PTS-01 | The satellite shall follow the 3U CubeSat form factor, 100 x 100 x 340.5 mm. | CubeSat Design Specification Rev. 14.1 |
| PTS-02 | The satellite mass shall stay within the 3U limit of the CubeSat Design Specification Rev. 14.1 (typical maximum 6 kg; a launch provider may set a lower limit). | CDS Rev. 14.1 |
| PTS-03 | The mission analysis shall assume a low Earth orbit; the exact altitude and inclination are chosen in Phase A. | Assumption |
| PTS-04 | The satellite shall store messages from ground user nodes in non-volatile memory and forward them on later passes. | OBJ-1 |
| PTS-05 | The ground demo link shall use LoRa in the licence-free 868 MHz band. | Concept C1-a |
| PTS-06 | The satellite shall measure the current, voltage and temperature of its main subsystems. | OBJ-3 |
| PTS-07 | The satellite shall take visible and thermal images of its own internal boards. | OBJ-3 |
| PTS-08 | The satellite shall run the health prediction model onboard. | OBJ-3 |
| PTS-09 | The satellite shall downlink health results, not raw video. | OBJ-4 |
| PTS-10 | The satellite shall be able to transfer stored messages and its user list to another satellite. | OBJ-5 |
| PTS-11 | The satellite shall have a safe mode that it enters on a serious fault or after a handover. | OBJ-5 |
| PTS-12 | The health model shall be updatable from the ground (trained on Earth, uploaded over the radio link). | OBJ-3 |
| PTS-13 | The system shall be powered by solar panels and a rechargeable battery. | Platform |
| PTS-14 | All software shall be open source and kept in one version-controlled repository. | OBJ-7 |
