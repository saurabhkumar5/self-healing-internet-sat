# Bill of Materials and Order Plan

**Document:** BOM-01 · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026
**Data:** `docs/bom/bom.csv` · **Cost check:** `sim/budgets/bom_check.py` -> `results/budgets/cost_budget.md`

## 1. Cost summary

| Item | Value |
|---|---|
| Parts with checked prices (10 to 12 December 2026) | 536.70 EUR |
| Estimated items (load switches, small parts, filament) | 133.00 EUR |
| **Baseline total** | **669.70 EUR** |
| Limit (MR-10) | 750.00 EUR |
| Margin | 80.30 EUR (10.7 %) |
| Optional, not in the baseline (reaction wheel) | 45.98 EUR |

The full list with quantities and unit prices is in `bom.csv`. Prices change; they are re-checked before each order.

## 2. Order plan

Ordering in two batches keeps money free until the design is proven in software.

| Batch | When | Parts | Why now |
|---|---|---|---|
| 1 | After the PDR (start of Phase C) | XIAO ESP32-S3 Sense, MLX90640, Pico 2 x3, Pico-CAN-B x2, Pico-LoRa-SX1262 x2, INA3221 x2, DS18B20 x3, Debug Probe, logic analyzer | Breadboard the critical parts (cameras, CAN, radio); measure the payload current (OI-A5); first hardware tests next to the software-in-the-loop work |
| 2 | After the CDR (start of Phase D) | All other parts: Sat B set, user nodes, ground station, GNSS, IMU, FRAM and microSD, power parts, solar panels, battery, load switches, small parts, filament, RTL-SDR | Build the FlatSat and the engineering model |

Batch 1 costs about 235 EUR; batch 2 the rest.

## 3. Checks before ordering

| Check | Reason |
|---|---|
| FRAM size is at least 8 KB | ICD section 6.1 |
| The MLX90640 is the 55 degree version | Watched bay layout (SYS-063) |
| LoRa modules are the 868 MHz version | EU band (SYS-005) |
| Pico-CAN-B modules (not 5 V CAN modules) | 5 V-only CAN modules can damage the 3.3 V Pico |
| Battery has a protection circuit or is used only through the power board protection | Safety (MR-12, SYS-052) |
