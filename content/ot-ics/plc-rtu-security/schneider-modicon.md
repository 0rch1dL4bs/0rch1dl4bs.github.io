---
title: "Schneider Electric Modicon Security"
linkTitle: "04. Schneider Modicon"
weight: 40
description: "Defensive security architecture for Schneider Electric Modicon M340 and M580 PLCs: Modbus/TCP and UMAS (FC 90) exposure, EcoStruxure Control Expert hardening, IPsec, ACLs, and signed firmware."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "schneider-modicon"
  - "plc"
  - "modbus"
  - "umas"
---

## Learning Objectives

- Identify the protocol attack surface of **Schneider Electric Modicon M340 and M580** controllers, specifically **Modbus/TCP (`502/TCP`)** and the proprietary **UMAS (`Function Code 90 / 0x5A`)** engineering sub-protocol.
- Apply Modicon M580 built-in cybersecurity controls (Access Control Lists, IPsec, signed firmware, memory protection, disabling unused services).
- Monitor `502/TCP` passively for unauthorized `FC 90` (`0x5A`) UMAS engineering traffic.

---

## 1. Platform Architecture & The UMAS (`FC 90`) Surface

Schneider Electric's **Modicon M340** and modern **Modicon M580 (ePAC)** controllers serve water, oil & gas, energy, and manufacturing processes worldwide and are programmed via **EcoStruxure Control Expert** (formerly Unity Pro).

- **Critical Security Detail — UMAS (`FC 90 / 0x5A`):** Schneider Modicon controllers tunnel proprietary engineering commands—**reading/writing PLC configuration, starting/stopping the CPU, and uploading/downloading application logic**—directly inside **Modbus/TCP Function Code `90` (`0x5A`)** on standard port **`502/TCP`**!
- **Security Implication:** A basic firewall rule permitting `502/TCP` from an HMI or historian to a Modicon PLC *without* deep-packet Function Code inspection inadvertently allows **full UMAS engineering commands** over the same TCP port!

---

## 2. Core Defensive Controls for Modicon Controllers

1. **Enable M580 Built-In Security Services:** Modern Modicon M580 CPUs (built to IEC 62443-4-2 SL2 design principles) support **IPsec** for engineering communications, **HTTPS/TLS** for embedded web diagnostics, **Role-Based Access Control (RBAC)** via EcoStruxure Control Expert Security Editor, **digitally signed firmware verification**, and **syslog** event forwarding to the OT SIEM.
2. **Restrict IP Access Control Lists (ACLs) Inside the Controller:** Configure the Ethernet Access Control table on Modicon communication modules (`BMXNOC` / `BMENOC` / CPU Ethernet) to permit `502/TCP` **only** from exact authorized HMI, SCADA, and EWS IP addresses.
3. **Disable Unused Legacy Services:** Explicitly turn off FTP, HTTP (port 80), TFTP, SNMP (or restrict SNMPv3 read-only), and unused Ethernet ports in the hardware configuration before deployment.
4. **Protocol-Aware Firewall Filtering:** Deploy an OT stateful firewall between Level 2/3 and Modicon cells that permits **only `FC 01–04` (reads)** from historians and **blocks `FC 90 (0x5A)` UMAS** from every host except the dedicated Engineering Workstation during maintenance windows!
5. **Physical Memory Protect & Project Passwords:** Protect EcoStruxure Control Expert project files (`.stu`/`.sta`) with strong application passwords and enable SD-card write protection where supported.

---

## 3. Passive Monitoring & Operational Safety

- **Wireshark / Suricata Detection:** Monitor `modbus.func_code == 90` (`0x5A`) passively across all Modicon subnets; **any `FC 90` packet originating from a non-EWS IP is an immediate High/Critical alert!**
- **Operational Safety:** Changing Ethernet ACL tables or enabling IPsec on an M580 requires a coordinated Control Expert build/download—validate changes on a spare M580 lab rack before applying during a scheduled outage.

---

## 4. References

- Schneider Electric Modicon M580 Cybersecurity Reference Manual & Trust Center — [https://www.se.com/ww/en/work/support/cybersecurity/overview.jsp](https://www.se.com/ww/en/work/support/cybersecurity/overview.jsp)
- Schneider Electric Security Notifications — [https://www.se.com/ww/en/work/support/cybersecurity/security-notifications.jsp](https://www.se.com/ww/en/work/support/cybersecurity/security-notifications.jsp)
- CISA ICS Advisories (Modicon) — [https://www.cisa.gov/news-events/ics-advisories](https://www.cisa.gov/news-events/ics-advisories)
