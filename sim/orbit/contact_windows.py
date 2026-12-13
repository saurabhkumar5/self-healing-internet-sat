"""
Orbit and contact window analysis for the Self-Healing Internet Satellite (Phase A).

Reference orbit: 500 km circular sun-synchronous orbit (SSO), local time of
descending node 10:30. Ground station: Berlin. The orbit is propagated with
SGP4 from generated mean elements (no drag), which is accurate enough for
feasibility-level pass statistics.

Outputs (written to results/orbit/):
  passes.csv      one row per pass above the elevation mask
  summary.json    pass and eclipse statistics
  elevation_day1.png, pass_durations.png, ground_track.png
"""
import json
import math
import os
from datetime import datetime, timedelta, timezone

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sgp4.api import Satrec, WGS72
from skyfield.api import EarthSatellite, load, wgs84

# ---------------- inputs ----------------
ALT_KM = 500.0
LTDN_HOURS = 10.5             # local time of descending node
EPOCH = datetime(2027, 3, 1, tzinfo=timezone.utc)
DAYS = 7
GS_NAME, GS_LAT, GS_LON, GS_ALT_M = "Berlin", 52.52, 13.405, 34.0
MASKS_DEG = [0.0, 5.0, 10.0, 20.0, 30.0]
MAIN_MASK = 10.0
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "results", "orbit")

R_E = 6378.137                 # km
MU = 398600.4418               # km^3/s^2
J2 = 1.08262668e-3


def sso_inclination(a_km):
    """Inclination that makes the orbit plane precess at 360 deg per year."""
    omega_dot = 2 * math.pi / (365.2422 * 86400)            # rad/s
    n = math.sqrt(MU / a_km ** 3)
    cos_i = -omega_dot / (1.5 * n * J2 * (R_E / a_km) ** 2)
    return math.degrees(math.acos(cos_i))


def sun_unit_vector(jd):
    """Low-precision Sun direction in an Earth-centred inertial frame."""
    n = jd - 2451545.0
    L = math.radians((280.460 + 0.9856474 * n) % 360)
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = L + math.radians(1.915) * math.sin(g) + math.radians(0.020) * math.sin(2 * g)
    eps = math.radians(23.439 - 0.0000004 * n)
    return np.array([math.cos(lam), math.cos(eps) * math.sin(lam), math.sin(eps) * math.sin(lam)])


def sun_right_ascension_deg(jd):
    s = sun_unit_vector(jd)
    return math.degrees(math.atan2(s[1], s[0])) % 360


def julian_date(dt):
    return dt.timestamp() / 86400.0 + 2440587.5


def make_satellite(ts):
    a = R_E + ALT_KM
    inc = sso_inclination(a)
    jd0 = julian_date(EPOCH)
    # descending node at LTDN means ascending node at LTDN + 12 h
    ltan = (LTDN_HOURS + 12.0) % 24.0
    raan = (sun_right_ascension_deg(jd0) + (ltan - 12.0) * 15.0) % 360
    n_rad_min = math.sqrt(MU / a ** 3) * 60.0
    sat = Satrec()
    epoch_days = jd0 - 2433281.5   # days since 1949 December 31 00:00 UT
    sat.sgp4init(WGS72, "i", 99999, epoch_days, 0.0, 0.0, 0.0,
                 1e-4, 0.0, math.radians(inc), 0.0, n_rad_min, math.radians(raan))
    return EarthSatellite.from_satrec(sat, ts), inc, raan, ltan


def slant_range_km(elev_deg, alt_km=ALT_KM):
    e = math.radians(elev_deg)
    r = R_E + alt_km
    return -R_E * math.sin(e) + math.sqrt((R_E * math.sin(e)) ** 2 + r ** 2 - R_E ** 2)


def main():
    os.makedirs(OUT, exist_ok=True)
    ts = load.timescale(builtin=True)
    sat, inc, raan, ltan = make_satellite(ts)
    gs = wgs84.latlon(GS_LAT, GS_LON, elevation_m=GS_ALT_M)
    t0 = ts.from_datetime(EPOCH)
    t1 = ts.from_datetime(EPOCH + timedelta(days=DAYS))
    period_min = 2 * math.pi * math.sqrt((R_E + ALT_KM) ** 3 / MU) / 60

    # ---- passes for each mask ----
    stats = {}
    main_passes = []
    for mask in MASKS_DEG:
        times, events = sat.find_events(gs, t0, t1, altitude_degrees=mask)
        passes, cur = [], {}
        for ti, ev in zip(times, events):
            if ev == 0:
                cur = {"aos": ti}
            elif ev == 1 and "aos" in cur:
                cur["tca"] = ti
            elif ev == 2 and "aos" in cur:
                cur["los"] = ti
                if "tca" in cur:
                    passes.append(cur)
                cur = {}
        rows = []
        for p in passes:
            dur = (p["los"].tt - p["aos"].tt) * 1440
            el = (sat - gs).at(p["tca"]).altaz()[0].degrees
            rows.append({"aos_utc": p["aos"].utc_strftime("%Y-%m-%d %H:%M:%S"),
                         "los_utc": p["los"].utc_strftime("%Y-%m-%d %H:%M:%S"),
                         "duration_min": round(dur, 2), "max_elev_deg": round(el, 1)})
        durs = np.array([r["duration_min"] for r in rows])
        aos = np.array([p["aos"].tt for p in passes])
        los = np.array([p["los"].tt for p in passes])
        gaps = (aos[1:] - los[:-1]) * 24 if len(passes) > 1 else np.array([0.0])
        stats[f"mask_{int(mask)}deg"] = {
            "passes_total": len(rows),
            "passes_per_day": round(len(rows) / DAYS, 2),
            "mean_duration_min": round(float(durs.mean()), 2),
            "max_duration_min": round(float(durs.max()), 2),
            "contact_min_per_day": round(float(durs.sum()) / DAYS, 1),
            "max_gap_hours": round(float(gaps.max()), 2),
        }
        if mask == MAIN_MASK:
            main_passes = rows

    with open(os.path.join(OUT, "passes.csv"), "w") as f:
        f.write("aos_utc,los_utc,duration_min,max_elev_deg\n")
        for r in main_passes:
            f.write(f"{r['aos_utc']},{r['los_utc']},{r['duration_min']},{r['max_elev_deg']}\n")

    # ---- time spent per elevation band (for adaptive data-rate capacity) ----
    tb = ts.from_datetimes([EPOCH + timedelta(seconds=10 * i) for i in range(int(DAYS * 8640))])
    elev_all = (sat - gs).at(tb).altaz()[0].degrees
    bands = [(10, 20), (20, 30), (30, 45), (45, 60), (60, 90)]
    minutes_in_band = {f"{lo}-{hi}": round(float(((elev_all >= lo) & (elev_all < hi)).sum()) * 10 / 60 / DAYS, 2)
                       for lo, hi in bands}

    # ---- eclipse (cylindrical Earth shadow) ----
    step_s = 20
    n = int(DAYS * 86400 / step_s)
    t = ts.from_datetimes([EPOCH + timedelta(seconds=i * step_s) for i in range(n)])
    pos = sat.at(t).position.km.T
    lit = np.empty(n, dtype=bool)
    for i in range(n):
        s = sun_unit_vector(t[i].tt)
        r = pos[i]
        proj = r @ s
        perp = np.linalg.norm(r - proj * s)
        lit[i] = not (proj < 0 and perp < R_E)
    # eclipse durations
    ecl, run = [], 0
    for v in lit:
        if not v:
            run += 1
        elif run:
            ecl.append(run * step_s / 60)
            run = 0
    ecl = np.array(ecl[1:]) if len(ecl) > 1 else np.array(ecl)
    summary = {
        "inputs": {"altitude_km": ALT_KM, "orbit": "circular sun-synchronous",
                   "ltdn_hours": LTDN_HOURS, "epoch_utc": EPOCH.isoformat(),
                   "days_simulated": DAYS, "ground_station": GS_NAME,
                   "gs_lat_deg": GS_LAT, "gs_lon_deg": GS_LON},
        "orbit": {"inclination_deg": round(inc, 2), "raan_deg": round(raan, 2),
                  "period_min": round(period_min, 2),
                  "orbits_per_day": round(1440 / period_min, 2)},
        "passes": stats,
        "minutes_per_day_by_elevation_band_deg": minutes_in_band,
        "eclipse": {"sunlit_fraction": round(float(lit.mean()), 3),
                    "mean_eclipse_min": round(float(ecl.mean()), 1),
                    "max_eclipse_min": round(float(ecl.max()), 1)},
        "slant_range_km": {f"elev_{e}deg": round(slant_range_km(e), 0) for e in (0, 5, 10, 20, 30, 45, 60, 90)},
    }
    with open(os.path.join(OUT, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    # ---- plots ----
    td = ts.from_datetimes([EPOCH + timedelta(seconds=30 * i) for i in range(2880)])
    el = (sat - gs).at(td).altaz()[0].degrees
    hrs = np.arange(2880) * 30 / 3600
    plt.figure(figsize=(10, 3.4))
    plt.plot(hrs, np.where(el > 0, el, np.nan), color="#1F3A5F")
    plt.axhline(MAIN_MASK, color="#C0392B", ls="--", lw=1, label=f"{MAIN_MASK:.0f} deg mask")
    plt.xlabel("Hours from epoch (UTC)"); plt.ylabel("Elevation (deg)")
    plt.title(f"Passes over {GS_NAME}, first 24 h (500 km SSO)")
    plt.xlim(0, 24); plt.ylim(0, 90); plt.legend(loc="upper right"); plt.grid(alpha=0.3)
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "elevation_day1.png"), dpi=130); plt.close()

    d = [r["duration_min"] for r in main_passes]
    plt.figure(figsize=(6, 3.4))
    plt.hist(d, bins=12, color="#1F3A5F", edgecolor="white")
    plt.xlabel("Pass duration above 10 deg (min)"); plt.ylabel("Number of passes")
    plt.title(f"Pass durations over {DAYS} days")
    plt.grid(alpha=0.3); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "pass_durations.png"), dpi=130); plt.close()

    tg = ts.from_datetimes([EPOCH + timedelta(seconds=60 * i) for i in range(int(period_min * 3))])
    sp = wgs84.subpoint_of(sat.at(tg))
    lat, lon = sp.latitude.degrees, sp.longitude.degrees
    lon_plot = lon.copy(); lon_plot[np.abs(np.diff(lon, prepend=lon[0])) > 180] = np.nan
    plt.figure(figsize=(9, 4.5))
    plt.plot(lon_plot, lat, color="#1F3A5F", lw=1.2, label="ground track (3 orbits)")
    plt.scatter([GS_LON], [GS_LAT], color="#C0392B", zorder=3, label=GS_NAME + " ground station")
    plt.xlim(-180, 180); plt.ylim(-90, 90); plt.xlabel("Longitude (deg)"); plt.ylabel("Latitude (deg)")
    plt.title("Ground track, 500 km SSO"); plt.grid(alpha=0.3); plt.legend(loc="lower left")
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "ground_track.png"), dpi=130); plt.close()

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
