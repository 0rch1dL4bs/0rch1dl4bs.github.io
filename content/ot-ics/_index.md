---
title: "OT / ICS Cybersecurity Basics"
linkTitle: "OT/ICS"
weight: 50
description: "Beginner-friendly introduction to Operational Technology (OT), Industrial Control Systems (ICS), IT vs. OT priorities, the Purdue Model, industrial architectures, risks, basic defenses, and IEC 62443."
level: "Basic"
tags:
  - ot
  - ics
  - scada
  - purdue-model
  - iec-62443
  - basics
---

## Overview

Modern society depends on physical processes controlled by computers: generating electricity, treating drinking water, controlling factory assembly lines, and regulating temperature in hospitals and cold-storage facilities. The hardware and software that monitor and control these physical processes belong to **Operational Technology (OT)** and **Industrial Control Systems (ICS)**.

Securing industrial environments requires a different mindset from securing office laptops or web servers. In an industrial plant, **human safety and physical reliability come first**, equipment often runs for 15 to 25 years, and an unplanned reboot can halt production or create a physical hazard.

This domain introduces OT/ICS cybersecurity from the ground up in plain language. Every module stays strictly at a **Basic** conceptual and architectural level—focusing on how industrial environments are organized, why they are uniquely challenging to defend, and which foundational security controls reduce risk safely.

---

## Learning Modules

Follow the modules in order from Module 1 through Module 8:

| # | Module | Focus Area | Level |
|---|--------|------------|-------|
| 1 | [Introduction to OT and ICS](/ot-ics/01-introduction-to-ot-and-ics/) | What OT and ICS are, critical infrastructure examples, and cyber-physical impact | Basic |
| 2 | [IT vs. OT](/ot-ics/02-it-versus-ot/) | CIA vs. Safety-Availability-Integrity-Confidentiality, lifecycles, patching, and real-time constraints | Basic |
| 3 | [Purdue Model Fundamentals](/ot-ics/03-purdue-model-fundamentals/) | Purdue Enterprise Reference Architecture Levels 0–5 and the Level 3.5 Industrial DMZ | Basic |
| 4 | [PLC, RTU, and SCADA Concepts](/ot-ics/04-plc-rtu-and-scada-concepts/) | Plain-language roles of sensors, actuators, PLCs, RTUs, HMIs, SCADA servers, and historians | Basic |
| 5 | [Industrial Network Fundamentals](/ot-ics/05-industrial-network-fundamentals/) | How OT networks differ from office LANs, serial-to-Ethernet evolution, and Modbus, DNP3, and OPC UA concepts | Basic |
| 6 | [Industrial Cybersecurity Risks](/ot-ics/06-industrial-cybersecurity-risks/) | IT/OT convergence, remote vendor access, legacy systems, removable media, phishing pivots, and safety risks | Basic |
| 7 | [Basic Segmentation and Defense Principles](/ot-ics/07-basic-segmentation-and-defense-principles/) | Asset inventory, Industrial DMZ, MFA jump hosts, passive monitoring, offline backups, and change management | Basic |
| 8 | [Introduction to IEC 62443](/ot-ics/08-introduction-to-iec-62443/) | IEC 62443's four groups, Zones and Conduits, Security Levels (SL 1–4), and NIST SP 800-82 Rev. 3 | Basic |

---

## Scope and Prerequisites

- **Target Audience:** IT beginners, networking students, aspiring cybersecurity analysts, and engineers looking for a clear conceptual foundation in industrial security.
- **Helpful Background:** Basic familiarity with computer networks (IP addresses, switches, firewalls) and foundational security ideas (such as the CIA Triad). Review the [Networking](/networking/) and [Cybersecurity](/cybersecurity/) sections anytime if you want a refresher.
- **Intentionally Basic Scope:** This track focuses on architecture, vocabulary, risk awareness, and safe defensive principles. It intentionally stays conceptual and omits advanced offensive topics, low-level packet analysis, intrusion-detection rule writing, and industrial controller programming.

---

## Authoritative Reference Frameworks

Throughout this domain, concepts align with widely recognized public guidance:

- [NIST SP 800-82 Rev. 3 — Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- [CISA Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems)
- [ISA/IEC 62443 Series of Standards Overview](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)

Ready to begin? Start with [Module 1: Introduction to OT and ICS](/ot-ics/01-introduction-to-ot-and-ics/).
