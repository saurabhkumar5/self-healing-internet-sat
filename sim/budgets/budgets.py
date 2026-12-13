"""
Phase A budgets for the Self-Healing Internet Satellite:
link budget, power budget, mass budget and data budget.

All component values are current best estimates (CBE) from datasheets or
typical values. They are replaced by measured values in Phases C and D.
Run after sim/orbit/contact_windows.py (it reads results/orbit/summary.json).
Writes results/budgets/budgets.json and results/budgets/budget_tables.md.
"""
import json
import math
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
ORBIT = json.load(open(os.path.join(ROOT, "results", "orbit", "summary.json")))
OUT = os.path.join(ROOT, "results", "budgets")
os.makedirs(OUT, exist_ok=True)

md = []


def table(header, rows):
    md.append("| " + " | ".join(header) + " |")
    md.append("|" + "---|" * len(header))
    for r in rows:
        md.append("| " + " | ".join(str(c) for c in r) + " |")
    md.append("")


# =========================================================== LINK BUDGET
F_MHZ = 868.0
BW_HZ = 125e3
CR = 4 / 5
# SX1262 typical sensitivity at BW 125 kHz. SF7 and SF12 from the datasheet;
# SF8 to SF11 interpolated in roughly 2.5 to 3 dB steps.
SENS = {7: -124.0, 8: -127.0, 9: -130.0, 10: -133.0, 11: -135.5, 12: -137.0}
LOSS = {"polarisation": 3.0, "atmosphere_ionosphere": 1.0}


def fspl_db(d_km):
    return 20 * math.log10(d_km) + 20 * math.log10(F_MHZ) + 32.44


def bitrate(sf):
    return sf * BW_HZ / 2 ** sf * CR


links = {
    "Uplink, user node 14 dBm ERP (868.0-868.6 MHz, 1 % duty)":
        {"eirp": 14 + 2.15, "rx_gain": 0.0, "rx_cable": 0.5},
    "Uplink, user node 22 dBm (869.4-869.65 MHz sub-band, 10 % duty)":
        {"eirp": 22 + 2.15 - 0.5, "rx_gain": 0.0, "rx_cable": 0.5},
    "Downlink, satellite 22 dBm to ground station (3 dBi antenna)":
        {"eirp": 22 + 0.0 - 0.5, "rx_gain": 3.0, "rx_cable": 1.0},
    "Downlink, satellite 22 dBm to ground station with 12 dBi tracking Yagi":
        {"eirp": 22 + 0.0 - 0.5, "rx_gain": 12.0, "rx_cable": 1.0},
}
ELEVS = [10, 20, 30, 45, 60, 90]
link_res = {}
md.append("### Link budget (868 MHz, LoRa, BW 125 kHz)\n")
md.append("Margin = received power minus receiver sensitivity. Positive margin of at least 3 dB "
          "means the link closes; 6 dB is the design target for a tumbling satellite.\n")
for name, p in links.items():
    rows = []
    link_res[name] = {}
    for e in ELEVS:
        d = ORBIT["slant_range_km"][f"elev_{e}deg"]
        prx = p["eirp"] - fspl_db(d) - sum(LOSS.values()) + p["rx_gain"] - p["rx_cable"]
        margins = {sf: round(prx - SENS[sf], 1) for sf in (7, 9, 10, 12)}
        link_res[name][f"{e}deg"] = {"range_km": d, "fspl_db": round(fspl_db(d), 1),
                                    "prx_dbm": round(prx, 1), "margin_db": margins}
        rows.append([f"{e}", f"{d:.0f}", f"{fspl_db(d):.1f}", f"{prx:.1f}"] +
                    [f"{margins[sf]:+.1f}" for sf in (7, 9, 10, 12)])
    md.append(f"**{name}** (EIRP {p['eirp']:.1f} dBm)\n")
    table(["Elev (deg)", "Range (km)", "FSPL (dB)", "Rx power (dBm)",
           "Margin SF7", "Margin SF9", "Margin SF10", "Margin SF12"], rows)

md.append("LoRa bit rates at BW 125 kHz, coding rate 4/5: " + ", ".join(
    f"SF{sf} {bitrate(sf):.0f} bit/s" for sf in (7, 9, 10, 12)) + ".\n")
v_orbit = math.sqrt(398600.4418 / (6378.137 + 500))
doppler_khz = F_MHZ * 1e6 * v_orbit * 6378.137 / (6378.137 + 500) / 299792.458 / 1e3
md.append(f"Maximum Doppler shift at 868 MHz (near the horizon): about ±{doppler_khz:.1f} kHz.\n")

# =========================================================== POWER BUDGET
loads = [  # name, power W when on, duty fraction, source
    ("Main computer (Pico 2)", 0.10, 1.00, "estimate, about 25 mA at 3.3 V"),
    ("Second controller (Pico 2)", 0.10, 1.00, "estimate"),
    ("Payload computer active (ESP32-S3 + camera + inference)", 1.00, 0.05, "estimate; 30 s every 10 min"),
    ("Payload computer sleep", 0.01, 0.95, "estimate"),
    ("Thermal camera MLX90640", 0.08, 0.05, "datasheet about 23 mA at 3.3 V"),
    ("Camera LED lighting", 0.10, 0.05, "estimate"),
    ("LoRa receive (SX1262)", 0.02, 1.00, "datasheet 4.6 mA plus module overhead"),
    ("LoRa transmit 22 dBm (SX1262)", 0.39, 0.03, "datasheet about 118 mA at 3.3 V"),
    ("CAN interfaces x2", 0.10, 1.00, "estimate"),
    ("Sensors: INA3221 x2, IMU, DS18B20 x3", 0.02, 1.00, "datasheets"),
    ("GNSS L76K", 0.12, 0.10, "estimate"),
    ("Storage FRAM + microSD", 0.03, 1.00, "estimate, write bursts averaged"),
]
CONV_EFF = 0.85
MARGIN = 0.20
load_avg = sum(p * d for _, p, d, _ in loads)
load_bus = load_avg / CONV_EFF
load_with_margin = load_bus * (1 + MARGIN)
peak = sum(p for _, p, _, _ in loads if _ != "Payload computer sleep") / CONV_EFF

sunlit = ORBIT["eclipse"]["sunlit_fraction"]
period = ORBIT["orbit"]["period_min"]
ecl_min = ORBIT["eclipse"]["max_eclipse_min"]
area_avg = (4 * 0.1 * 0.3405 + 2 * 0.1 * 0.1) / 4          # tumbling average projected area
p_sun = 1361 * area_avg * 0.60 * 0.28 * 0.85                 # packing, cell eff, degradation
gen_avg = p_sun * sunlit * CONV_EFF
batt_wh = 2.1 * 3.7
ecl_energy = load_with_margin * ecl_min / 60
dod = ecl_energy / batt_wh

md.append("### Power budget (orbit design case)\n")
table(["Load", "Power when on (W)", "Duty", "Orbit average (W)", "Source"],
      [[n, f"{p:.2f}", f"{d * 100:.0f} %", f"{p * d:.3f}", s] for n, p, d, s in loads])
table(["Item", "Value"], [
    ["Sum of loads, orbit average", f"{load_avg:.2f} W"],
    [f"At the bus, with {CONV_EFF * 100:.0f} % converter efficiency", f"{load_bus:.2f} W"],
    [f"With {MARGIN * 100:.0f} % system margin", f"{load_with_margin:.2f} W"],
    ["Peak (everything on at once)", f"{peak:.2f} W"],
    ["Solar generation in sunlight, tumbling, body-mounted cells (assumed flight case)", f"{p_sun:.2f} W"],
    [f"Orbit-average generation (sunlit {sunlit * 100:.0f} %, {CONV_EFF * 100:.0f} % chain)", f"{gen_avg:.2f} W"],
    ["Power margin, orbit average", f"{(gen_avg - load_with_margin) / load_with_margin * 100:.0f} %"],
    [f"Energy used in longest eclipse ({ecl_min:.0f} min)", f"{ecl_energy:.2f} Wh"],
    ["Battery capacity (2100 mAh, 3.7 V)", f"{batt_wh:.2f} Wh"],
    ["Depth of discharge per eclipse", f"{dod * 100:.0f} %"],
])
md.append("Assumptions for generation: 3U box tumbling, average projected area = total surface / 4 = "
          f"{area_avg:.4f} m2; 60 % of the surface covered by cells; 28 % cell efficiency (space triple-"
          "junction, as a flight model would use); 0.85 for temperature and ageing. The engineering model "
          "uses low-cost hobby panels and a bench supply instead.\n")

# =========================================================== MASS BUDGET
items = [  # name, qty, mass each g, MGA fraction
    ("3D-printed 3U frame (PLA, LibreCube LC2103)", 1, 300, 0.20),
    ("Solar panels (2 sets)", 2, 80, 0.10),
    ("LiPo battery 2100 mAh", 1, 42, 0.05),
    ("Solar power manager board", 1, 15, 0.05),
    ("Raspberry Pi Pico 2", 2, 3, 0.05),
    ("XIAO ESP32-S3 Sense", 1, 10, 0.05),
    ("MLX90640 thermal camera module", 1, 6, 0.05),
    ("LoRa SX1262 868 MHz board + antenna", 1, 27, 0.10),
    ("CAN module (B)", 2, 15, 0.05),
    ("INA3221 current/voltage sensor", 2, 3, 0.05),
    ("ICM-20948 IMU", 1, 3, 0.05),
    ("DS18B20 temperature sensor", 3, 4, 0.10),
    ("L76K GNSS + antenna", 1, 20, 0.10),
    ("FRAM + microSD", 1, 8, 0.05),
    ("Wiring harness and connectors", 1, 60, 0.20),
    ("Mounting plates, standoffs, fasteners", 1, 120, 0.20),
]
cbe = sum(q * m for _, q, m, _ in items)
mev = sum(q * m * (1 + g) for _, q, m, g in items)
limit = 6000
md.append("### Mass budget (Sat A)\n")
table(["Item", "Qty", "Mass each (g)", "Total CBE (g)", "MGA", "With MGA (g)"],
      [[n, q, m, q * m, f"{g * 100:.0f} %", f"{q * m * (1 + g):.0f}"] for n, q, m, g in items])
table(["Item", "Value"], [
    ["Current best estimate (CBE)", f"{cbe:.0f} g"],
    ["With mass growth allowance (MGA)", f"{mev:.0f} g"],
    ["With 20 % system margin", f"{mev * 1.2:.0f} g"],
    ["3U limit (CubeSat Design Specification Rev. 14.1)", f"{limit} g"],
    ["Margin to limit", f"{(limit - mev * 1.2) / limit * 100:.0f} %"],
])
md.append("MGA values follow common practice: 5 % for off-the-shelf parts, 10 % for parts that "
          "need small changes, 20 % for new designs.\n")

# =========================================================== DATA BUDGET
users, msgs_per_user, msg_bytes = 20, 10, 64
health_period_min, health_bytes = 10, 64
hk_period_min, hk_bytes = 5, 48
thermal_frames_per_day, thermal_frame_bytes = 1, 32 * 24 * 2
demand = {
    "User messages (20 users x 10 per day x 64 B)": users * msgs_per_user * msg_bytes,
    "Health reports (1 per 10 min x 64 B)": 1440 // health_period_min * health_bytes,
    "Housekeeping summary (1 per 5 min x 48 B)": 1440 // hk_period_min * hk_bytes,
    "One thermal frame per day for validation (32 x 24 x 2 B)": thermal_frames_per_day * thermal_frame_bytes,
}
total_demand = sum(demand.values())
eff = 0.5   # protocol overhead, acknowledgements, retries
cap = {}
cap_rows = []
SFS = (7, 8, 9, 10, 11, 12)
bands = ORBIT["minutes_per_day_by_elevation_band_deg"]


def adaptive_capacity(p):
    """Bytes per day: in each elevation band use the fastest SF with >= 3 dB margin
    at the band's lowest elevation (conservative)."""
    total, used = 0.0, []
    for band, mins in bands.items():
        lo = int(band.split("-")[0])
        r = R_E_KM = 6378.137
        e = math.radians(lo)
        d = -r * math.sin(e) + math.sqrt((r * math.sin(e)) ** 2 + (r + 500) ** 2 - r ** 2)
        prx = p["eirp"] - fspl_db(d) - sum(LOSS.values()) + p["rx_gain"] - p["rx_cable"]
        ok = [sf for sf in SFS if prx - SENS[sf] >= 3.0]
        if ok:
            sf = min(ok)
            total += mins * 60 * bitrate(sf) * eff / 8
            used.append(f"{band}: SF{sf}")
        else:
            used.append(f"{band}: no link")
    return total, used


for name, p in links.items():
    c, used = adaptive_capacity(p)
    cap[name] = round(c)
    cap_rows.append([name, "; ".join(used), f"{c / 1000:.1f}",
                     f"{c / total_demand:.1f}x" if "Downlink" in name else "(uplink, see note)"])
md.append("### Data budget (downlink to one ground station in Berlin)\n")
table(["Data", "Bytes per day"], [[k, f"{v:,}"] for k, v in demand.items()] +
      [["**Total demand**", f"**{total_demand:,}**"]])
md.append("Time per day above Berlin by elevation band (min): " +
          ", ".join(f"{k} deg: {v}" for k, v in bands.items()) + ".\n")
table(["Link", "Spreading factor used per elevation band (3 dB margin)",
       "Capacity (kB/day, 50 % efficiency)", "Downlink capacity / demand"], cap_rows)
md.append("Uplink note: the uplink capacity is shared by all user nodes in view. User messages need "
          f"{users * msgs_per_user * msg_bytes:,} bytes per day in total.\n")

# =========================================================== MEMORY / COMPUTE
md.append("### Memory and onboard compute\n")
table(["Resource", "Available", "Needed (estimate)", "Margin"], [
    ["Message store (microSD)", "several GB", "< 1 MB (all messages for 30 days)", "very large"],
    ["Critical state (FRAM)", "at least 8 KB (ICD 6.1)", "about 5 KB (two copies of every record, ICD 6.1)", "about 3 KB"],
    ["Main computer RAM (Pico 2, RP2350)", "520 KB", "< 150 KB", "> 70 %"],
    ["Payload computer RAM (ESP32-S3 + 8 MB PSRAM)", "512 KB + 8 MB", "< 2 MB (images + model)", "> 70 %"],
    ["Doctor model size (int8)", "8 MB flash", "< 500 KB", "> 90 %"],
    ["Doctor inference time", "30 s window", "< 2 s per inference (to be measured)", "to be measured"],
])

json.dump({"link": link_res, "doppler_khz": round(doppler_khz, 1),
           "power": {"load_avg_w": round(load_avg, 3), "load_bus_w": round(load_bus, 3),
                     "load_with_margin_w": round(load_with_margin, 3), "peak_w": round(peak, 2),
                     "gen_sun_w": round(p_sun, 2), "gen_avg_w": round(gen_avg, 2),
                     "eclipse_energy_wh": round(ecl_energy, 2), "battery_wh": round(batt_wh, 2),
                     "dod": round(dod, 3)},
           "mass": {"cbe_g": cbe, "mev_g": round(mev), "with_margin_g": round(mev * 1.2), "limit_g": limit},
           "data": {"demand_bytes_per_day": total_demand, "capacity_bytes_per_day": cap}},
          open(os.path.join(OUT, "budgets.json"), "w"), indent=2)
open(os.path.join(OUT, "budget_tables.md"), "w").write("\n".join(md))
print("\n".join(md))
