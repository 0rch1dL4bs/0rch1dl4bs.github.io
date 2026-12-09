---
title: "Hands-on Services Labs"
linkTitle: "Hands-on Services Labs"
description: "Five hands-on Cisco IOS laboratories covering DHCP Server/Relay, NTP synchronization, Static NAT, Dynamic NAT, and PAT Overload."
weight: 6
category: "Network Services"
tags: ["lab", "cisco", "dhcp", "ntp", "nat", "pat", "beginner", "intermediate", "network-services"]
---

## Overview

These five hands-on laboratories reinforce the core concepts from [03. Network Services](/networking/03-network-services/) using realistic Cisco IOS router, switch, and Linux endpoint topologies (compatible with Cisco CML, GNS3, EVE-NG, or Packet Tracer).

Every lab includes:
- An **exact ASCII topology** matching every device name, interface, and IPv4 subnet.
- Complete **Initial Configuration Commands** to reproduce the starting state cleanly.
- Objective-driven **Lab Tasks** (attempt them yourself before consulting the solution).
- **Step-by-Step Solution** commands with engineering commentary and **Verification** outputs.

---

## Laboratory Index

| Lab | Title | Level | Topology Devices | Core Objectives |
| :-: | :--- | :---: | :--- | :--- |
| **01** | [DHCP Server & Relay Agent Lab](/networking/03-network-services/labs/01-dhcp-and-relay-lab/) | Beginner | `R1`, `R2`, `DHCP_SERVER` | Configure excluded ranges, `DEMO` DHCP pool, router DHCP client, and `ip helper-address` across a routed L3 boundary |
| **02** | [NTP Master & Client Lab](/networking/03-network-services/labs/02-ntp-lab/) | Beginner | `R1`, `INTERNET` | Configure Stratum 3 `ntp master`, UTC/EST timezones, recurring EDT summer-time, and verify Stratum 4 convergence |
| **03** | [Static NAT Lab](/networking/03-network-services/labs/03-static-nat-lab/) | Beginner | `PC1`, `SW1`, `R1`, `INTERNET` | Mark `ip nat inside`/`outside` interfaces and configure 1:1 static NAT (`10.1.1.100` ↔ `4.4.4.2`) |
| **04** | [Dynamic NAT Lab](/networking/03-network-services/labs/04-dynamic-nat-lab/) | Intermediate | `PC1`, `PC2`, `SW1`, `R1`, `INTERNET` | Match inside local subnet with ACL 1, create `POOL` (`4.4.4.2–4.4.4.3`), and verify multi-host dynamic bindings |
| **05** | [Port Address Translation (PAT) Lab](/networking/03-network-services/labs/05-pat-overload-lab/) | Intermediate | `PC1`, `PC2`, `SW1`, `R1`, `INTERNET` | Configure interface-based NAT `overload` on `Gi0/1` and verify concurrent TCP/80 sessions sharing `4.4.4.4` |

---

## Lab Prerequisites

- Familiarity with Cisco IOS EXEC modes (`>`, `#`, `(config)#`, `(config-if)#`).
- Basic understanding of IPv4 subnetting and OSPF Area 0 reachability (pre-loaded in each lab's Initial Configuration).
- Review the corresponding conceptual guides before starting:
  - [01. DHCP & ARP Services](/networking/03-network-services/01-dhcp-and-arp-services/)
  - [03. NTP Time Synchronization](/networking/03-network-services/03-ntp-time-synchronization/)
  - [04. NAT & PAT Translation](/networking/03-network-services/04-nat-and-pat-translation/)
