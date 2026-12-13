# Verification Plan

**Document:** VER-01 · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026
**Matrix:** `docs/verification/verification_matrix.md` · **Model:** `model/verification.sysml`

## 1. Approach

Every system requirement has exactly one verification activity (VT-xxx, same number as the requirement). The activities are generated into the matrix and into the SysML model by `kg/verification.py`, so the knowledge graph can check the full chain **mission requirement -> system requirement -> part -> verification** (query Q6).

## 2. Methods and where they are used

| Method | Count | Examples |
|---|---|---|
| Test (T, alone or with another method) | 36 | Handover with link break (VT-034), over-current power-cycle (VT-045), doctor accuracy (VT-015) |
| Analysis (A) | 7 | Power and eclipse budgets (VT-050, VT-051), link budget (VT-073), simulations (VT-080, VT-081) |
| Inspection (I) | 5 | Envelope and mass (VT-060, VT-061), camera view of the watched bay (VT-062, VT-063) |
| Review (R) | 3 | EU short-range device limits (VT-005), traceability (VT-090), cost check (VT-092) |

## 3. Test environments in order

| Order | Environment | Phase | What is verified first |
|---|---|---|---|
| 1 | Simulation | A to C | Orbit, budgets, constellation, handover at scale |
| 2 | Software-in-the-loop (SIL) with the digital twin | C | Modes, message store, handover protocol, doctor on synthetic data, command checks |
| 3 | Breadboards | C | Cameras, CAN, radio, inference time and current |
| 4 | FlatSat | D | All electrical interfaces, power switching, watchdog, storage, fault injection |
| 5 | Hardware-in-the-loop (HIL) | D | Flight software on real boards with simulated orbit and passes |
| 6 | Engineering model in the 3U frame | D, E | Envelope, mass, camera view, full mission test, end-of-life demo |

## 4. Status today

| Status | Count |
|---|---|
| Passed (analyses already done in Phase A) | 3 (VT-005, VT-073, VT-080) |
| Open | 48 |

## 5. Rules

| Rule | Detail |
|---|---|
| Test reports | Each test gets a short report in `docs/phaseD/test_reports/` (or `phaseC/` for SIL) with setup, data, result and pass/fail |
| Failures | Logged in `docs/verification/ncr_log.md` with cause and fix (product assurance plan) |
| Re-test | A failed test is repeated after the fix; the matrix keeps both results |
| Closure | The matrix is closed at the Acceptance Review (AR, Phase D) |
