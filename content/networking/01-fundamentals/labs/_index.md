---
title: "Hands-on Switching Labs"
linkTitle: "Hands-on Switching Labs"
description: "Four hands-on Cisco IOS Layer 2 switching labs covering VLANs, 802.1Q trunking, EtherChannel, and CDP/LLDP discovery."
weight: 5
category: "Networking Fundamentals"
tags: ["fundamentals", "cisco", "ios", "switching", "lab", "beginner"]
---

## Overview

These four hands-on laboratories reinforce the Layer 2 switching, VLAN, trunking, link aggregation, and neighbor discovery concepts covered in [03. Ethernet Switching, VLANs & Link Aggregation](/networking/01-fundamentals/03-ethernet-switching-and-vlans/) and [04. Router & Switch Administration Basics](/networking/01-fundamentals/04-router-and-switch-basics/).

Each lab provides an exact **ASCII topology**, copy-pasteable **Initial Configuration Commands**, structured **Lab Tasks**, a **Step-by-Step Solution**, real **Cisco IOS Verification Outputs**, and **Key Takeaways**.

---

## Lab Catalog

| # | Lab | Topology | Core Skills Practiced | Level |
|---|-----|----------|-----------------------|-------|
| 01 | [VLAN Creation & Port Assignment Lab](/networking/01-fundamentals/labs/01-vlan-lab/) | `SW1`–`SW2`–`SW3` | `show vlan brief`, `show cdp neighbors`, creating VLAN 100, access port assignment, orphaned port behavior after `no vlan` | Beginner |
| 02 | [IEEE 802.1Q Trunking & DTP Lab](/networking/01-fundamentals/labs/02-trunking-lab/) | `SW1`–`SW2`–`SW3` | `interface range`, `switchport trunk encapsulation dot1q`, DTP (`dynamic desirable` / `dynamic auto`) vs static `trunk` | Beginner–Intermediate |
| 03 | [EtherChannel Link Aggregation Lab](/networking/01-fundamentals/labs/03-etherchannel-lab/) | `SW1`–`SW2`–`SW3` Triangle | Static speed/duplex (`no negotiation auto`), PAgP (`desirable`/`auto`), `Port-channel1` 2 Gbps trunk, LACP 802.3ad comparison | Intermediate |
| 04 | [CDP & LLDP Neighbor Discovery Lab](/networking/01-fundamentals/labs/04-cdp-and-lldp-lab/) | `SW1`–`R1` | `show cdp neighbors detail`, `lldp run`, per-interface LLDP filtering (`no lldp transmit`/`receive`), LLDP TLV inspection | Beginner |

---

## Lab Environment Notes

These labs are designed for virtualized Cisco IOS images and work smoothly across major network emulators:

| Platform | Recommended Images | Interface Notes |
|----------|--------------------|-----------------|
| **GNS3 / EVE-NG / Cisco CML** | Cisco `IOSvL2` (switches) + `IOSv` (routers) | Uses `GigabitEthernet0/0` – `GigabitEthernet0/3` exactly as shown in these labs. Requires `switchport trunk encapsulation dot1q` before `switchport mode trunk`. |
| **Cisco Packet Tracer** | Catalyst `3560` / `3650` (L3) or `2960` (L2) + `2911`/`4321` Router | Adjust interface names (e.g., `FastEthernet0/1` or `GigabitEthernet0/1`). On Catalyst `2960` switches, 802.1Q is the only supported encapsulation, so `switchport trunk encapsulation dot1q` is omitted. |

> **Tip Before Starting:** Always apply the **Initial Configuration Commands** block to each device first so hostnames, console hygiene (`logging synchronous`, `no ip domain-lookup`), and baseline interface states match the lab steps.
