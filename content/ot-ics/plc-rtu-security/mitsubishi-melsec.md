---
title: "Mitsubishi Electric MELSEC Security"
linkTitle: "05. Mitsubishi MELSEC"
weight: 50
description: "Defensive security architecture for Mitsubishi Electric MELSEC iQ-R, iQ-F, and legacy Q-Series PLCs: SLMP/MC Protocol risks, IP Filter, GX Works3 password/block protection, and passive monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "mitsubishi-melsec"
  - "plc"
  - "slmp"
  - "gx-works3"
---

## Learning Objectives

- Understand the network communication architecture (**SLMP / MC Protocol**) and security boundaries of **Mitsubishi Electric MELSEC iQ-R, iQ-F, and Q-Series** controllers.
- Configure MELSEC controller access controls (**IP Filter**, **File/Block Passwords**, **Remote Operation restrictions**, and **Security Key Authentication**) via **GX Works3**.
- Monitor MELSEC cell networks passively for unauthorized engineering or remote `STOP` commands.

---

## 1. Platform Architecture & SLMP / MC Protocol Exposure

**Mitsubishi Electric MELSEC** controllers (modern **iQ-R / iQ-F** and widely deployed legacy **Q / L / FX** series) dominate Asian and global discrete manufacturing, semiconductor fabs, robotics, and water/building automation, programmed via **GX Works3** (or legacy GX Works2).

- **SLMP (Seamless Message Protocol) / MELSEC Communication (MC) Protocol:** Uses TCP or UDP (commonly user-configured ports such as `5006/UDP`, `5007/TCP`, `5001/TCP`, or `5002/TCP` in engineering settings) to read/write PLC memory devices (`D`, `M`, `X`, `Y` registers) and issue remote `RUN`/`STOP`/`PAUSE` operations.
- **Native Limitation:** Standard SLMP/MC Protocol frames transmit cleartext device reads/writes without cryptographic encryption—making **controller IP filtering, disabling unused remote operations, and cell-level firewall segmentation** mandatory!

---

## 2. Core Defensive Controls for MELSEC Controllers

1. **Enable Built-In IP Filter Function:** On MELSEC iQ-R / iQ-F Ethernet ports (`RJ71EN71` / built-in Ethernet), configure the **IP Filter** allowlist to accept connections strictly from authorized HMI and EWS IP addresses—blocking every other IP at the controller Ethernet stack.
2. **Disable Remote `RUN`/`STOP`/`RESET` Over Network:** Unless explicitly required by operational procedures, disable remote `STOP`/`PAUSE`/`Clear` commands in GX Works3 module parameters and rely on the physical CPU `RUN`/`STOP`/`RESET` switch.
3. **Configure Strong File Passwords, Remote Passwords & Security Keys:**
   - Set **Remote Passwords** on Ethernet ports exposed to supervisory networks.
   - Use **Block Passwords** and **Security Key Authentication** (on iQ-R / iQ-F) to prevent unauthorized upload/tampering of critical control program blocks.
   - Replace factory default accounts on embedded Web/FTP/OPC UA interfaces—or disable FTP and HTTP completely when unused.
4. **Protect GX Works3 Workstations & Archives:** Isolate GX Works3 laptops from corporate networks, archive verified golden `.gx3` project files with SHA-256 digests, and enforce formal MoC before any online write.

---

## 3. Passive Monitoring & Operational Safety

- **Passive Detection:** Baseline exact `(hmi_ip, plc_ip, slmp_port)` flows at the cell switch TAP; alert immediately on any unauthorized source IP contacting configured SLMP/MC ports, unexpected FTP (`21/TCP`) sessions to a MELSEC CPU, or `Remote STOP` command patterns.
- **Operational Safety:** Misconfiguring the MELSEC IP Filter (e.g., forgetting to include the primary HMI or engineering workstation IP before downloading parameters) can immediately lock out operators—always verify IP allowlists against the approved [OT Asset Inventory](/ot-ics/ot-ics-fundamentals/asset-inventory/) and keep direct local USB engineering cable recovery procedures ready during maintenance windows.

---

## 4. References

- Mitsubishi Electric PSIRT & Factory Automation Security Guidelines — [https://www.mitsubishielectric.com/en/psirt/](https://www.mitsubishielectric.com/en/psirt/)
- CISA ICS Advisories (Mitsubishi Electric) — [https://www.cisa.gov/news-events/ics-advisories](https://www.cisa.gov/news-events/ics-advisories)
- NIST SP 800-82 Rev. 3 (PLC Hardening Guidance) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
