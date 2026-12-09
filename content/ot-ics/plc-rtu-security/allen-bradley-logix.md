---
title: "Allen-Bradley / Rockwell Logix Security"
linkTitle: "03. Allen-Bradley Logix"
weight: 30
description: "Defensive security controls for Allen-Bradley ControlLogix and CompactLogix controllers: physical keyswitch governance, CIP Security, FactoryTalk Policy Manager, Studio 5000 protection, and backplane isolation."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "allen-bradley"
  - "rockwell"
  - "logix"
  - "cip-security"
---

## Learning Objectives

- Enforce physical **ControlLogix / CompactLogix keyswitch** discipline (`RUN` vs. `REM` vs. `PROG`).
- Deploy **ODVA CIP Security** via **FactoryTalk Policy Manager** and harden **Studio 5000** project files and controller audit logs.
- Eliminate dangerous **multi-NIC chassis backplane CIP bridging** across network security zones.

---

## 1. Platform Security Architecture (ControlLogix & CompactLogix)

Rockwell Automation's **ControlLogix (1756)** and **CompactLogix (5370/5380)** controllers communicate primarily over **EtherNet/IP (`44818/TCP`, `2222/UDP`)** and are programmed using **Studio 5000 Logix Designer**.

### The Physical Keyswitch — Your Strongest Hardware Control
Every ControlLogix/CompactLogix CPU includes a physical three-position keyswitch (remove the physical key and store it in a locked control-room key box!):
- **`RUN` (Recommended Production State):** Executes control logic normally and **physically blocks** remote firmware flashes, online logic edits, program downloads, and remote `STOP` commands over the network!
- **`REM` (Remote Mode — High Risk if Left Permanently!):** Allows Studio 5000 EWS connections to switch the controller remotely into Program mode, edit logic online, or halt execution. Use **only** during approved, time-bounded maintenance tickets.
- **`PROG` (Program Mode):** Halts physical outputs for offline downloads/firmware updates.

---

## 2. Core Vendor-Specific Defensive Controls

1. **Enable CIP Security (`2221/TCP` & `2221/UDP`):** On supported ControlLogix 5580 / CompactLogix 5380 and `1756-EN4TR` modules, deploy **FactoryTalk Policy Manager** to enforce mutual X.509 certificate authentication, TLS/DTLS encryption, and per-zone communication policies.
2. **Prevent Backplane Zone Bridging:** Never install two Ethernet communication modules (`1756-EN2T`/`EN4TR`) connected to **different security zones** (e.g., Level 3 and Level 1) inside the same ControlLogix chassis without explicit CIP Security/Slot-based routing restrictions—otherwise an attacker can route CIP packets across the chassis backplane right past your firewall!
3. **Studio 5000 Source Protection & FactoryTalk AssetCentre:** Protect sensitive Add-On Instructions (AOIs) and routines, disable embedded HTTP/SNMP diagnostics on Ethernet modules where unneeded, and configure automated **controller change detection / golden backup comparison** (e.g., FactoryTalk AssetCentre) plus controller audit log forwarding (`Logix Designer` change logs).
4. **Disable Unused Ethernet Ports & Enforce Switch Port Security:** On dual-port DLR modules (`EN2TR`/`EN4TR`), shut down unused physical ports or lock MAC bindings on managed Stratix/industrial switches.

---

## 3. Passive Monitoring & Operational Safety

- **Passive Detection:** Alert on unexpected `44818/TCP` connections from non-HMI/non-EWS hosts, unauthorized `Write_Tag` (`0x4D`), controller `Stop`/`Reset` (`0x07`/`0x05`), or keyswitch transitions from `RUN` to `REM` captured in controller syslog/HMI tags.
- **Operational Safety:** Turning a keyswitch from `REM` to `RUN` does **not** interrupt running processes, whereas accidentally turning it into `PROG` **immediately stops the PLC and de-energizes outputs**—always verify keyswitch transitions with a qualified controls engineer.

---

## 4. References

- Rockwell Automation Converged Plantwide Ethernet (CPwE) Design & Security Guides — [https://www.rockwellautomation.com/](https://www.rockwellautomation.com/)
- Rockwell Automation Security Advisories — [https://www.rockwellautomation.com/en-us/trust-center/security-advisories.html](https://www.rockwellautomation.com/en-us/trust-center/security-advisories.html)
- ODVA CIP Security Overview — [https://www.odva.org/technology-standards/key-technologies/cip-security/](https://www.odva.org/technology-standards/key-technologies/cip-security/)
