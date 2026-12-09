---
title: "OT Asset Risk Assessment & Safety-Cyber Integration (Cyber-PHA)"
linkTitle: "05. OT Risk & Cyber-PHA"
weight: 50
description: "Consequence-driven OT asset risk assessment integrating cybersecurity threat scenarios with industrial process safety (HAZOP, LOPA, Cyber-PHA), attack paths, and risk treatment planning."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "risk-assessment"
  - "cyber-pha"
  - "safety"
  - "threat-modeling"
---

## Learning Objectives

- Perform a **consequence-driven OT asset risk assessment** grounded in physical engineering outcomes rather than raw IT CVSS scores.
- Integrate cybersecurity threat scenarios with existing **Process Hazard Analysis (PHA / HAZOP / LOPA)** to evaluate **safety–cybersecurity interactions**.
- Build prioritized attack paths and a practical **Risk Treatment Plan** (mitigate, isolate, monitor, or formally accept with compensating controls).

---

## 1. Consequence-Driven OT Risk & Cyber-PHA

Traditional Process Safety Management already identifies every credible physical catastrophe inside a facility using **HAZOP** (Hazard and Operability Study) and **LOPA** (Layer of Protection Analysis). A **Cyber-PHA** (and methodologies like INL's **Consequence-Driven Cyber-Informed Engineering — CCE**) asks one disciplined question for every existing HAZOP hazard node:

> *"Could a cyber adversary intentionally initiate this exact physical hazard—AND simultaneously defeat the digital Independent Protection Layers (IPLs) meant to stop it?"*

```mermaid
flowchart LR
    HAZ["1. Identify Crown-Jewel Physical Hazards<br/>(From HAZOP / P&IDs: Overpressure · Overdosing · Outage)"] --> DEP["2. Map Digital Dependencies & Trust Boundaries<br/>(PLCs · HMIs · EWS · Remote Access · SIS)"]
    DEP --> PATH["3. Construct Credible Attack Paths<br/>(MITRE ATT&CK for ICS + Zones/Conduits)"]
    PATH --> SAFE["4. Evaluate Safety & Non-Digital Barriers<br/>(Does an Independent SIS or Mechanical Relief Valve Hold?)"]
    SAFE --> TREAT["5. Prioritize Risk Treatment<br/>(Engineering Controls -> Segmentation -> Passive Detection)"]
```

### Why Independent Mechanical / SIS Safeguards Change Risk Ranking
- If a compromised BPCS pump controller can over-pressurize a vessel, **but** an independent physical spring-loaded relief valve safely vents excess pressure, physical safety risk is dramatically bounded (economic/availability risk remains).
- Conversely, if a shared/misconfigured SIS can be reached over the same network as the BPCS—or if **no non-digital safeguard** prevents chemical overdosing—that asset immediately becomes a **Critical Priority 1** remediation target!

---

## 2. Practical OT Risk Treatment Hierarchy

1. **Engineering Out Risk (Highest Assurance):** Physical mechanical interlocks, hardware flow limiters, hardwired emergency stops, physical PLC keyswitches in `RUN`, physically isolated SIS.
2. **Architectural Containment:** IEC 62443 cell segmentation, Level 3.5 IDMZ jump host & dual-historian, decoupling OT AD from IT AD.
3. **Host & Protocol Hardening:** Application allowlisting, OPC UA `SignAndEncrypt`, CIP Security, Modicon/MELSEC controller IP ACLs, verified offline 3-2-1-1 backups.
4. **Passive Visibility & Detection:** Hardware TAPs + Zeek/Suricata baselines + OT SIEM alerting + practiced manual-operation / "island mode" incident playbooks.

---

## 3. References

- Idaho National Laboratory (INL): Consequence-Driven Cyber-Informed Engineering (CCE) — [https://inl.gov/cce/](https://inl.gov/cce/)
- CISA: Critical Infrastructure Cyber-Informed Engineering — [https://www.cisa.gov/topics/industrial-control-systems](https://www.cisa.gov/topics/industrial-control-systems)
- Practice running a full threat modeling workshop in [OT-LAB-05: OT Threat Modeling Workshop](/ot-ics/labs/ot-lab-05-threat-modeling/).
