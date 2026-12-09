---
title: "Safety vs. Security & Safety Instrumented Systems (SIS)"
linkTitle: "04. Safety vs. Security & SIS"
weight: 40
description: "Industrial functional safety versus cybersecurity, Availability/Integrity/Confidentiality priorities in OT, Safety Instrumented Systems (SIS / IEC 61511), and protecting physical interlocks."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "safety"
  - "sis"
  - "iec-61511"
  - "availability"
  - "integrity"
---

## Learning Objectives

- Explain why **industrial functional safety** takes absolute precedence over IT-centric security measures.
- Analyze how **Availability**, **Integrity**, and **Confidentiality** manifest concretely in physical processes.
- Explain the purpose, architecture, and strict independence requirements of **Safety Instrumented Systems (SIS)** under **IEC 61511**.

---

## 1. Safety vs. Security in Industrial Operations

**Functional Safety** protects people, the environment, and physical assets from accidental equipment failure or hazardous process excursions (over-pressure, thermal runaway, toxic release). **OT Cybersecurity** protects control and safety systems from intentional or accidental digital interference.

- **Critical Interaction:** Security controls can **harm safety** if poorly engineered (e.g., an inline IPS falsely dropping emergency shutdown packets, or an aggressive EDR quarantining an HMI binary causing operator loss of view). Conversely, **cyber compromise directly threatens safety** if an attacker manipulates process setpoints while blinding operator alarms or disabling safety interlocks (demonstrated historically by the 2017 **TRITON / Trisis** incident targeting Schneider Triconex safety controllers).

---

## 2. Availability, Integrity & Confidentiality in OT

1. **Availability (Continuous Control & Visibility):** Loss of availability blinds operators ("Loss of View") or prevents stopping equipment ("Loss of Control"). High-availability industrial designs use redundant PLCs, dual ring networks (MRP/PRP/HSR), and local manual overrides.
2. **Integrity (Trustworthy Measurements & Logic):** **Integrity is arguably co-equal with safety in OT.** Spoofing a tank-level sensor to read `45%` when the physical tank is at `98%`—or silently altering PLC ladder logic—causes catastrophic physical damage even while every dashboard looks "Available and Green."
3. **Confidentiality:** Traditionally lowest priority in field telemetry, yet increasingly important for proprietary chemical recipes, authentication credentials, network topology diagrams, and engineering project backups.

---

## 3. Safety Instrumented Systems (SIS) Fundamentals

A **Safety Instrumented System (SIS)** (e.g., Triconex, HIMA, Siemens S7-1500F / Safety Matrix) is an independent protective layer engineered under **IEC 61508 / IEC 61511** with defined **Safety Integrity Levels (SIL 1 to SIL 4)** designed to bring a hazardous process safely to a **fail-safe state** (e.g., opening a relief valve, tripping a fuel shutoff) if the Basic Process Control System (**BPCS**) fails.

```mermaid
flowchart LR
    PROC["Physical Process<br/>(Reactor / Boiler / Pipeline)"]
    BPCS["Basic Process Control System (BPCS)<br/>Standard PLCs · HMIs · SCADA"]
    SIS["Independent Safety Instrumented System (SIS)<br/>Dedicated Sensors · Safety PLC · Independent Shutdown Valves"]
    MECH["Physical Mechanical Protection<br/>Rupture Discs · Mechanical Relief Valves"]

    BPCS <-->|"Normal Control Loop"| PROC
    SIS -->|"Independent Trip / Safe Shutdown"| PROC
    SIS -. "Unidirectional Read-Only Status (SOE/Alarms) Only!" .-> BPCS
    MECH -->|"Non-Digital Last Resort"| PROC
```

### Non-Negotiable SIS Cybersecurity Rules
1. **Physical & Logical Independence:** The SIS must run on separate controllers, separate sensors/actuators, and a **physically isolated Safety Network**—never sharing routable connectivity with Enterprise IT or normal BPCS engineering networks.
2. **Physical Keyswitch in `RUN` Mode:** Safety controllers must remain physically locked in `RUN` mode (blocking remote program/firmware downloads) except during formally approved, supervised plant turnarounds.
3. **Read-Only Status Reporting:** Where SCADA/HMIs display SIS alarm status, enforce **strictly unidirectional (read-only)** communication (hardware data diode or strictly enforced one-way serial/firewall boundary) so a compromised SCADA server can never write commands to the SIS.

---

## 4. Common Mistakes, Defensive Recommendations & References

- **Common Mistake:** Connecting the SIS Engineering Workstation to the corporate network or leaving the SIS physical keyswitch permanently in `REMOTE / PROGRAM` mode for convenience.
- **Defensive Recommendation:** Treat every SIS engineering terminal as a physically secured, offline high-assurance asset; monitor any physical keyswitch state change (`RUN → PROGRAM`) as an immediate Critical security & safety alert.
- **References:**
  - IEC 61511 (Functional Safety — Safety Instrumented Systems for the Process Industry Sector) — [https://webstore.iec.ch/](https://webstore.iec.ch/)
  - CISA Advisory MAR-17-352-01 (*HatMan / TRITON Safety System Targeted Malware*) — [https://www.cisa.gov/news-events/ics-advisories](https://www.cisa.gov/news-events/ics-advisories)
  - NIST SP 800-82 Rev. 3 (Section 3.3: Safety Systems) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
