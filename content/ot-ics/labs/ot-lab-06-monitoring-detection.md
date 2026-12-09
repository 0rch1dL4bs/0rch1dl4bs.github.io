---
title: "OT-LAB-06: Passive OT Network Monitoring & Detection Engineering"
linkTitle: "OT-LAB-06: Monitoring & Detection"
weight: 60
description: "Hands-on passive OT monitoring lab: build an OT communication baseline from synthetic Modbus/TCP PCAP traffic, detect unauthorized writes and unknown assets, and author validated Suricata and Zeek detection rules."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "lab"
  - "monitoring"
  - "zeek"
  - "suricata"
  - "detection-engineering"
---

## 1. Lab Objectives

1. Construct an **automated passive OT communication baseline** from synthetic Modbus/TCP PCAP traffic (`OT-LAB-02`).
2. Detect **three high-priority OT SIEM use cases** automatically: **Unknown OT Asset (`UC-2`)**, **Unauthorized PLC Write (`UC-4`)**, and **Unauthorized Engineering Command (`UC-3`, Modicon UMAS `FC 90`)**.
3. Write and document matching **Suricata** passive alert rules and **Zeek** log-hunting queries for operational deployment.

## 2. Prerequisites

- Complete [OT-LAB-02: Industrial Protocol Analysis](/ot-ics/labs/ot-lab-02-protocol-analysis/).
- Read [Passive OT Monitoring](/ot-ics/monitoring-detection/ot-network-monitoring/), [Zeek](/ot-ics/monitoring-detection/zeek/), [Suricata](/ot-ics/monitoring-detection/suricata/), and [OT SIEM Use Cases](/ot-ics/monitoring-detection/ot-siem-use-cases/).

## 3. Required Hardware and Software

- Linux workstation with `python3` and `tcpdump` (verified locally; optional `zeek` and `suricata` packages for live offline PCAP replay in Step 3).

## 4. Architecture Diagram

```mermaid
flowchart LR
    PCAP["Offline Synthetic PCAP<br/>(synthetic_modbus.pcap)"] --> BASE["Passive Baseline & Anomaly Detector<br/>Compares Observed (src, dst, fc) Against Approved Matrix"]
    PCAP -. "Optional Local Replay" .-> ZEEK["Zeek (-r PCAP)<br/>conn.log + modbus.log"]
    PCAP -. "Optional Local Replay" .-> SURI["Suricata (-r PCAP)<br/>ot_local.rules -> eve.json"]
    BASE --> RPT["Detection Engineering Report & SIEM Playbook"]
```

## 5. Scenario and Background

After investigating the unauthorized `10.20.30.99` Modbus traffic in `OT-LAB-02`, your OT SOC Manager tasks you with turning that one-off PCAP investigation into **repeatable passive detection rules**—combining a baseline-drift check, Suricata alert signatures, and Zeek hunting queries ready for the Level 3 passive monitoring sensor.

## 6. Step-by-Step Activities

1. Reuse (or regenerate) `synthetic_modbus.pcap` from [OT-LAB-02](/ot-ics/labs/ot-lab-02-protocol-analysis/) inside `~/ot-labs/ot-lab-06/`.
2. Run the Python baseline-vs-anomaly evaluation engine below to verify automatic detection of `UC-2`, `UC-3`, and `UC-4` with `0` false positives on baseline polling (`Pkt#1–Pkt#3`).
3. Create the accompanying `ot_local.rules` Suricata file and test offline if Suricata/Zeek are installed (`suricata -r` / `zeek -r`).
4. Draft an alert-triage escalation checklist specifying exactly how the SOC verifies alerts with the Control Room before any containment step.

## 7. Commands and Configuration Examples

```bash
mkdir -p ~/ot-labs/ot-lab-06 && cd ~/ot-labs/ot-lab-06

# Step 1: Copy or regenerate synthetic_modbus.pcap using the OT-LAB-02 script, then run baseline detector:
cat << 'EOF' > ot_local.rules
# Passive Alert-Only Suricata Rules for Filtration Cell (10.20.10.0/24)
alert modbus ![10.20.20.10] any -> [10.20.10.0/24] 502 (msg:"OT-UC4 Unauthorized Source Issuing Modbus FC06 Register Write"; flow:to_server; modbus:function 6; sid:9002001; rev:1;)
alert modbus ![10.20.30.50] any -> [10.20.10.0/24] 502 (msg:"OT-UC3 Unauthorized Non-EWS Modicon UMAS Engineering Probe (FC90)"; flow:to_server; modbus:function 90; sid:9002002; rev:1;)
EOF

cat << 'EOF' > baseline_detector.py
#!/usr/bin/env python3
"""Passive OT Baseline Comparison & SIEM Alert Generator (Offline PCAP)."""
import json, socket, struct
from pathlib import Path

BASELINE_MATRIX = {
    ("10.20.20.10", "10.20.10.11", 502): {3},  # Only HMI-01 reading Holding Registers (FC03)
}

def analyze(pcap_file: Path):
    raw = pcap_file.read_bytes()
    off, total, alerts = 24, 0, []
    while off < len(raw):
        ts, _, incl_len, _ = struct.unpack_from("<IIII", raw, off)
        off += 16
        f = raw[off:off + incl_len]
        off += incl_len
        total += 1
        src, dst = socket.inet_ntoa(f[26:30]), socket.inet_ntoa(f[30:34])
        dport = struct.unpack_from("!H", f, 36)[0]
        fc = f[61]
        key = (src, dst, dport)
        if key not in BASELINE_MATRIX:
            alerts.append({"pkt": total, "ts": ts, "use_case": "UC-2/UC-4", "src": src, "dst": dst, "fc": fc,
                           "severity": "CRITICAL" if fc in (5, 6, 15, 16, 90) else "HIGH"})
        elif fc not in BASELINE_MATRIX[key]:
            alerts.append({"pkt": total, "ts": ts, "use_case": "UC-4", "src": src, "dst": dst, "fc": fc, "severity": "HIGH"})
    print(f"Analyzed {total} packets | Baseline-Clean: {total - len(alerts)} | SIEM Alerts Fired: {len(alerts)}")
    for a in alerts:
        print(" ", json.dumps(a))

if __name__ == "__main__":
    p = Path("/tmp/orchidlabs-ot-verify/synthetic_modbus.pcap")
    if not p.exists():
        p = Path("./synthetic_modbus.pcap")
    analyze(p)
EOF

# Optional offline replay if Zeek / Suricata are installed on your analysis VM:
# zeek -C -r synthetic_modbus.pcap LogAscii::use_json=T
# suricata -S ./ot_local.rules -r synthetic_modbus.pcap -l ./suri_out/
```

## 8. Expected Outputs

Running `baseline_detector.py` against `synthetic_modbus.pcap` (generated in `OT-LAB-02`):

```text
Analyzed 5 packets | Baseline-Clean: 3 | SIEM Alerts Fired: 2
  {"pkt": 4, "ts": 1765260005, "use_case": "UC-2/UC-4", "src": "10.20.30.99", "dst": "10.20.10.11", "fc": 6, "severity": "CRITICAL"}
  {"pkt": 5, "ts": 1765260006, "use_case": "UC-2/UC-4", "src": "10.20.30.99", "dst": "10.20.10.11", "fc": 90, "severity": "CRITICAL"}
```

## 9. Analysis Questions

1. Why do `ot_local.rules` use `alert` instead of `drop` or `reject` on OT cell sensors?
2. Suppose `HMI-01` (`10.20.20.10`) legitimately starts issuing occasional `FC 06` operator setpoint changes. How should you update `BASELINE_MATRIX` and SIEM triage correlation without blinding yourself to rogue writes?
3. What first phone call/verification step must the SOC perform when `{"src": "10.20.30.99", "fc": 90}` fires at `02:30 AM`?

## 10. Validation Checklist

- [ ] `baseline_detector.py` fires `0` alerts on baseline `FC 03` packets (`Pkt#1–Pkt#3`) and `2` `CRITICAL` alerts on `Pkt#4` (`FC 06`) and `Pkt#5` (`FC 90`).
- [ ] `ot_local.rules` uses passive `alert` actions only and matches exact OT asset IP ranges.
- [ ] Alert-triage procedure explicitly includes MoC ticket verification and Control Room coordination before containment.

## 11. Cleanup Procedure

```bash
rm -rf ~/ot-labs/ot-lab-06
```

## 12. Safety Warnings

- **Never deploy Suricata in inline IPS blocking mode (`drop`/`reject`) on Level 1/2 process control links, and never run active scans from a passive monitoring sensor.** Ensure capture interfaces have no IP address and receive traffic strictly via read-only TAP or SPAN ports.

## 13. References

- Suricata Modbus Keyword Reference — [https://docs.suricata.io/en/latest/rules/modbus-keyword.html](https://docs.suricata.io/en/latest/rules/modbus-keyword.html)
- Zeek ICSNPP Protocol Parsers — [https://github.com/cisagov/icsnpp](https://github.com/cisagov/icsnpp)
- CISA Malcolm OT Visibility Platform — [https://malcolm.fyi/](https://malcolm.fyi/)
