# Risk Register

**Document:** RISK-01 · **Version:** 1 (Phase 0) · **Date:** 13 December 2026

Scale: Likelihood (L) and Impact (I) from 1 (low) to 5 (high). Score = L x I. Red is 15 or more, amber is 8 to 14, green is 7 or less.

| ID | Risk | L | I | Score | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-01 | Simulated or bench fault data does not look like real satellite faults, so the doctor model does not generalise. | 4 | 4 | 16 | Base fault types on the FMEA and on published CubeSat failure statistics; use real bench fault injection in Phase D; report the limits honestly. | Saurabh | Open |
| R-02 | The doctor model does not fit the memory or speed of the payload microcontroller. | 3 | 4 | 12 | Size the model in Phase A; use quantisation; fall back to a smaller model or move inference to a stronger board. | Saurabh | Open |
| R-03 | Handover between Sat A and Sat B is more complex than expected (timing, lost packets). | 3 | 4 | 12 | Prove the protocol in simulation first (Phase C); keep the hardware protocol simple with acknowledgements. | Saurabh | Open |
| R-04 | Budget overrun. | 3 | 3 | 9 | Fixed parts list; buy only after PDR; keep optional parts optional. | Saurabh | Open |
| R-05 | Parts go out of stock (already happened with Raspberry Pi Zero 2 W). | 3 | 3 | 9 | Choose parts with alternatives; check stock before PDR; order long-lead parts early in Phase B. | Saurabh | Open |
| R-06 | Not enough time alongside studies and work. | 4 | 3 | 12 | Short sprints; minimum success defined first; full success is optional. | Saurabh | Open |
| R-07 | LiPo battery damage or fire during tests. | 2 | 5 | 10 | Battery protection board; safe charging rules; no heating tests with the battery connected. | Saurabh | Open |
| R-08 | 3D-printed frame tolerances do not fit the boards. | 3 | 2 | 6 | Print one unit section first and test fit before the full frame. | Saurabh | Open |
| R-09 | 6G NTN simulation tools are too heavy for the laptop. | 3 | 2 | 6 | Start with lighter tools; use the team's Jetson or cloud only if needed. | Saurabh | Open |
| R-10 | One-person team, so reviews are not independent. | 4 | 3 | 12 | Ask a professor or mentor to read each review document; keep checklists strict. | Saurabh | Open |
| R-11 | The camera views inside the satellite are blocked or badly lit. | 3 | 3 | 9 | Plan camera position in Phase B; add small LED lighting; thermal camera does not need light. | Saurabh | Open |
