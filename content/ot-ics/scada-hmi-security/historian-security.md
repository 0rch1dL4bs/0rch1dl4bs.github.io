---
title: "Historian Security & Safe IT/OT Data Exchange"
linkTitle: "02. Historian Security"
weight: 20
description: "Securing industrial Data Historians (AVEVA PI, Ignition, InfluxDB): dual-historian Level 3.5 DMZ replication, unidirectional security gateways (data diodes), and preventing direct IT-to-OT database access."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "historian"
  - "dmz"
  - "data-diode"
  - "segmentation"
---

## Learning Objectives

- Explain why **Data Historians** sit at the highest-risk intersection of Enterprise IT analytics and Industrial OT operations.
- Design a **Dual-Historian Level 3.5 DMZ Architecture** and compare it with **Unidirectional Security Gateways (Hardware Data Diodes)**.
- Eliminate dangerous direct Level 4 (IT) SQL/ODBC queries into Level 3 OT networks.

---

## 1. The Historian Security Problem

Enterprise teams (ERP, billing, supply chain, cloud AI/ML analytics) constantly demand real-time process telemetry stored in the plant's **Data Historian** (e.g., AVEVA/OSIsoft PI, GE Proficy Historian, Ignition Tag Historian).

- **Insecure Pattern:** Opening SQL (`1433/TCP`), PI (`5450/TCP`), or OPC UA directly from Level 4 Corporate IT straight into the primary Level 3 Historian. If an IT reporting server is compromised, the attacker gains direct authenticated network reachability into Level 3 OT!

---

## 2. Recommended Historian Architectures

```mermaid
flowchart LR
    L12["Level 1–2 PLCs / SCADA"] -->|"Read-Only Telemetry"| H_OT["Level 3 Primary OT Historian<br/>(Authoritative Plant Record)"]
    H_OT -->|"Option A: Outbound Push via L3/DMZ Firewall<br/>Option B: Hardware Unidirectional Data Diode"| H_DMZ["Level 3.5 IDMZ Historian Mirror<br/>(Read-Only Replica)"]
    H_DMZ <-->|"Authenticated Query Only"| IT["Level 4/5 Enterprise BI / ERP / Cloud"]
```

### Architecture Comparison & Trade-Offs

| Pattern | Directionality | Security Strength | Operational Trade-Off |
| :--- | :--- | :--- | :--- |
| **Dual-Historian (L3 Push → L3.5 DMZ Mirror)** | Outbound-initiated TCP push from L3 to DMZ; **zero inbound connections** from DMZ to L3 | High — eliminates direct IT→OT database exposure while supporting standard TLS replication | Requires mirror server & secondary vendor license |
| **Unidirectional Gateway (Hardware Data Diode)** | Physical optical TX-only LED → RX-only photodiode (zero physical return wire!) | Maximum (High-Consequence / Critical Infrastructure / SIS status) | Higher hardware cost; requires specialized vendor UDP/proxy replication agents |

---

## 3. Hardening Controls & Operational Safety

1. **Enforce Read-Only Collection from Level 1/2:** Configure Historian data collectors/interfaces with read-only credentials and protocol-aware firewall rules (`Modbus FC 01–04` only, read-only OPC UA nodes) so a compromised Historian can **never** write setpoints back to PLCs.
2. **Isolate Historian Accounts:** Never join the Level 3 Historian to Enterprise Active Directory; use separate OT credentials and mutual TLS certificates for L3 → DMZ replication.
3. **Operational Safety Consideration:** Configure local **store-and-forward buffering** on the Level 3 Historian so if the IT/DMZ firewall is severed during an IT cyber incident, zero regulatory or process-safety historical data is lost!

---

## 4. References

- NIST SP 800-82 Rev. 3 (Section 5.3: DMZ & Historian Placement) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA: Recommended Practice — Improving Industrial Control System Cybersecurity with Defense-in-Depth Strategies — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
