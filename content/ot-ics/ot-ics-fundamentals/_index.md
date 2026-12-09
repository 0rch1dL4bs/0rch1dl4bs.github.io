---
title: "OT/ICS Fundamentals"
linkTitle: "01. OT/ICS Fundamentals"
weight: 10
description: "Core industrial cybersecurity foundations: Purdue Model, ISA-95, IT/OT convergence, safety versus security and SIS, passive OT asset inventory, and IEC 62443 zones and conduits."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "purdue-model"
  - "isa-95"
  - "iec-62443"
  - "safety"
---

## Overview

Effective OT security begins with respect for **physics, engineering determinism, and operational safety**. Applying standard enterprise IT playbooks (such as automated rebooting after Patch Tuesday or running aggressive vulnerability scanners on subnets) directly to industrial control networks can trip turbines, halt manufacturing lines, or impair safety monitoring. This study area builds the architectural and risk-governance foundations shared by control engineers and OT security specialists.

---

## Learning Objectives

1. Map industrial control hierarchies using the **Purdue Model** and **ISA-95**, understanding where modern IIoT and cloud connectivity diverge from classic strict layering.
2. Contrast IT (**CIA**) vs. OT (**Safety → Availability → Integrity → Confidentiality**) security priorities and explain the strict independence of **Safety Instrumented Systems (SIS)**.
3. Build a passive, risk-classified **OT Asset Inventory** and segment networks cleanly using **IEC 62443 Zones, Conduits, and Level 3.5 IT/OT DMZs**.

---

## Modules & Lab

| Weight | Module | Focus |
| :--- | :--- | :--- |
| **10** | [Purdue Enterprise Reference Architecture](/ot-ics/ot-ics-fundamentals/purdue-model/) | Levels 0–5, Level 3.5 DMZ, industrial network topology, and reference-model caveats |
| **20** | [ISA-95 & OT Governance](/ot-ics/ot-ics-fundamentals/isa-95/) | ISA-95 enterprise-control integration, relationship to Purdue, governance & risk management |
| **30** | [IT/OT Convergence](/ot-ics/ot-ics-fundamentals/it-ot-convergence/) | Drivers of convergence, legacy dependencies, IT vs. OT operational differences |
| **40** | [Safety vs. Security & SIS Fundamentals](/ot-ics/ot-ics-fundamentals/safety-vs-security/) | Functional safety (IEC 61511 / SIL), SIS independence, Availability/Integrity/Confidentiality |
| **50** | [OT Asset Inventory & Classification](/ot-ics/ot-ics-fundamentals/asset-inventory/) | Passive inventory collection, criticality tiers, firmware/lifecycle tracking |
| **60** | [Zones, Conduits & Segmentation Architecture](/ot-ics/ot-ics-fundamentals/zones-and-conduits/) | IEC 62443 zones/conduits + insecure vs. recommended IT/OT DMZ reference architectures |
| **Lab** | [OT-LAB-01: Purdue Architecture & Segmentation](/ot-ics/labs/ot-lab-01-purdue-architecture/) | Hands-on network segmentation & asset inventory workshop for a fictional plant |
