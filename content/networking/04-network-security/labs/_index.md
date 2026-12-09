---
title: "Hands-on Security Labs"
linkTitle: "Hands-on Security Labs"
description: "Hands-on network security labs covering Cisco standard and extended ACLs plus pfSense DoS defense in isolated environments."
weight: 8
category: "Network Security"
tags:
  - "lab"
  - "security"
  - "cisco"
  - "acl"
  - "pfsense"
  - "firewall"
  - "beginner"
  - "intermediate"
---

## Overview

Theory becomes operational skill only when verified on real interfaces, packet captures, and live counters. This lab suite provides three self-contained, reproducible network security exercises with exact topologies, initial device configurations, step-by-step solutions, and verification outputs.

---

## Lab Index

| Lab | Title | Difficulty | Platforms | Core Skills Practiced |
| :---: | :--- | :---: | :--- | :--- |
| **01** | [Standard Numbered ACL Lab](/networking/04-network-security/labs/01-standard-numbered-acl-lab/) | Beginner | Cisco IOS + Linux Hosts | Configuring Standard Numbered ACL `1`, source-IP filtering, inbound interface application, verifying hit counts and ICMP denial |
| **02** | [Extended Named ACL Lab](/networking/04-network-security/labs/02-extended-named-acl-lab/) | Intermediate | Cisco IOS + Linux Hosts | Creating Extended Named ACL `BLOCK_PC1_SERVICES`, filtering TCP ports (23/80/443), inserting mid-list sequence number `15`, port connectivity testing |
| **03** | [pfSense DoS Defense Lab](/networking/04-network-security/labs/03-pfsense-dos-defense-lab/) | Intermediate | pfSense CE + Kali + Ubuntu (VirtualBox) | Building a two-zone WAN/LAN VirtualBox lab, configuring LAN DHCP & static routes, observing `hping3` flood traffic in Wireshark, mitigating and logging via top-ordered WAN Block rules |

---

## Lab Environment Standards & Safety Rules

- **Strict Isolation:** Always execute traffic-generation and DoS defense exercises (Lab 03) exclusively inside an isolated hypervisor network (`LabNet` / host-only / isolated lab VLAN). Never direct `hping3` or flood tools toward production networks or third-party hosts.
- **Verify Baseline First:** In every lab, confirm full baseline reachability (`ping` / routing table) *before* applying any ACL or firewall rule so you can prove the security policy caused the traffic drop.
- **Inspect Counters & Logs:** Always verify security enforcement using both client-side tests and firewall-side counters (`show access-list` on Cisco IOS; **Firewall Logs** and **States** on pfSense).
