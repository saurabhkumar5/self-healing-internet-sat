# PDR - Preliminary Design Review

**Phase:** End of Phase B · **Date prepared:** 14 December 2026 · **Status:** Passed with open items (14 December 2026)

## 1. Documents under review

| ID | Document | Version |
|---|---|---|
| PB-01 to PB-04 | Architecture, modes, system model, knowledge graph (reviewed at the SRR) | 0.1 to 0.2 |
| ICD-01 | docs/icd/icd.md | 0.1 |
| PB-05 | docs/phaseB/software_architecture.md | 0.1 |
| PB-06 | docs/phaseB/fdir.md | 0.1 |
| PB-07 | docs/phaseB/ground_segment.md | 0.1 |
| PB-08 | docs/phaseB/disposal_plan.md | 0.1 |
| VER-01 | docs/verification/verification_plan.md | 0.1 |
| VER-02 | docs/verification/verification_matrix.md (generated) | 0.1 |
| BOM-01 | docs/bom/bom.md + bom.csv | 0.1 |
| Model | model/*.sysml (incl. new verification.sysml), checked with the official SysML v2 pilot | 0.2 |
| RISK-01 | docs/risk/risk_register.md | 4 |

## 2. Checklist

| # | Question | Self-check | Where |
|---|---|---|---|
| 1 | Does the architecture meet all system requirements? | Yes: every requirement is satisfied by a part (Q1) | results/kg/query_results.md |
| 2 | Are all interfaces defined (electrical, buses, protocols, data formats)? | Yes, preliminary pins to be confirmed on the FlatSat | ICD-01 |
| 3 | Is the flight software framework chosen and the software broken into components? | Yes: F Prime on Zephyr; components for OBC, EPS, payload | PB-05 |
| 4 | Is there an FDIR concept covering every FMEA failure mode? | Yes: all 14 failure modes, plus predictive handover | PB-06 |
| 5 | Is the ground segment defined? | Yes | PB-07 |
| 6 | Is there a debris mitigation and disposal plan? | Yes (decay time to compute in Phase C) | PB-08 |
| 7 | Does every requirement have a verification activity, and is the chain complete? | Yes: 51 of 51 (Q6) | VER-01, VER-02 |
| 8 | Do the budgets still close, including cost? | Yes: cost 669.70 EUR, 10.7 % margin; other budgets unchanged | BOM-01, results/budgets/ |
| 9 | Are long-lead parts identified and an order plan made? | Yes: two batches | BOM-01 section 2 |
| 10 | Are the SRR open items closed? | OI-A2, OI-A4 and OI-B1 closed; OI-05 open; OI-A5 planned for Phase C | Section 3 |
| 11 | Is the risk register updated? | Yes, version 4 | RISK-01 |

## 3. Open items

| ID | Item | Status | Due |
|---|---|---|---|
| OI-A2 | FRAM size and storage layout | **Closed**: layout in ICD 6.1, FRAM at least 8 KB | - |
| OI-A4 | Flight software framework | **Closed**: F Prime on Zephyr (PB-05) | - |
| OI-B1 | Check the SysML v2 model with a SysML v2 tool | **Closed**: official SysML v2 pilot (0.64.0) reports 0 errors and 0 warnings in all three files after four fixes (PB-03 section 6; `results/kg/sysml_check.txt`) | - |
| OI-05 | Independent read of the review packages by a professor or mentor | Open | Before the CDR |
| OI-A5 | Measure payload current during inference | Planned | Phase C, batch 1 parts |
| DP-1 | Natural decay time from 500 km | Planned | Phase C |
| DP-2 | Battery disconnect switch for passivation | Planned | Phase C |

## 4. Readiness for Phase C

| Phase C needs | Ready? |
|---|---|
| Detailed design can start from the ICD and the software components | Yes |
| Software-in-the-loop can start (F Prime on Linux, digital twin) | Yes |
| Batch 1 parts can be ordered | Yes, after this review |

## 5. Decision

| Decision | Pass / Pass with open items / Rework |
|---|---|
| Reviewer | Saurabh Kumar |
| Date | 14 December 2026 |
| Result | **Pass with open items** |
| Reason | The design meets every system requirement (Q1), every interface is defined, every requirement has a verification activity (Q6), all budgets including cost close, and the SysML v2 model passes the official check. The open items need Phase C work and do not block it. |
| Conditions | OI-05 is still open; OI-A5, DP-1 and DP-2 are done in Phase C and checked at the CDR. |
| Baseline tag | v3-PDR |
