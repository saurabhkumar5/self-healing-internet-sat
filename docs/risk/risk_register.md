# Risk Register

**Document:** RISK-01 · **Version:** 4 (Phase B, PDR) · **Date:** 14 December 2026

Scale: Likelihood (L) and Impact (I) from 1 (low) to 5 (high). Score = L x I. Red is 15 or more, amber is 8 to 14, green is 7 or less.

**Changes from version 1:** R-02 lowered (model budget now confirmed with large memory margin). New risks R-12 to R-15 from the budgets and the prior-art update.

**Changes from version 2:** R-11 lowered (watched bay layout fixed, SYS-063). New risks R-16 and R-17 from the architecture and the system model.

**Changes from version 3:** R-04 lowered (cost check: 669.70 EUR with 10.7 % margin). R-16 closed (model passes the official SysML v2 check). New risks R-18 and R-19 from the software architecture and the ICD.

| ID | Risk | L | I | Score | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-01 | Simulated or bench fault data does not look like real satellite faults, so the doctor model does not generalise. | 4 | 4 | 16 | Base fault types on the FMEA and on published CubeSat failure statistics; use safe bench fault injection in Phase D; report the limits honestly. | Saurabh | Open |
| R-02 | The doctor model does not fit the memory or speed of the payload computer. | 2 | 4 | 8 | Budget set at 500 KB and 2 s (SYS-014); similar models need about 30 kB RAM; quantisation; fall back to a smaller model. | Saurabh | Open, lowered |
| R-03 | Handover between Sat A and Sat B is more complex than expected (timing, lost packets). | 3 | 4 | 12 | Prove the protocol in simulation first (Phase C); message IDs, block CRC and acknowledgements. | Saurabh | Open |
| R-04 | Budget overrun. | 2 | 3 | 6 | Bill of materials with cost check (669.70 EUR, margin 80.30 EUR); order in two batches (BOM-01). | Saurabh | Open, lowered |
| R-05 | Parts go out of stock (already happened with Raspberry Pi Zero 2 W). | 3 | 3 | 9 | Parts with alternatives (TO-01 to TO-03); order long-lead parts early in Phase B. | Saurabh | Open |
| R-06 | Not enough time alongside studies and work. | 4 | 3 | 12 | Short sprints; minimum success defined first; full success is optional. | Saurabh | Open |
| R-07 | LiPo battery damage or fire during tests. | 2 | 5 | 10 | Protection board; safe charging; heating tests only on a dummy battery block (FMEA-01). | Saurabh | Open |
| R-08 | 3D-printed frame tolerances do not fit the boards. | 3 | 2 | 6 | Print one unit section first and test fit. | Saurabh | Open |
| R-09 | 6G NTN simulation tools are too heavy for the laptop. | 3 | 2 | 6 | Start with lighter tools; use the team's Jetson or cloud only if needed. | Saurabh | Open |
| R-10 | One-person team, so reviews are not independent. | 4 | 3 | 12 | Offer each review package to a professor or mentor (OI-05). | Saurabh | Open |
| R-11 | The camera views inside the satellite are blocked or badly lit. | 2 | 3 | 6 | Watched bay layout (SYS-063): all four targets in one 90 x 55 mm area, 85 to 90 mm from the cameras; LED lighting. | Saurabh | Open, lowered |
| R-12 | Uplink from small user nodes to LEO has little margin in the orbit design case. | 3 | 3 | 9 | 22 dBm in the 869.4 to 869.65 MHz sub-band with SF10 to SF12; LR-FHSS noted for a flight version; tested in link simulation in Phase C. | Saurabh | New |
| R-13 | Doppler shift and drift (about plus or minus 20 kHz) break LoRa reception at SF11 and SF12. | 3 | 3 | 9 | Frequency offset and drift test (SYS-006); Doppler pre-compensation from the orbit prediction. | Saurabh | New |
| R-14 | The orbit design case needs a 12 dBi tracking ground antenna, which is not in the budget. | 2 | 2 | 4 | Documented only (SYS-073); the engineering model works at short range. | Saurabh | New |
| R-15 | Close prior art (for example PHOENIX) narrows the novelty of onboard prediction. | 3 | 3 | 9 | Novelty is stated precisely: image and thermal fusion, link to handover, hardware demonstration (P0-05 v0.2). | Saurabh | New |
| R-16 | The SysML v2 model has syntax that a SysML v2 tool does not accept. | 1 | 2 | 2 | Checked with the official SysML v2 pilot 0.64.0: 0 errors, 0 warnings after four fixes; re-run the check after every model change. | Saurabh | Closed |
| R-17 | In orbit, Sat A and Sat B may be too far apart for a direct LoRa handover link. | 4 | 3 | 12 | Demonstration uses a direct link; the simulation compares direct link and relay through the ground station (SYS-036). | Saurabh | New |
| R-18 | F Prime on Zephyr is hard to learn and slows down the flight software work. | 3 | 3 | 9 | Start from the PROVES Core Reference (F Prime + Zephyr on RP2350); develop and test on Linux first (SIL). | Saurabh | New |
| R-19 | Pin assignments clash when the modules are wired together. | 2 | 2 | 4 | ICD pins taken from the module pinouts (CAN on SPI0, LoRa on SPI1, no overlap); check against schematics before wiring the FlatSat. | Saurabh | New |
