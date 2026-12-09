---
title: "SCADA, HMI & Engineering Workstation Architecture"
linkTitle: "01. SCADA & HMI Architecture"
weight: 10
description: "Supervisory Control and Data Acquisition (SCADA) and HMI architecture, kiosk hardening, network segmentation, and resilient OT backup and disaster recovery."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "scada"
  - "hmi"
  - "architecture"
  - "backup-dr"
---

## Learning Objectives

- Map the communication architecture linking **SCADA servers**, **operator HMIs**, **Data Historians**, **Engineering Workstations**, and **Level 1 PLCs/RTUs**.
- Harden Windows/Linux HMI and SCADA hosts safely without disrupting real-time operator visualization.
- Architect resilient, ransomware-proof **OT Backup and Disaster Recovery (DR)** plans tested during scheduled outages.

---

## 1. Supervisory Control Architecture

- **SCADA Master Server (Level 2/3):** Aggregates telemetry across local cells or wide-area RTUs, processes alarms, executes supervisory setpoints, and logs operational trends to the Historian. Often deployed in **Active/Standby redundant pairs** for continuous availability.
- **Human-Machine Interface (HMI — Level 2):** Operator console displaying real-time P&ID schematics, tank/pump states, trend charts, and alarm banners. HMIs should run in locked-down **kiosk mode**—zero web browsers, zero email, zero local admin privileges for daily operators!
- **Engineering Workstation (EWS — Level 3):** Dedicated administrative system for configuring SCADA screens, HMI tags, and PLC projects; strictly separated from daily operator HMIs.

---

## 2. SCADA Network Segmentation & Secure Design

```mermaid
flowchart LR
    DMZ["Level 3.5 IDMZ<br/>Jump Host · Historian Mirror · Patch Relay"]
    FW["OT Core Firewall (Stateful + Protocol Allowlist)"]
    SCADA["Level 2/3 SCADA Redundant Pair<br/>Primary + Standby"]
    HMI["Level 2 Operator HMIs<br/>Locked Kiosk Mode · No Internet"]
    EWS["Level 3 Engineering Workstation<br/>Dedicated Auth · Maintenance Conduit"]
    L1["Level 1 Field Zone<br/>PLCs · RTUs (Modbus / DNP3 / OPC UA)"]

    DMZ <--> FW
    FW <--> SCADA
    SCADA <--> HMI
    EWS -. "Time-Bound Admin Access" .-> SCADA
    EWS -. "Maintenance Window Only" .-> L1
    SCADA <--> L1
```

---

## 3. OT Backup & Disaster Recovery (Ransomware Resilience)

Ransomware incidents against industrial facilities repeatedly prove that **untested or online-only backups get encrypted alongside SCADA servers**. Implement the **OT 3-2-1-1 Backup Rule**:
- **3 copies** of every SCADA server image, HMI runtime project, Historian config, firewall config, switch config, and PLC golden project.
- **2 distinct media types** (local OT backup appliance + offline removable/immutable storage).
- **1 strictly offline / immutable air-gapped copy** (unreachable via SMB/Windows AD credentials!).
- **1 verified offline restoration test** performed annually on a staging/spare VM to prove real Recovery Time Objective (**RTO**).

---

## 4. Common Mistakes, Defensive Recommendations & Safety

- **Common Mistake:** Allowing shared auto-login Windows `Administrator` accounts on HMIs so operators can click out of the HMI runtime into PowerShell or File Explorer.
- **Defensive Recommendation:** Enforce OS shell replacement / kiosk mode, application allowlisting (e.g., Windows Defender Application Control / AppLocker in audit-then-enforce mode after vendor validation), and dedicated non-privileged HMI service accounts.
- **Operational Safety Consideration:** Never enable aggressive automatic AV quarantine or automatic Windows Update reboots on active SCADA/HMI servers—validate all updates and allowlist rules on a staging twin first to prevent operator **Loss of View**.

---

## 5. References

- NIST SP 800-82 Rev. 3 (SCADA & HMI Security Architecture) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA: Ransomware & Backup Readiness for OT Environments — [https://www.cisa.gov/stopransomware](https://www.cisa.gov/stopransomware)
