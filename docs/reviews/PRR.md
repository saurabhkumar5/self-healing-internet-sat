# PRR - Preliminary Requirements Review

**Phase:** End of Phase A · **Date prepared:** 13 December 2026 · **Status:** Passed with open items (13 December 2026)

## 1. Documents under review

| ID | Document | Version |
|---|---|---|
| PA-01 | docs/phaseA/requirements.md | 0.1 |
| PA-02 | docs/phaseA/function_tree.md | 0.1 |
| PA-03 | docs/phaseA/tradeoffs.md | 0.1 |
| PA-04 | docs/phaseA/orbit_analysis.md (+ sim/orbit, results/orbit) | 0.1 |
| PA-05 | docs/phaseA/budgets.md (+ sim/budgets, results/budgets) | 0.1 |
| PA-06 | docs/phaseA/plans.md | 0.1 |
| PA-07 | docs/phaseA/feasibility_summary.md | 0.1 |
| FMEA-01 | docs/fmea/fmea_v1.md | 1 |
| RISK-01 | docs/risk/risk_register.md | 2 |
| P0-05 | docs/phase0/prior_art.md (updated) | 0.2 |

## 2. Checklist

| # | Question | Self-check | Where |
|---|---|---|---|
| 1 | Is every mission objective covered by mission requirements? | Yes (OBJ-1 to OBJ-7 covered by MR-01 to MR-12) | PA-01 |
| 2 | Is every mission requirement broken down into system requirements? | Yes, 46 system requirements | PA-01 |
| 3 | Does every requirement have one verification method? | Yes | PA-01 |
| 4 | Is there a function tree? | Yes | PA-02 |
| 5 | Were architecture options compared with trade-offs? | Yes, 8 trade-offs | PA-03 |
| 6 | Is the reference orbit chosen and analysed? | Yes | PA-04 |
| 7 | Do the power, mass, data and link budgets close with margin? | Yes, with two design changes for the orbit design case (ground antenna, user node sub-band) | PA-05 |
| 8 | Are critical technologies identified with a plan? | Yes, CT-1 to CT-5 | PA-07 |
| 9 | Is a preliminary FMEA done? | Yes, 14 failure modes | FMEA-01 |
| 10 | Are project, product assurance and verification plans drafted? | Yes | PA-06 |
| 11 | Is the risk register updated? | Yes, version 2 | RISK-01 |
| 12 | Are the MDR open items closed? | OI-01 to OI-04 closed; OI-05 open | PA-07 section 3 |

## 3. Changes to earlier baselines

| Document | Change | Reason |
|---|---|---|
| P0-05 Prior art | Version 0.2: two entries corrected, four sources added, one removed | OI-04 citation check |
| README | Novelty text for M3 corrected | Same |

## 4. Open items carried into Phase B

| ID | Item |
|---|---|
| OI-05 | Independent read of the review package by a professor or mentor (from MDR) |
| OI-A1 | Decide the roles of the two Pico 2 boards in Sat A (for example main computer and power/watchdog controller) |
| OI-A2 | Fix the FRAM size and the message storage layout |
| OI-A3 | Plan camera positions so that the cameras see the battery, power board, radio and main connectors (SYS-062) |
| OI-A4 | Choose the flight software framework (for example Zephyr or F Prime) |
| OI-A5 | Measure real current draw of the payload computer during inference as soon as the board is available |

## 5. Decision

| Decision | Pass / Pass with open items / Rework |
|---|---|
| Reviewer | Saurabh Kumar |
| Date | 13 December 2026 |
| Result | **Pass with open items** |
| Reason | Requirements, budgets, FMEA and plans are complete; all budgets close with the design changes recorded in PA-05. The open items need Phase B work and do not block it. |
| Conditions | OI-05 and OI-A1 to OI-A5 must be closed before the PDR at the end of Phase B. |
| Note | The reviewer is also the author; an independent read is still requested (OI-05, risk R-10). |
| Baseline tag | v1-PRR |
