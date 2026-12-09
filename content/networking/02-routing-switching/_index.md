---
title: "Routing & Switching"
linkTitle: "02. Routing & Switching"
description: "Multi-vendor routing and switching guide covering Static, OSPF, EIGRP, HSRP, BGP, MPLS, and CLI references."
weight: 2
category: "Routing & Switching"
tags:
  - "routing"
  - "switching"
  - "mikrotik"
  - "cisco"
  - "ospf"
  - "bgp"
  - "mpls"
---

## Overview

This study area provides a structured, multi-vendor engineering curriculum for IP routing, high availability, and service-provider transport architectures. Topics progress from foundational static routing and multi-WAN failover through enterprise Interior Gateway Protocols (IGPs) to advanced inter-domain BGP traffic engineering and MPLS label switching.

Every technical module pairs vendor-neutral protocol theory with separated, side-by-side implementations for **MikroTik RouterOS** (explicitly contrasting **RouterOS v6** and **RouterOS v7** syntax) and **Cisco IOS**.

## Progressive Curriculum

| Track | Module | Scope & Core Competencies | Vendors |
| :--- | :--- | :--- | :--- |
| **Beginner** | [01. Static, Policy Routing & Failover](/networking/02-routing-switching/01-static-policy-routing-and-failover/) | Routing table lookup, Longest Prefix Match, Administrative Distance, PBR, Basic & Recursive Multi-WAN Failover | MikroTik (v6/v7), Cisco IOS |
| **Intermediate** | [02. OSPF Dynamic Routing](/networking/02-routing-switching/02-ospf-dynamic-routing/) | Link-state theory, Router ID, Neighbor FSM, Multi-area design (IR/BR/ABR/ASBR), DR/BDR election, Cost, OSPF v6 vs v7 | MikroTik (v6/v7), Cisco IOS |
| **Intermediate** | [03. EIGRP, HSRP & Redistribution](/networking/02-routing-switching/03-eigrp-hsrp-and-redistribution/) | EIGRP DUAL & composite metrics, First-Hop Redundancy (HSRP & VRRP), multi-protocol route redistribution & loop prevention | Cisco IOS, MikroTik (v6/v7) |
| **Advanced** | [04. BGP & Path Selection](/networking/02-routing-switching/04-bgp-routing-and-path-selection/) | Autonomous Systems, Path Vector & TCP 179, eBGP/iBGP, Attributes & Best-Path algorithm, Filtering, Aggregation, RR & Confederations | MikroTik (v6/v7), Cisco IOS |
| **Advanced** | [05. MPLS Fundamentals](/networking/02-routing-switching/05-mpls-fundamentals/) | Shim header & MTU, LER/LSR forwarding, LDP & LFIB, Penultimate Hop Popping (PHP), VPLS/L3VPN & MPLS-TE overview | MikroTik (v6/v7), Cisco IOS |
| **Reference** | [06. CLI Command Reference](/networking/02-routing-switching/06-cli-command-reference/) | Production quick-reference tables for Cisco IOS (CCNA), MikroTik RouterOS (v6 vs v7), and TCP/UDP/IP protocol ports | Cisco IOS, MikroTik (v6/v7) |
| **Practice** | [Hands-on Routing Labs](/networking/02-routing-switching/labs/) | Guided topology labs with initial configs, step-by-step solutions, and annotated verification outputs | Cisco IOS |

## Vendor Architecture Coverage

```text
+-------------------------------------------------------------------------+
|                    Study Area 02: Multi-Vendor Scope                    |
+------------------------------------+------------------------------------+
|        MikroTik RouterOS           |             Cisco IOS              |
|  - RouterOS v6 (legacy syntax)     |  - Enterprise IOS / IOS-XE CLI     |
|  - RouterOS v7 (modern FIB/BGP/    |  - Static, Floating Static, IP SLA |
|    OSPF templates & filter rules)  |  - Multi-area OSPF & EIGRP DUAL    |
|  - MTCNA -> MTCRE -> MTCINE depth  |  - HSRP, BGP & MPLS LDP            |
+------------------------------------+------------------------------------+
```

## Study Roadmap & Upcoming Modules

The current curriculum establishes full coverage across MTCNA, MTCRE, CCNA, and MTCINE routing tracks. Planned additions to this study area include:

- **IS-IS (Intermediate System to Intermediate System):** Link-state IGP architecture, NET addressing, Level-1/Level-2 areas, and multi-vendor carrier backbone deployment.
- **VRF & MPLS L3VPN Deep Dive:** Multi-tenant Virtual Routing and Forwarding (VRF-Lite), route leaking, MP-BGP VPNv4 route targets, and end-to-end PE-CE provisioning labs.
