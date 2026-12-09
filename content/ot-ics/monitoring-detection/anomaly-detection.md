---
title: "OT Baselines & Behavioral Anomaly Detection"
linkTitle: "05. Baselines & Anomaly Detection"
weight: 50
description: "Leveraging the deterministic nature of industrial control networks to build passive communication baselines, discover unknown OT assets, and detect subtle behavioral anomalies."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "anomaly-detection"
  - "baselining"
  - "asset-discovery"
  - "monitoring"
---

## Learning Objectives

- Explain why **deterministic OT network behavior** makes behavioral anomaly detection dramatically higher-signal in OT than in chaotic corporate IT networks.
- Establish a reproducible **OT Baseline Communication Matrix** capturing assets, protocols, function codes, and polling intervals.
- Distinguish legitimate operational changes (shift changes, scheduled maintenance) from malicious anomalies (rogue assets, off-hours engineering writes, scan bursts).

---

## 1. Why Baselining Works So Well in OT

On a corporate IT LAN, thousands of employees browse arbitrary websites, install updates, and spin up ephemeral cloud connections every minute. By contrast, an industrial process cell is **repetitive and deterministic**:
- The exact same 2 HMIs poll the exact same 12 PLCs on the exact same TCP/UDP ports every `1.0` second, 24 hours a day, 365 days a year.
- The Engineering Workstation connects to PLCs **only** during scheduled maintenance windows.
- Almost zero new MAC addresses or external protocols ever appear unexpectedly.

Therefore, **baseline deviation** is one of the highest-fidelity security signals available to OT defenders!

---

## 2. Five-Dimension OT Baseline Matrix

| Baseline Dimension | Normal Steady-State Example | High-Signal Anomaly Trigger |
| :--- | :--- | :--- |
| **1. Passive Asset Set** | Fixed list of known `(MAC, IP, VLAN)` tuples | Any **new MAC or IP** appearing on Level 1/2 VLAN (e.g., contractor laptop plugged into panel switch) |
| **2. Peer Communication Graph** | `HMI-01 -> PLC-01..06 (502/TCP)` only | `Historian -> PLC-01 (502/TCP)` or `PLC-01 -> PLC-05` unexpected lateral connection |
| **3. Allowed Protocol & Function Codes** | `HMI-01`: `FC 03` (99%), `FC 06` (1% operator setpoints) | Sudden burst of `FC 05/06/16` writes, `FC 90` UMAS, or `SMB`/`RDP` inside Level 1 |
| **4. Polling Periodicity & Volume** | Steady `1 pkt/sec` ± 5% jitter | Sudden `50×` packet rate spike (scanning/flooding) or complete polling silence (comms loss) |
| **5. Maintenance Schedule Context** | EWS downloads strictly Tuesday `08:00–12:00` local with ticket | EWS→PLC session at Sunday `03:15 AM` with zero active MoC ticket |

---

## 3. Operational Tuning & Reducing False Positives

- **Capture a Full Operational Cycle Before Alerting:** Run passive baselining across at least **14–30 days** covering normal production, batch changeovers, weekend idle states, and one planned maintenance window so legitimate periodic tasks (monthly backups, scheduled historian sync) are whitelisted cleanly.
- **Integrate Change Management (MoC):** Feed active maintenance ticket windows into the SOC triage dashboard so planned EWS downloads are immediately verified against authorized tickets rather than causing alert fatigue.

---

## 4. References

- NIST SP 800-82 Rev. 3 (Anomaly Detection & Continuous Monitoring) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- Practice computing a passive baseline and catching injected anomalies on synthetic traffic in [OT-LAB-06](/ot-ics/labs/ot-lab-06-monitoring-detection/).
