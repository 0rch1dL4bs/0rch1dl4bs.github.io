---
title: "OT / ICS Security"
weight: 50
chapter: false
icon: "industry"
description: "OrchidLabs OT/ICS Security Learning Hub covering Purdue/ISA-95/IEC 62443 architecture, seven industrial protocols, PLC/RTU and SCADA/HMI hardening, OT threat modeling, passive network monitoring, and isolated hands-on labs."
---

Welcome to the **OrchidLabs OT / ICS Security Learning Hub** — a structured, engineering-grounded curriculum for industrial cybersecurity practitioners, OT network architects, control-system defenders, and SOC analysts transitioning into Operational Technology (**OT**) and Industrial Control Systems (**ICS**).

In industrial environments—power grids, water treatment facilities, chemical plants, and manufacturing lines—cybersecurity directly intersects **physical safety, environmental protection, and continuous availability**. Unlike enterprise IT security, defensive decisions in OT must never endanger personnel or destabilize physical processes. Approximately **70–80% of this curriculum** centers on practical architecture reviews, passive packet dissection, hardening checklists, threat modeling, and isolated simulated laboratories.

> **Mandatory Industrial Safety Policy:** All exercises, PCAP captures, and controller reviews in this hub use **fictional facilities, simulated logic, and synthetic network traffic inside isolated lab environments**. Never run active port scanners, vulnerability scanners, packet injectors, or unauthorized logic changes against production OT/ICS networks or Safety Instrumented Systems (SIS).

---

## Learning Architecture (Industrial Engineering → Protocols → Hardening & Passive Defense)

```mermaid
flowchart TD
    S1["01. OT/ICS Fundamentals<br/>Purdue Model · ISA-95 · Convergence · Safety vs. Security · Zones & Conduits"]
    S2["02. Industrial Protocols<br/>Modbus/TCP · DNP3 · IEC 104 · PROFINET · EtherNet/IP · OPC UA · BACnet"]
    S3["03. PLC & RTU Security<br/>Architecture · Siemens S7 · Allen-Bradley · Modicon · MELSEC · Firmware"]
    S4["04. SCADA & HMI Security<br/>SCADA/HMI · Historians · Alarms · Secure Remote Access · Hardening Checklists"]
    S5["05. Threat Modeling & Standards<br/>MITRE ATT&CK for ICS · IEC 62443 · NIST SP 800-82 · TARA · OT Risk"]
    S6["06. Monitoring & Detection<br/>Passive Visibility · Wireshark · Zeek · Suricata · Baselines · OT SIEM"]
    LABS["07. Hands-On OT/ICS Labs (OT-LAB-01 to 06)<br/>Isolated & Simulated Practical Workshops"]

    S1 --> S2
    S1 --> S3
    S1 --> S4
    S2 --> S6
    S3 --> S5
    S4 --> S5
    S5 --> LABS
    S6 --> LABS
```

---

## Study Areas & Dedicated Laboratories

| # | Section | Core Scope & Industrial Domains | Linked Lab | Level |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [OT/ICS Fundamentals](/ot-ics/ot-ics-fundamentals/) | Purdue Model, ISA-95, IT/OT convergence, Safety vs. Security & SIS, passive asset inventory, IEC 62443 zones & conduits | [OT-LAB-01: Purdue Architecture & Segmentation](/ot-ics/labs/ot-lab-01-purdue-architecture/) | Beginner |
| **02** | [Industrial Protocols](/ot-ics/industrial-protocols/) | Deep 10-part protocol guides for **Modbus/TCP, DNP3, IEC 60870-5-104, PROFINET, EtherNet/IP, OPC UA, and BACnet** | [OT-LAB-02: Industrial Protocol Analysis](/ot-ics/labs/ot-lab-02-protocol-analysis/) | Beginner → Intermediate |
| **03** | [PLC & RTU Security](/ot-ics/plc-rtu-security/) | PLC/RTU scan cycle, ladder logic hygiene, **Siemens S7, Allen-Bradley Logix, Schneider Modicon, Mitsubishi MELSEC**, and firmware integrity | [OT-LAB-03: PLC Security Fundamentals](/ot-ics/labs/ot-lab-03-plc-security/) | Intermediate |
| **04** | [SCADA & HMI Security](/ot-ics/scada-hmi-security/) | SCADA/HMI architecture, historian DMZ replication, alarm security, jump-host VPN remote access, and 10-domain hardening checklists | [OT-LAB-04: SCADA/HMI Security Assessment](/ot-ics/labs/ot-lab-04-scada-hardening/) | Intermediate |
| **05** | [Threat Modeling & Standards](/ot-ics/threat-modeling-standards/) | **MITRE ATT&CK for ICS, IEC 62443, NIST SP 800-82 Rev. 3, TARA**, and safety-aware OT risk assessment | [OT-LAB-05: OT Threat Modeling Workshop](/ot-ics/labs/ot-lab-05-threat-modeling/) | Intermediate → Advanced |
| **06** | [Monitoring & Detection](/ot-ics/monitoring-detection/) | Passive TAP/SPAN visibility, Wireshark, Zeek, Suricata, OT baselines, anomaly detection, and OT SIEM use cases | [OT-LAB-06: OT Monitoring & Detection](/ot-ics/labs/ot-lab-06-monitoring-detection/) | Intermediate |
| **07** | [Hands-On OT/ICS Labs](/ot-ics/labs/) | Six isolated, synthetic-traffic practical workshops (OT-LAB-01 through OT-LAB-06) with full safety warnings & validation checklists | Labs 01–06 | Beginner → Advanced |

---

## Consolidated Learning Materials

- **OT Network Architecture & Segmentation Guides:** [Purdue Model](/ot-ics/ot-ics-fundamentals/purdue-model/) · [Zones & Conduits (Insecure vs. Recommended)](/ot-ics/ot-ics-fundamentals/zones-and-conduits/) · [Secure Remote Access](/ot-ics/scada-hmi-security/remote-access-security/)
- **Protocol Dissection & Analysis:** [Industrial Protocols (7 Guides)](/ot-ics/industrial-protocols/) · [Wireshark Passive Analysis](/ot-ics/monitoring-detection/wireshark-analysis/) · [OT-LAB-02](/ot-ics/labs/ot-lab-02-protocol-analysis/)
- **PLC Programming & Security Exercises:** [PLC Architecture & Control Logic Hygiene](/ot-ics/plc-rtu-security/plc-architecture/) · [OT-LAB-03](/ot-ics/labs/ot-lab-03-plc-security/)
- **SCADA Hardening Checklists:** [10-Domain SCADA Hardening Checklists](/ot-ics/scada-hmi-security/scada-hardening/) · [OT-LAB-04](/ot-ics/labs/ot-lab-04-scada-hardening/)
- **Threat Modeling Workshops:** [OT Risk & Cyber-PHA Assessment](/ot-ics/threat-modeling-standards/ot-risk-assessment/) · [OT-LAB-05](/ot-ics/labs/ot-lab-05-threat-modeling/)

---

*OrchidLabs — Technical Knowledge Base. All OT/ICS materials prioritize operational safety, passive monitoring, and isolated lab execution.*
