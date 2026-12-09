---
title: "ISA-95, Purdue Relationship & OT Security Governance"
linkTitle: "02. ISA-95 & OT Governance"
weight: 20
description: "ANSI/ISA-95 (IEC 62264) enterprise-control integration standard, its relationship with the Purdue Model, and practical OT security governance and risk management."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "isa-95"
  - "governance"
  - "risk-management"
---

## Learning Objectives

- Explain the purpose and five-level functional hierarchy of **ANSI/ISA-95 (IEC 62264)**.
- Clarify the relationship between **ISA-95** (business-to-manufacturing data integration), the **Purdue Model** (network architecture reference), and **IEC 62443** (cybersecurity controls).
- Design an effective **OT security governance model** bridging plant engineering, safety officers, and corporate cybersecurity teams.

---

## 1. ISA-95 and Its Relationship to the Purdue Model

**ANSI/ISA-95** (internationally **IEC 62264**) is an engineering standard defining clean interfaces and data models between **Enterprise Business Systems (ERP)** and **Manufacturing Operations & Control Systems (MES/SCADA/PLC)**.

- **How They Relate:** ISA-95 adopted the Purdue Model's **Levels 0–4 functional hierarchy** (Process → Sensing/Manipulation → Monitoring/Control → Manufacturing Operations Management → Business Planning & Logistics) to standardize *which operational data* crosses Level 3 ↔ Level 4 (production schedules, quality logs, inventory consumption, maintenance work orders).
- **Security Implication:** Because ISA-95 explicitly defines the **Level 3 ↔ Level 4 business-control interface**, security architects use those exact standardized data flows to design tightly scoped **Level 3.5 DMZ conduits**—replacing ad-hoc database links with authenticated, auditable API/historian replication.

---

## 2. OT Security Governance & Risk Management

Technology controls fail in industrial plants without shared ownership between **OT Operations/Engineering** and **Cybersecurity**:

| Governance Pillar | Practical OT Implementation |
| :--- | :--- |
| **Joint IT/OT Steering Committee** | Co-chaired by Plant Operations/Engineering Lead and CISO; safety and production engineering retain veto power over disruptive IT security changes |
| **OT-Specific Change Management (MoC)** | Every firewall rule, firmware update, PLC logic change, or vendor remote session follows formal **Management of Change (MoC)** with rollback verification |
| **Risk-Driven Patch & Exception Register** | Acknowledge that real-time controllers often cannot be patched immediately; document formal compensating controls (segmentation, allowlisting, passive detection) until the next scheduled plant turnaround |
| **Supply-Chain & Vendor Governance** | Enforce contractual security requirements on OEMs/integrators (secure remote access via plant jump host, pre-delivery malware scans, signed firmware hashes) |

---

## 3. Common Mistakes, Defensive Recommendations & Safety

- **Common Mistake:** Enforcing corporate IT policies verbatim (e.g., mandatory 14-day patching SLA or automated endpoint agent reboots) onto Level 2/3 OT servers—causing unplanned outages and prompting plant engineers to bypass security teams.
- **Defensive Recommendation:** Align OT governance policies with **IEC 62443-2-1** (Security Program Requirements for IACS Asset Owners) and **NIST SP 800-82 Rev. 3**.
- **Operational Safety Consideration:** Always integrate cybersecurity MoC with the facility's **Process Safety Management (PSM)** review so security updates cannot inadvertently alter alarm thresholds, watchdog timers, or emergency shutdown logic.

---

## 4. References

- ISA-95 / IEC 62264 Enterprise-Control System Integration Overview — [https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard)
- NIST SP 800-82 Rev. 3 (OT Risk Management & Governance) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- IEC 62443-2-1 Asset Owner Security Program Overview — [https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)
