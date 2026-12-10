---
title: "Basic Segmentation and Defense Principles"
linkTitle: "07. Segmentation & Defense Basics"
weight: 70
description: "Learn foundational, safe OT defensive practices: asset inventory, network segmentation and Industrial DMZs, MFA jump hosts, passive monitoring, offline golden backups, and change management."
level: "Basic"
tags:
  - segmentation
  - idmz
  - jump-host
  - passive-monitoring
  - backups
  - defense
  - basics
---

## Introduction

### What You Will Learn

- Why **defense-in-depth** in OT starts with knowing what you own (**asset inventory**) and separating critical zones (**network segmentation & Industrial DMZ**).
- How **MFA-protected jump hosts** eliminate risky direct vendor and IT connections into plant networks.
- How **read-only passive monitoring**, **golden offline backups**, and **formal change management** protect industrial reliability without disrupting live operations.

### Why It Matters

Because industrial environments cannot rely on rapid patching or aggressive endpoint tools alone, architectural and operational controls do the heavy lifting. Even a small facility with legacy controllers can dramatically reduce its risk by applying six foundational, safety-conscious defense principles.

### Prerequisites

- Completion of [Module 3: Purdue Model Fundamentals](/ot-ics/03-purdue-model-fundamentals/) and [Module 6: Industrial Cybersecurity Risks](/ot-ics/06-industrial-cybersecurity-risks/).

---

## Fundamentals

### The Six Pillars of Basic OT Defense

Every effective OT security program—whether for a small water station or a global manufacturing network—builds on six practical pillars:

1. **Asset Inventory:** You cannot protect or recover devices you do not know exist. Maintain an accurate list of every PLC, RTU, HMI, server, switch, and remote link, including its physical location, owner, function, firmware version, and network connections.
2. **Network Segmentation & Industrial DMZ (IDMZ):** Separate corporate IT (Levels 4–5) from industrial OT (Levels 0–3) using firewalls and an Industrial DMZ (Level 3.5). Enforce **no direct Level 4 → Level 1 traffic**, and segment separate plant areas so an issue on one line cannot spread to every other line.
3. **Controlled Remote Access (Jump Hosts with MFA):** Replace always-on vendor modems and direct VPNs with a single, brokered remote-access path through a hardened **jump host (bastion)** inside the IDMZ. Require **unique individual accounts**, **Multi-Factor Authentication (MFA)**, time-bound approval by plant operations, and session logging.
4. **Read-Only Passive Monitoring:** Instead of actively scanning fragile controllers, copy switch traffic via a one-way mirror port (SPAN) or hardware network TAP to a passive monitoring sensor. This gives defenders visibility into assets and unusual communications with **zero impact** on live control traffic.
5. **Golden Offline Backups:** Keep verified, up-to-date backups of PLC/RTU configurations, HMI screens, SCADA databases, and engineering projects stored **offline** (disconnected from the live network) so ransomware cannot encrypt them—and periodically test restoring them.
6. **Change Management & Media Control:** Require documented approval before changing firewall rules, controller logic, or software settings, and scan any authorized USB media or transient laptop at a dedicated clean kiosk before it touches OT equipment.

---

## Core Concepts

### Safe Defensible OT Architecture Overview

```mermaid
flowchart TB
    EXT["Authorized Remote Engineer or Vendor"] --> MFA["MFA & Time-Bound Approval Gate"]
    IT["Corporate IT User (Level 4)"] --> FW1{{"Outer Firewall"}}
    MFA --> FW1

    subgraph IDMZ["Level 3.5: Industrial DMZ"]
        JH["Hardened Jump Host (MFA + Session Logging)"]
        HM["Read-Only Historian Mirror"]
    end

    FW1 --> JH
    FW1 --> HM
    JH --> FW2{{"Inner Firewall (Strict Allowlist Only)"}}
    HM <-- "One-Way / Controlled Replication" --- FW2

    subgraph OT["Segmented OT Network (Levels 1–3)"]
        L3["Level 3: Primary Historian & OT Services"]
        L2["Level 2: HMI / SCADA / EWS"]
        L1["Level 1: PLCs & RTUs"]
        SW["OT Network Switch"]
        SW --- L3
        SW --- L2
        SW --- L1
    end

    FW2 --> SW
    SW -- "One-Way Mirror / TAP" --> MON["Read-Only Passive Monitoring Sensor"]
    L3 -. "Scheduled Offline Export" .-> BKP["Golden Offline Backups (Safe Storage)"]
```

### Mapping Risks to Foundational Defenses

| OT Risk Driver (Module 6) | Primary Basic Defense Control | How It Reduces Risk Safely |
|---------------------------|-------------------------------|----------------------------|
| **Flat IT/OT network** | Network segmentation & Level 3.5 IDMZ | Blocks direct Level 4 → Level 1 connections and stops corporate ransomware from reaching controllers |
| **Unsegmented remote vendor access** | IDMZ Jump Host with MFA & time-bound access | Removes direct internet-to-PLC paths, enforces individual accountability, and disables access when maintenance ends |
| **Unknown or forgotten devices** | Accurate OT Asset Inventory | Reveals shadow modems, legacy devices, and critical dependencies before an incident happens |
| **Fragile legacy devices that cannot be scanned** | Read-only passive network monitoring | Detects new rogue devices or unexpected communication paths without injecting packets into live control loops |
| **Ransomware or corrupted controller logic** | Golden offline backups & tested recovery plan | Guarantees operators can rebuild HMIs and restore trusted controller logic quickly without paying ransoms |
| **Accidental or unauthorized plant changes** | Formal change management & removable-media kiosks | Prevents misconfigurations and checks authorized maintenance files before they reach OT systems |

### Understanding "Read-Only Passive Monitoring" in Plain Language

Think of passive monitoring like a one-way glass observation window overlooking a factory floor:

- **Active scanning** walks onto the factory floor and taps every worker on the shoulder asking rapid-fire questions—which can distract or trip up older equipment.
- **Passive monitoring** quietly observes copies of network traffic through a one-way tap or switch mirror port. Because it never sends packets back onto the control network, it cannot disrupt real-time control loops, yet it can still alert defenders if an unknown laptop connects or if an IT server suddenly attempts to reach a PLC.

---

## Practical Examples

### Exercise 1: Review and Fix Three Proposed Firewall Rules

A small water utility is setting up an Industrial DMZ between its corporate network (Level 4) and its plant OT network (Levels 1–3). Review each proposed firewall rule below and decide whether to **Approve**, **Modify**, or **Reject**:

1. **Rule 1:** Allow `Corporate Finance PC (Level 4)` → `Main Pump PLC (Level 1)` on any port.
2. **Rule 2:** Allow `Vendor Technician (Internet)` → `IDMZ Jump Host (Level 3.5)` using MFA, only when enabled for an approved maintenance ticket, with separate inner firewall control from the Jump Host to the `Level 2 Engineering Workstation`.
3. **Rule 3:** Allow `Level 3 Primary Historian` → `Level 3.5 Historian Mirror` on the specific replication port only, so corporate analysts can read reports from Level 3.5 without touching Level 3.

<details>
<summary>Review Suggested Decisions</summary>

- **Rule 1 — Reject:** Direct Level 4 → Level 1 traffic violates core segmentation and Industrial DMZ principles. Finance has no operational reason to communicate with a live pump controller.
- **Rule 2 — Approve:** Terminates remote access in the Level 3.5 IDMZ, enforces MFA and time-bound operational approval, and prevents direct external connections to Level 1–2 devices.
- **Rule 3 — Approve:** Uses staged data replication through the IDMZ with least-privilege port restrictions so business users get the data they need safely.

</details>

### Exercise 2: Prioritize First-90-Day Defenses for a Legacy Factory

Imagine you join a 20-year-old food packaging plant that currently has no formal OT security program and cannot afford to replace its PLCs for five years. Put these four actions in a sensible beginner implementation order:

- (A) Build an accurate asset inventory and network diagram of all plant controllers, HMIs, switches, and remote links.
- (B) Remove direct internet/cellular vendor links and route remote support through an MFA-protected jump host.
- (C) Create and verify golden offline backups of all PLC programs and HMI configurations.
- (D) Separate corporate IT and plant OT with a firewall and Level 3.5 IDMZ.

<details>
<summary>Review Suggested Prioritization</summary>

While exact schedules depend on site risk, a practical foundational sequence is:

1. **(A) Asset Inventory & Network Diagram** — First discover what devices and hidden connections actually exist.
2. **(C) Golden Offline Backups** — Secure a safe recovery baseline immediately before making any network or configuration changes.
3. **(B) Eliminate Direct Remote Access (MFA Jump Host)** — Quickly close the highest-exposure external entry points.
4. **(D) Segment IT/OT with Firewalls & IDMZ** — Establish durable architectural boundaries using the verified inventory and communication map from Step 1.

</details>

---

## Knowledge Check

**1. Why is an accurate OT asset inventory considered the starting point of industrial cybersecurity?**

<details>
<summary>Show Answer</summary>

You cannot segment, back up, monitor, or recover equipment you do not know exists. An inventory identifies critical controllers, reveals undocumented vendor modems or IT bridges, and guides safe firewall rules.

</details>

**2. What security problem does an MFA-protected jump host in the Industrial DMZ solve?**

<details>
<summary>Show Answer</summary>

It eliminates direct remote connections from the internet or corporate IT into OT control networks. All remote sessions terminate in the IDMZ, require individual multi-factor authentication and operational approval, and can be monitored and logged.

</details>

**3. Why is read-only passive monitoring generally preferred over aggressive active scanning on live OT networks?**

<details>
<summary>Show Answer</summary>

Passive monitoring observes mirrored copies of network traffic without sending probes to industrial controllers, providing visibility into assets and anomalies with zero risk of crashing fragile legacy equipment or disrupting real-time control loops.

</details>

**4. Why must "golden backups" of PLC logic and HMI configurations be stored offline?**

<details>
<summary>Show Answer</summary>

If backups remain continuously connected to the live network, ransomware or an attacker who compromises the network can encrypt or delete the backups too. Offline storage protects trusted recovery files so the facility can safely rebuild after an incident.

</details>

---

## Further Reading

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Detailed guidance on OT network segmentation, defense-in-depth architectures, remote access, monitoring, and backup recovery.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Includes CISA's foundational OT security recommendations and architecture guides.
- **Next Module:** [Module 8: Introduction to IEC 62443](/ot-ics/08-introduction-to-iec-62443/) — Discover how international industrial cybersecurity standards organize these defenses into structured Zones, Conduits, and Security Levels.
