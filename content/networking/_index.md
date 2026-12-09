---
title: "Networking"
weight: 40
chapter: false
icon: "network-wired"
description: "Networking fundamentals, routing and switching, core services, security, and observability across MikroTik, Cisco, pfSense, and FortiGate."
---

Welcome to the OrchidLabs **Networking** knowledge base.

This section progresses from **networking fundamentals** to **enterprise routing, security, and data center operations**, combining vendor-neutral concepts with side-by-side configurations for **MikroTik RouterOS (v6 & v7)**, **Cisco IOS**, **pfSense**, and **FortiGate NGFW**, reinforced by hands-on laboratories.

---

## Knowledge Map (Fundamental → Advanced)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                     ORCHIDLABS NETWORKING TRACK                              │
├──────────────────────────────────────────────────────────────────────────────┤
│  01. NETWORKING FUNDAMENTALS  (Beginner)                                     │
│      OSI/TCP-IP · IPv4/CIDR/IPv6 · Switching/VLAN/CSS · RouterOS & IOS       │
│      └─ 4 Switching Labs: VLAN, Trunking, EtherChannel, CDP/LLDP             │
│                                   │                                          │
│                                   ▼                                          │
│  02. ROUTING & SWITCHING      (Beginner → Advanced / MTCNA·MTCRE·MTCINE·CCNA)│
│      Static/Policy/Failover · OSPF · EIGRP/HSRP · BGP · MPLS · CLI Reference │
│      └─ 1 Routing Lab: Single-Area OSPF                                      │
│                                   │                                          │
│                                   ▼                                          │
│  03. NETWORK SERVICES         (Beginner → Advanced)                          │
│      DHCP/ARP · DNS/DoH/DDNS · NTP · NAT/PAT · Load Balancing (ECMP/PCC/Nth) │
│      & QoS (Simple Queue, PCQ, HTB Queue Tree)                               │
│      └─ 5 Services Labs: DHCP Relay, NTP, Static NAT, Dynamic NAT, PAT       │
│                                   │                                          │
│                                   ▼                                          │
│  04. NETWORK SECURITY         (Beginner → Advanced)                          │
│      Zero Trust · MikroTik Firewall & Cisco ACLs · pfSense · FortiGate NGFW  │
│      (Modes, Mini DC LACP/VIP, VDOM/HA/SD-WAN) · VPN & Tunneling             │
│      └─ 3 Security Labs: Standard ACL, Extended ACL, pfSense DoS Defense     │
│                                   │                                          │
│                                   ▼                                          │
│  05. MONITORING & OBSERVABILITY (Beginner → Intermediate)                    │
│      Diagnostics & Troubleshooting Workflows (MikroTik · Cisco · FortiGate)  │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## Study Areas

| # | Study Area | Core Topics & Vendors | Level |
|---|---|---|---|
| **01** | [Networking Fundamentals](/networking/01-fundamentals/) | OSI/TCP-IP models, IPv4/IPv6 addressing, CIDR/VLSM subnetting, Ethernet switching, VLANs, MikroTik CSS/SwOS, RouterOS & Cisco IOS basics + **4 Switching Labs** | Beginner |
| **02** | [Routing & Switching](/networking/02-routing-switching/) | Static & policy routing, recursive failover, OSPF (ROSv6/v7 & Cisco), EIGRP, HSRP, route redistribution, BGP path selection, MPLS fundamentals, CLI reference + **OSPF Lab** | Beginner → Advanced |
| **03** | [Network Services](/networking/03-network-services/) | DHCP & Relay, DNS/DoH & DDNS, NTP, Static/Dynamic NAT & PAT, Multi-WAN Load Balancing (ECMP, PCC, Nth), QoS (Simple Queue, PCQ, HTB) + **5 Services Labs** | Beginner → Advanced |
| **04** | [Network Security](/networking/04-network-security/) | Zero Trust architecture, MikroTik Firewall & Cisco ACL/Port Security, pfSense DoS mitigation, FortiGate NGFW (Basics, Mini DC Deployment, VDOM/HA/SD-WAN), VPN & Tunneling + **3 Security Labs** | Beginner → Advanced |
| **05** | [Monitoring & Observability](/networking/05-monitoring-observability/) | Structured troubleshooting workflows, RouterOS Torch/Graphing/Profile, Cisco IOS diagnostics, FortiGate session/routing/`iperf` triage + SNMP/NetFlow/Prometheus/Grafana roadmap | Beginner → Intermediate |

---

## Learning Materials

- **Network design and architecture guides** with ASCII and Mermaid topologies
- **Side-by-side multi-vendor configurations** comparing MikroTik RouterOS (v6 vs v7), Cisco IOS, pfSense, and FortiGate
- **13 hands-on laboratories** covering switching, routing, core services, NAT/PAT, ACLs, and firewall defense
- **Security hardening practices** from perimeter filtering to Zero Trust and High Availability NGFW deployments
- **Monitoring and troubleshooting workflows** for rapid layer-by-layer fault isolation

All materials are provided for educational and practical technical development purposes.

---

*OrchidLabs — Technical Knowledge Base.*
