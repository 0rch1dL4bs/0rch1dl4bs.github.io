---
title: "OT Asset Inventory & Classification"
linkTitle: "05. OT Asset Inventory"
weight: 50
description: "Building and maintaining a passive, safety-compliant OT asset inventory: required metadata fields, passive discovery sources, criticality classification, and lifecycle tracking."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "asset-inventory"
  - "passive-discovery"
  - "classification"
---

## Learning Objectives

- Assemble a complete **OT Asset Inventory** safely using **passive network telemetry, physical walkdowns, and engineering drawings** (never aggressive active scanning).
- Classify industrial assets by **Purdue Level, Zone, Process Criticality, Safety Impact, and Remote-Access Exposure**.
- Track firmware versions, end-of-life status, and golden backup references for rapid incident response.

---

## 1. Why OT Asset Inventory Requires Passive-First Collection

In enterprise IT, an automated vulnerability scanner sweeps `/16` subnets weekly to discover hosts. On an OT floor, active scans can crash brittle PLC network cards, fill small TCP connection tables (causing HMIs to lose PLC communication!), or trigger watchdogs. Instead, OT asset inventories combine **four safe sources**:

1. **Physical Walkdowns & Panel Audits:** Reading physical controller labels, backplane slot cards, serial numbers, and physical keyswitch positions directly from control cabinets (with a plant engineer escort).
2. **Engineering Documentation:** Reviewing P&IDs (Piping & Instrumentation Diagrams), electrical loop diagrams, PLC project archives, and switch port allocation spreadsheets.
3. **Passive Network Monitoring (TAP / SPAN):** Using **Zeek**, **Malcolm**, or dedicated OT passive sensors to extract MAC addresses, OUI vendor prefixes, IP pairs, and protocol-level device identities (e.g., Modbus Device Identification `FC 43`, EtherNet/IP ListIdentity, PROFINET DCP, S7 SZL metadata observed passively in normal traffic).
4. **Switch MAC/ARP Tables & Config Exports:** Exporting read-only CAM/ARP tables from managed industrial switches (`show mac address-table`, `show arp`) offline.

---

## 2. Standard OT Asset Inventory Schema

| Field | Example Value (Fictional Plant) | Why Security & Operations Need It |
| :--- | :--- | :--- |
| **Asset ID & Tag** | `PLC-WTP-01` (`PMP-101-CTRL`) | Links IT/network IP to physical P&ID engineering tag |
| **Purdue Level & Zone** | `Level 1` / `Zone: Filtration-Cell` | Enforces IEC 62443 zone & firewall policy alignment |
| **Vendor / Model / Firmware** | `Siemens S7-1515-2 PN` / `v2.9.4` | Enables passive CVE matching against CISA ICS Advisories without touching the PLC |
| **Network (IP / MAC / VLAN)** | `10.20.10.11` / `00:1B:1B:...` / `VLAN 110` | Baseline for passive anomaly detection & switch port security |
| **Allowed Protocols & Peers** | `S7commPlus (102/TCP)` from `HMI-01`, `EWS-01` | Drives firewall allowlists and Suricata/Zeek unauthorized-peer rules |
| **Criticality & Safety Tier** | `Critical (Tier 1)` — Direct Chlorine Dosing Control | Prioritizes risk treatment, backup cadence, and incident escalation |
| **Golden Backup Ref & Hash** | `vault://backups/PLC-WTP-01_202611.zap18` (`sha256:...`) | Enables rapid verified recovery after compromise or hardware failure |

---

## 3. Common Mistakes, Defensive Recommendations & Safety

- **Common Mistake:** Tracking only IP-enabled Level 2/3 Windows hosts while omitting Level 1 PLCs, serial-to-Ethernet gateways, managed switches, UPS network cards, and vendor remote-access appliances.
- **Defensive Recommendation:** Reconcile passive sensor asset discoveries monthly against the authoritative OT CMDB; alert immediately whenever a **new MAC/IP** appears on any Level 1–3 VLAN.
- **Operational Safety Consideration:** Never enable active SNMP/WMI/port discovery modules inside IT CMDB tools pointed at OT subnets; restrict discovery strictly to passive mirroring and engineering change logs.

---

## 4. References

- CISA: Asset Inventory & OT Visibility Guidance — [https://www.cisa.gov/topics/industrial-control-systems](https://www.cisa.gov/topics/industrial-control-systems)
- NIST SP 800-82 Rev. 3 (Asset Management & Passive Discovery) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- Practice building a classified OT asset inventory in [OT-LAB-01](/ot-ics/labs/ot-lab-01-purdue-architecture/).
