---
title: "MITRE ATT&CK for ICS"
linkTitle: "01. MITRE ATT&CK for ICS"
weight: 10
description: "Structured guide to MITRE ATT&CK for ICS: purpose, scope, 12 tactics, techniques, industrial assets, practical threat modeling and detection mapping, limitations, and assessment workflow."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "mitre-attack-ics"
  - "threat-modeling"
  - "detection"
---

## 1. Purpose

**MITRE ATT&CK for ICS** is a globally accessible, community-maintained knowledge base of adversary **Tactics, Techniques, and Procedures (TTPs)** specifically observed in real-world intrusions targeting Industrial Control Systems (such as Stuxnet, Ukraine 2015/2016/2022 power grid attacks, TRITON/Trisis, and PIPEDREAM/INCONTROLLER). It provides a common language linking OT threat intelligence, threat modeling, and passive detection engineering.

*(Normative Status: Informative knowledge framework—not a regulatory compliance standard.)*

## 2. Scope

Covers adversary operations across **Purdue Levels 0, 1, and 2** (plus Level 3 transitions) across electric, water, manufacturing, oil & gas, and building automation sectors—complementing MITRE ATT&CK for Enterprise (which covers IT/Level 4–5 initial intrusion).

## 3. Main Concepts

- **12 ICS Tactics:** `Initial Access`, `Execution`, `Persistence`, `Privilege Escalation`, `Evasion`, `Discovery`, `Lateral Movement`, `Collection`, `Command and Control`, `Inhibit Response Function`, `Impair Process Control`, and `Impact`.
  - Notice the two uniquely industrial tactics: **`Inhibit Response Function`** (e.g., `T0878 Alarm Suppression`, `T0800 Activate Firmware Update Mode`, `T0881 Service Stop`) and **`Impair Process Control`** (e.g., `T0855 Unauthorized Command Message`, `T0836 Modify Parameter`, `T0831 Manipulation of Control`).
- **ICS Assets:** Standardized asset taxonomy (`PLC`, `RTU`, `HMI`, `Engineering Workstation`, `Safety Instrumented System`, `Historian`, `Jump Host`, `Field I/O`) mapping which techniques target which devices.
- **Data Sources & Mitigations:** Maps every technique to concrete defensive telemetry (`Network Traffic`, `Operational Databases`, `Application Log`) and mitigations (`M0930 Network Segmentation`, `M0804 Human User Authentication`).

## 4. Practical Application

- **Threat Modeling:** Map realistic end-to-end attack paths from Enterprise phishing (`T1566`) → Pivot via remote access (`T0886`) → EWS compromise → Program Download (`T0843`) / Unauthorized Command Message (`T0855`) → Loss of Safety (`T0880`).
- **Detection Coverage Mapping:** Score passive Zeek/Suricata rules and SIEM alerts against ATT&CK for ICS techniques to uncover blind spots.

## 5. Limitations

- Catalogs *documented* adversary behaviors rather than quantifying physical safety consequence or likelihood directly—must be paired with engineering risk methods (IEC 62443 / Cyber-PHA / TARA).
- Does not prescribe governance policies or compliance audit criteria.

## 6. Example Assessment Workflow

1. Select a critical industrial process (e.g., Water Treatment Chlorine Dosing PLC + HMI).
2. Identify relevant ICS Assets (`Engineering Workstation`, `HMI`, `PLC`, `SIS`).
3. Enumerate applicable ATT&CK for ICS techniques (`T0886`, `T0855`, `T0843`, `T0878`, `T0836`).
4. Map existing preventive controls (keyswitch `RUN`, cell firewall) and passive detections (Suricata Modbus write rule).
5. Prioritize uncovered high-impact techniques into your engineering remediation backlog (practiced in [OT-LAB-05](/ot-ics/labs/ot-lab-05-threat-modeling/)).

## References

- MITRE ATT&CK for ICS Matrix — [https://attack.mitre.org/matrices/ics/](https://attack.mitre.org/matrices/ics/)
- MITRE ATT&CK for ICS Assets — [https://attack.mitre.org/assets/](https://attack.mitre.org/assets/)
- Verification date: `2026-12-09`.
