---
title: "Network Services"
linkTitle: "03. Network Services"
description: "Core IP infrastructure services: DHCP, ARP, DNS/DoH/DDNS, NTP, NAT/PAT, Multi-WAN Load Balancing, and QoS Traffic Control."
weight: 3
category: "Network Services"
tags: ["network-services", "dhcp", "dns", "ntp", "nat", "qos", "load-balancing", "mikrotik", "cisco", "fortigate"]
---

## Overview

Core network services bridge raw Layer 2/Layer 3 connectivity with usable, resilient, and well-governed production networks. Without automated IP addressing (DHCP), name resolution (DNS), synchronized clocks (NTP), address translation (NAT/PAT), uplink distribution (Load Balancing), and congestion management (QoS), even a perfectly routed topology cannot reliably support modern users or applications.

This study area provides structured engineering guides and hands-on laboratories spanning **MikroTik RouterOS (v6 and v7)**, **Cisco IOS**, and **FortiGate** edge appliances. Every vendor configuration is cleanly separated so you can compare syntax, architecture, and operational trade-offs side by side.

```text
                        CORE NETWORK SERVICES STACK
  +----------------------------------------------------------------------+
  |  CLIENT ACCESS & NAMING                                              |
  |  [ DHCP / Relay / Static ARP ]  <--->  [ DNS / DoH / DDNS ]          |
  +----------------------------------------------------------------------+
  |  SYNCHRONIZATION & EDGE TRANSLATION                                  |
  |  [ NTP Stratum Hierarchy ]      <--->  [ Static NAT / Dynamic / PAT ]|
  +----------------------------------------------------------------------+
  |  TRAFFIC ENGINEERING & RESILIENCE                                    |
  |  [ ECMP / PCC / Nth Multi-WAN ] <--->  [ Mangle / PCQ / HTB QoS ]    |
  +----------------------------------------------------------------------+
```

---

## Study Guides

| # | Guide | Level | Key Topics & Vendors |
| :-: | :--- | :---: | :--- |
| **01** | [DHCP & ARP Services](/networking/03-network-services/01-dhcp-and-arp-services/) | Beginner | DORA lifecycle, DHCP Server/Client/Relay (`ip helper-address`), Static Leases, ARP modes (`enabled`/`reply-only`) — **MikroTik & Cisco** |
| **02** | [DNS, DoH & Dynamic DNS](/networking/03-network-services/02-dns-doh-and-ddns/) | Beginner → Intermediate | Recursive resolution, router DNS cache, RFC 8484 DoH with CA certs, WAN port 53 hardening, IP Cloud & DDNS scripts — **MikroTik & Cisco** |
| **03** | [NTP Time Synchronization](/networking/03-network-services/03-ntp-time-synchronization/) | Beginner | Stratum hierarchy, clock discipline, timezones/DST, RouterOS v6 SNTP vs v7 NTP Server/Client, Cisco NTP master/client — **MikroTik & Cisco** |
| **04** | [NAT & PAT Translation](/networking/03-network-services/04-nat-and-pat-translation/) | Beginner → Intermediate | Inside/Outside Local & Global, Static/Dynamic NAT, PAT/Masquerade, Dst-NAT/Hairpin NAT, FortiGate NAT & VIP — **MikroTik, Cisco & FortiGate** |
| **05** | [Load Balancing & QoS Traffic Control](/networking/03-network-services/05-load-balancing-and-qos-traffic-control/) | Intermediate → Advanced | Dual-WAN ECMP, PCC (ROSv6 vs v7), Nth, Mangle marking, Simple Queue, Burst, PCQ, HTB Queue Tree & Cisco MQC — **MikroTik & Cisco** |

---

## Hands-on Services Labs

Apply theory directly on emulated Cisco IOS topologies with exact initial configurations, step-by-step tasks, and verification outputs. Visit the [Hands-on Services Labs](/networking/03-network-services/labs/) index or jump directly to a lab:

| Lab | Title | Core Skills Practiced |
| :-: | :--- | :--- |
| **Lab 01** | [DHCP Server & Relay Agent Lab](/networking/03-network-services/labs/01-dhcp-and-relay-lab/) | Excluded ranges, `DEMO` DHCP pool, router DHCP client, L3 broadcast boundary & `ip helper-address` |
| **Lab 02** | [NTP Master & Client Lab](/networking/03-network-services/labs/02-ntp-lab/) | Authoritative `ntp master 3`, UTC/EST timezone, recurring EDT summer-time, Stratum 4 convergence |
| **Lab 03** | [Static NAT Lab](/networking/03-network-services/labs/03-static-nat-lab/) | Inside/outside interface roles, 1:1 static translation (`10.1.1.100` ↔ `4.4.4.2`), translation table verification |
| **Lab 04** | [Dynamic NAT Lab](/networking/03-network-services/labs/04-dynamic-nat-lab/) | Standard ACL matching, global NAT pool (`4.4.4.2–4.4.4.3`), multi-client dynamic allocation |
| **Lab 05** | [Port Address Translation (PAT) Lab](/networking/03-network-services/labs/05-pat-overload-lab/) | Interface-based NAT overload (`Gi0/1`), concurrent HTTP sessions from multiple hosts sharing one public IP |

---

## Linux Server Daemons Roadmap

Router-embedded services excel at branch offices, SMB edges, and campus access layers. In larger enterprise and datacenter environments, these same protocols are typically offloaded to dedicated Linux server daemons for high availability, API automation, and massive scale:

| Service | Router Appliances (Covered Here) | Linux Enterprise Daemons (Roadmap / Linux Track) |
| :--- | :--- | :--- |
| **DNS** | MikroTik DNS Cache / DoH, Cisco IOS DNS | **BIND9** (authoritative + DNSSEC), **Unbound** (validating recursive), **PowerDNS** |
| **DHCP** | MikroTik DHCP Server/Relay, Cisco IOS DHCP | **ISC Kea** (REST API + HA failover), **dnsmasq** (lightweight edge/PXE) |
| **NTP** | MikroTik ROSv7 NTP, Cisco IOS NTP | **Chrony** (fast convergence, NTS, PTP hardware timestamping), **NTPsec** |
| **Load Balancing** | MikroTik ECMP / PCC / Nth (L3/L4 WAN) | **HAProxy** (L4/L7 reverse proxy), **NGINX** (HTTP/TLS termination & upstream pools) |

> For Linux server deployments of BIND9, Kea DHCP, Chrony, and NGINX reverse proxies, see [Hands-on Debian and Ubuntu Server Laboratories](/linux/debian-13/02-server-labs/).
