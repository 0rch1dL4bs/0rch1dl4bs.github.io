---
title: "PROFINET Protocol Security & Analysis"
linkTitle: "04. PROFINET"
weight: 40
description: "10-part technical guide to PROFINET (EtherType 0x8892, UDP 34964): IO-Controller/Device architecture, RT/IRT/DCP protocols, PROFINET Security Classes 1–3, Wireshark dissection, and L2 cell monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "profinet"
  - "siemens"
  - "industrial-protocols"
  - "layer2"
---

## 1. Protocol Overview

**PROFINET** (Process Field Network, maintained by PROFIBUS & PROFINET International — PI) is an Industrial Ethernet standard engineered for high-speed, deterministic real-time communication between controllers and distributed field I/O—bypassing TCP/IP overhead for cyclic real-time frames directly at Ethernet Layer 2.

## 2. Typical Industrial Use Cases

- Discrete factory automation, automotive robotics, motion control, packaging lines, and Siemens-ecosystem process automation connecting PLCs to remote I/O racks, servo drives, and safety devices (PROFIsafe).

## 3. Architecture and Communication Model

PROFINET defines three primary roles:
- **IO-Controller:** The PLC driving automation logic and cyclic I/O exchange.
- **IO-Device:** Field devices (distributed I/O modules, drives, sensors) controlled by the IO-Controller.
- **IO-Supervisor:** Engineering/commissioning workstation (e.g., TIA Portal) used temporarily for diagnostics, device naming, and parameterization.

Communication splits into **NRT** (Non-Real-Time TCP/UDP for configuration/RPC), **RT** (Real-Time direct Layer-2 Ethernet with 1–10 ms cycles), and **IRT** (Isochronous Real-Time hardware-scheduled sub-millisecond motion control).

## 4. Network Ports and Transport Characteristics

- **Layer-2 Real-Time & DCP/PTCP:** Direct Ethernet **EtherType `0x8892`** (VLAN Priority 802.1Q PCP 6; **non-routable across L3 routers**!).
- **Acyclic Context Manager (DCE/RPC):** **`34964/UDP`** (and dynamic high UDP/TCP ports negotiated for diagnostics/configuration).
- **Discovery & Topology:** Uses **PN-DCP** (Discovery and Configuration Protocol, L2 multicast MAC `01:0E:CF:00:00:00`) and **LLDP** (`0x88CC`).

## 5. Packet Structure and Protocol Fields

A PROFINET Real-Time (L2) frame carries:
- Standard Ethernet II + optional 802.1Q VLAN tag (`EtherType 0x8892`),
- **Frame ID (2 bytes):** Identifies frame class (`0xFEFE`/`0xFEFF` = DCP Identify/Set; `0x8000–0xBFFF` = RT cyclic I/O; `0xFC01` = Alarm High; `0xFE01` = Alarm Low),
- **Payload Data** (I/O status & process values or DCP TLV blocks: NameOfStation, IP Parameter),
- **Cycle Counter (2B), Data Status (1B), Transfer Status (1B)**.

## 6. Security Mechanisms and Limitations

- **Classic PROFINET (Security Class 1):** Relies on **physical/Layer-2 cell isolation** ("defense-in-depth perimeter"); PN-DCP `Set` frames and cyclic RT frames are unauthenticated and unencrypted! Any unauthorized device plugged into the Layer-2 cell switch can rename or reassign IPs to IO-Devices via DCP `Set`.
- **Modern PROFINET Security Classes 2 & 3 (PI Specification v2.4x+):** Introduce cryptographic integrity (Class 2) and confidentiality + authentication (Class 3) using X.509 certificates and TLS/DTLS for acyclic RPC plus cryptographic protection of cyclic frames—gradually rolling out on next-generation controllers.

## 7. Common Misconfigurations

- Bridging PROFINET cell VLANs into broad Layer-2 plant networks instead of isolating each machine cell behind an L3 firewall.
- Leaving unused switch ports on the plant floor unlocked (enabling unauthorized physical plug-in and rogue PN-DCP `Set` broadcasts).

## 8. Network Traffic Analysis

Because RT traffic is purely Layer 2, passive monitoring sensors **must tap directly at the cell switch** (L3 routers do not forward `0x8892`). Watch for unexpected **PN-DCP `Set` requests** (`pn_dcp.service_id == 4`) changing station names/IPs or **DCP Factory Reset** requests outside planned commissioning!

## 9. Wireshark Packet Inspection Examples

```text
# All PROFINET Real-Time / DCP frames (EtherType 0x8892)
eth.type == 0x8892 || pn_rt

# Detect PN-DCP Set commands (changing device IP/NameOfStation or Factory Reset!)
pn_dcp.service_id == 4

# Isolate PROFINET acyclic DCE/RPC connection setup (UDP 34964)
pn_io && udp.port == 34964
```

## 10. Defensive Monitoring Recommendations

- Enforce strict **IEEE 802.1X / MAC port security** and shut down unused switch ports on all PROFINET cell switches.
- Monitor passively at the cell switch for any **new MAC emitting `0x8892`** or any **PN-DCP `Set` (`service_id == 4`)** outside scheduled maintenance tickets.

## References

- PROFIBUS & PROFINET International (PI) Security Guidelines — [https://www.profibus.com/technology/profinet](https://www.profibus.com/technology/profinet)
- Wireshark PROFINET Display Filter Reference — [https://www.wireshark.org/docs/dfref/p/pn_dcp.html](https://www.wireshark.org/docs/dfref/p/pn_dcp.html)
