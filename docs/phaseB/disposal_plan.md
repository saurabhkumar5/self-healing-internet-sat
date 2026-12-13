# Space Debris Mitigation and Disposal Plan

**Document:** PB-08 Disposal Plan · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026

This plan is written for the orbit design case. The engineering model does not fly; the plan shows how a flight version would meet the rules.

## 1. Rules that apply

| Rule | Source |
|---|---|
| ESA missions must leave the protected low Earth orbit region within five years after the end of the mission (reduced from 25 years in 2023). | ESA Space Debris Mitigation Requirements, ESSB-ST-U-007 Issue 1 (October 2023) |
| Satellites must be passivated at end of life so that they cannot break up (no stored energy left in batteries or other sources). | ESSB-ST-U-007; ISO 24113:2023 |
| No parts released on purpose. | ESSB-ST-U-007 |

## 2. How the mission meets them

| Topic | Approach |
|---|---|
| Orbit | 500 km circular. The satellite has no propulsion, so it relies on natural decay. The decay time is computed in Phase C with a standard tool (for example ESA DRAMA); if it is above five years, a lower orbit or a drag device is needed. |
| Passivation | At end of life: transfer all messages and users to Sat B (handover), then disconnect the battery from the bus and the solar array, and switch the radio off. The handover sequence already ends in safe mode, so passivation is one more step. |
| No released parts | No covers, no deployable parts that separate. |
| Break-up risk | LiPo battery with protection board; doctor watches battery heating (T1) and passivates early if a battery fault is predicted. |
| Collision risk | Small cross-section; to be assessed with the decay analysis in Phase C. |

## 3. Link to the mission idea

The satellite doctor helps with debris mitigation: by predicting a battery or power failure early, the satellite can finish its handover and passivate *before* it loses control, instead of failing with energy still stored in the battery. This is in line with ESA's call for better health monitoring and robust passivation.

## 4. Open points

| ID | Point | Phase |
|---|---|---|
| DP-1 | Compute the natural decay time from 500 km for the 3U mass and area | C |
| DP-2 | Design the battery disconnect switch for passivation | C |
