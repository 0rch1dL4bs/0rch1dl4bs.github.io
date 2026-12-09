---
title: "OT-LAB-03: PLC Security Fundamentals & Simulated Logic Review"
linkTitle: "OT-LAB-03: PLC Security"
weight: 30
description: "Hands-on isolated PLC security lab: review simulated ladder logic interlocks, test physical keyswitch RUN vs. REM access control, verify SHA-256 golden backup drift detection, and complete a PLC security checklist."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "lab"
  - "plc"
  - "ladder-logic"
  - "integrity"
---

## 1. Lab Objectives

1. Inspect a simulated water-tank pump ladder-logic rung and verify how removing a software high-level interlock causes an unsafe overflow condition.
2. Demonstrate how a **physical controller keyswitch (`RUN` vs. `REM`)** prevents unauthorized remote logic downloads at the hardware boundary.
3. Implement **SHA-256 golden-backup integrity comparison** to detect unauthorized logic drift automatically.

## 2. Prerequisites

- Read [PLC & RTU Architecture](/ot-ics/plc-rtu-security/plc-architecture/), [Siemens S7](/ot-ics/plc-rtu-security/siemens-s7/), [Allen-Bradley Logix](/ot-ics/plc-rtu-security/allen-bradley-logix/), and [Firmware Integrity](/ot-ics/plc-rtu-security/firmware-analysis/).

## 3. Required Hardware and Software

- Linux workstation with `python3` (100% pure Python simulator — no physical PLC required).

## 4. Architecture Diagram

```mermaid
flowchart LR
    EWS["Simulated EWS"] -->|"Remote Logic Download Attempt"| KEY{"Physical Keyswitch<br/>RUN vs. REM"}
    KEY -->|"RUN (Locked)"| BLK["Hardware Block: Download Denied"]
    KEY -->|"REM (Maintenance)"| PLC["Simulated PLC Logic Scan"]
    PLC --> CMP["SHA-256 Golden Backup Compare<br/>Detect Unauthorized Interlock Removal"]
```

## 5. Scenario and Background

During a quarterly OT security review at the fictional Cascadia Water Treatment Plant, an engineer notices that `PLC-WTP-01`'s physical keyswitch was left in `REM` mode after a vendor visit and wonders what risk that poses if the EWS is ever compromised. Using a safe local Python PLC scan simulator, you will test safe vs. tampered pump-control logic, verify hardware `RUN` mode protection, and validate SHA-256 golden-project change detection.

## 6. Step-by-Step Activities

1. Create `~/ot-labs/ot-lab-03/` and save `ot_plc_logic_sim.py`.
2. Execute the simulator to observe pump output at `92%` tank level (`HI_LEVEL_TRIP=True`) under both `SAFE_PROJECT` and `TAMPERED_PROJECT`.
3. Observe remote download rejection in `Mode=RUN` vs. integrity-drift alert in `Mode=REM`.
4. Complete a 5-point PLC Security Assessment Checklist for `PLC-WTP-01`.

## 7. Commands and Configuration Examples

```bash
mkdir -p ~/ot-labs/ot-lab-03 && cd ~/ot-labs/ot-lab-03

cat << 'EOF' > ot_plc_logic_sim.py
#!/usr/bin/env python3
"""Simulated PLC Scan Cycle, Keyswitch Access Control & Golden Project Integrity Check (OT-LAB-03)."""
import hashlib
import json

SAFE_PROJECT = {
    "controller": "SIM-PLC-WTP-01",
    "firmware": "v2.9.4",
    "rung_1": "PUMP_CMD = (START_BTN OR PUMP_CMD) AND (NOT STOP_BTN) AND (NOT HI_LEVEL_TRIP) AND (LEVEL_PCT < 85)",
    "enforce_hi_level_trip": True,
    "max_level_pct": 85,
}

TAMPERED_PROJECT = {
    **SAFE_PROJECT,
    "rung_1": "PUMP_CMD = (START_BTN OR PUMP_CMD) AND (NOT STOP_BTN)",
    "enforce_hi_level_trip": False,
}

def project_hash(proj: dict) -> str:
    return hashlib.sha256(json.dumps(proj, sort_keys=True).encode()).hexdigest()

def evaluate_scan(proj: dict, start_btn: bool, stop_btn: bool, hi_level_trip: bool, level_pct: int, prev_pump: bool) -> bool:
    base = (start_btn or prev_pump) and (not stop_btn)
    if proj["enforce_hi_level_trip"]:
        return base and (not hi_level_trip) and (level_pct < proj["max_level_pct"])
    return base

def attempt_remote_download(keyswitch_mode: str, new_proj: dict, golden_sha: str) -> str:
    if keyswitch_mode == "RUN":
        return "BLOCKED_BY_HARDWARE: Physical keyswitch in RUN mode denies remote logic download."
    new_sha = project_hash(new_proj)
    drift = "MISMATCH (ALERT: differs from golden backup!)" if new_sha != golden_sha else "MATCH"
    return f"ALLOWED_IN_{keyswitch_mode}: Downloaded hash={new_sha[:16]} -> Integrity={drift}"

def main():
    golden_sha = project_hash(SAFE_PROJECT)
    print(f"Golden Project SHA-256: {golden_sha[:24]}...")
    print("\n=== Simulated Scan Test (Tank at 92% with HI_LEVEL_TRIP=True) ===")
    safe_pump = evaluate_scan(SAFE_PROJECT, start_btn=True, stop_btn=False, hi_level_trip=True, level_pct=92, prev_pump=True)
    tamp_pump = evaluate_scan(TAMPERED_PROJECT, start_btn=True, stop_btn=False, hi_level_trip=True, level_pct=92, prev_pump=True)
    print(f"  Safe Project PUMP_CMD:     {safe_pump} (Pump safely stopped by high-level interlock)")
    print(f"  Tampered Project PUMP_CMD: {tamp_pump} (HAZARD: Pump keeps running past 92%!)")

    print("\n=== Controller Physical Keyswitch & Change Integrity Simulation ===")
    print("  Mode=RUN ->", attempt_remote_download("RUN", TAMPERED_PROJECT, golden_sha))
    print("  Mode=REM ->", attempt_remote_download("REM", TAMPERED_PROJECT, golden_sha))

if __name__ == "__main__":
    main()
EOF

python3 ot_plc_logic_sim.py
```

## 8. Expected Outputs

Observed output from executing `ot_plc_logic_sim.py` locally on Python 3:

```text
Golden Project SHA-256: a2237100135088d9f91e1b94...

=== Simulated Scan Test (Tank at 92% with HI_LEVEL_TRIP=True) ===
  Safe Project PUMP_CMD:     False (Pump safely stopped by high-level interlock)
  Tampered Project PUMP_CMD: True (HAZARD: Pump keeps running past 92%!)

=== Controller Physical Keyswitch & Change Integrity Simulation ===
  Mode=RUN -> BLOCKED_BY_HARDWARE: Physical keyswitch in RUN mode denies remote logic download.
  Mode=REM -> ALLOWED_IN_REM: Downloaded hash=af51dfdedd0e2eb2 -> Integrity=MISMATCH (ALERT: differs from golden backup!)
```

## 9. Analysis Questions

1. Why should physical safety protection against tank overflow rely on an **independent hardwired float-switch trip / SIS** in addition to the BPCS software rung `[ /HI_LEVEL_TRIP ]`?
2. Why is locking the physical PLC keyswitch in `RUN` (and removing the physical key) considered one of the highest-leverage, lowest-cost OT security controls?
3. What three Engineering Workstation (EWS) controls complement physical keyswitch protection?

## 10. Validation Checklist

- [ ] Simulated scan confirms `Safe Project` halts `PUMP_CMD` at `92%` while `Tampered Project` keeps pumping.
- [ ] Keyswitch `RUN` blocks remote logic modification; `REM` triggers SHA-256 golden-backup mismatch alert.
- [ ] PLC Security Assessment Checklist completed (Keyswitch, Access Level/IP ACL, EWS isolation, Golden Backup Hash, MoC).

## 11. Cleanup Procedure

```bash
rm -rf ~/ot-labs/ot-lab-03
```

## 12. Safety Warnings

- **Never attempt logic modification, keyswitch toggling, or online-download testing against any production PLC or Safety Instrumented System.** Use isolated simulators or dedicated non-production testbench hardware only.

## 13. References

- Top 20 Secure PLC Coding Practices — [https://plc-security.com/](https://plc-security.com/)
- CISA ICS Recommended Practices — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
