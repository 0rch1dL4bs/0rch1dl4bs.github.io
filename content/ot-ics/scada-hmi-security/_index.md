---
title: "SCADA & HMI Security"
linkTitle: "04. SCADA & HMI Security"
weight: 40
description: "Securing Level 2–3.5 industrial supervisory infrastructure: SCADA & HMI architecture, DMZ historian replication, alarm management security, jump-host VPN remote access, and 10-domain SCADA hardening checklists."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "scada"
  - "hmi"
  - "historian"
  - "remote-access"
  - "hardening"
---

## Overview

Supervisory Control and Data Acquisition (**SCADA**) servers, Human-Machine Interfaces (**HMIs**), and **Data Historians** sit at the operational nerve center of industrial facilities (Purdue Levels 2–3.5). Because they typically run Windows or Linux operating systems with rich network connectivity to both field controllers and enterprise reporting tools, compromised SCADA/HMI or remote-access servers are among the most common pivot points in major ICS intrusions.

---

## Modules & Lab

| Weight | Module | Focus |
| :--- | :--- | :--- |
| **10** | [SCADA, HMI & Engineering Workstation Architecture](/ot-ics/scada-hmi-security/scada-architecture/) | Supervisory topologies, HMI kiosk hardening, segmentation, and OT backup/DR |
| **20** | [Historian Security & IT/OT Data Exchange](/ot-ics/scada-hmi-security/historian-security/) | Dual-historian DMZ mirror, unidirectional gateways (data diodes), preventing direct IT-to-OT queries |
| **30** | [Alarm Management & Operator Integrity](/ot-ics/scada-hmi-security/alarm-management/) | ISA-18.2 alarm rationalization, preventing alarm suppression/flooding, operator situational awareness |
| **40** | [Secure OT Remote Access Architecture](/ot-ics/scada-hmi-security/remote-access-security/) | VPN + MFA + Level 3.5 Jump Host/Bastion + session recording + time-bound vendor access governance |
| **50** | [SCADA Hardening Checklists (10 Domains)](/ot-ics/scada-hmi-security/scada-hardening/) | Comprehensive hardening checklists with risks, verification procedures, expected secure states, and operational caveats |
| **Lab** | [OT-LAB-04: SCADA/HMI Security Assessment](/ot-ics/labs/ot-lab-04-scada-hardening/) | Audit a fictional SCADA architecture and apply the hardening checklist |
