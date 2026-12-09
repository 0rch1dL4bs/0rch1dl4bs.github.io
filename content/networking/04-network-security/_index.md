---
title: "04. Network Security"
linkTitle: "04. Network Security"
description: "Zero Trust architecture, MikroTik & Cisco firewalls/ACLs, pfSense, FortiGate NGFW, VPN tunneling, and hands-on security labs."
weight: 4
category: "Network Security"
tags:
  - "security"
  - "zero-trust"
  - "firewall"
  - "acl"
  - "vpn"
  - "mikrotik"
  - "cisco"
  - "pfsense"
  - "fortigate"
  - "beginner"
  - "intermediate"
  - "advanced"
---

## Overview

Network Security protects infrastructure, workloads, and data in transit against unauthorized access, lateral movement, denial-of-service (DoS) attacks, and eavesdropping. Rather than relying on a single perimeter device, modern network engineering applies **defense-in-depth** and **Zero Trust** principles across Layer 2 switches, Layer 3 routers, stateful edge firewalls, Next-Generation Firewalls (NGFW), and encrypted overlay tunnels.

This study area follows a structured progression from **Beginner** to **Advanced** across major enterprise and open-source platforms (**MikroTik RouterOS**, **Cisco IOS**, **pfSense**, and **FortiGate FortiOS**), paired with three repeatable hands-on labs.

> **Looking for Linux host-level firewalls (`nftables` / `iptables`), SSH hardening, or WireGuard/OpenVPN on Linux servers?**
> See the dedicated Linux host security track in [Debian 13 — 03. Networking & Security](/linux/debian-13/03-networking-security/).

---

## Security Architecture Layers

```text
                       [ Untrusted Internet / WAN ]
                                    |
                     +--------------+--------------+
                     |   Edge NGFW / Firewall      |  <- FortiGate / pfSense / MikroTik
                     |  (Stateful Filter, IPS,     |     DoS Defense, VIP/DNAT, VPN
                     |   App Control, Web Filter)  |
                     +--------------+--------------+
                                    |  802.3ad LACP / 802.1Q Trunk
                     +--------------+--------------+
                     |  Distribution Router / L3   |  <- Cisco IOS / MikroTik
                     |  (Extended ACLs, Policy     |     Inter-VLAN Segmentation
                     |   Routing, Micro-Segment)   |
                     +--------------+--------------+
                                    |
                     +--------------+--------------+
                     |  Access Switch (Layer 2)    |  <- Cisco Catalyst / Bridge VLAN
                     |  (Port Security, BPDU Guard,|     DHCP Snooping, Static ARP
                     |   VLAN Isolation)           |
                     +--------------+--------------+
                                    |
                     +--------------+--------------+
                     |  Servers & Endpoints        |  <- Linux nftables, Zero Trust
                     |  (Host Firewall, Identity,  |     Continuous Verification
                     |   Encrypted Tunnels)        |
                     +-----------------------------+
```

---

## Study Progression Path

| Order | Guide | Level | Platform / Scope | Key Topics |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [Zero Trust Network Architecture](/networking/04-network-security/01-zero-trust-network-architecture/) | Beginner | Vendor-Neutral | Perimeter vs. Zero Trust, six pillars, NIST guidelines, continuous risk scoring, adoption roadmap |
| 2 | [Firewalls & ACLs: MikroTik & Cisco](/networking/04-network-security/02-firewalls-and-acls-mikrotik-cisco/) | Beginner → Intermediate | MikroTik ROS v6/v7 & Cisco IOS | Stateful chains, connection tracking, website blocking, TTL anti-tethering, Cisco ACLs, Port Security, SSH |
| 3 | [pfSense Firewall & DoS Mitigation](/networking/04-network-security/03-pfsense-firewall-and-dos-mitigation/) | Beginner → Intermediate | pfSense CE | WAN/LAN segmentation, stateful rule order, DHCP, SYN/ICMP flood concepts, rate-limiting & hardening |
| 4 | [FortiGate NGFW Fundamentals](/networking/04-network-security/04-fortigate-ngfw-fundamentals/) | Beginner → Intermediate | FortiGate (FortiOS) | NGFW/UTM stack, NAT/Route vs. Transparent vs. Proxy vs. Virtual Wire Pair, Zones, FortiGuard, Security Fabric |
| 5 | [FortiGate Mini Data Center Deployment](/networking/04-network-security/05-fortigate-mini-dc-deployment/) | Intermediate → Advanced | FortiGate 200F + Cisco Catalyst | Production Mini-DC build: Management, 802.3ad LACP trunking, Service VLAN, Outbound NAT, VIP/DNAT, Logging |
| 6 | [FortiGate Advanced: VDOM, HA & SD-WAN](/networking/04-network-security/06-fortigate-advanced-vdom-ha-sdwan/) | Advanced | FortiGate (FortiOS) | Multi-tenant VDOMs, FGCP High Availability clusters, Secure SD-WAN, Policy/Identity Routing, QoS, IPsec suites |
| 7 | [VPN & Tunneling Technologies](/networking/04-network-security/07-vpn-and-tunneling/) | Intermediate → Advanced | MikroTik ROS v6/v7 & Cisco IOS | Site-to-Site & Remote-Access VPNs, L2TP/IPsec, SSTP, EoIP/GRE/IPIP, WireGuard (v7), legacy PPTP warning, Cisco GRE/IPsec |

---

## Hands-on Security Labs

Apply firewall and access-control theory in isolated virtualized environments:

| Lab | Title | Level | Platforms | Objective |
| :---: | :--- | :---: | :--- | :--- |
| Lab 01 | [Standard Numbered ACL Lab](/networking/04-network-security/labs/01-standard-numbered-acl-lab/) | Beginner | Cisco IOS + Linux Hosts | Filter host-to-server IP traffic using standard numbered ACL `1` |
| Lab 02 | [Extended Named ACL Lab](/networking/04-network-security/labs/02-extended-named-acl-lab/) | Intermediate | Cisco IOS + Linux Hosts | Enforce TCP port-level filtering (Telnet/HTTP/HTTPS) with named ACLs and sequence insertion |
| Lab 03 | [pfSense DoS Defense Lab](/networking/04-network-security/labs/03-pfsense-dos-defense-lab/) | Intermediate | pfSense + Kali + Ubuntu | Build a two-zone VirtualBox firewall lab, observe `hping3` flood traffic in Wireshark, and block/log the attack |

Visit the [Hands-on Security Labs index](/networking/04-network-security/labs/) for prerequisites and topology standards.

---

## Related Tracks & Roadmap

- **Host-Level Linux Security (Available Now):** For server-side packet filtering (`nftables`), port knocking, SSH Certificate Authorities, `fail2ban`/`CrowdSec`, and Linux-native WireGuard/OpenVPN deployments, continue with [Linux — 03. Networking & Security](/linux/debian-13/03-networking-security/).
- **Upcoming Network Security Modules (Roadmap):**
  - **OPNsense Enterprise Firewalls** — Hardened FreeBSD alternative to pfSense with modern REST API and WireGuard integration.
  - **Network IDS/IPS with Suricata** — Inline IPS mode, ET Open rulesets, Eve JSON telemetry, and SIEM ingestion.
  - **Network Security Monitoring with Zeek** — Passive protocol metadata logging (`conn.log`, `dns.log`, `ssl.log`) and threat hunting workflows.
