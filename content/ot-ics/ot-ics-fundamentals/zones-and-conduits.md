---
title: "Zones, Conduits & OT Network Segmentation Architecture"
linkTitle: "06. Zones, Conduits & Segmentation"
weight: 60
description: "Practical OT network architecture and segmentation guide: IEC 62443 zones and conduits, insecure flat networks versus recommended Level 3.5 IT/OT DMZ architectures, firewall placement, historian/EWS isolation, and passive monitoring placement."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "iec-62443"
  - "zones-and-conduits"
  - "segmentation"
  - "dmz"
  - "architecture"
---

## Learning Objectives

- Partition an industrial facility into **IEC 62443 Security Zones** connected by tightly governed **Conduits**.
- Contrast an **insecure flat IT/OT architecture** against a **recommended segmented Level 3.5 DMZ architecture** covering firewalls, jump hosts, historians, EWS, and passive monitoring.
- Evaluate the security gains, latency trade-offs, and operational failure modes of segmentation designs.

---

## 1. IEC 62443 Zones and Conduits

Defined in **IEC 62443-3-2**, **Zones** and **Conduits** turn abstract risk requirements into concrete network boundaries:

- **Security Zone:** A grouping of physical or logical OT assets sharing **common security requirements** and a target Security Level (**SL-T 1–4**)—for example, *Safety Zone (SIS)*, *Filtration Control Cell (L1)*, *Supervisory HMI Zone (L2)*, *Site Operations & EWS Zone (L3)*, and *Industrial DMZ (L3.5)*.
- **Conduit:** A controlled logical or physical communication pathway connecting two zones, enforcing strict **protocol allowlisting, directionality, authentication, inspection, and logging** (typically via industrial stateful firewalls, application proxies, or unidirectional hardware data diodes).

---

## 2. Insecure Architecture Example (Common Brownfield Risk)

```mermaid
flowchart LR
    IT["Corporate IT / Internet (L4/L5)"] -->|"Single Routed Link (Any/Any or Direct RDP)"| FLAT["Flat Unsegmented Plant Network (10.0.0.0/16)<br/>HMIs · SCADA · Historian · EWS · PLCs · SIS All Together"]
    VEND["External Vendor Laptop"] -->|"Direct Cellular Modem / Port Forward"| FLAT
```

**Why This Fails:**
1. A single phished corporate laptop or ransomware worm on IT spreads directly via SMB/RDP into HMIs, historians, and Engineering Workstations.
2. Any compromised Level 2 workstation can send unauthenticated Modbus/S7 write commands directly to every PLC and SIS controller across the entire plant.
3. Vendor cellular modems create unmonitored backdoors bypassing every perimeter control.

---

## 3. Recommended Segmented OT Architecture (Level 3.5 IDMZ + Cell Zones)

```mermaid
flowchart TB
    IT["Level 4/5: Enterprise IT<br/>Corporate Users · ERP · Corporate SIEM"]
    FW1["Perimeter IT/DMZ Firewall<br/>Default Deny · Inspect North-South"]

    subgraph IDMZ["Level 3.5: Industrial DMZ (IDMZ)"]
        JH["MFA Jump Host / Bastion<br/>Session Recording"]
        HIST_DMZ["DMZ Historian Mirror<br/>Read-Only for IT"]
        PATCH["Patch / AV Staging Relay"]
    end

    FW2["OT Core Firewall (DMZ/L3)<br/>Default Deny · Zero Direct IT->OT Routing"]

    subgraph OT_L3["Level 3: Site Operations Zone"]
        HIST_OT["Primary OT Historian"]
        EWS["Isolated Engineering Workstation"]
        MON["Passive OT Sensor (Zeek/Suricata)<br/>Receives Read-Only TAP/SPAN Mirror"]
    end

    FW3["Cell / Area Firewall<br/>Protocol Allowlist (e.g. Modbus/OPC UA Only)"]

    subgraph CELL["Level 1–2: Process Cell Zone"]
        HMI["Area HMI / SCADA"]
        PLC["PLCs / RTUs (L1)"]
    end

    SIS["Isolated Safety Zone (SIS)<br/>Physically Segregated · Keyswitch RUN"]

    IT <--> FW1 <--> IDMZ
    IDMZ <--> FW2 <--> OT_L3
    HIST_OT -->|"Push-Only / Data Diode"| HIST_DMZ
    OT_L3 <--> FW3 <--> CELL
    CELL -. "Read-Only Network TAP" .-> MON
    SIS -. "Unidirectional Status Only" .-> HMI
```

### Key Architectural Placement Rules

| Component | Recommended Placement | Security & Operational Rationale |
| :--- | :--- | :--- |
| **Firewalls** | Dual-tier (IT↔IDMZ + IDMZ↔OT, ideally distinct vendors/rulebases) + Cell firewalls between Level 3 and Level 1/2 cells | Prevents single-firewall misconfiguration from exposing OT directly to IT |
| **Historian** | Primary in **Level 3**; Read-Only Mirror in **Level 3.5 IDMZ** (pushed outbound from L3 or via hardware data diode) | Enterprise ERP/BI queries hit only the DMZ mirror—zero inbound queries enter Level 3 |
| **Remote Access** | Terminates in **Level 3.5 Jump Host** (VPN + MFA + time-bound approval + session recording) | Eliminates direct vendor VPN routing into Level 1/2 subnets |
| **Engineering Workstation (EWS)** | Dedicated hardened host in **Level 3** (or offline portable EWS) with strict allowlisted access to Level 1 during maintenance windows | Limits who can upload/download PLC logic |
| **Passive Monitoring (Zeek/Suricata)** | Dedicated sensor fed via **one-way hardware TAP / read-only SPAN**; management NIC isolated from OT data plane | Provides deep visibility across L1–L3 with zero packet injection risk |

---

## 4. Architectural Trade-Offs & Operational Safety

- **Trade-Offs:** Strict Level 3.5 DMZ termination and cell firewalls increase upfront capital cost, require dual-historian licensing, and add administrative overhead for firewall change requests—yet dramatically contain ransomware blast radius so plants can run safely in **"island mode"** if corporate IT is compromised.
- **Operational Safety Consideration:** Design cell firewalls with **high-availability active/passive pairs** and test failover switching time against PLC communication watchdogs in a lab or scheduled outage before production cutover.

---

## 5. References

- IEC 62443-3-2 (*Security Risk Assessment for System Design — Zones & Conduits*) — [https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)
- NIST SP 800-82 Rev. 3 (Section 5: OT Network Architecture & Segmentation) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA: Seven Steps to Effectively Defend Industrial Control Systems — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
