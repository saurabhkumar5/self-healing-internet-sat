# SRR - System Requirements Review

**Phase:** B (mid-phase) · **Date prepared:** 13 December 2026 · **Status:** Passed with open items (13 December 2026)

## 1. Documents under review

| ID | Document | Version |
|---|---|---|
| PA-01 | docs/phaseA/requirements.md | 0.2 |
| PB-01 | docs/phaseB/architecture.md | 0.1 |
| PB-02 | docs/phaseB/modes.md | 0.1 |
| PB-03 | docs/phaseB/system_model.md (+ model/*.sysml) | 0.1 |
| PB-04 | docs/phaseB/knowledge_graph.md (+ kg/, results/kg/) | 0.1 |
| RISK-01 | docs/risk/risk_register.md | 3 |

## 2. Checklist

| # | Question | Self-check | Where |
|---|---|---|---|
| 1 | Is every system requirement clear, single and verifiable (one method each)? | Yes, 51 system requirements | PA-01 |
| 2 | Is every system requirement derived from a mission requirement? | Yes (checked by query Q1) | results/kg/query_results.md |
| 3 | Does every mission requirement have at least one system requirement? | Yes (Q1; MR-10 fixed with SYS-092) | Q1 |
| 4 | Is every system requirement assigned to a part that satisfies it? | Yes (Q1) | Q1 |
| 5 | Is every level-2 function allocated to a part? | Yes, 39 of 39 (Q1) | Q1 |
| 6 | Are the operating modes defined, reachable and safe? | Yes (Q5) | PB-02 |
| 7 | Can Sat B take over the full service? | Yes after SYS-037 (Q4) | PB-04 |
| 8 | Can every doctor target be seen by at least two kinds of signal? | Yes, three or more for each (Q3) | PB-04 |
| 9 | Are system-level interfaces identified? | Yes, at bus level; details in the ICD | PB-01 section 5 |
| 10 | Are changes since the PRR recorded? | Yes | PA-01 section 0 |
| 11 | Is the risk register updated? | Yes, version 3 | RISK-01 |

## 3. Changes since the PRR

| Item | Change |
|---|---|
| Requirements | Version 0.2: SYS-041 and SYS-042 changed; SYS-018 and SYS-042 got mission parents; new SYS-036, SYS-037, SYS-054, SYS-063, SYS-092 |
| Architecture | Roles of the two Pico 2 boards fixed (OI-A1 closed); watched bay layout set (OI-A3 closed) |
| Parts | Load switches added to the small parts |

## 4. Open items

| ID | Item | Due |
|---|---|---|
| OI-05 | Independent read of the review packages by a professor or mentor | PDR |
| OI-A2 | Fix the FRAM size and the message storage layout | PDR (ICD) |
| OI-A4 | Choose the flight software framework | PDR |
| OI-A5 | Measure the payload current during inference | When the board is available (Phase C) |
| OI-B1 | Check the SysML v2 model with a SysML v2 tool | PDR |

## 5. Decision

| Decision | Pass / Pass with open items / Rework |
|---|---|
| Reviewer | Saurabh Kumar |
| Date | 13 December 2026 |
| Result | **Pass with open items** |
| Reason | All system requirements are verifiable, traced to mission requirements and assigned to parts (checked by the knowledge graph). The open items need Phase B part 2 work and do not block it. |
| Conditions | OI-05, OI-A2, OI-A4 and OI-B1 must be closed before the PDR; OI-A5 is closed in Phase C. |
| Note | The reviewer is also the author; an independent read is still requested (OI-05, risk R-10). |
| Baseline tag | v2-SRR |
