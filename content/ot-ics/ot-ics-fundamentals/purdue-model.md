---
title: "Purdue Enterprise Reference Architecture Model"
linkTitle: "01. Purdue Model"
weight: 10
description: "Introduction to OT/ICS, Purdue Model Levels 0–5 and Level 3.5 IT/OT DMZ, industrial network communication boundaries, and modern reference-architecture caveats."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "purdue-model"
  - "architecture"
  - "dmz"
---

## Learning Objectives

- Define **Operational Technology (OT)** and **Industrial Control Systems (ICS)** and distinguish them from enterprise IT systems.
- Map industrial assets and communication flows across **Purdue Levels 0 through 5**, including the **Level 3.5 IT/OT DMZ**.
- Explain why the Purdue Model is a **reference architecture**—not a literal blueprint of every modern cloud-connected or IIoT facility.

---

## 1. Introduction to OT & ICS

**Operational Technology (OT)** encompasses hardware and software that directly monitors and controls physical devices, processes, and infrastructure (power generation, water treatment, oil refining, discrete manufacturing, HVAC). **Industrial Control Systems (ICS)**—including PLCs, RTUs, DCS, SCADA, HMIs, and Safety Instrumented Systems (SIS)—translate physical sensor signals (pressure, flow, temperature, voltage) into deterministic real-time actuation commands.

---

## 2. The Purdue Model Architecture (Levels 0–5 + Level 3.5 DMZ)

Originally developed at Purdue University in the 1990s for Computer Integrated Manufacturing (CIM) and adopted by **ISA-99 / IEC 62443** as a cybersecurity reference framework, the Purdue Model organizes plant functions into hierarchical trust tiers:

```mermaid
flowchart TB
    L5["Level 5: Enterprise Network<br/>Corporate LAN · Internet · ERP · Cloud Analytics"]
    L4["Level 4: Enterprise Business Logistics<br/>Email · Active Directory · Plant Scheduling · ERP Clients"]
    DMZ["Level 3.5: Industrial DMZ (IDMZ)<br/>Jump Hosts · Historian Mirror · Patch/AV Proxy · Remote Access Broker"]
    L3["Level 3: Site Operations & Control<br/>Primary Historian · Engineering Workstations · OT AD · Batch/MES"]
    L2["Level 2: Area Supervisory Control<br/>SCADA Servers · Operator HMIs · Alarm Consoles"]
    L1["Level 1: Basic Control<br/>PLCs · RTUs · DCS Controllers · IEDs"]
    L0["Level 0: Physical Process<br/>Sensors · Actuators · Valves · Pumps · Drives"]
    SIS["Independent Safety Zone (SIS)<br/>Dedicated Safety PLCs · Hardwired Interlocks (IEC 61511)"]

    L5 <--> L4
    L4 <-->|"Strict Firewall Rules"| DMZ
    DMZ <-->|"Strict Firewall Rules (No Direct L4->L3 Bypass)"| L3
    L3 <--> L2
    L2 <--> L1
    L1 <--> L0
    SIS <-. "Physically / Logically Isolated Safety Boundary" .-> L0
```

| Level | Function | Typical Assets | Security Boundary Rule |
| :--- | :--- | :--- | :--- |
| **Level 5 / 4** | Enterprise IT & Business Systems | Corporate endpoints, ERP, internet gateways | Untrusted from OT perspective; **zero direct routing** to Levels 0–2 |
| **Level 3.5** | Industrial DMZ (IDMZ) | Jump hosts, historian replica, WSUS/AV relay, file-transfer kiosk | Terminates all IT↔OT sessions; inspects and proxies approved data flows |
| **Level 3** | Site Manufacturing Operations | Site historian, EWS, MES, OT patch server, passive monitoring collector | Segregated from Enterprise AD; strictly controlled administrative access |
| **Level 2** | Supervisory Control | Local HMIs, SCADA servers, engineering consoles | Communicates downward to Level 1 via allowlisted industrial protocols |
| **Level 1** | Basic Process Control | PLCs, RTUs, DCS controllers, VFDs | Deterministic real-time control; minimal open ports; keyswitch protection |
| **Level 0** | Physical Process | Temperature/pressure sensors, motors, valves | Direct physical actuation; safety instrumented layer isolated |

---

## 3. Important Caveat: Reference Model, Not Universal Reality

Modern industrial environments frequently depart from strict textbook Purdue hierarchies:
- **IIoT & Direct-to-Cloud Sensors:** Cellular/LoRaWAN/MQTT edge telemetry devices sometimes bypass Levels 2–3 to send vibration or predictive-maintenance metrics directly to cloud platforms.
- **Distributed Wide-Area SCADA (Electric/Water/Pipeline):** Geographically dispersed RTUs communicate over private microwave, cellular VPN, or leased WAN links rather than a single plant LAN.
- **Legacy Flat Networks:** Many brownfield facilities still run Levels 1, 2, and 3 on one flat `/16` subnet—requiring incremental migration toward [IEC 62443 Zones and Conduits](/ot-ics/ot-ics-fundamentals/zones-and-conduits/).

---

## 4. Common Mistakes, Defensive Recommendations & Safety

- **Common Mistake:** Allowing a "temporary" firewall rule directly from Level 4 (IT) to Level 2 (SCADA/HMI) bypassing the Level 3.5 DMZ—creating a direct ransomware/lateral-movement highway.
- **Defensive Recommendation:** Use Purdue as a **baseline taxonomy** during asset discovery, then implement actual firewall segmentation around **IEC 62443 Zones & Conduits** based on risk and functional dependency.
- **Operational Safety Consideration:** Never insert inline firewalls or break existing flat OT subnets without validating fail-open/fail-closed behavior, deterministic latency budgets, and PLC heartbeat timeouts during a planned maintenance outage.

---

## 5. References

- NIST SP 800-82 Rev. 3 (*Guide to Operational Technology (OT) Security*, Sept 2023) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA ICS Recommended Practices — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
- Practice mapping a fictional plant in [OT-LAB-01: Purdue Architecture](/ot-ics/labs/ot-lab-01-purdue-architecture/).
