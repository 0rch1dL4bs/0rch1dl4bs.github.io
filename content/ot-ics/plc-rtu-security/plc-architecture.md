---
title: "PLC & RTU Architecture, Ladder Logic & Engineering Security"
linkTitle: "01. PLC & RTU Architecture"
weight: 10
description: "PLC and RTU hardware/scan-cycle architecture, IEC 61131-3 ladder logic and digital/analog I/O fundamentals, engineering workstation hardening, project integrity, backup/recovery, and change management."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "plc"
  - "rtu"
  - "ladder-logic"
  - "ews"
  - "change-management"
---

## Learning Objectives

- Trace the deterministic **PLC scan cycle** and distinguish **PLCs** from wide-area **RTUs**.
- Read basic **IEC 61131-3 Ladder Logic** rungs involving digital/analog I/O and safety interlocks.
- Harden **Engineering Workstations (EWS)**, protect PLC project files, verify logic/configuration integrity, and enforce resilient backup and Management of Change (MoC) procedures.

---

## 1. PLC vs. RTU Architecture & The Deterministic Scan Cycle

- **PLC (Programmable Logic Controller):** Ruggedized industrial computer executing high-speed, deterministic local control loops (milliseconds) with modular backplane I/O racks (digital inputs/outputs, analog 4–20 mA / 0–10 V modules, communication processors).
- **RTU (Remote Terminal Unit):** Ruggedized field controller designed for harsh, geographically dispersed remote sites (substations, pump stations, pipelines) with battery backup, store-and-forward telemetry buffering, and wide-area protocols (DNP3, IEC 104).

```mermaid
flowchart LR
    IN["1. Read Physical Inputs<br/>Sensors · Switches (4–20mA / 24VDC)"] --> EXEC["2. Execute User Program<br/>Ladder Logic / Structured Text / FBD"]
    EXEC --> OUT["3. Write Physical Outputs<br/>Valves · Pumps · Relays"]
    OUT --> COMM["4. Diagnostics & Communications<br/>HMI Polls · Watchdog Timer Check"]
    COMM --> IN
```

**Security Consequence of the Scan Cycle:** If a malformed network flood or rogue logic loop causes the scan time to exceed the **Watchdog Timer** threshold, the PLC automatically halts (`STOP` / fault state) to protect machinery—turning even a non-malicious IT network scan into a physical plant shutdown!

---

## 2. Educational Ladder Logic & Digital/Analog I/O Fundamentals

Under **IEC 61131-3**, industrial controllers are programmed in Ladder Diagram (`LD`), Function Block Diagram (`FBD`), Structured Text (`ST`), Instruction List (`IL`), or Sequential Function Chart (`SFC`).

### Safe Educational Example: Tank Pump Control with High-Level Interlock
Consider a simplified water storage tank pump controlled by three **Digital Inputs** (`START_BTN`, `STOP_BTN`, `HI_LEVEL_TRIP` normally-closed float switch), one **Analog Input** (`TANK_LEVEL_PCT`, 0–100%), and one **Digital Output** (`PUMP_CMD`):

```text
Rung 1 — Start/Stop Seal-In with Hardware/Software High-Level Interlock:
  |--[ START_BTN ]---+--[ /STOP_BTN ]--[ /HI_LEVEL_TRIP ]--[ LEVEL_LT_85 ]--( PUMP_CMD )--|
  |                  |
  |--[ PUMP_CMD  ]---+
```

- **Reading the Logic:** Pressing `START_BTN` energizes `PUMP_CMD` and seals it in—**ONLY** while `STOP_BTN` is not pressed, `HI_LEVEL_TRIP` has not tripped, and analog `TANK_LEVEL_PCT < 85%`.
- **Why Unauthorized Logic Modification Is Catastrophic:** If an attacker compromises the EWS and silently downloads a modified project removing `[ /HI_LEVEL_TRIP ]` (or forcing `PUMP_CMD = TRUE` while spoofing HMI readings), the tank overflows unless an **independent physical Safety Instrumented System (SIS)** intervenes!

---

## 3. Engineering Workstation (EWS) Security & Project Protection

The **Engineering Workstation** (running TIA Portal, Studio 5000, Control Expert, or GX Works3) is the single highest-privilege IT/OT bridge in a plant because it holds **full read/write/download authority** over Level 1 controllers.

### Hardening & Lifecycle Controls
1. **Dedicated Isolation:** Never browse the internet, read email, or run corporate Office apps on an EWS. Restrict network conduits so the EWS communicates with Level 1 controllers strictly during approved maintenance windows.
2. **Project File Integrity & Access Control:** Store master PLC project archives in a version-controlled, access-controlled OT repository (or dedicated OT backup vault) with **SHA-256 checksums** and offline immutable copies—never leave master `.zap18` / `.acd` files on shared network drives or unencrypted USB sticks!
3. **USB & Removable Media Hygiene:** Enforce physical USB port locks or mandatory **air-gapped media-scanning kiosks** (multi-AV + allowlist) before transferring firmware or project files to an EWS.
4. **Online-vs-Offline Logic Comparison & MoC:** Every PLC logic modification must follow formal **Management of Change (MoC)**: peer engineering review → test on simulator/testbench → scheduled window → physical keyswitch unlock → verified download → **post-change online/offline compare** → return physical keyswitch to `RUN` → commit signed golden backup!

---

## 4. Common Mistakes, Safety & References

- **Common Mistake:** Leaving the vendor commissioning laptop plugged into the plant switch permanently with saved plaintext controller passwords and no verified golden backup of the running PLC logic.
- **Operational Safety Consideration:** Always verify golden backups exist and match the currently running PLC memory **before** any maintenance or security hardening activity—if a controller fails or suffers ransomware on its EWS, verified backups are the difference between a 2-hour recovery and weeks of downtime.
- **References:**
  - CISA: Securing Engineering Workstations & PLCs — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
  - PLC Security Top 20 Secure PLC Coding Practices — [https://plc-security.com/](https://plc-security.com/)
  - Practice reviewing simulated ladder logic & EWS hygiene in [OT-LAB-03: PLC Security Fundamentals](/ot-ics/labs/ot-lab-03-plc-security/).
