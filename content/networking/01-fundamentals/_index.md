---
title: "01. Networking Fundamentals"
linkTitle: "01. Networking Fundamentals"
description: "Core networking concepts, OSI/TCP-IP models, IPv4/IPv6 subnetting, Ethernet switching, VLANs, and MikroTik/Cisco device basics."
weight: 1
category: "Networking Fundamentals"
tags: ["fundamentals", "networking", "mikrotik", "cisco", "beginner"]
---

## Overview

This study area establishes the theoretical and operational foundation required for modern network engineering. It bridges vendor-neutral protocol mechanics (OSI/TCP-IP, IPv4/IPv6 addressing, CIDR/VLSM, Ethernet switching, VLANs, STP, and Link Aggregation) with practical administration across **MikroTik RouterOS / SwOS** and **Cisco IOS**.

Whether you are preparing for **MTCNA** / **CCNA** certifications or building production enterprise and data center infrastructure, start here before advancing to dynamic routing, network services, firewalling, and observability.

---

## Guides in This Study Area

| # | Guide | Focus Areas | Vendors | Level |
|---|-------|-------------|---------|-------|
| 01 | [OSI & TCP/IP Reference Models](/networking/01-fundamentals/01-osi-and-tcpip-models/) | OSI 7-layer vs TCP/IP 4-layer mapping, encapsulation, Ethernet/IP/TCP/UDP headers, TCP 3-way handshake, ICMP, well-known ports | Vendor-Neutral | Beginner |
| 02 | [IP Addressing, Subnetting & CIDR](/networking/01-fundamentals/02-ip-addressing-subnetting-cidr/) | IPv4 binary & classes, RFC 1918 private vs public space, CIDR & VLSM walkthroughs, ARP, default gateway, DNS, IPv6 essentials | Vendor-Neutral | Beginner–Intermediate |
| 03 | [Ethernet Switching, VLANs & Link Aggregation](/networking/01-fundamentals/03-ethernet-switching-and-vlans/) | MAC learning, collision vs broadcast domains, 802.1Q trunking, Inter-VLAN routing (RoAS/SVI), RSTP, EtherChannel/LACP, Data Center CSS/SwOS | MikroTik & Cisco | Intermediate |
| 04 | [Router & Switch Administration Basics](/networking/01-fundamentals/04-router-and-switch-basics/) | Management access (WinBox 3/4, SSH, Console), Safe Mode, initial WAN/LAN setup, backups (`.backup`/`.rsc`, `startup-config`), upgrades, hardening, Netinstall, CDP/LLDP | MikroTik & Cisco | Beginner–Intermediate |

---

## Hands-on Switching Labs

Apply Layer 2 concepts directly in GNS3, EVE-NG, CML, or Cisco Packet Tracer through four structured Cisco IOS laboratories:

| # | Lab | Core Skills Practiced | Level |
|---|-----|-----------------------|-------|
| 01 | [VLAN Creation & Port Assignment Lab](/networking/01-fundamentals/labs/01-vlan-lab/) | `show vlan brief`, CDP neighbor check, VLAN creation, access port assignment, orphaned port recovery | Beginner |
| 02 | [IEEE 802.1Q Trunking & DTP Lab](/networking/01-fundamentals/labs/02-trunking-lab/) | Interface ranges, 802.1Q encapsulation, DTP `dynamic desirable` / `dynamic auto` vs static `trunk` | Beginner–Intermediate |
| 03 | [EtherChannel Link Aggregation Lab](/networking/01-fundamentals/labs/03-etherchannel-lab/) | Static speed/duplex matching, PAgP (`desirable`/`auto`), `Port-channel1` trunking, LACP 802.3ad comparison | Intermediate |
| 04 | [CDP & LLDP Neighbor Discovery Lab](/networking/01-fundamentals/labs/04-cdp-and-lldp-lab/) | `show cdp neighbors detail`, enabling LLDP globally, disabling LLDP per-interface, inspecting LLDP TLVs | Beginner |

→ Browse the [Hands-on Switching Labs Index](/networking/01-fundamentals/labs/) for emulator prerequisites and topology conventions.

---

## Recommended Learning Path

```mermaid
flowchart LR
    A["01. OSI & TCP/IP"] --> B["02. IP & Subnetting"]
    B --> C["03. Switching & VLANs"]
    B --> D["04. Device Basics"]
    C --> E["Hands-on Labs (01-04)"]
    D --> E
```

| Goal | Recommended Sequence |
|------|----------------------|
| **First-time Network Engineer** | Read Guides **01 → 02 → 04 → 03**, then complete **Labs 01 → 04** in order. |
| **MikroTik (MTCNA) Focus** | Read Guides **01 → 02**, focus on the **MikroTik RouterOS** sections in Guides **04** and **03** (including RouterOS v6 vs v7 and SwOS/CRS). |
| **Cisco (CCNA) Focus** | Read Guides **01 → 02**, focus on the **Cisco IOS** sections in Guides **04** and **03**, then complete all four [Hands-on Switching Labs](/networking/01-fundamentals/labs/). |
| **Data Center & Linux Admin** | Review **02** (CIDR/VLSM & IPv6) and **03** (802.1Q, LACP, RSTP, ToR CSS/CRS switching architecture). |
