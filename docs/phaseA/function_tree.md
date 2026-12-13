# Function Tree

**Document:** PA-02 Function Tree · **Phase:** A · **Version:** 0.1 · **Date:** 13 December 2026

The function tree breaks the top mission function down into what the system must do, without saying yet which hardware does it. It is the starting point for the architecture in Phase B.

```
F0  Provide self-healing store-and-forward connectivity
|
+-- F1  Communicate with the ground
|   +-- F1.1  Receive messages from user nodes
|   +-- F1.2  Send messages to user nodes
|   +-- F1.3  Downlink messages, health reports and housekeeping to the ground station
|   +-- F1.4  Receive and check telecommands (sequence number, CRC)
|   +-- F1.5  Adapt the data rate (spreading factor) to link quality
|
+-- F2  Store and forward messages
|   +-- F2.1  Store messages with unique IDs in non-volatile memory
|   +-- F2.2  Track delivery state and acknowledgements
|   +-- F2.3  Keep messages safe across resets and power loss
|
+-- F3  Monitor own health (satellite doctor, sensing)
|   +-- F3.1  Capture thermal images of internal boards
|   +-- F3.2  Capture visible images of internal boards
|   +-- F3.3  Measure voltage and current of power lines
|   +-- F3.4  Measure temperatures and attitude rates
|   +-- F3.5  Time-stamp and buffer all health data
|
+-- F4  Predict failures (satellite doctor, reasoning)
|   +-- F4.1  Fuse image, thermal and telemetry features
|   +-- F4.2  Classify the fault type and affected part (T1 to T4)
|   +-- F4.3  Estimate time to failure and confidence
|   +-- F4.4  Build a health report of at most 64 bytes
|   +-- F4.5  Fall back to telemetry-only mode if a camera fails
|   +-- F4.6  Accept, check and roll back model updates
|
+-- F5  Hand over before failure
|   +-- F5.1  Decide when to start a handover (time-to-failure threshold)
|   +-- F5.2  Transfer undelivered messages and the user list in checked blocks
|   +-- F5.3  Resume an interrupted transfer without loss or duplicates
|   +-- F5.4  Announce the new serving satellite to users
|   +-- F5.5  Enter safe mode after a confirmed transfer
|
+-- F6  Provide and manage power
|   +-- F6.1  Generate power from solar panels
|   +-- F6.2  Store energy in the battery and protect it
|   +-- F6.3  Distribute power and switch lines on and off
|   +-- F6.4  Detect over-current and power-cycle a line
|
+-- F7  Command and control the satellite
|   +-- F7.1  Run the mode logic (Safe, Nominal, Comms, Doctor, Handover)
|   +-- F7.2  Schedule tasks (doctor windows, passes)
|   +-- F7.3  Keep time (GNSS)
|   +-- F7.4  Recover from hangs (watchdog) and faults (FDIR)
|   +-- F7.5  Exchange data between computers (CAN bus)
|
+-- F8  Hold and protect the hardware
|   +-- F8.1  Provide the 3U structure and mounting
|   +-- F8.2  Give cameras a clear view of target parts
|
+-- F9  Operate from the ground
    +-- F9.1  Plan passes and send commands
    +-- F9.2  Log and display all packets and health reports
    +-- F9.3  Train doctor models on Earth and upload them
    +-- F9.4  Run user nodes
```

## Function to module map

| Function | M1 Internet | M2 Doctor | M3 Handover | Platform |
|---|---|---|---|---|
| F1 Communicate | X | | X | |
| F2 Store and forward | X | | X | |
| F3 Monitor health | | X | | |
| F4 Predict failures | | X | X | |
| F5 Hand over | X | | X | |
| F6 Power | | | | X |
| F7 Command and control | | | | X |
| F8 Structure | | X | | X |
| F9 Ground operations | X | X | X | |
