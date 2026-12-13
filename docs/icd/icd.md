# Interface Control Document (ICD)

**Document:** ICD-01 · **Phase:** B · **Version:** 0.1 (preliminary) · **Date:** 14 December 2026

Pin numbers are preliminary. They follow the published pinouts of the Waveshare Pico-CAN-B and Pico-LoRa-SX1262-868M modules and are re-checked against the module schematics when the FlatSat is wired (Phase D).

## 1. Electrical interfaces

### 1.1 Main computer (OBC, Raspberry Pi Pico 2 #1)

| Pico pin | Function | Connected to | Notes |
|---|---|---|---|
| GP0 / GP1 | UART0 TX / RX | GNSS L76K | 9600 baud, NMEA |
| GP2 | LoRa BUSY | SX1262 | Fixed by the LoRa module |
| GP3 | LoRa CS | SX1262 | Fixed by the LoRa module |
| GP4 | SPI0 MISO | CAN controller, FRAM, microSD | Shared bus |
| GP5 | SPI0 CS (CAN) | MCP2515 | Pico-CAN-B default |
| GP6 / GP7 | SPI0 SCK / MOSI | CAN controller, FRAM, microSD | Shared bus |
| GP8 / GP9 | UART1 TX / RX | Payload (XIAO ESP32-S3) | 115200 baud |
| GP10 / GP11 / GP12 | SPI1 SCK / MOSI / MISO | SX1262 | Fixed by the LoRa module |
| GP13 | SPI0 CS (FRAM) | FRAM | |
| GP14 | SPI0 CS (microSD) | microSD | |
| GP15 | LoRa RESET | SX1262 | Fixed by the LoRa module |
| GP16 / GP17 | I2C0 SDA / SCL | ICM-20948 IMU | 400 kHz |
| GP20 | LoRa DIO1 (interrupt) | SX1262 | Fixed by the LoRa module |
| GP21 | CAN INT | MCP2515 | Pico-CAN-B option |
| GP26 | ADC | LoRa module battery sense | Fixed by the LoRa module; unused |
| RUN | Reset input | EPS controller GP14 (through an open-drain transistor) | External watchdog reset |
| VSYS | 5 V input | Main connector block | |

### 1.2 EPS controller (Raspberry Pi Pico 2 #2)

| Pico pin | Function | Connected to | Notes |
|---|---|---|---|
| GP4 to GP7 | SPI0 + CS | MCP2515 (Pico-CAN-B) | Same as on the OBC |
| GP21 | CAN INT | MCP2515 | |
| GP10 | Load switch: payload | MOSFET gate driver | High = on |
| GP11 | Load switch: radio | MOSFET gate driver | High = on |
| GP12 | Load switch: GNSS | MOSFET gate driver | High = on |
| GP13 | Load switch: thermal camera | MOSFET gate driver | High = on |
| GP14 | OBC reset | OBC RUN pin through an open-drain transistor | Pulse low 10 ms |
| GP16 / GP17 | I2C0 SDA / SCL | INA3221 #1 (address 0x40), INA3221 #2 (address 0x41) | 400 kHz |
| GP18 | 1-Wire | DS18B20 x3 | 4.7 kOhm pull-up to 3.3 V |
| GP26 | ADC | Battery voltage divider | Backup battery measurement |
| VSYS | 5 V input | Main connector block | Always on |

### 1.3 Payload (XIAO ESP32-S3 Sense)

| XIAO pin | Function | Connected to | Notes |
|---|---|---|---|
| D6 / D7 | UART TX / RX | OBC GP9 / GP8 | 115200 baud |
| D4 / D5 | I2C SDA / SCL | MLX90640 (address 0x33) | 400 kHz to 1 MHz |
| D0 | GPIO | LED driver | Lighting for visible images |
| Camera connector | Camera | On-board camera module | Internal pins |
| 5V | Power input | Load switch "payload" | |

The on-board microSD slot of the Sense board is not used, to keep its SPI pins free.

### 1.4 Power sensing channels

| Sensor | Channel | Line measured | Used for |
|---|---|---|---|
| INA3221 #1 | 1 | Battery (charge and discharge) | T1 |
| INA3221 #1 | 2 | Solar input to the power board | FM-04, power budget |
| INA3221 #1 | 3 | Power board output (before the connector block) | T2 efficiency, T4 voltage drop |
| INA3221 #2 | 1 | Radio line (after the connector block) | T3, T4 |
| INA3221 #2 | 2 | Payload line | Inference power (OI-A5) |
| INA3221 #2 | 3 | OBC line | Latch-up detection (FM-07) |

| Temperature sensor | Mounted on | Used for |
|---|---|---|
| DS18B20 #1 | Battery | T1, cross-check of the thermal image |
| DS18B20 #2 | Power board | T2 |
| DS18B20 #3 | Radio | T3 |

## 2. CAN bus (OBC <-> EPS controller)

Bit rate 250 kbit/s, 11-bit identifiers, 120 Ohm termination at both ends. Lower identifiers win arbitration, so faults have the highest priority.

| ID | Sender | Rate | Content (bytes) |
|---|---|---|---|
| 0x050 | EPS | On event | Fault event: line (1), type (1), value (2), time (4) |
| 0x060 | OBC | On command | Load switch command: line mask (1), on/off mask (1) |
| 0x061 | EPS | Reply | Load switch state: line mask (1), state mask (1) |
| 0x070 | OBC | On command | Mode change notice: new mode (1), reason (1) |
| 0x100 | OBC | 1 Hz | Heartbeat: counter (2), mode (1), flags (1) |
| 0x101 | EPS | 1 Hz | Heartbeat: counter (2), battery state (1), flags (1) |
| 0x110 to 0x115 | EPS | 1 Hz | Power channel 1 to 6: voltage mV (2), current mA signed (2) |
| 0x120 | EPS | 0.2 Hz | Temperatures: 3 x 0.1 degC signed (6) |
| 0x130 | EPS | 0.2 Hz | Battery: voltage mV (2), estimated charge % (1), flags (1) |
| 0x7F0 | OBC | 0.1 Hz | Time sync: GNSS time seconds (4), sub-seconds (2) |

**Watchdog rule (SYS-041):** if the EPS controller receives no OBC heartbeat (0x100) for 5 s, it pulses the OBC reset line and logs a fault event.

## 3. UART protocol (OBC <-> payload)

115200 baud, 8N1. Every frame:

| Field | Size (bytes) | Value |
|---|---|---|
| Sync | 2 | 0xAA 0x55 |
| Type | 1 | See below |
| Sequence | 1 | Counter, used for acknowledgement |
| Length | 2 | Payload length (0 to 1024) |
| Payload | 0 to 1024 | |
| CRC | 2 | CRC-16/CCITT over type, sequence, length and payload |

| Type | Direction | Meaning |
|---|---|---|
| 0x01 | OBC -> payload | Doctor start (with mode and time) |
| 0x02 | OBC -> payload | Telemetry window: last 60 s of power and temperature values |
| 0x10 | payload -> OBC | Health report (64 bytes, section 5) |
| 0x11 | payload -> OBC | Thermal frame (768 x 2 bytes), only on ground request |
| 0x20 | OBC -> payload | Model update chunk (offset 4 + data) |
| 0x21 | OBC -> payload | Model update commit (total size 4 + CRC-32 4) |
| 0x22 | payload -> OBC | Model update result (OK, CRC fail, rolled back) |
| 0x7E | both | ACK (sequence of the acknowledged frame) |
| 0x7F | both | NACK (sequence + reason) |

## 4. LoRa link frames

Physical: 868 MHz band, BW 125 kHz, coding rate 4/5, SF7 to SF12 (adaptive), LoRa hardware CRC on. Frames are kept at 128 bytes or less to limit time on air.

| Field | Size (bytes) | Meaning |
|---|---|---|
| Version and type | 1 | 4 bits version, 4 bits frame type |
| Source ID | 2 | Satellite, ground station or user node |
| Destination ID | 2 | 0xFFFF = broadcast |
| Sequence | 2 | Per source |
| Length | 1 | Payload length |
| Payload | 0 to 118 | |
| CRC | 2 | CRC-16/CCITT (on top of the LoRa CRC) |

| Type | Name | Payload |
|---|---|---|
| 0x1 | USER_MSG | Message ID (4), final destination (2), time (4), text or data up to 64 |
| 0x2 | ACK | Message IDs acknowledged (up to 16 x 4) |
| 0x3 | BEACON | Serving satellite ID, mode, free storage, next pass hint |
| 0x4 | TC (telecommand) | Command ID (2), arguments; authenticated by sequence + CRC (SYS-044) |
| 0x5 | TM_HK | Housekeeping summary (48) |
| 0x6 | HEALTH | Health report (64, section 5) |
| 0x7 | HANDOVER_OFFER | Number of messages, number of users, total blocks |
| 0x8 | HANDOVER_BLOCK | Block index (2), total blocks (2), packed messages and user entries |
| 0x9 | HANDOVER_ACK | Block index (2), status (1) |
| 0xA | HANDOVER_DONE | Final count of messages and users received |
| 0xB | MODEL_CHUNK | Doctor model update chunk from the ground |

## 5. Health report (64 bytes)

| Offset | Size | Field |
|---|---|---|
| 0 | 4 | Time (GNSS seconds) |
| 4 | 1 | Satellite ID |
| 5 | 2 | Report sequence |
| 7 | 1 | Mode |
| 8 | 1 | Fault class (0 none, 1 to 4 = T1 to T4, 15 unknown anomaly) |
| 9 | 1 | Affected part ID |
| 10 | 1 | Confidence (0 to 255) |
| 11 | 2 | Predicted time to failure, minutes (0xFFFF = none) |
| 13 | 2 | Battery voltage, mV |
| 15 | 2 | Battery current, mA (signed) |
| 17 | 2 | Hottest pixel, 0.1 degC (signed) |
| 19 | 2 | Hot-spot position (x, y in the 32 x 24 frame) |
| 21 | 3 | Temperatures from DS18B20 #1 to #3, degC (signed) |
| 24 | 6 | Line currents: radio, payload, OBC, mA |
| 30 | 2 | Voltage drop across the connector block, mV |
| 32 | 8 | Top 4 feature scores (2 bytes each) |
| 40 | 1 | Flags (camera status, telemetry-only mode, model rolled back) |
| 41 | 2 | Model version |
| 43 | 19 | Reserved |
| 62 | 2 | CRC-16/CCITT |

## 6. Storage layout (closes OI-A2)

### 6.1 FRAM (critical state)

Every record is stored twice, each copy with its own CRC; on read, the copy with a valid CRC and the higher counter wins (protects against bit flips, FM-08).

| Address | Size | Content |
|---|---|---|
| 0x0000 | 2 x 64 B | Boot counter, reset reason, last mode |
| 0x0100 | 2 x 128 B | Configuration (thresholds, doctor period, handover threshold) |
| 0x0200 | 2 x 256 B | Message store index: head, tail, next message ID, delivered count |
| 0x0400 | 2 x 256 B | Handover state: peer, total blocks, last acknowledged block |
| 0x0800 | 2 x 1 KB | User list (up to 64 users x 16 B: ID, last seen, last SF, flags) |
| 0x1000 | 1 KB | Last 16 health reports |
| 0x1400 | 3 KB | Free |
| **Total used** | **about 5 KB** | **FRAM must be at least 8 KB** (check the purchased part) |

### 6.2 microSD (messages)

Append-only files, one per day, fixed 80-byte records:

| Field | Size (bytes) |
|---|---|
| Message ID | 4 |
| Source ID | 2 |
| Destination ID | 2 |
| Time received | 4 |
| State (stored, delivered, handed over) | 1 |
| Length | 1 |
| Payload | 64 |
| CRC-16 | 2 |

10,000 messages need 800 KB (SYS-002), a tiny part of any microSD card.

## 7. Power interfaces

| Line | Voltage | Source | Switched by | Typical load |
|---|---|---|---|---|
| Battery bus | 3.0 to 4.2 V | LiPo | Power board protection | All |
| 5 V bus | 5 V | Power board output, through the connector block | Always on | OBC, EPS controller, CAN modules |
| Payload line | 5 V | Load switch | EPS GP10 | XIAO ESP32-S3 Sense + LED |
| Radio line | 5 V (module regulates to 3.3 V) | Load switch | EPS GP11 | SX1262 module |
| GNSS line | 3.3 V | Load switch | EPS GP12 | L76K |
| Thermal camera line | 3.3 V | Load switch | EPS GP13 | MLX90640 |
| 3.3 V from OBC | 3.3 V | OBC regulator | Always on with OBC | FRAM, microSD, IMU |
| 3.3 V from EPS | 3.3 V | EPS regulator | Always on with EPS | INA3221 x2, DS18B20 x3 |
