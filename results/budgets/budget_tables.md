### Link budget (868 MHz, LoRa, BW 125 kHz)

Margin = received power minus receiver sensitivity. Positive margin of at least 3 dB means the link closes; 6 dB is the design target for a tumbling satellite.

**Uplink, user node 14 dBm ERP (868.0-868.6 MHz, 1 % duty)** (EIRP 16.1 dBm)

| Elev (deg) | Range (km) | FSPL (dB) | Rx power (dBm) | Margin SF7 | Margin SF9 | Margin SF10 | Margin SF12 |
|---|---|---|---|---|---|---|---|
| 10 | 1695 | 155.8 | -144.1 | -20.1 | -14.1 | -11.1 | -7.1 |
| 20 | 1193 | 152.7 | -141.1 | -17.1 | -11.1 | -8.1 | -4.1 |
| 30 | 910 | 150.4 | -138.7 | -14.7 | -8.7 | -5.7 | -1.7 |
| 45 | 683 | 147.9 | -136.2 | -12.2 | -6.2 | -3.2 | +0.8 |
| 60 | 571 | 146.3 | -134.7 | -10.7 | -4.7 | -1.7 | +2.3 |
| 90 | 500 | 145.2 | -133.5 | -9.5 | -3.5 | -0.5 | +3.5 |

**Uplink, user node 22 dBm (869.4-869.65 MHz sub-band, 10 % duty)** (EIRP 23.6 dBm)

| Elev (deg) | Range (km) | FSPL (dB) | Rx power (dBm) | Margin SF7 | Margin SF9 | Margin SF10 | Margin SF12 |
|---|---|---|---|---|---|---|---|
| 10 | 1695 | 155.8 | -136.6 | -12.6 | -6.6 | -3.6 | +0.4 |
| 20 | 1193 | 152.7 | -133.6 | -9.6 | -3.6 | -0.6 | +3.4 |
| 30 | 910 | 150.4 | -131.2 | -7.2 | -1.2 | +1.8 | +5.8 |
| 45 | 683 | 147.9 | -128.7 | -4.7 | +1.3 | +4.3 | +8.3 |
| 60 | 571 | 146.3 | -127.2 | -3.2 | +2.8 | +5.8 | +9.8 |
| 90 | 500 | 145.2 | -126.0 | -2.0 | +4.0 | +7.0 | +11.0 |

**Downlink, satellite 22 dBm to ground station (3 dBi antenna)** (EIRP 21.5 dBm)

| Elev (deg) | Range (km) | FSPL (dB) | Rx power (dBm) | Margin SF7 | Margin SF9 | Margin SF10 | Margin SF12 |
|---|---|---|---|---|---|---|---|
| 10 | 1695 | 155.8 | -136.3 | -12.3 | -6.3 | -3.3 | +0.7 |
| 20 | 1193 | 152.7 | -133.2 | -9.2 | -3.2 | -0.2 | +3.8 |
| 30 | 910 | 150.4 | -130.9 | -6.9 | -0.9 | +2.1 | +6.1 |
| 45 | 683 | 147.9 | -128.4 | -4.4 | +1.6 | +4.6 | +8.6 |
| 60 | 571 | 146.3 | -126.8 | -2.8 | +3.2 | +6.2 | +10.2 |
| 90 | 500 | 145.2 | -125.7 | -1.7 | +4.3 | +7.3 | +11.3 |

**Downlink, satellite 22 dBm to ground station with 12 dBi tracking Yagi** (EIRP 21.5 dBm)

| Elev (deg) | Range (km) | FSPL (dB) | Rx power (dBm) | Margin SF7 | Margin SF9 | Margin SF10 | Margin SF12 |
|---|---|---|---|---|---|---|---|
| 10 | 1695 | 155.8 | -127.3 | -3.3 | +2.7 | +5.7 | +9.7 |
| 20 | 1193 | 152.7 | -124.2 | -0.2 | +5.8 | +8.8 | +12.8 |
| 30 | 910 | 150.4 | -121.9 | +2.1 | +8.1 | +11.1 | +15.1 |
| 45 | 683 | 147.9 | -119.4 | +4.6 | +10.6 | +13.6 | +17.6 |
| 60 | 571 | 146.3 | -117.8 | +6.2 | +12.2 | +15.2 | +19.2 |
| 90 | 500 | 145.2 | -116.7 | +7.3 | +13.3 | +16.3 | +20.3 |

LoRa bit rates at BW 125 kHz, coding rate 4/5: SF7 5469 bit/s, SF9 1758 bit/s, SF10 977 bit/s, SF12 293 bit/s.

Maximum Doppler shift at 868 MHz (near the horizon): about ±20.4 kHz.

### Power budget (orbit design case)

| Load | Power when on (W) | Duty | Orbit average (W) | Source |
|---|---|---|---|---|
| Main computer (Pico 2) | 0.10 | 100 % | 0.100 | estimate, about 25 mA at 3.3 V |
| Second controller (Pico 2) | 0.10 | 100 % | 0.100 | estimate |
| Payload computer active (ESP32-S3 + camera + inference) | 1.00 | 5 % | 0.050 | estimate; 30 s every 10 min |
| Payload computer sleep | 0.01 | 95 % | 0.009 | estimate |
| Thermal camera MLX90640 | 0.08 | 5 % | 0.004 | datasheet about 23 mA at 3.3 V |
| Camera LED lighting | 0.10 | 5 % | 0.005 | estimate |
| LoRa receive (SX1262) | 0.02 | 100 % | 0.020 | datasheet 4.6 mA plus module overhead |
| LoRa transmit 22 dBm (SX1262) | 0.39 | 3 % | 0.012 | datasheet about 118 mA at 3.3 V |
| CAN interfaces x2 | 0.10 | 100 % | 0.100 | estimate |
| Sensors: INA3221 x2, IMU, DS18B20 x3 | 0.02 | 100 % | 0.020 | datasheets |
| GNSS L76K | 0.12 | 10 % | 0.012 | estimate |
| Storage FRAM + microSD | 0.03 | 100 % | 0.030 | estimate, write bursts averaged |

| Item | Value |
|---|---|
| Sum of loads, orbit average | 0.46 W |
| At the bus, with 85 % converter efficiency | 0.54 W |
| With 20 % system margin | 0.65 W |
| Peak (everything on at once) | 2.44 W |
| Solar generation in sunlight, tumbling, body-mounted cells (assumed flight case) | 7.59 W |
| Orbit-average generation (sunlit 63 %, 85 % chain) | 4.08 W |
| Power margin, orbit average | 526 % |
| Energy used in longest eclipse (35 min) | 0.38 Wh |
| Battery capacity (2100 mAh, 3.7 V) | 7.77 Wh |
| Depth of discharge per eclipse | 5 % |

Assumptions for generation: 3U box tumbling, average projected area = total surface / 4 = 0.0391 m2; 60 % of the surface covered by cells; 28 % cell efficiency (space triple-junction, as a flight model would use); 0.85 for temperature and ageing. The engineering model uses low-cost hobby panels and a bench supply instead.

### Mass budget (Sat A)

| Item | Qty | Mass each (g) | Total CBE (g) | MGA | With MGA (g) |
|---|---|---|---|---|---|
| 3D-printed 3U frame (PLA, LibreCube LC2103) | 1 | 300 | 300 | 20 % | 360 |
| Solar panels (2 sets) | 2 | 80 | 160 | 10 % | 176 |
| LiPo battery 2100 mAh | 1 | 42 | 42 | 5 % | 44 |
| Solar power manager board | 1 | 15 | 15 | 5 % | 16 |
| Raspberry Pi Pico 2 | 2 | 3 | 6 | 5 % | 6 |
| XIAO ESP32-S3 Sense | 1 | 10 | 10 | 5 % | 10 |
| MLX90640 thermal camera module | 1 | 6 | 6 | 5 % | 6 |
| LoRa SX1262 868 MHz board + antenna | 1 | 27 | 27 | 10 % | 30 |
| CAN module (B) | 2 | 15 | 30 | 5 % | 32 |
| INA3221 current/voltage sensor | 2 | 3 | 6 | 5 % | 6 |
| ICM-20948 IMU | 1 | 3 | 3 | 5 % | 3 |
| DS18B20 temperature sensor | 3 | 4 | 12 | 10 % | 13 |
| L76K GNSS + antenna | 1 | 20 | 20 | 10 % | 22 |
| FRAM + microSD | 1 | 8 | 8 | 5 % | 8 |
| Wiring harness and connectors | 1 | 60 | 60 | 20 % | 72 |
| Mounting plates, standoffs, fasteners | 1 | 120 | 120 | 20 % | 144 |

| Item | Value |
|---|---|
| Current best estimate (CBE) | 825 g |
| With mass growth allowance (MGA) | 949 g |
| With 20 % system margin | 1139 g |
| 3U limit (CubeSat Design Specification Rev. 14.1) | 6000 g |
| Margin to limit | 81 % |

MGA values follow common practice: 5 % for off-the-shelf parts, 10 % for parts that need small changes, 20 % for new designs.

### Data budget (downlink to one ground station in Berlin)

| Data | Bytes per day |
|---|---|
| User messages (20 users x 10 per day x 64 B) | 12,800 |
| Health reports (1 per 10 min x 64 B) | 9,216 |
| Housekeeping summary (1 per 5 min x 48 B) | 13,824 |
| One thermal frame per day for validation (32 x 24 x 2 B) | 1,536 |
| **Total demand** | **37,376** |

Time per day above Berlin by elevation band (min): 10-20 deg: 13.76, 20-30 deg: 6.17, 30-45 deg: 3.24, 45-60 deg: 0.74, 60-90 deg: 0.57.

| Link | Spreading factor used per elevation band (3 dB margin) | Capacity (kB/day, 50 % efficiency) | Downlink capacity / demand |
|---|---|---|---|
| Uplink, user node 14 dBm ERP (868.0-868.6 MHz, 1 % duty) | 10-20: no link; 20-30: no link; 30-45: no link; 45-60: no link; 60-90: no link | 0.0 | (uplink, see note) |
| Uplink, user node 22 dBm (869.4-869.65 MHz sub-band, 10 % duty) | 10-20: no link; 20-30: SF12; 30-45: SF11; 45-60: SF10; 60-90: SF10 | 18.1 | (uplink, see note) |
| Downlink, satellite 22 dBm to ground station (3 dBi antenna) | 10-20: no link; 20-30: SF12; 30-45: SF11; 45-60: SF10; 60-90: SF9 | 19.8 | 0.5x |
| Downlink, satellite 22 dBm to ground station with 12 dBi tracking Yagi | 10-20: SF10; 20-30: SF9; 30-45: SF8; 45-60: SF7; 60-90: SF7 | 155.9 | 4.2x |

Uplink note: the uplink capacity is shared by all user nodes in view. User messages need 12,800 bytes per day in total.

### Memory and onboard compute

| Resource | Available | Needed (estimate) | Margin |
|---|---|---|---|
| Message store (microSD) | several GB | < 1 MB (all messages for 30 days) | very large |
| Critical state (FRAM) | at least 8 KB (ICD 6.1) | about 5 KB (two copies of every record, ICD 6.1) | about 3 KB |
| Main computer RAM (Pico 2, RP2350) | 520 KB | < 150 KB | > 70 % |
| Payload computer RAM (ESP32-S3 + 8 MB PSRAM) | 512 KB + 8 MB | < 2 MB (images + model) | > 70 % |
| Doctor model size (int8) | 8 MB flash | < 500 KB | > 90 % |
| Doctor inference time | 30 s window | < 2 s per inference (to be measured) | to be measured |
