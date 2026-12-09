---
title: "OT-Specific SIEM Use Cases, Alert Triage & Incident Response"
linkTitle: "06. OT SIEM & Incident Response"
weight: 60
description: "Six high-signal OT SIEM detection use cases, structured alert triage workflows bridging SOC analysts and plant engineers, and safety-first OT incident containment."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "siem"
  - "detection-engineering"
  - "incident-response"
  - "alert-triage"
---

## Learning Objectives

- Implement **six foundational OT SIEM detection use cases** spanning network, remote access, EWS, and controller telemetry.
- Execute collaborative **OT alert triage** with plant control engineers before taking any containment action.
- Apply **safety-first OT incident response** (protecting physical processes and "island mode" isolation).

---

## 1. Six Essential OT SIEM Detection Use Cases

| # | Use Case | Primary Data Sources | Detection Logic | MITRE ATT&CK for ICS |
| :--- | :--- | :--- | :--- | :--- |
| **UC-1** | **Unexpected Industrial Protocol Communication** | Zeek `conn.log` / Suricata | Industrial port (`502, 102, 2404, 20000, 44818, 47808`) observed on an IT/DMZ VLAN or between non-baselined zones | `T0855` / `T0869` |
| **UC-2** | **New or Unknown OT Asset** | Passive Zeek DHCP/ARP/MAC + Switch syslog | Unregistered MAC/IP appears on any Level 1–3 VLAN not present in the authoritative OT CMDB | `T0847` / `T0848` |
| **UC-3** | **Unauthorized Engineering Workstation Activity** | Zeek protocol logs + EWS Windows Event/Sysmon + MoC feed | EWS initiates PLC program upload/download (`S7`, `UMAS FC 90`, `CIP Write`) outside an active approved MoC window | `T0843` / `T0845` |
| **UC-4** | **Unusual PLC Communication Patterns** | Zeek `modbus.log`/`dnp3.log` + Suricata | Non-HMI host issues write Function Codes (`FC 5/6/15/16`), burst of Modbus exceptions, or sudden `STOP`/`Reset` command | `T0855` / `T0816` |
| **UC-5** | **Unexpected Remote Access** | Level 3.5 Jump Host logs + VPN/MFA + Firewall logs | Remote VPN/Jump Host session outside approved ticket window, failed MFA burst, or direct RDP/SSH bypassing the IDMZ | `T0886` / `T0822` |
| **UC-6** | **Shift in Normal Industrial Network Behavior** | Zeek flow baselines + Historian/Alarm SOE logs | Sudden 10× polling volume spike, unexpected SMB/WMI lateral sweep inside L2/L3, or mass SCADA alarm shelving (`T0878`) | `T0846` / `T0878` |

---

## 2. OT Alert Triage & Safety-First Incident Response

**Golden Rule of OT Incident Response:** *An IT SOC analyst must NEVER unilaterally isolate a SCADA server, reboot an HMI, or drop an OT firewall link without coordinating directly with the Control Room Shift Supervisor and Plant Control Engineer!*

```mermaid
flowchart LR
    ALT["1. SIEM Alert Fires<br/>(e.g., UC-4 Unauthorized Modbus Write)"] --> TRI["2. Passive Triage<br/>Check Active MoC Tickets · Verify Zeek/PCAP · Check Asset Criticality"]
    TRI --> ESC["3. Joint Verification Call<br/>SOC + Control Room + Plant Controls Engineer"]
    ESC --> SAFE["4. Safety Assessment First<br/>Confirm Physical Process Stability & Independent SIS Integrity"]
    SAFE --> CON["5. Engineered Containment<br/>Revoke Jump Host · Sever IT/IDMZ Firewall ('Island Mode') · Switch to Manual Local Control if Required"]
    CON --> REC["6. Verified Recovery<br/>Restore Golden Backups · Compare Online/Offline PLC Logic"]
```

---

## 3. References

- CISA: *Cyber Incident Response Guide for Industrial Control Systems* — [https://www.cisa.gov/topics/industrial-control-systems](https://www.cisa.gov/topics/industrial-control-systems)
- SANS ICS515 / Active Defense & Incident Response Concepts — [https://www.sans.org/industrial-control-systems-security/](https://www.sans.org/industrial-control-systems-security/)
- Practice detection engineering hands-on in [OT-LAB-06: OT Monitoring & Detection](/ot-ics/labs/ot-lab-06-monitoring-detection/).
