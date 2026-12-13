// Self-Healing Internet Satellite - system model (Phase B, version 0.2)
// SysML v2 textual notation. Requirements are in requirements.sysml (generated).
//
// Modelling conventions used by the knowledge-graph mapper (kg/sysml_to_kg.py):
//   * connect A to B             data or RF link; for power ports the direction is A -> B (A powers B)
//   * dependency observes_* from SENSOR to PART      the sensor can see a change in the part
//   * dependency affects_*  from FAILURE_MODE to PART the failure mode happens in that part
//   * satisfy REQ by PART         the part is responsible for meeting the requirement
//   * allocate FUNCTION to PART   the part performs the function

package SelfHealingSat {
    private import ScalarValues::*;

    // ------------------------------------------------------------------ definitions
    package Definitions {
        port def PowerPort;
        port def CanPort;
        port def SpiPort;
        port def I2cPort;
        port def UartPort;
        port def OneWirePort;
        port def GpioPort;
        port def RfPort;

        part def Satellite;
        part def GroundSegment;
        part def Microcontroller { attribute model : String; }
        part def CanInterface;
        part def Radio;
        part def Antenna;
        part def Storage;
        part def GnssReceiver;
        part def Imu;
        part def VisibleCamera;
        part def ThermalCamera;
        part def Led;
        part def PowerSensor;
        part def TemperatureSensor;
        part def SolarArray;
        part def Battery;
        part def PowerBoard;
        part def ConnectorBlock;
        part def LoadSwitches;
        part def Structure;
        part def Sdr;
        part def Software;

        // events that trigger mode transitions
        item def BootDone;
        item def RecoverCmd;
        item def PassStart;
        item def PassEnd;
        item def DoctorTimer;
        item def DoctorDone;
        item def TtfBelowThreshold;
        item def TransferConfirmed;
        item def CriticalFault;

        occurrence def FailureMode {
            attribute severity : Integer;
            attribute probability : Integer;
            attribute doctorTarget : String;
        }
    }

    // ------------------------------------------------------------------ functions
    package Functions {
        action F1 { doc /* Communicate with the ground */
            action F1_1 { doc /* Receive messages from user nodes */ }
            action F1_2 { doc /* Send messages to user nodes */ }
            action F1_3 { doc /* Downlink messages, health reports and housekeeping */ }
            action F1_4 { doc /* Receive and check telecommands */ }
            action F1_5 { doc /* Adapt the spreading factor to link quality */ }
        }
        action F2 { doc /* Store and forward messages */
            action F2_1 { doc /* Store messages with unique IDs in non-volatile memory */ }
            action F2_2 { doc /* Track delivery state and acknowledgements */ }
            action F2_3 { doc /* Keep messages safe across resets and power loss */ }
        }
        action F3 { doc /* Monitor own health (sensing) */
            action F3_1 { doc /* Capture thermal images of internal boards */ }
            action F3_2 { doc /* Capture visible images of internal boards */ }
            action F3_3 { doc /* Measure voltage and current of power lines */ }
            action F3_4 { doc /* Measure temperatures and attitude rates */ }
            action F3_5 { doc /* Time-stamp and buffer health data */ }
        }
        action F4 { doc /* Predict failures (reasoning) */
            action F4_1 { doc /* Fuse image, thermal and telemetry features */ }
            action F4_2 { doc /* Classify fault type and affected part */ }
            action F4_3 { doc /* Estimate time to failure and confidence */ }
            action F4_4 { doc /* Build a health report of at most 64 bytes */ }
            action F4_5 { doc /* Fall back to telemetry-only mode */ }
            action F4_6 { doc /* Accept, check and roll back model updates */ }
        }
        action F5 { doc /* Hand over before failure */
            action F5_1 { doc /* Decide when to start a handover */ }
            action F5_2 { doc /* Transfer undelivered messages and user list */ }
            action F5_3 { doc /* Resume an interrupted transfer */ }
            action F5_4 { doc /* Announce the new serving satellite */ }
            action F5_5 { doc /* Enter safe mode after a confirmed transfer */ }
        }
        action F6 { doc /* Provide and manage power */
            action F6_1 { doc /* Generate power from solar panels */ }
            action F6_2 { doc /* Store energy and protect the battery */ }
            action F6_3 { doc /* Distribute and switch power */ }
            action F6_4 { doc /* Detect over-current and power-cycle a line */ }
        }
        action F7 { doc /* Command and control */
            action F7_1 { doc /* Run the mode logic */ }
            action F7_2 { doc /* Schedule tasks */ }
            action F7_3 { doc /* Keep time */ }
            action F7_4 { doc /* Recover from hangs and faults */ }
            action F7_5 { doc /* Exchange data between computers */ }
        }
        action F8 { doc /* Hold and protect the hardware */
            action F8_1 { doc /* Provide the 3U structure and mounting */ }
            action F8_2 { doc /* Give cameras a clear view of target parts */ }
        }
        action F9 { doc /* Operate from the ground */
            action F9_1 { doc /* Plan passes and send commands */ }
            action F9_2 { doc /* Log and display packets and reports */ }
            action F9_3 { doc /* Train doctor models and upload them */ }
            action F9_4 { doc /* Run user nodes */ }
        }
    }

    // ------------------------------------------------------------------ behaviour
    package Behavior {
        private import Definitions::*;

        state def OperatingModes {
            doc /* Operating modes of Sat A (SYS-040) */
            entry; then boot;
            state boot { doc /* Power-up, self-test, load state from FRAM */ }
            state safe { doc /* Minimum loads: OBC, EPS controller, radio receive only. Payload, GNSS, thermal camera off. */ }
            state nominal { doc /* Store-and-forward active, radio listening, housekeeping every 5 min */ }
            state comms { doc /* Ground station pass: downlink messages and reports, receive commands */ }
            state doctor { doc /* Payload and cameras on for about 30 s: capture, infer, build health report */ }
            state handover { doc /* Transfer stored messages and user list to Sat B, then announce Sat B */ }

            transition boot_to_safe first boot accept BootDone then safe;
            transition safe_to_nominal first safe accept RecoverCmd then nominal;
            transition nominal_to_comms first nominal accept PassStart then comms;
            transition comms_to_nominal first comms accept PassEnd then nominal;
            transition nominal_to_doctor first nominal accept DoctorTimer then doctor;
            transition doctor_to_nominal first doctor accept DoctorDone then nominal;
            transition doctor_to_handover first doctor accept TtfBelowThreshold then handover;
            transition nominal_to_handover first nominal accept TtfBelowThreshold then handover;
            transition comms_to_handover first comms accept TtfBelowThreshold then handover;
            transition handover_to_safe first handover accept TransferConfirmed then safe;
            transition nominal_fault first nominal accept CriticalFault then safe;
            transition comms_fault first comms accept CriticalFault then safe;
            transition doctor_fault first doctor accept CriticalFault then safe;
            transition handover_fault first handover accept CriticalFault then safe;
        }
    }

    // ------------------------------------------------------------------ architecture
    package Architecture {
        private import Definitions::*;

        part satA : Satellite {
            doc /* 3U engineering model, the satellite that serves users and predicts its own failures */
            exhibit state modes : Behavior::OperatingModes;

            part structure : Structure { doc /* 3D-printed 3U frame, LibreCube LC2103; holds the watched bay */ }
            part solarArray : SolarArray { port pwrOut : PowerPort; }
            part battery : Battery { doc /* LiPo 2100 mAh, 3.7 V */ port pwrOut : PowerPort; }
            part powerBoard : PowerBoard {
                doc /* Solar power manager: MPPT charging, battery protection, 5 V and 3.3 V outputs */
                port pwrIn : PowerPort; port battIn : PowerPort; port pwrOut : PowerPort;
            }
            part mainConnectors : ConnectorBlock {
                doc /* Main power connector block between the power board and all loads */
                port pwrIn : PowerPort; port pwrOut : PowerPort;
            }
            part loadSwitches : LoadSwitches {
                doc /* MOSFET switches for payload, radio, GNSS and thermal camera lines */
                port pwrIn : PowerPort; port ctrl : GpioPort;
                port outPayload : PowerPort; port outRadio : PowerPort;
                port outGnss : PowerPort; port outThermal : PowerPort;
            }
            part epsCtrl : Microcontroller {
                doc /* Raspberry Pi Pico 2 #2: EPS controller and supervisor (power sensing, load switching, external watchdog of the OBC) */
                attribute :>> model = "Raspberry Pi Pico 2";
                port pwrIn : PowerPort; port pwr3v3 : PowerPort;
                port spiCan : SpiPort; port i2c : I2cPort; port oneWire : OneWirePort;
                port gpioSwitch : GpioPort; port gpioObcReset : GpioPort;
            }
            part obc : Microcontroller {
                doc /* Raspberry Pi Pico 2 #1: on-board computer (modes, store-and-forward, radio, handover logic) */
                attribute :>> model = "Raspberry Pi Pico 2";
                port pwrIn : PowerPort; port pwr3v3 : PowerPort; port resetIn : GpioPort;
                port spiCan : SpiPort; port spiRadio : SpiPort; port spiStorage : SpiPort;
                port uartGnss : UartPort; port uartPayload : UartPort; port i2c : I2cPort;
            }
            part canIfObc : CanInterface { doc /* Waveshare Pico-CAN-B (MCP2515 + 3.3 V transceiver) */
                port spi : SpiPort; port can : CanPort; port pwrIn : PowerPort; }
            part canIfEps : CanInterface { doc /* Waveshare Pico-CAN-B (MCP2515 + 3.3 V transceiver) */
                port spi : SpiPort; port can : CanPort; port pwrIn : PowerPort; }
            part radio : Radio { doc /* SX1262 LoRa 868 MHz */
                port spi : SpiPort; port pwrIn : PowerPort; port rf : RfPort; }
            part antenna : Antenna { doc /* 868 MHz dipole */ port rf : RfPort; }
            part storage : Storage { doc /* FRAM for critical state + microSD for messages */
                port spi : SpiPort; port pwrIn : PowerPort; }
            part gnss : GnssReceiver { doc /* L76K, time and position */
                port uart : UartPort; port pwrIn : PowerPort; }
            part imu : Imu { doc /* ICM-20948 */ port i2c : I2cPort; port pwrIn : PowerPort; }
            part payload : Microcontroller {
                doc /* XIAO ESP32-S3 Sense: satellite doctor (image capture, fusion, inference) */
                attribute :>> model = "XIAO ESP32-S3 Sense";
                port pwrIn : PowerPort; port uart : UartPort; port i2c : I2cPort; port gpioLed : GpioPort;
                part visCam : VisibleCamera { doc /* On-board camera of the XIAO Sense board */ }
            }
            part thermalCam : ThermalCamera { doc /* MLX90640, 32 x 24 pixels, 55 x 35 deg */
                port i2c : I2cPort; port pwrIn : PowerPort; }
            part led : Led { doc /* Lighting for the visible camera */ port gpio : GpioPort; }
            part ina1 : PowerSensor { doc /* INA3221 #1: battery, solar input, power board output */
                port i2c : I2cPort; port pwrIn : PowerPort; }
            part ina2 : PowerSensor { doc /* INA3221 #2: radio, payload and OBC lines after the connector block */
                port i2c : I2cPort; port pwrIn : PowerPort; }
            part tBatt : TemperatureSensor { doc /* DS18B20 on the battery */ port ow : OneWirePort; }
            part tPower : TemperatureSensor { doc /* DS18B20 on the power board */ port ow : OneWirePort; }
            part tRadio : TemperatureSensor { doc /* DS18B20 on the radio */ port ow : OneWirePort; }

            // power distribution (A powers B)
            connect solarArray.pwrOut to powerBoard.pwrIn;
            connect battery.pwrOut to powerBoard.battIn;
            connect powerBoard.pwrOut to mainConnectors.pwrIn;
            connect mainConnectors.pwrOut to loadSwitches.pwrIn;
            connect mainConnectors.pwrOut to epsCtrl.pwrIn;
            connect mainConnectors.pwrOut to obc.pwrIn;
            connect loadSwitches.outPayload to payload.pwrIn;
            connect loadSwitches.outRadio to radio.pwrIn;
            connect loadSwitches.outGnss to gnss.pwrIn;
            connect loadSwitches.outThermal to thermalCam.pwrIn;
            connect obc.pwr3v3 to storage.pwrIn;
            connect obc.pwr3v3 to imu.pwrIn;
            connect mainConnectors.pwrOut to canIfObc.pwrIn;
            connect mainConnectors.pwrOut to canIfEps.pwrIn;
            connect epsCtrl.pwr3v3 to ina1.pwrIn;
            connect epsCtrl.pwr3v3 to ina2.pwrIn;

            // data links
            connect obc.spiCan to canIfObc.spi;
            connect canIfObc.can to canIfEps.can;
            connect canIfEps.spi to epsCtrl.spiCan;
            connect obc.spiRadio to radio.spi;
            connect obc.spiStorage to storage.spi;
            connect obc.uartGnss to gnss.uart;
            connect obc.uartPayload to payload.uart;
            connect obc.i2c to imu.i2c;
            connect payload.i2c to thermalCam.i2c;
            connect payload.gpioLed to led.gpio;
            connect epsCtrl.i2c to ina1.i2c;
            connect epsCtrl.i2c to ina2.i2c;
            connect epsCtrl.oneWire to tBatt.ow;
            connect epsCtrl.oneWire to tPower.ow;
            connect epsCtrl.oneWire to tRadio.ow;
            connect epsCtrl.gpioSwitch to loadSwitches.ctrl;
            connect epsCtrl.gpioObcReset to obc.resetIn;
            connect radio.rf to antenna.rf;
        }

        part satB : Satellite {
            doc /* Second satellite board set that takes over users and messages */
            part solarArray : SolarArray { doc /* Bench power supply in the engineering model; solar array in the flight case */
                port pwrOut : PowerPort; }
            part battery : Battery { port pwrOut : PowerPort; }
            part powerBoard : PowerBoard { port pwrIn : PowerPort; port battIn : PowerPort; port pwrOut : PowerPort; }
            part obc : Microcontroller { doc /* Raspberry Pi Pico 2: store-and-forward and handover receiver */
                attribute :>> model = "Raspberry Pi Pico 2";
                port pwrIn : PowerPort; port spiRadio : SpiPort; port i2c : I2cPort; }
            part radio : Radio { port spi : SpiPort; port pwrIn : PowerPort; port rf : RfPort; }
            part antenna : Antenna { port rf : RfPort; }
            part ina : PowerSensor { port i2c : I2cPort; }

            connect solarArray.pwrOut to powerBoard.pwrIn;
            connect battery.pwrOut to powerBoard.battIn;
            connect powerBoard.pwrOut to obc.pwrIn;
            connect powerBoard.pwrOut to radio.pwrIn;
            connect obc.spiRadio to radio.spi;
            connect obc.i2c to ina.i2c;
            connect radio.rf to antenna.rf;
        }

        part ground : GroundSegment {
            doc /* Ground station, user nodes, simulation and development environment */
            part gsCtrl : Microcontroller { doc /* Pico 2 + LoRa ground station controller */
                attribute :>> model = "Raspberry Pi Pico 2"; port spiRadio : SpiPort; port uart : UartPort; }
            part gsRadio : Radio { port spi : SpiPort; port rf : RfPort; }
            part gsAntenna : Antenna { doc /* Simple antenna for the engineering model; 12 dBi tracking Yagi in the orbit design case */
                port rf : RfPort; }
            part sdr : Sdr { doc /* RTL-SDR V4 for spectrum monitoring */ port rf : RfPort; }
            part missionControl : Software { doc /* Laptop: commanding, logging, display, model training */ port uart : UartPort; }
            part userNode1 : Microcontroller { doc /* Pico 2 W + LoRa user node */
                attribute :>> model = "Raspberry Pi Pico 2 W"; port rf : RfPort; }
            part userNode2 : Microcontroller { doc /* Pico 2 W + LoRa user node */
                attribute :>> model = "Raspberry Pi Pico 2 W"; port rf : RfPort; }
            part simEnv : Software { doc /* Simulations: orbit, constellation, 6G NTN, digital twin, handover at scale */ }
            part devEnv : Software { doc /* GitHub repository with CI, documents and bill of materials */ }

            connect gsCtrl.spiRadio to gsRadio.spi;
            connect gsRadio.rf to gsAntenna.rf;
            connect gsCtrl.uart to missionControl.uart;
        }

        // RF links between segments
        connect satA.antenna.rf to ground.gsAntenna.rf;
        connect satA.antenna.rf to ground.userNode1.rf;
        connect satA.antenna.rf to ground.userNode2.rf;
        connect satA.antenna.rf to satB.antenna.rf;
        connect satB.antenna.rf to ground.gsAntenna.rf;
        connect satB.antenna.rf to ground.userNode1.rf;
        connect satB.antenna.rf to ground.userNode2.rf;
        connect ground.sdr.rf to ground.gsAntenna.rf;
    }

    // ------------------------------------------------------------------ allocation
    package Allocations {
        allocate Functions::F1.F1_1 to Architecture::satA.radio;
        allocate Functions::F1.F1_2 to Architecture::satA.radio;
        allocate Functions::F1.F1_3 to Architecture::satA.radio;
        allocate Functions::F1.F1_4 to Architecture::satA.obc;
        allocate Functions::F1.F1_5 to Architecture::satA.obc;
        allocate Functions::F2.F2_1 to Architecture::satA.storage;
        allocate Functions::F2.F2_2 to Architecture::satA.obc;
        allocate Functions::F2.F2_3 to Architecture::satA.storage;
        allocate Functions::F3.F3_1 to Architecture::satA.thermalCam;
        allocate Functions::F3.F3_2 to Architecture::satA.payload.visCam;
        allocate Functions::F3.F3_3 to Architecture::satA.ina1;
        allocate Functions::F3.F3_3 to Architecture::satA.ina2;
        allocate Functions::F3.F3_4 to Architecture::satA.tBatt;
        allocate Functions::F3.F3_4 to Architecture::satA.imu;
        allocate Functions::F3.F3_5 to Architecture::satA.obc;
        allocate Functions::F4.F4_1 to Architecture::satA.payload;
        allocate Functions::F4.F4_2 to Architecture::satA.payload;
        allocate Functions::F4.F4_3 to Architecture::satA.payload;
        allocate Functions::F4.F4_4 to Architecture::satA.payload;
        allocate Functions::F4.F4_5 to Architecture::satA.payload;
        allocate Functions::F4.F4_6 to Architecture::satA.payload;
        allocate Functions::F5.F5_1 to Architecture::satA.obc;
        allocate Functions::F5.F5_2 to Architecture::satA.obc;
        allocate Functions::F5.F5_2 to Architecture::satB.obc;
        allocate Functions::F5.F5_3 to Architecture::satA.obc;
        allocate Functions::F5.F5_3 to Architecture::satB.obc;
        allocate Functions::F5.F5_4 to Architecture::satB.obc;
        allocate Functions::F5.F5_5 to Architecture::satA.obc;
        allocate Functions::F6.F6_1 to Architecture::satA.solarArray;
        allocate Functions::F6.F6_2 to Architecture::satA.battery;
        allocate Functions::F6.F6_2 to Architecture::satA.powerBoard;
        allocate Functions::F6.F6_3 to Architecture::satA.loadSwitches;
        allocate Functions::F6.F6_3 to Architecture::satA.mainConnectors;
        allocate Functions::F6.F6_4 to Architecture::satA.epsCtrl;
        allocate Functions::F7.F7_1 to Architecture::satA.obc;
        allocate Functions::F7.F7_2 to Architecture::satA.obc;
        allocate Functions::F7.F7_3 to Architecture::satA.gnss;
        allocate Functions::F7.F7_4 to Architecture::satA.epsCtrl;
        allocate Functions::F7.F7_5 to Architecture::satA.canIfObc;
        allocate Functions::F7.F7_5 to Architecture::satA.canIfEps;
        allocate Functions::F8.F8_1 to Architecture::satA.structure;
        allocate Functions::F8.F8_2 to Architecture::satA.structure;
        allocate Functions::F9.F9_1 to Architecture::ground.missionControl;
        allocate Functions::F9.F9_1 to Architecture::ground.gsCtrl;
        allocate Functions::F9.F9_2 to Architecture::ground.missionControl;
        allocate Functions::F9.F9_3 to Architecture::ground.missionControl;
        allocate Functions::F9.F9_4 to Architecture::ground.userNode1;
        allocate Functions::F9.F9_4 to Architecture::ground.userNode2;
        // Sat B can take over the M1 service
        allocate Functions::F1.F1_1 to Architecture::satB.radio;
        allocate Functions::F1.F1_2 to Architecture::satB.radio;
        allocate Functions::F1.F1_3 to Architecture::satB.radio;
        allocate Functions::F2.F2_1 to Architecture::satB.obc;
        allocate Functions::F2.F2_2 to Architecture::satB.obc;
        allocate Functions::F1.F1_4 to Architecture::satB.obc;
        allocate Functions::F1.F1_5 to Architecture::satB.obc;
        allocate Functions::F2.F2_3 to Architecture::satB.obc;
    }

    // ------------------------------------------------------------------ traceability
    package Traceability {
        satisfy SatRequirements::SYS_001 by Architecture::satA.radio;
        satisfy SatRequirements::SYS_002 by Architecture::satA.storage;
        satisfy SatRequirements::SYS_003 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_004 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_005 by Architecture::ground.userNode1;
        satisfy SatRequirements::SYS_005 by Architecture::ground.userNode2;
        satisfy SatRequirements::SYS_006 by Architecture::satA.radio;
        satisfy SatRequirements::SYS_007 by Architecture::satA.storage;
        satisfy SatRequirements::SYS_010 by Architecture::satA.thermalCam;
        satisfy SatRequirements::SYS_011 by Architecture::satA.payload.visCam;
        satisfy SatRequirements::SYS_012 by Architecture::satA.ina1;
        satisfy SatRequirements::SYS_012 by Architecture::satA.ina2;
        satisfy SatRequirements::SYS_012 by Architecture::satA.tBatt;
        satisfy SatRequirements::SYS_012 by Architecture::satA.tPower;
        satisfy SatRequirements::SYS_012 by Architecture::satA.tRadio;
        satisfy SatRequirements::SYS_013 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_014 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_015 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_016 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_017 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_018 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_019 by Architecture::satA.payload;
        satisfy SatRequirements::SYS_020 by Architecture::ground.simEnv;
        satisfy SatRequirements::SYS_030 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_031 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_031 by Architecture::satB.obc;
        satisfy SatRequirements::SYS_032 by Architecture::satB.obc;
        satisfy SatRequirements::SYS_033 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_034 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_034 by Architecture::satB.obc;
        satisfy SatRequirements::SYS_035 by Architecture::ground.simEnv;
        satisfy SatRequirements::SYS_036 by Architecture::satA.radio;
        satisfy SatRequirements::SYS_036 by Architecture::satB.radio;
        satisfy SatRequirements::SYS_036 by Architecture::ground.simEnv;
        satisfy SatRequirements::SYS_037 by Architecture::satB.obc;
        satisfy SatRequirements::SYS_040 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_041 by Architecture::satA.epsCtrl;
        satisfy SatRequirements::SYS_042 by Architecture::satA.canIfObc;
        satisfy SatRequirements::SYS_042 by Architecture::satA.canIfEps;
        satisfy SatRequirements::SYS_043 by Architecture::satA.gnss;
        satisfy SatRequirements::SYS_044 by Architecture::satA.obc;
        satisfy SatRequirements::SYS_045 by Architecture::satA.epsCtrl;
        satisfy SatRequirements::SYS_045 by Architecture::satA.loadSwitches;
        satisfy SatRequirements::SYS_050 by Architecture::satA.solarArray;
        satisfy SatRequirements::SYS_051 by Architecture::satA.battery;
        satisfy SatRequirements::SYS_052 by Architecture::satA.powerBoard;
        satisfy SatRequirements::SYS_053 by Architecture::satA.ina1;
        satisfy SatRequirements::SYS_053 by Architecture::satA.tBatt;
        satisfy SatRequirements::SYS_054 by Architecture::satA.loadSwitches;
        satisfy SatRequirements::SYS_054 by Architecture::satA.epsCtrl;
        satisfy SatRequirements::SYS_060 by Architecture::satA.structure;
        satisfy SatRequirements::SYS_061 by Architecture::satA.structure;
        satisfy SatRequirements::SYS_062 by Architecture::satA.structure;
        satisfy SatRequirements::SYS_063 by Architecture::satA.structure;
        satisfy SatRequirements::SYS_070 by Architecture::ground.gsRadio;
        satisfy SatRequirements::SYS_071 by Architecture::ground.missionControl;
        satisfy SatRequirements::SYS_072 by Architecture::ground.userNode1;
        satisfy SatRequirements::SYS_072 by Architecture::ground.userNode2;
        satisfy SatRequirements::SYS_073 by Architecture::ground.gsAntenna;
        satisfy SatRequirements::SYS_080 by Architecture::ground.simEnv;
        satisfy SatRequirements::SYS_081 by Architecture::ground.simEnv;
        satisfy SatRequirements::SYS_082 by Architecture::ground.simEnv;
        satisfy SatRequirements::SYS_090 by Architecture::ground.devEnv;
        satisfy SatRequirements::SYS_091 by Architecture::ground.devEnv;
        satisfy SatRequirements::SYS_092 by Architecture::ground.devEnv;
    }

    // ------------------------------------------------------------------ reliability (FMEA-01)
    package Reliability {
        private import Definitions::*;

        occurrence FM_01 : FailureMode { doc /* Battery capacity fade, internal resistance rise */
            :>> severity = 5; :>> probability = 4; :>> doctorTarget = "T1"; }
        occurrence FM_02 : FailureMode { doc /* Battery abnormal heating or swelling */
            :>> severity = 5; :>> probability = 2; :>> doctorTarget = "T1"; }
        occurrence FM_03 : FailureMode { doc /* Power regulator overheating, component degradation */
            :>> severity = 4; :>> probability = 3; :>> doctorTarget = "T2"; }
        occurrence FM_04 : FailureMode { doc /* Solar string degradation or open circuit */
            :>> severity = 3; :>> probability = 3; :>> doctorTarget = "none"; }
        occurrence FM_05 : FailureMode { doc /* Radio power amplifier overheating, output drop */
            :>> severity = 4; :>> probability = 3; :>> doctorTarget = "T3"; }
        occurrence FM_06 : FailureMode { doc /* High-resistance connection (loose connector, cracked joint) */
            :>> severity = 4; :>> probability = 3; :>> doctorTarget = "T4"; }
        occurrence FM_07 : FailureMode { doc /* Main computer latch-up */
            :>> severity = 4; :>> probability = 2; :>> doctorTarget = "none"; }
        occurrence FM_08 : FailureMode { doc /* Memory bit flips */
            :>> severity = 3; :>> probability = 3; :>> doctorTarget = "none"; }
        occurrence FM_09 : FailureMode { doc /* Software hang or crash */
            :>> severity = 3; :>> probability = 3; :>> doctorTarget = "none"; }
        occurrence FM_10 : FailureMode { doc /* Temperature sensor stuck or wrong */
            :>> severity = 2; :>> probability = 3; :>> doctorTarget = "none"; }
        occurrence FM_11 : FailureMode { doc /* Camera gives no image or a bad image */
            :>> severity = 3; :>> probability = 2; :>> doctorTarget = "none"; }
        occurrence FM_12 : FailureMode { doc /* CAN bus errors or bus-off */
            :>> severity = 4; :>> probability = 2; :>> doctorTarget = "none"; }
        occurrence FM_13 : FailureMode { doc /* Antenna or RF cable damage */
            :>> severity = 3; :>> probability = 2; :>> doctorTarget = "none"; }
        occurrence FM_14 : FailureMode { doc /* Structure part or fastener loosens */
            :>> severity = 3; :>> probability = 1; :>> doctorTarget = "none"; }

        dependency affects_01 from FM_01 to Architecture::satA::battery;
        dependency affects_02 from FM_02 to Architecture::satA::battery;
        dependency affects_03 from FM_03 to Architecture::satA::powerBoard;
        dependency affects_04 from FM_04 to Architecture::satA::solarArray;
        dependency affects_05 from FM_05 to Architecture::satA::radio;
        dependency affects_06 from FM_06 to Architecture::satA::mainConnectors;
        dependency affects_07 from FM_07 to Architecture::satA::obc;
        dependency affects_08 from FM_08 to Architecture::satA::storage;
        dependency affects_09 from FM_09 to Architecture::satA::obc;
        dependency affects_10a from FM_10 to Architecture::satA::tBatt;
        dependency affects_10b from FM_10 to Architecture::satA::tPower;
        dependency affects_10c from FM_10 to Architecture::satA::tRadio;
        dependency affects_11a from FM_11 to Architecture::satA::thermalCam;
        dependency affects_11b from FM_11 to Architecture::satA::payload::visCam;
        dependency affects_12a from FM_12 to Architecture::satA::canIfObc;
        dependency affects_12b from FM_12 to Architecture::satA::canIfEps;
        dependency affects_13 from FM_13 to Architecture::satA::antenna;
        dependency affects_14 from FM_14 to Architecture::satA::structure;

        // what each sensor can see (watched bay: battery, power board, radio, main connectors)
        dependency observes_th_batt from Architecture::satA::thermalCam to Architecture::satA::battery;
        dependency observes_th_pwr from Architecture::satA::thermalCam to Architecture::satA::powerBoard;
        dependency observes_th_radio from Architecture::satA::thermalCam to Architecture::satA::radio;
        dependency observes_th_conn from Architecture::satA::thermalCam to Architecture::satA::mainConnectors;
        dependency observes_vis_batt from Architecture::satA::payload::visCam to Architecture::satA::battery;
        dependency observes_vis_pwr from Architecture::satA::payload::visCam to Architecture::satA::powerBoard;
        dependency observes_vis_radio from Architecture::satA::payload::visCam to Architecture::satA::radio;
        dependency observes_vis_conn from Architecture::satA::payload::visCam to Architecture::satA::mainConnectors;
        dependency observes_vis_struct from Architecture::satA::payload::visCam to Architecture::satA::structure;
        dependency observes_ina1_batt from Architecture::satA::ina1 to Architecture::satA::battery;
        dependency observes_ina1_solar from Architecture::satA::ina1 to Architecture::satA::solarArray;
        dependency observes_ina1_pwr from Architecture::satA::ina1 to Architecture::satA::powerBoard;
        dependency observes_ina1_conn from Architecture::satA::ina1 to Architecture::satA::mainConnectors;
        dependency observes_ina2_conn from Architecture::satA::ina2 to Architecture::satA::mainConnectors;
        dependency observes_ina2_radio from Architecture::satA::ina2 to Architecture::satA::radio;
        dependency observes_ina2_payload from Architecture::satA::ina2 to Architecture::satA::payload;
        dependency observes_ina2_obc from Architecture::satA::ina2 to Architecture::satA::obc;
        dependency observes_tbatt from Architecture::satA::tBatt to Architecture::satA::battery;
        dependency observes_tpwr from Architecture::satA::tPower to Architecture::satA::powerBoard;
        dependency observes_tradio from Architecture::satA::tRadio to Architecture::satA::radio;
        dependency observes_gs_radio from Architecture::ground::missionControl to Architecture::satA::radio;
        dependency observes_gs_antenna from Architecture::ground::missionControl to Architecture::satA::antenna;
    }
}
