---
title: "PLC & RTU Security"
linkTitle: "03. PLC & RTU Security"
weight: 30
description: "Controller architecture, engineering workstation hardening, ladder logic hygiene, vendor-specific security for Siemens S7, Allen-Bradley Logix, Schneider Modicon, and Mitsubishi MELSEC, plus safe firmware analysis fundamentals."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "plc"
  - "rtu"
  - "siemens-s7"
  - "allen-bradley"
  - "modicon"
  - "melsec"
---

## Overview

Programmable Logic Controllers (**PLCs**) and Remote Terminal Units (**RTUs**) form the direct bridge between digital commands and physical actuators—valves, pumps, breakers, and motors. Securing Level 1 controllers requires understanding the deterministic **PLC scan cycle**, securing **Engineering Workstations (EWS)** and project files, enforcing physical keyswitch and access-level controls, and verifying firmware and logic integrity through disciplined change management.

> **Safety Boundary:** All guides and exercises in this section focus strictly on defensive engineering, architecture hardening, and synthetic/simulated project review. Never modify logic, flash firmware, or bypass interlocks on live production controllers.

---

## Modules & Lab

| Weight | Module | Focus |
| :--- | :--- | :--- |
| **10** | [PLC & RTU Architecture, Logic & Engineering Security](/ot-ics/plc-rtu-security/plc-architecture/) | Scan cycle, ladder logic & I/O basics, EWS isolation, project backups, change management |
| **20** | [Siemens S7 Security](/ot-ics/plc-rtu-security/siemens-s7/) | S7-300/400 vs. S7-1200/1500, S7comm vs. S7commPlus, Access Levels, TIA Portal protection |
| **30** | [Allen-Bradley Logix Security](/ot-ics/plc-rtu-security/allen-bradley-logix/) | ControlLogix/CompactLogix, keyswitch (`RUN`/`REM`/`PROG`), CIP Security, Studio 5000 |
| **40** | [Schneider Electric Modicon Security](/ot-ics/plc-rtu-security/schneider-modicon/) | Modicon M340/M580, EcoStruxure Control Expert, Modbus/UMAS controls, IPsec & signed firmware |
| **50** | [Mitsubishi MELSEC Security](/ot-ics/plc-rtu-security/mitsubishi-melsec/) | MELSEC iQ-R/iQ-F/Q, SLMP/MC Protocol controls, IP filtering, GX Works3 protection |
| **60** | [Controller Firmware & Configuration Integrity](/ot-ics/plc-rtu-security/firmware-analysis/) | Legal/synthetic firmware verification, SHA-256 provenance, SBOMs, static inspection fundamentals |
| **Lab** | [OT-LAB-03: PLC Security Fundamentals](/ot-ics/labs/ot-lab-03-plc-security/) | Review simulated ladder logic, unsafe EWS practices, and controller hardening checklists |
