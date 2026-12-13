"""
Verification plan generator.

Reads the system requirements from docs/phaseA/requirements.md and the test
descriptions below, then writes:
  docs/verification/verification_matrix.md   one row per system requirement
  model/verification.sysml                    SysML v2 verification cases (verify ... )
Any system requirement without a test description is reported as an error.
"""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
REQ = os.path.join(ROOT, "docs", "phaseA", "requirements.md")
MATRIX = os.path.join(ROOT, "docs", "verification", "verification_matrix.md")
SYSML = os.path.join(ROOT, "model", "verification.sysml")

# requirement -> (short procedure, pass criterion, phase)
TESTS = {
    "SYS-001": ("Inspect the radio module and send test frames at 868 MHz", "Frames received by the ground station", "D"),
    "SYS-002": ("Fill the message store with 10,000 messages of 64 bytes", "All 10,000 read back with valid CRC", "D"),
    "SYS-003": ("Send 1,000 messages through the full chain and check IDs and acknowledgements", "Every message has a unique ID and an end-to-end ACK", "C, D"),
    "SYS-004": ("Attenuate the link in steps on the bench", "Radio moves between SF7 and SF12 as link quality changes", "D"),
    "SYS-005": ("Review user node settings against EU short-range device limits", "Power and duty cycle within limits for the chosen sub-band", "B"),
    "SYS-006": ("Transmit with a frequency offset of plus or minus 25 kHz and a drift profile", "Packet error rate below 1 % at the test SF", "D"),
    "SYS-007": ("Cut power while messages are being stored; restart", "No message lost or corrupted; delivery state kept", "D"),
    "SYS-010": ("Record thermal frames during a doctor window", "32 x 24 frames at 0.5 Hz or faster", "D"),
    "SYS-011": ("Record visible images of the watched bay", "96 x 96 grayscale or better, all four targets visible", "D"),
    "SYS-012": ("Log all power and temperature channels for 1 hour", "6 power lines at 1 Hz or faster, 3 temperatures", "D"),
    "SYS-013": ("Run nominal mode for 2 hours and log doctor runs", "A doctor run at least every 10 minutes", "C, D"),
    "SYS-014": ("Time 100 inferences on the ESP32-S3 and check model size", "Each inference 2 s or less; model 500 KB or less", "D"),
    "SYS-015": ("Evaluate the fusion model on the held-out test set (simulated and bench data)", "Recall 90 % or more, false alarms 5 % or less for T1 to T4", "C, D"),
    "SYS-016": ("Inject slow faults in simulation and on the bench; measure warning time", "Warning 5 min or more before threshold (bench), one orbit or more (simulation)", "C, D"),
    "SYS-017": ("Decode health reports from the link", "Every report 64 bytes with all required fields and valid CRC", "C"),
    "SYS-018": ("Upload a good model and a corrupted model", "Good model is used; corrupted model is rejected and the old one kept", "D"),
    "SYS-019": ("Disconnect each camera during a doctor run", "Doctor continues in telemetry-only mode and reports it", "D"),
    "SYS-020": ("Train a telemetry-only model on the same data split", "Both models evaluated on identical test data", "C"),
    "SYS-030": ("Feed predicted time-to-failure values around the threshold", "Handover starts only below the threshold", "C, D"),
    "SYS-031": ("Run a handover with stored messages and users", "All messages and users arrive at Sat B; every block acknowledged", "D"),
    "SYS-032": ("After handover, measure time until user nodes use Sat B", "Users switch within 60 s on the bench", "D"),
    "SYS-033": ("Interrupt the last acknowledgement", "Sat A stays in handover mode until Sat B confirms", "D"),
    "SYS-034": ("Break the link in the middle of a handover, then restore it", "Transfer resumes; no message lost or duplicated", "D"),
    "SYS-035": ("Run the same scenario with reactive handover", "Baseline results recorded for comparison", "C, D"),
    "SYS-036": ("Run handover over direct LoRa on the bench; compare direct and ground-relay paths in simulation", "Bench transfer works; simulation gives delay and loss for both paths", "C, D"),
    "SYS-037": ("After takeover, run the full message service on Sat B including commands and a reset", "Sat B stores, delivers, acknowledges, accepts commands and keeps messages over a reset", "D"),
    "SYS-040": ("Drive every transition of the mode state machine", "All 14 transitions behave as specified", "C"),
    "SYS-041": ("Stop the OBC heartbeat (hang the software)", "EPS controller resets the OBC within 5 s", "D"),
    "SYS-042": ("Exchange CAN messages OBC-EPS and UART frames OBC-payload", "All message types received without errors for 1 hour", "D"),
    "SYS-043": ("Compare telemetry time stamps with GNSS time", "All records time-stamped; GNSS time used when locked", "D"),
    "SYS-044": ("Send commands with wrong CRC and repeated sequence numbers", "Invalid commands rejected and logged", "C"),
    "SYS-045": ("Create an over-current on a line with an electronic load", "Line switched off and back on within 100 ms", "D"),
    "SYS-050": ("Power budget analysis with measured loads", "Generation exceeds load by 20 % or more (orbit design case)", "B, D"),
    "SYS-051": ("Eclipse energy analysis with measured loads", "Depth of discharge per eclipse below 20 %", "B, D"),
    "SYS-052": ("Inspect the protection circuit; test with a bench supply instead of the battery", "Over-voltage, under-voltage and over-current protection act", "D"),
    "SYS-053": ("Log battery voltage, current and temperature", "All three measured and logged", "D"),
    "SYS-054": ("Switch each line from the EPS controller", "Payload, radio, GNSS and thermal camera lines switch on and off", "D"),
    "SYS-060": ("Measure the assembled engineering model", "Fits 100 x 100 x 340.5 mm", "D"),
    "SYS-061": ("Weigh the assembled engineering model", "Below 6.0 kg including margins", "D"),
    "SYS-062": ("Inspect camera images of the watched bay", "Battery, power board, radio and connectors all visible", "D"),
    "SYS-063": ("Measure the watched bay and camera distance", "Bay 90 x 55 mm or less, cameras 85 to 90 mm away", "D"),
    "SYS-070": ("Send and receive frames at SF7 to SF12 with the ground station", "All spreading factors work", "D"),
    "SYS-071": ("Check mission control logs after a test session", "Every frame logged with a time stamp", "D"),
    "SYS-072": ("Exchange messages between two user nodes through the satellite", "Both nodes send and receive", "E"),
    "SYS-073": ("Link budget analysis for the orbit design case", "Downlink closes with a 12 dBi tracking antenna", "A"),
    "SYS-080": ("Run the orbit and contact window simulation", "Passes, durations and eclipses produced", "A"),
    "SYS-081": ("Run the constellation and NTN simulation", "Coverage, delay and handover events produced", "C"),
    "SYS-082": ("Run flight software against the digital twin", "All modes exercised in SIL", "C"),
    "SYS-090": ("Generate the verification matrix and the knowledge graph", "Every requirement linked to a verification activity", "B"),
    "SYS-091": ("Inspect the CI configuration and run history", "Tests run on every push", "C"),
    "SYS-092": ("Run the bill-of-materials cost check", "Every part priced; total at or below 750 EUR", "B"),
}

MODEL_OF = {"SIM": "Simulation", "SIL": "SIL", "FS": "FlatSat", "HIL": "HIL", "EM": "Engineering model",
            "DOC": "Documents"}


def parse_reqs():
    rows = []
    for line in open(REQ, encoding="utf-8"):
        if not line.startswith("| SYS-"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 5:
            continue
        rows.append({"id": c[0], "text": c[1], "method": c[3], "where": c[4]})
    return rows


def main():
    reqs = parse_reqs()
    missing = [r["id"] for r in reqs if r["id"] not in TESTS]
    extra = [k for k in TESTS if k not in {r["id"] for r in reqs}]
    os.makedirs(os.path.dirname(MATRIX), exist_ok=True)

    L = ["# Verification Matrix", "",
         "**Document:** VER-02 · **Phase:** B · **Version:** 0.1 · **Date:** 14 December 2026", "",
         "Generated by `kg/verification.py` from `docs/phaseA/requirements.md`. "
         "Status is updated as tests are run (open, passed, failed, waived).", "",
         "Methods: T test, A analysis, I inspection, R review. Phase: when the activity is done.", "",
         "| Verification | Requirement | Method | Model | Phase | Procedure | Pass criterion | Status |",
         "|---|---|---|---|---|---|---|---|"]
    s = ["// Generated by kg/verification.py. Do not edit by hand.",
         "package Verification {",
         "    private import ScalarValues::*;", ""]
    for r in reqs:
        proc, crit, phase = TESTS.get(r["id"], ("(missing)", "(missing)", "-"))
        vid = "VT-" + r["id"].split("-")[1]
        models = ", ".join(MODEL_OF.get(w.strip(), w.strip()) for w in r["where"].split(","))
        status = "passed (analysis done)" if r["id"] in ("SYS-073", "SYS-080", "SYS-005") else "open"
        L.append(f"| {vid} | {r['id']} | {r['method']} | {models} | {phase} | {proc} | {crit} | {status} |")
        name = vid.replace("-", "_")
        s += [f"    verification <'{vid}'> {name} {{",
              f"        doc /* {proc}. Pass: {crit}. */",
              f"        attribute method : String = \"{r['method']}\";",
              f"        attribute phase : String = \"{phase}\";",
              f"        attribute status : String = \"{status}\";",
              f"        objective {{ verify SatRequirements::{r['id'].replace('-', '_')}; }}",
              "    }"]
    s.append("}")
    n_open = sum(1 for x in L if x.endswith("| open |"))
    L += ["", f"Total: {len(reqs)} verification activities, {len(reqs) - n_open} already passed (analyses), {n_open} open."]
    open(MATRIX, "w", encoding="utf-8").write("\n".join(L) + "\n")
    open(SYSML, "w", encoding="utf-8").write("\n".join(s) + "\n")
    print(f"{len(reqs)} requirements, {len(reqs) - n_open} passed, {n_open} open")
    if missing or extra:
        print("missing test descriptions:", missing, "unknown requirements:", extra)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
