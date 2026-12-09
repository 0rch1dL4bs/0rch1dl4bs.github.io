---
title: "IT/OT Convergence & Security Priority Differences"
linkTitle: "03. IT/OT Convergence"
weight: 30
description: "Drivers and risks of IT/OT convergence, comparing IT (CIA) and OT (Safety-Availability-Integrity-Confidentiality) priorities, lifecycles, patching, and legacy protocol constraints."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "it-ot-convergence"
  - "availability"
  - "legacy-systems"
---

## Learning Objectives

- Explain the business and engineering drivers behind **IT/OT convergence** and why "air-gapped OT" is largely a myth in modern plants.
- Contrast **IT vs. OT** across security priorities, latency determinism, equipment lifecycles, patching windows, and failure consequences.
- Identify hidden IT/OT dependencies (Active Directory, DNS, NTP, shared virtualization, vendor cellular modems) that create unexpected lateral-movement paths.

---

## 1. The Reality of IT/OT Convergence

Historically, industrial control networks ran on proprietary serial buses (RS-485, Fieldbus, DH+) physically isolated from corporate offices. Today, **IT/OT convergence** connects industrial systems onto standard Ethernet/IP networks, Windows/Linux servers, virtualization clusters, and cloud analytics to enable real-time ERP scheduling, remote OEM diagnostics, and predictive maintenance.

Even facilities claiming to be "air-gapped" routinely maintain **transient connectivity paths**:
- USB drives carrying PLC project files or antivirus signatures,
- Contractor laptops plugged directly into plant floor switches,
- Undocumented OEM 4G/5G cellular routers installed inside vendor skids ("dual-homed bypasses"),
- Shared IT Active Directory or backup networks.

---

## 2. IT vs. OT Security Priorities Comparison

| Dimension | Enterprise IT | Industrial OT / ICS |
| :--- | :--- | :--- |
| **Primary Priority Order** | **C → I → A** (Confidentiality, Integrity, Availability) | **Safety → Availability → Integrity → Confidentiality** |
| **Equipment Lifecycle** | 3–5 years | 15–30+ years (legacy OS & unencrypted protocols common) |
| **Real-Time Determinism** | Tolerates jitter, retries, and brief reboots | Millisecond/second deterministic control loops; jitter can trip machinery |
| **Patching Cadence** | Monthly / automated | Only during scheduled maintenance turnarounds after vendor validation |
| **Active Scanning (`nmap`/Nessus)** | Routine weekly practice | **Dangerous** — legacy PLC TCP stacks crash or lock up under malformed probes |
| **Failure Consequence** | Data breach, financial/reputational loss | Equipment destruction, environmental spill, injury, or loss of life |

---

## 3. Common Convergence Failure Modes & Defensive Controls

- **Shared Active Directory (Flat Trust):** Compromising a corporate IT Domain Admin account via phishing immediately grants administrative control over Level 2 SCADA/HMI Windows hosts if OT joins the corporate AD forest. *Mitigation:* Deploy a **dedicated, independent OT Active Directory** (or local managed accounts) with zero trust back to Enterprise AD.
- **Hidden OEM Remote Modems:** Vendor-supplied skids often ship with unauthorized cellular modems bypassing the plant firewall entirely. *Mitigation:* Contractually prohibit unauthorized modems, inspect vendor panels during Factory Acceptance Testing (FAT), and enforce centralized [Level 3.5 Jump Host Remote Access](/ot-ics/scada-hmi-security/remote-access-security/).
- **Operational Safety Consideration:** Whenever breaking shared IT/OT dependencies (such as decoupling NTP, DNS, or licensing servers), provision redundant local OT services inside Level 3 first so industrial operations continue uninterrupted if the IT firewall is severed during a ransomware incident ("island mode").

---

## 4. References

- NIST SP 800-82 Rev. 3 (Section 2: Overview of OT & IT/OT Differences) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA: Stopping Ransomware Lateral Movement Between IT and OT — [https://www.cisa.gov/topics/industrial-control-systems](https://www.cisa.gov/topics/industrial-control-systems)
