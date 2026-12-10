---
title: "03. Practical Networking Labs"
linkTitle: "03. Practical Labs"
weight: 30
description: "Hands-on Cisco IOS networking labs with Mermaid topology diagrams, baseline configs, structured tasks, and verified step-by-step solutions."
level: "Beginner to Intermediate"
tags: ["networking", "labs", "cisco", "ios", "vlan", "trunking", "dhcp", "ospf", "nat", "pat"]
---

Theory becomes instinct only when you configure real interfaces, observe live `show` outputs, and diagnose why traffic fails before fixing it.

This section brings together **five verified Cisco IOS hands-on labs** designed to run in Cisco Packet Tracer, GNS3, EVE-NG, or Cisco Modeling Labs (CML). Every lab features a clean **Mermaid topology diagram**, addressing tables, baseline initial configurations, guided tasks, and verified step-by-step solutions.

## Lab Index

| Lab | Title | Focus Area | Difficulty | Recommended Theory Prerequisite |
| :---: | :--- | :--- | :--- | :--- |
| **01** | [Lab 01: VLAN Creation & Port Assignment](/networking/03-labs/01-vlan-lab/) | VLAN database, CDP discovery, access ports, orphaned port behavior | Beginner | [06. VLANs](/networking/01-fundamentals/06-vlans/) |
| **02** | [Lab 02: IEEE 802.1Q Trunking & DTP](/networking/03-labs/02-trunking-lab/) | `dot1q` trunks, `dynamic desirable`, `dynamic auto`, static trunking | Beginner | [06. VLANs](/networking/01-fundamentals/06-vlans/) |
| **03** | [Lab 03: DHCP Server & Relay Agent](/networking/03-labs/03-dhcp-and-relay-lab/) | Cisco IOS DHCP pools, exclusions, `ip helper-address`, `giaddr` | Intermediate | [04. DNS & DHCP](/networking/02-intermediate/04-dns-and-dhcp/) |
| **04** | [Lab 04: Multi-Area OSPF Configuration](/networking/03-labs/04-ospf-lab/) | 3-router 2-area OSPF (Area 0 & Area 1), ABR, LSDB Types 1–3 | Intermediate | [02. Static & Dynamic Routing](/networking/02-intermediate/02-static-and-dynamic-routing/) |
| **05** | [Lab 05: Static NAT & PAT Overload](/networking/03-labs/05-nat-and-pat-lab/) | 1:1 Static NAT + Many:1 PAT Overload with clean private-route isolation | Intermediate | [03. NAT & PAT](/networking/02-intermediate/03-nat/) |

Start with [Lab 01: VLAN Creation & Port Assignment](/networking/03-labs/01-vlan-lab/) and progress in order.
