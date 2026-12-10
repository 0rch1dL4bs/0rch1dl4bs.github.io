---
title: "02. Intermediate Networking"
linkTitle: "02. Intermediate"
weight: 20
description: "Intermediate operational networking covering IP routing, static and OSPF dynamic routing, NAT/PAT, DNS and DHCP, stateful firewalls, VPNs, troubleshooting, and Zero Trust segmentation."
level: "Intermediate"
tags: ["networking", "intermediate", "routing", "ospf", "nat", "firewall", "vpn", "troubleshooting"]
---

With Layer 2 switching, VLANs, and CIDR subnetting under your belt, this section moves into **Layer 3+ network engineering, core services, and defense**. Each guide pairs clear architecture diagrams with verified Cisco IOS, MikroTik RouterOS v7, and modern Linux commands.

## Learning Path

1. [01. Routing Fundamentals](/networking/02-intermediate/01-routing-fundamentals/) — Packet forwarding, routing tables, longest prefix match, default gateways, and administrative distance vs. metrics.
2. [02. Static and Dynamic Routing](/networking/02-intermediate/02-static-and-dynamic-routing/) — Static and floating failover routes plus single-area OSPF fundamentals on Cisco IOS and MikroTik RouterOS v7.
3. [03. Network Address Translation (NAT)](/networking/02-intermediate/03-nat/) — Static NAT, Dynamic NAT, PAT (Overload / Masquerade), and Inside/Outside Local vs. Global terminology.
4. [04. DNS and DHCP](/networking/02-intermediate/04-dns-and-dhcp/) — DHCP DORA, relay agents, Cisco DHCP snooping, DNS hierarchy, essential record types, and `dig` inspection.
5. [05. Firewall Fundamentals](/networking/02-intermediate/05-firewall-fundamentals/) — Stateless ACLs vs. stateful inspection, default-deny design, LAN/WAN/DMZ zones, and hardened RouterOS v7 rules.
6. [06. VPN Fundamentals](/networking/02-intermediate/06-vpn-fundamentals/) — Site-to-site vs. remote-access tunnels and comparing WireGuard, IPsec (IKEv2), and OpenVPN.
7. [07. Network Troubleshooting](/networking/02-intermediate/07-network-troubleshooting/) — Structured troubleshooting workflows using modern Linux (`ip`, `ss`, `dig`, `tcpdump`), Cisco IOS, and RouterOS v7 tools.
8. [08. Network Security and Segmentation](/networking/02-intermediate/08-network-security-and-segmentation/) — Defense in depth, DMZ and management isolation, port security, and the CISA Zero Trust Maturity Model v2.0.

After working through these guides, reinforce Layer 3 services hands-on in [Part 3: Practical Networking Labs](/networking/03-labs/).
