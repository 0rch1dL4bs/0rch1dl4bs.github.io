---
title: "Siemens S7 Controller Security"
linkTitle: "02. Siemens S7 Security"
weight: 20
description: "Defensive security architecture for Siemens SIMATIC S7-300/400 and S7-1200/1500 PLCs: S7comm vs. S7commPlus TLS, CPU Access Levels, TIA Portal protection, and passive monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "siemens-s7"
  - "plc"
  - "s7comm"
  - "tia-portal"
---

## Learning Objectives

- Contrast the security architectures of legacy **SIMATIC S7-300/400** (`S7comm`) versus modern **S7-1200/1500** (`S7commPlus` with TLS).
- Configure Siemens **CPU Access Levels**, **TIA Portal project/know-how protection**, and **IP/interface controls** safely.
- Monitor `102/TCP` (`ISO-TSAP / COTP`) passively for unauthorized engineering connections and CPU state changes.

---

## 1. Platform Architecture: Legacy S7-300/400 vs. Modern S7-1200/1500

| Feature | Legacy SIMATIC S7-300 / S7-400 | Modern SIMATIC S7-1200 / S7-1500 (FW v2.9+ / v3.x) |
| :--- | :--- | :--- |
| **Protocol** | Classic **S7comm** (`102/TCP` over RFC 1006 ISO-TSAP) — cleartext, weak authentication | **S7commPlus** (`102/TCP`) with **TLS 1.2/1.3** PG/PC & HMI communication security |
| **Keyswitch / Mode** | Physical `RUN` / `RUN-P` / `STOP` switch (S7-300/400) | Physical `RUN`/`STOP` switch on S7-1500 (plus configurable Access Levels) |
| **Access Control** | Simple password levels (historically replayable on older S7comm) | **4-Tier Access Levels** (Full, Read, HMI, No Access) + **User Management & Access Control (UMAC)** in TIA Portal v19+ |
| **Web Server / OPC UA** | Optional legacy HTTP | Built-in HTTPS Web Server & OPC UA (`SignAndEncrypt` supported) |

---

## 2. Core Defensive Controls for Siemens S7

1. **Enforce Strict Access Levels & UMAC:** Configure the lowest functional Access Level (e.g., *HMI Access* or *No Access (Complete Protection)* with strong unique per-CPU credentials or UMAC roles) so unauthorized hosts cannot upload/download blocks or stop the CPU.
2. **Enable Secure PG/PC & HMI Communication (TLS):** On S7-1500 (FW >= v2.9) and S7-1200 (FW >= v4.5), disable legacy unencrypted `PUT/GET` access unless explicitly required by legacy HMIs, and enable TLS-secured PG/PC & HMI communication via TIA Portal.
3. **Disable Unused Services & Interfaces:** Turn off the embedded CPU Web Server, SNMP write communities, unused PROFINET ports, and legacy `PUT/GET` when unneeded.
4. **TIA Portal Project & Know-How Protection:** Encrypt TIA Portal project archives (`.zap*`) with strong passwords, maintain verified golden project backups, and enable CPU syslog forwarding (on supported S7-1500 firmware/CP modules) to the OT SIEM.
5. **Compensating Controls for Legacy S7-300/400:** Because S7-300/400 hardware cannot run modern TLS S7commPlus, place them behind **IEC 62443 cell firewalls** (such as SCALANCE S) strictly allowlisting `102/TCP` from exact approved HMI and EWS IPs, and keep physical keyswitches in `RUN` mode (not `RUN-P`) outside maintenance windows.

---

## 3. Passive Monitoring & Safety Considerations

- **Monitoring (`102/TCP`):** Watch passively via Zeek (`icsnpp-s7comm`) and Suricata for any new source IP initiating `ISO-TSAP` (`102/TCP`) connections, unexpected `CPU STOP` / `Download Block` / `Upload Block` jobs, or cleartext `PUT/GET` writes from non-approved peers.
- **Operational Safety:** Always test enabling Access Levels or disabling `PUT/GET` against a staged testbench or during a planned shutdown—legacy third-party HMIs or historians often rely silently on `PUT/GET` and will lose telemetry if disabled without migration!

---

## 4. References

- Siemens Industrial Security Operational Guidelines — [https://www.siemens.com/global/en/products/automation/topic-areas/industrial-cybersecurity.html](https://www.siemens.com/global/en/products/automation/topic-areas/industrial-cybersecurity.html)
- Siemens ProductCERT Security Advisories — [https://www.siemens.com/cert](https://www.siemens.com/cert)
- CISA ICSNPP S7comm Zeek Parser — [https://github.com/cisagov/icsnpp-s7comm](https://github.com/cisagov/icsnpp-s7comm)
