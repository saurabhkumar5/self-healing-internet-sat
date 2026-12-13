# Users and Needs

**Document:** P0-02 Users and Needs · **Version:** 0.1 · **Date:** 13 December 2026

## 1. Stakeholders

| ID | Stakeholder | Who they are |
|---|---|---|
| ST-1 | Ground users | People and IoT sensor nodes in areas without reliable mobile network (rural villages, farms, rivers, disaster zones). |
| ST-2 | Mission operator | The team that runs the ground station and commands the satellite. |
| ST-3 | Network / constellation operator | The system that decides which satellite serves which users. |
| ST-4 | Researchers and reviewers | People who read the results (for example space agencies, universities, companies). |

## 2. Needs

| ID | Need | Stakeholder | Served by |
|---|---|---|---|
| N-1 | Send and receive short messages and sensor data without ground network coverage. | ST-1 | M1 |
| N-2 | Messages must not be lost, even if a satellite fails. | ST-1, ST-3 | M1, M3 |
| N-3 | Know early that a part of the satellite is going to fail, and which part. | ST-2 | M2 |
| N-4 | Get health information without using much of the small downlink. | ST-2 | M2 |
| N-5 | Move users and data away from a failing satellite before it fails. | ST-3 | M3 |
| N-6 | Measured, repeatable results that compare the new method with the normal method. | ST-4 | M1, M2, M3 |
| N-7 | Low cost, using commercial off-the-shelf parts and open-source software. | All | All |

## 3. Operational scenario (story of one day)

1. A farmer's soil sensor and a villager's phone-side LoRa node send short messages when Sat A passes overhead.
2. Sat A stores the messages in non-volatile memory.
3. On a later pass over the ground station, Sat A downlinks the messages and receives messages going back to users.
4. All day, Sat A's doctor watches its own boards with the visible and thermal cameras and the power and temperature sensors.
5. The doctor predicts that the battery (or another part) will fail soon.
6. Before that happens, Sat A transfers its stored messages and its user list to Sat B and tells the users to use Sat B.
7. Sat A goes into a safe state. Users keep their service through Sat B and no message is lost.
