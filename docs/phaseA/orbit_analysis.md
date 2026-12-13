# Orbit and Contact Analysis

**Document:** PA-04 Orbit Analysis · **Phase:** A · **Version:** 0.1 · **Date:** 13 December 2026
**Script:** `sim/orbit/contact_windows.py` · **Results:** `results/orbit/`

## 1. Inputs

| Item | Value |
|---|---|
| Orbit | Circular sun-synchronous, 500 km altitude |
| Local time of descending node | 10:30 |
| Epoch | 1 March 2027, 00:00 UTC |
| Time simulated | 7 days |
| Propagator | SGP4 (no drag), via the `sgp4` and `skyfield` Python libraries |
| Ground station | Berlin, 52.52 N, 13.405 E |
| Eclipse model | Cylindrical Earth shadow, low-precision Sun position |

## 2. Orbit

| Item | Value |
|---|---|
| Inclination | 97.40 deg |
| Period | 94.62 min |
| Orbits per day | 15.22 |
| Time in sunlight | 63.3 % |
| Eclipse per orbit | 34.7 min average, 35.0 min longest |

## 3. Passes over Berlin

| Elevation mask | Passes per day | Average pass (min) | Longest pass (min) | Contact per day (min) | Longest gap (h) |
|---|---|---|---|---|---|
| 0 deg | 7.0 | 8.75 | 11.54 | 61.2 | 9.7 |
| 5 deg | 5.0 | 7.44 | 9.20 | 37.2 | 11.3 |
| 10 deg | 4.0 | 6.11 | 7.37 | 24.4 | 12.8 |
| 20 deg | 2.9 | 3.80 | 4.91 | 10.8 | 12.9 |
| 30 deg | 1.7 | 2.64 | 3.41 | 4.5 | 23.6 |

Time per day by elevation band (above 10 deg): 10 to 20 deg: 13.8 min · 20 to 30 deg: 6.2 min · 30 to 45 deg: 3.2 min · 45 to 60 deg: 0.7 min · 60 to 90 deg: 0.6 min.

## 4. Slant range

| Elevation (deg) | 0 | 5 | 10 | 20 | 30 | 45 | 60 | 90 |
|---|---|---|---|---|---|---|---|---|
| Range (km) | 2575 | 2078 | 1695 | 1193 | 910 | 683 | 571 | 500 |

## 5. Plots

![Elevation over Berlin, first 24 hours](../../results/orbit/elevation_day1.png)

![Pass durations above 10 degrees](../../results/orbit/pass_durations.png)

![Ground track, three orbits](../../results/orbit/ground_track.png)

## 6. What this means for the mission

1. **Contact is short.** Above 10 deg there are about 4 passes per day of about 6 minutes each, so about 24 minutes per day in total. Most of that time the satellite is low in the sky (10 to 30 deg), where the link is weakest.
2. **Gaps are long.** The longest gap between passes above 10 deg is about 13 hours. A ground-based doctor would see a problem only after such a gap. This supports running the doctor onboard (TO-08) and starting a handover without waiting for the ground (M3).
3. **Eclipse is about 35 minutes every orbit.** The battery must carry the satellite through it about 15 times per day (power budget in PA-05).
4. **Doppler.** At 868 MHz the frequency shift reaches about plus or minus 20 kHz near the horizon (SYS-006).

## 7. Limits of this analysis

No atmospheric drag, a simple shadow model and a single ground station. These are acceptable for feasibility. A higher-fidelity analysis can be added in Phase C if needed.
