# Project, Product Assurance and Verification Plans

**Document:** PA-06 Plans · **Phase:** A · **Version:** 0.1 · **Date:** 13 December 2026

These are light versions of the plans that ECSS asks for in Phase A. They are finalised in Phase B.

## 1. Project plan

### 1.1 Organisation

One-person project. Saurabh Kumar is project manager, systems engineer, developer and reviewer. To make reviews less self-checked, each review package is offered to a professor or mentor for an independent read (risk R-10).

### 1.2 Phases and estimated duration

| Phase | Main output | Estimated duration | Review |
|---|---|---|---|
| 0 | Mission definition | Done | MDR (passed with open items) |
| A | Requirements, budgets, FMEA, orbit analysis | 1 to 2 weeks | PRR |
| B | SysML model, knowledge graph, interfaces, verification plan, parts ordered | 3 to 4 weeks | SRR, PDR |
| C | Flight software in SIL, all simulations, doctor model trained | 6 to 8 weeks | CDR |
| D | FlatSat, HIL, 3U engineering model, tests | 6 to 8 weeks | QR, AR, ORR |
| E | Operations demonstration | 2 weeks | FRR, LRR, CRR, ELR |
| F | End-of-life demonstration, final report, paper draft | 1 to 2 weeks | MCR |

Durations are estimates for part-time work and will be updated at each review.

### 1.3 Way of working

- Work in 1 to 2 week sprints. Each sprint ends with a commit and a short progress note.
- A phase ends only with its review document in `docs/reviews/`.
- After each review, the repository gets a Git tag (`v0-MDR`, `v1-PRR`, and so on) and a GitHub release.

## 2. Product assurance plan (light)

| Area | Rule |
|---|---|
| Software quality | C/C++: a small, documented coding standard (inspired by MISRA C), compiler warnings as errors, static analysis (cppcheck, clang-tidy). Python: formatting and linting with ruff. |
| Testing | Unit tests for every module; tests run automatically on every push (GitHub Actions). |
| Parts | Every part is listed in the bill of materials with its datasheet link and supplier. |
| Workmanship | Soldering checklist (IPC-A-610 used as a reference), visual inspection with a magnifier, continuity check before first power-on. |
| ESD | Work on an antistatic mat with a wrist strap when handling boards. |
| Battery safety | LiPo only with a protection board; charging on a fire-safe surface and never unattended; no heating or puncturing (MR-12). |
| Non-conformances | Every problem found in a test is written in `docs/verification/ncr_log.md` with cause and fix. |

## 3. Verification approach

### 3.1 Methods

| Method | Code | When used |
|---|---|---|
| Test | T | Function can be run and measured |
| Analysis | A | Result comes from calculation or simulation |
| Inspection | I | Visual or dimensional check |
| Review of design | R | Checked against documents |

### 3.2 Levels and models

| Level | Model | Phase |
|---|---|---|
| Unit (one function or board) | SIL, bench | C, D |
| Subsystem (for example the doctor, the radio link) | SIL, FlatSat | C, D |
| System (full Sat A, Sat B, ground) | HIL, engineering model | D, E |
| Mission (full scenario with handover) | Engineering model + simulation | E, F |

### 3.3 Verification matrix

In Phase B every requirement in PA-01 gets a row in `docs/verification/verification_matrix.md` with: requirement ID, method, model, test or analysis ID, status (open, passed, failed, waived). The matrix is closed in Phase D (AR).

## 4. Configuration management

| Item | Rule |
|---|---|
| Single source of truth | The GitHub repository |
| Baselines | A Git tag and a release after each review |
| Documents | Every document has an ID, version and date in its header |
| Changes after a baseline | Recorded in the next review document, with the reason |
