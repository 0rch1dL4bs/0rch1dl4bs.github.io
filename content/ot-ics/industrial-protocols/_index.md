---
title: "Industrial Protocols"
linkTitle: "02. Industrial Protocols"
weight: 20
description: "Deep 10-part technical guides for seven foundational industrial protocols: Modbus/TCP, DNP3, IEC 60870-5-104, PROFINET, EtherNet/IP, OPC UA, and BACnet."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "industrial-protocols"
  - "modbus"
  - "dnp3"
  - "opc-ua"
  - "bacnet"
---

## Overview

Industrial communication protocols were engineered decades ago for **deterministic real-time control, minimal latency, and decades-long interoperability**—not adversarial internet exposure. Many legacy protocols (Modbus/TCP, classic DNP3, IEC 104, BACnet/IP) transmit commands in cleartext with zero built-in authentication, meaning **network segmentation and passive protocol monitoring** serve as primary security controls unless modern secure extensions (OPC UA SecurityPolicies, DNP3 SAv5, IEC 62351, CIP Security, BACnet/SC) are deployed.

Every protocol guide below follows a standardized **10-part technical structure**: Overview, Industrial Use Cases, Architecture & Communication Model, Ports & Transport, Packet Structure, Security Mechanisms & Limitations, Common Misconfigurations, Traffic Analysis, Wireshark Inspection Examples, and Defensive Monitoring Recommendations.

---

## Protocol Coverage Matrix

| Protocol | Primary Sector | Standard Port / Transport | Native Security Extension | Guide |
| :--- | :--- | :--- | :--- | :--- |
| **Modbus/TCP** | Manufacturing, Water, Energy, Oil & Gas | `502/TCP` (`802/TCP` TLS) | Modbus/TCP Security (TLS, rarely deployed) | [Modbus/TCP](/ot-ics/industrial-protocols/modbus-tcp/) |
| **DNP3** | Electric Substations, Water SCADA | `20000/TCP` (or UDP/Serial) | DNP3 Secure Authentication (SAv5) + TLS | [DNP3](/ot-ics/industrial-protocols/dnp3/) |
| **IEC 60870-5-104** | European/Global Electric Grid Telecontrol | `2404/TCP` | IEC 62351-3 (TLS) / 62351-5 | [IEC 60870-5-104](/ot-ics/industrial-protocols/iec-104/) |
| **PROFINET** | Discrete & Process Automation (Siemens ecosystem) | L2 EtherType `0x8892` + `34964/UDP` | PROFINET Security Classes 1–3 | [PROFINET](/ot-ics/industrial-protocols/profinet/) |
| **EtherNet/IP** | North American Manufacturing (Rockwell ecosystem) | `44818/TCP` (Explicit) + `2222/UDP` (Implicit) | ODVA CIP Security (TLS/DTLS) | [EtherNet/IP](/ot-ics/industrial-protocols/ethernet-ip/) |
| **OPC UA** | Cross-Vendor Industrial Data Exchange / MES | `4840/TCP` (Binary / HTTPS) | Built-in X.509 + `SignAndEncrypt` | [OPC UA](/ot-ics/industrial-protocols/opc-ua/) |
| **BACnet** | Building Automation (HVAC, Access, Lighting) | `47808/UDP` (`0xBAC0`) | BACnet/SC (TLS 1.3 WebSockets) | [BACnet](/ot-ics/industrial-protocols/bacnet/) |

Pair these guides with [OT-LAB-02: Industrial Protocol Analysis](/ot-ics/labs/ot-lab-02-protocol-analysis/) to dissect synthetic industrial captures hands-on.
