---
title: "Hands-On OT/ICS Labs"
linkTitle: "07. Hands-On Labs"
weight: 70
description: "Six isolated, safety-first OT/ICS security laboratories (OT-LAB-01 through OT-LAB-06) covering Purdue segmentation, synthetic Modbus/TCP PCAP dissection, simulated PLC logic review, SCADA hardening, threat modeling, and Zeek/Suricata detection."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "labs"
  - "modbus"
  - "plc"
  - "scada"
  - "detection"
---

## Overview

Practical engineering exercises represent **70–80%** of the OrchidLabs OT/ICS Security Learning Hub. Every laboratory below follows our strict **13-section industrial lab standard**—including explicit **Safety Warnings**, isolated architecture diagrams, reproducible commands/scripts, expected outputs, validation checklists, and cleanup procedures.

> **Strict Lab Safety Guarantee:** Every lab runs exclusively on **fictional plant topologies, simulated controller logic, and locally generated synthetic PCAPs** (RFC 5737 / RFC 1918 lab ranges). Never execute packet tools, scripts, or configuration changes against live production OT networks.

---

## Lab Directory

| Lab ID | Lab Title | Study Area | Core Deliverable | Duration |
| :--- | :--- | :--- | :--- | :---: |
| **OT-LAB-01** | [Purdue Model & OT Network Architecture](/ot-ics/labs/ot-lab-01-purdue-architecture/) | 01. OT/ICS Fundamentals | Segmented reference architecture diagram + OT asset inventory | 60 min |
| **OT-LAB-02** | [Industrial Protocol Analysis (Synthetic Modbus/TCP)](/ot-ics/labs/ot-lab-02-protocol-analysis/) | 02. Industrial Protocols | Synthetic PCAP capture, `tcpdump`/Wireshark dissection & protocol observation report | 60 min |
| **OT-LAB-03** | [PLC Security Fundamentals (Simulated Logic)](/ot-ics/labs/ot-lab-03-plc-security/) | 03. PLC & RTU Security | Simulated ladder-logic review, SHA-256 project baseline & PLC security checklist | 60 min |
| **OT-LAB-04** | [SCADA/HMI Security Assessment](/ot-ics/labs/ot-lab-04-scada-hardening/) | 04. SCADA & HMI Security | Fictional SCADA architecture review, remote access audit & hardening plan | 60 min |
| **OT-LAB-05** | [OT Threat Modeling Workshop](/ot-ics/labs/ot-lab-05-threat-modeling/) | 05. Threat Modeling & Standards | ATT&CK-for-ICS threat scenarios, safety impact analysis & prioritized risk register | 75 min |
| **OT-LAB-06** | [OT Network Monitoring & Detection](/ot-ics/labs/ot-lab-06-monitoring-detection/) | 06. Monitoring & Detection | Passive baseline matrix, anomaly detection report & Suricata/Zeek detection rules | 60–75 min |
