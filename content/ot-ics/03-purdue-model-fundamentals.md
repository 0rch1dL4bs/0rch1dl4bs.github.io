---
title: "Purdue Model Fundamentals"
linkTitle: "03. Purdue Model Fundamentals"
weight: 30
description: "Learn how the Purdue Enterprise Reference Architecture organizes enterprise IT and industrial OT systems into Levels 0 through 5 with a Level 3.5 Industrial DMZ."
level: "Basic"
tags:
  - purdue-model
  - pera
  - idmz
  - architecture
  - segmentation
  - basics
---

## Introduction

### What You Will Learn

- What the **Purdue Model** (formally the Purdue Enterprise Reference Architecture, or PERA) is and why industrial security teams use it as a shared blueprint.
- The role of every layer from **Level 0** (physical process) up through **Level 5** (enterprise network).
- Why **Level 3.5 — the Industrial DMZ (IDMZ)** — serves as the critical security boundary between corporate IT and plant OT.

### Why It Matters

When IT teams, plant engineers, and security analysts talk about an industrial site, everyone needs a common map. Without a structured model, networks tend to become "flat"—meaning an office laptop infected by a phishing email could directly reach a factory controller on the shop floor. The Purdue Model gives organizations a clear architectural hierarchy so systems with similar trust levels and physical criticality stay grouped together and properly separated.

### Prerequisites

- Completion of [Module 1: Introduction to OT and ICS](/ot-ics/01-introduction-to-ot-and-ics/) and [Module 2: IT vs. OT](/ot-ics/02-it-versus-ot/).
- Basic awareness of network concepts such as subnets and firewalls (see [Networking](/networking/)).

---

## Fundamentals

### Origins and Purpose of the Purdue Model

The Purdue Model was developed in the early 1990s at Purdue University to describe how manufacturing enterprises organize their control and business systems. Over time, cybersecurity practitioners and standards (including ISA-95 and ISA/IEC 62443) adopted it as a practical reference architecture for segmenting industrial networks.

The model divides a facility into two major zones separated by a buffer zone:

- **Enterprise Zone (Levels 4–5):** Corporate IT networks handling business operations, email, ERP systems, and internet connectivity.
- **Industrial DMZ (Level 3.5):** A strictly controlled intermediary zone where data is safely exchanged between IT and OT without allowing direct connections across the boundary.
- **Control / Manufacturing Zone (Levels 0–3):** The industrial OT environment where plant operations, supervisory control, automated controllers, and physical machinery live.

### The Golden Rule of Purdue Segmentation

In a well-architected Purdue network, **traffic never bypasses the Industrial DMZ**. Corporate systems in Level 4 or Level 5 must not communicate directly with controllers in Level 1 or field devices in Level 0. Instead, necessary business data (such as production totals or maintenance schedules) is staged in Level 3.5 so IT and OT interact only through tightly controlled, monitored services.

---

## Core Concepts

### Purdue Model Architecture Diagram (Levels 0–5 + Level 3.5 IDMZ)

```mermaid
flowchart TB
    subgraph ENT["Enterprise Zone (Corporate IT)"]
        L5["Level 5: Enterprise Network & Internet Edge (WAN, VPNs, Corporate Services)"]
        L4["Level 4: Business Planning & Logistics (ERP, Email, Office Workstations)"]
        L5 <--> L4
    end

    FW_IT{{"Outer Firewall (IT to IDMZ Policy)"}}

    subgraph DMZ["Level 3.5: Industrial DMZ (Security Boundary)"]
        L35["Shared Staging Services (Historian Mirror, Patch Repository, MFA Jump Host)"]
    end

    FW_OT{{"Inner Firewall (IDMZ to OT Policy)"}}

    subgraph OT["OT / Industrial Control Zone"]
        L3["Level 3: Site Operations & Control (Historians, Patch Staging, OT Domain Services)"]
        L2["Level 2: Area Supervisory Control (HMIs, SCADA Servers, Engineering Workstations)"]
        L1["Level 1: Basic Control (PLCs, RTUs, Safety Controllers)"]
        L0["Level 0: Physical Process (Sensors, Actuators, Valves, Motors, Pumps)"]
        L3 <--> L2
        L2 <--> L1
        L1 <--> L0
    end

    L4 <--> FW_IT
    FW_IT <--> L35
    L35 <--> FW_OT
    FW_OT <--> L3
```

### Breakdown of Each Purdue Level

| Level | Name | Primary Role | Typical Devices & Systems |
|-------|------|--------------|---------------------------|
| **Level 5** | Enterprise Network | Connects the organization to the internet, cloud services, and remote corporate sites | Perimeter routers, corporate VPN gateways, external firewalls, cloud interfaces |
| **Level 4** | Business Planning & Logistics | Runs day-to-day business operations, finance, email, and production scheduling | ERP servers, email servers, corporate file shares, office laptops and desktops |
| **Level 3.5** | Industrial DMZ (IDMZ) | Security buffer zone that terminates connections between IT and OT; eliminates direct IT-to-OT links | Replicated Data Historian, patch/antivirus update mirror, MFA jump hosts (bastions), remote access brokers |
| **Level 3** | Site Operations & Control | Coordinates plant-wide operations, reporting, scheduling, and OT infrastructure management | Primary Data Historian, Manufacturing Execution Systems (MES), OT directory/time servers, backup servers |
| **Level 2** | Area Supervisory Control | Allows human operators and engineers to monitor and supervise specific plant areas | Human-Machine Interfaces (HMIs), SCADA servers, alarm servers, Engineering Workstations (EWS) |
| **Level 1** | Basic Control | Executes automated real-time logic to sense and control physical equipment | Programmable Logic Controllers (PLCs), Remote Terminal Units (RTUs), Safety Instrumented Systems (SIS) |
| **Level 0** | Physical Process | The physical machinery and field instrumentation performing real-world work | Temperature/pressure sensors, flow meters, valves, pumps, motors, circuit breakers |

### Notes on Safety Systems and Modern Environments

- **Safety Instrumented Systems (SIS):** Dedicated safety controllers often sit logically alongside Level 1 and Level 0, engineered to independently shut down a hazardous process even if normal Level 1–2 control systems fail or are compromised.
- **Cloud and IIoT Evolution:** Modern factories sometimes connect Industrial Internet of Things (IIoT) sensors to cloud analytics. Even when cloud tools are introduced, the Purdue principle remains valuable: never let cloud or corporate endpoints talk straight to safety-critical Level 1 controllers—route telemetry through controlled gateways and DMZ boundaries.

---

## Practical Examples

### Exercise 1: Map Facility Assets to Purdue Levels

You are reviewing an inventory list for a beverage bottling plant. Assign each asset to its appropriate Purdue level (`Level 0`, `Level 1`, `Level 2`, `Level 3`, `Level 3.5`, or `Level 4`):

1. **Optical bottle-fill sensor** mounted directly on the bottling conveyor belt.
2. **Line 1 Programmable Logic Controller (PLC)** that triggers the filler valve when a bottle arrives.
3. **Touchscreen HMI panel** next to the bottling line showing live bottles-per-minute and fault alarms.
4. **Plant-wide Data Historian** archiving production trends from all five bottling lines.
5. **Read-only Historian Mirror** that business analysts query from the corporate office.
6. **Corporate ERP server** used by supply-chain managers to order glass bottles and labels.

<details>
<summary>Review Suggested Mapping</summary>

| Asset | Purdue Level | Reasoning |
|-------|--------------|-----------|
| Optical bottle-fill sensor | **Level 0** | Physical field sensor interacting directly with the bottling process |
| Line 1 PLC | **Level 1** | Automated controller executing real-time basic control logic |
| Touchscreen HMI panel | **Level 2** | Area supervisory interface used by operators to monitor and adjust the line |
| Plant-wide Data Historian | **Level 3** | Site-level operations server aggregating data across multiple plant areas |
| Read-only Historian Mirror | **Level 3.5 (IDMZ)** | Intermediary staging server allowing IT reporting without direct access into Level 3 |
| Corporate ERP server | **Level 4** | Business planning and logistics application in corporate IT |

</details>

### Exercise 2: Identify the Architectural Violation

A plant manager asks the network team to open a single firewall rule allowing their corporate office laptop (Level 4) to connect directly to a factory PLC (Level 1) so they can check machine status from their desk.

Why does this violate the Purdue Model, and what is the safer alternative?

<details>
<summary>Review Suggested Solution</summary>

- **Violation:** Allowing direct Level 4 → Level 1 traffic completely bypasses Level 3.5, Level 3, and Level 2. If the manager's office laptop is compromised by phishing or ransomware, the attacker immediately gains a direct network path to a live controller.
- **Safer Alternative:** Have the Level 3 primary historian replicate read-only status metrics to a dashboard or historian mirror inside the **Level 3.5 Industrial DMZ**. The manager views production status safely from Level 4 without ever touching the OT control network.

</details>

---

## Knowledge Check

**1. What is the primary purpose of Level 3.5 (the Industrial DMZ) in the Purdue Model?**

<details>
<summary>Show Answer</summary>

Level 3.5 acts as a tightly controlled buffer zone between corporate IT (Levels 4–5) and industrial OT (Levels 0–3). It terminates connections from both sides so that data and administrative access are brokered safely without allowing direct IT-to-OT traffic.

</details>

**2. Which Purdue level contains physical sensors, valves, motors, and pumps?**

<details>
<summary>Show Answer</summary>

**Level 0 (Physical Process)** contains the physical machinery, sensors, and actuators performing the actual industrial work.

</details>

**3. Where do HMIs and SCADA servers typically belong in the Purdue Model?**

<details>
<summary>Show Answer</summary>

**Level 2 (Area Supervisory Control)**, where operators monitor processes, acknowledge alarms, and issue supervisory adjustments.

</details>

**4. Why is it dangerous for a corporate ERP server (Level 4) to query a PLC (Level 1) directly?**

<details>
<summary>Show Answer</summary>

Direct Level 4 → Level 1 connectivity exposes sensitive, real-time control hardware to threats originating in the higher-risk corporate IT network (such as phishing or malware) and can overload fragile controllers with unexpected enterprise traffic.

</details>

---

## Further Reading

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Covers OT reference architectures, segmentation, and Industrial DMZ design principles.
- **ISA/IEC 62443 Overview:** [ISA/IEC 62443 Series of Standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) — Shows how Purdue concepts map to modern security Zones and Conduits.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Architecture and defense guidance for critical infrastructure operators.
- **Next Module:** [Module 4: PLC, RTU, and SCADA Concepts](/ot-ics/04-plc-rtu-and-scada-concepts/) — Meet the core industrial devices that live inside Levels 0 through 3.
