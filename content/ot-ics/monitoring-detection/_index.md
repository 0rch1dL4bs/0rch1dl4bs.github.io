---
title: "Monitoring & Detection"
linkTitle: "06. Monitoring & Detection"
weight: 60
description: "Passive OT network visibility, Wireshark industrial dissection, Zeek ICS protocol logging, Suricata OT IDS rules, baseline anomaly detection, and OT-specific SIEM use cases."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "monitoring"
  - "zeek"
  - "suricata"
  - "wireshark"
  - "siem"
---

## Overview

You cannot defend industrial assets you cannot see—and in OT environments, **passive network monitoring** is the gold standard for visibility. By mirroring traffic via hardware **network TAPs** or switch **SPAN** ports into dedicated passive sensors running **Zeek**, **Suricata**, and **Wireshark/tcpdump**, defenders gain deep protocol visibility, continuous asset discovery, and behavioral anomaly detection with **zero risk of disrupting real-time control loops**.

---

## Modules & Lab

| Weight | Module | Focus |
| :--- | :--- | :--- |
| **10** | [Passive OT Network Monitoring Architecture](/ot-ics/monitoring-detection/ot-network-monitoring/) | Hardware TAPs vs. SPAN ports, out-of-band management, sensor placement, zero-active-scan discipline |
| **20** | [Wireshark & tcpdump Industrial Traffic Analysis](/ot-ics/monitoring-detection/wireshark-analysis/) | Safe capture workflows, protocol display filters, endpoint/conversation triage |
| **30** | [Zeek for OT/ICS Protocol Inspection](/ot-ics/monitoring-detection/zeek/) | `conn.log`, `modbus.log`, `dnp3.log`, CISA ICSNPP packages, passive asset discovery |
| **40** | [Suricata for OT Detection Engineering](/ot-ics/monitoring-detection/suricata/) | App-layer ICS parsers, concrete defensive rules for unauthorized writes, new EWS, and unexpected protocols |
| **50** | [OT Baselines & Behavioral Anomaly Detection](/ot-ics/monitoring-detection/anomaly-detection/) | Establishing deterministic OT communication matrices, polling periodicity, and baseline drift |
| **60** | [OT-Specific SIEM Use Cases & Incident Response](/ot-ics/monitoring-detection/ot-siem-use-cases/) | Six high-signal OT SIEM detections, alert triage with plant engineers, and safe OT incident containment |
| **Lab** | [OT-LAB-06: OT Monitoring & Detection](/ot-ics/labs/ot-lab-06-monitoring-detection/) | Analyze synthetic industrial PCAPs, establish baselines, and write Suricata/Zeek detection rules |
