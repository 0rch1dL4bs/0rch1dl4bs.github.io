---
title: "Modbus/TCP Protocol Security & Analysis"
linkTitle: "01. Modbus/TCP"
weight: 10
description: "Comprehensive 10-part technical guide to Modbus/TCP (port 502/TCP): MBAP header and PDU packet structure, function codes, security limitations, Wireshark dissection, and passive defensive monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "modbus"
  - "industrial-protocols"
  - "wireshark"
---

## 1. Protocol Overview

**Modbus** (created by Modicon in 1979 and maintained by the Modbus Organization) is the most widely deployed open industrial protocol worldwide due to its simplicity and royalty-free specification. **Modbus/TCP** encapsulates classic Modbus request/response Protocol Data Units (PDUs) directly inside TCP/IP packets.

## 2. Typical Industrial Use Cases

- Polling discrete inputs and holding registers between **HMIs/SCADA servers** and **PLCs, RTUs, VFDs, power meters, and smart I/O modules** across water treatment, manufacturing, oil & gas, and building sub-metering.

## 3. Architecture and Communication Model

Modbus/TCP uses a strict synchronous **Client–Server** (historically *Master–Slave*) polling model:
- The **Client** (HMI, SCADA master, or EWS) initiates a TCP connection and sends a Function Code request.
- The **Server** (PLC/RTU) reads or writes its internal 4-table memory map (**Coils** 1-bit R/W, **Discrete Inputs** 1-bit RO, **Input Registers** 16-bit RO, **Holding Registers** 16-bit R/W) and returns a response (or an Exception Code with `FC | 0x80`).

## 4. Network Ports and Transport Characteristics

- **Standard Port:** **`502/TCP`** (cleartext Modbus/TCP).
- **Modbus/TCP Security (TLS):** **`802/TCP`** (defined in Modbus Security Protocol Specification using TLS 1.2+ with X.509 mutual authentication—rarely deployed on legacy field devices).
- **Transport:** Stateful TCP; relies on TCP checksums rather than the serial CRC-16 used in Modbus RTU.

## 5. Packet Structure and Protocol Fields

A Modbus/TCP Application Data Unit (**ADU**) consists of a **7-byte MBAP Header** followed by the **PDU** (Function Code + Data):

```text
+-------------------+---------------+--------+---------+---------------+----------------------+
| Transaction ID    | Protocol ID   | Length | Unit ID | Function Code | Data (Addr/Qty/Vals) |
| (2 bytes)         | (2B: 0x0000)  | (2B)   | (1B)    | (1 byte)      | (Variable, <= 252B)  |
+-------------------+---------------+--------+---------+---------------+----------------------+
|<------------------ 7-Byte MBAP Header -------------->|<------------- PDU ------------------>|
```

Key Function Codes (FC) security analysts must recognize immediately:
- **Read-Only Operations:** `FC 01` (Read Coils), `FC 02` (Read Discrete Inputs), `FC 03` (Read Holding Registers), `FC 04` (Read Input Registers), `FC 43` (Read Device Identification).
- **State-Modifying / Write Operations (High Security Sensitivity):** `FC 05` (Write Single Coil), `FC 06` (Write Single Register), `FC 15 / 0x0F` (Write Multiple Coils), `FC 16 / 0x10` (Write Multiple Registers), `FC 22` (Mask Write Register), `FC 23` (Read/Write Multiple Registers).

## 6. Security Mechanisms and Limitations

- **Native Cleartext Design:** Standard port `502/TCP` has **zero authentication, zero encryption, zero integrity protection beyond TCP, and zero authorization**. Any host able to open a TCP socket to port `502` on a PLC can issue `FC 05`/`FC 06`/`FC 16` writes unless blocked by surrounding network firewalls or controller IP allowlists.
- **Surrounding Infrastructure Controls:** Security depends almost entirely on IEC 62443 zone segmentation, stateful deep-packet-inspection (DPI) OT firewalls restricting write Function Codes by source IP, and passive monitoring.

## 7. Common Misconfigurations

- Exposing port `502/TCP` directly across flat plant networks (or worse, internet-routable gateways).
- Allowing Read-Only Historians or Corporate BI collectors to send unrestricted Modbus write Function Codes instead of restricting conduits to `FC 01–04` only.
- Leaving serial-to-Ethernet Modbus gateways bridging unrestricted Unit IDs (`0x01–0xF7`) to legacy downstream RTUs.

## 8. Network Traffic Analysis

Normal Modbus/TCP traffic is highly **deterministic and periodic**: a specific HMI IP polls specific PLC IPs on fixed intervals (e.g., `FC 03` every 500 ms–2 s). High-priority anomalies include:
- Any **new client IP** connecting to `502/TCP`,
- **Write Function Codes** (`FC 05, 06, 15, 16`) originating from non-authorized hosts (e.g., Historian, IT workstation, or unknown asset),
- Bursts of **Exception Responses** (`modbus.exception_code`, e.g., `Illegal Data Address` indicating register scanning),
- `FC 43` (Device Identification) or `FC 08` (Diagnostics) outside approved maintenance windows.

## 9. Wireshark Packet Inspection Examples

Useful Wireshark display filters for passive Modbus/TCP analysis:
```text
# Show all Modbus/TCP traffic
mbtcp

# Isolate ONLY state-modifying write Function Codes (FC 5, 6, 15, 16)
modbus.func_code in {5, 6, 15, 16}

# Detect Modbus exception errors (potential misconfiguration or unauthorized probing)
modbus.exception_code

# Filter specific client-to-PLC write to a critical holding register (e.g., Register 40001 -> ref 0)
ip.dst == 10.20.10.11 && modbus.func_code == 6 && modbus.reference_num == 0
```

## 10. Defensive Monitoring Recommendations

- Baseline exact `(client_ip, server_ip, unit_id, allowed_func_codes)` tuples passively via **Zeek (`modbus.log`)** and **Suricata (`modbus` app-layer parser)**.
- Alert immediately on any unauthorized `FC 05/06/15/16` write or new Modbus client IP (practiced hands-on in [OT-LAB-02](/ot-ics/labs/ot-lab-02-protocol-analysis/) and [OT-LAB-06](/ot-ics/labs/ot-lab-06-monitoring-detection/)).
- Enforce protocol-aware firewall rules restricting Historian/monitoring hosts to Read Function Codes (`FC 01–04`) only.

## References

- Modbus Application Protocol Specification v1.1b3 — [https://modbus.org/specs.php](https://modbus.org/specs.php)
- Modbus/TCP Security Protocol Specification (Port 802/TLS) — [https://modbus.org/docs/MB-TCP-Security-v21_2018-07-24.pdf](https://modbus.org/docs/MB-TCP-Security-v21_2018-07-24.pdf)
- Wireshark Modbus Display Filter Reference — [https://www.wireshark.org/docs/dfref/m/modbus.html](https://www.wireshark.org/docs/dfref/m/modbus.html)
