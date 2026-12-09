---
title: "Hands-on Routing Labs"
linkTitle: "Hands-on Routing Labs"
description: "Practical multi-router lab exercises with topologies, initial configs, step-by-step solutions, and CLI verification."
weight: 7
category: "Routing & Switching"
tags:
  - "lab"
  - "routing"
  - "ospf"
  - "cisco"
  - "mikrotik"
---

## Overview

Theory becomes operational muscle memory through repeatable lab execution. Each lab in this section provides a reproducible ASCII topology, clean baseline startup configurations, explicit engineering objectives, step-by-step solutions, and annotated verification outputs so you can validate every routing table and protocol database state inside GNS3, EVE-NG, Containerlab, Packet Tracer, or physical rack hardware.

## Available Labs

| Lab | Title | Protocol / Focus | Platform | Difficulty |
| :--- | :--- | :--- | :--- | :---: |
| **Lab 01** | [Multi-Area OSPF Configuration](/networking/02-routing-switching/labs/01-ospf-lab/) | 2-Area OSPF (Area 0 & Area 1), ABR behavior, three IOS OSPF activation styles, LSDB Type 1/2/3 analysis | Cisco IOS | Intermediate |

## Lab Execution Workflow

1. **Build & Verify Layer 1–3 Baseline:** Apply the initial interface configurations and confirm point-to-point `ping` across every directly connected transit link before enabling any routing protocol.
2. **Complete Tasks Without Peeking:** Implement each requirement manually using the target CLI constraints (e.g., wildcard masks vs interface-level activation).
3. **Validate Control Plane & Data Plane:** Compare your `show ip route` and protocol database outputs (`show ip ospf database`, neighbor states, and end-to-end `ping`/`traceroute`) against the reference outputs.
