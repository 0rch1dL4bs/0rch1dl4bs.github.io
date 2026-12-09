---
title: "FortiGate Advanced: VDOM, HA & SD-WAN"
linkTitle: "06. FortiGate Advanced (VDOM/HA/SD-WAN)"
description: "Advanced FortiGate architecture: multi-tenant VDOMs, FGCP HA clusters, Secure SD-WAN, policy routing, QoS, and IPsec suites."
weight: 6
category: "Network Security"
tags:
  - "fortigate"
  - "ngfw"
  - "vdom"
  - "high-availability"
  - "sd-wan"
  - "ipsec"
  - "security"
  - "advanced"
---

## 1. Overview

In enterprise campuses, multi-tenant data centers, and Managed Security Service Provider (MSSP) networks, a single standalone firewall is not sufficient. Production designs require logical multi-tenancy, zero-downtime hardware redundancy, intelligent multi-WAN application steering, granular policy/identity routing, and strong cryptographic profiles.

This **Advanced FortiGate** guide covers **Virtual Domains (VDOMs)**, **FGCP High Availability (HA)**, **Secure SD-WAN**, **Policy & Identity-Based Routing**, **QoS Traffic Management**, and **IPsec Encryption Standards**.

---

## 2. Virtual Domains (VDOMs) — Multi-Tenant Segmentation

A **Virtual Domain (VDOM)** partitions a single physical FortiGate appliance into multiple independent virtual firewalls. Each VDOM maintains its own isolated:
- Interfaces and VLANs
- Operation mode (**NAT/Route** or **Transparent** independently per VDOM!)
- Routing table (static, OSPF, BGP)
- Firewall policies, NAT rules, UTM profiles, and VPN tunnels
- Delegated administrative accounts

### Multi-Tenant VDOM Architecture

```text
                       +-------------------------------------------------------+
                       |         Physical FortiGate Appliance (Global)         |
                       |   [ Management / Root VDOM ]  (FortiGuard, DNS, HA)   |
                       +-------------+---------------------------+-------------+
                                     |                           |
                    +----------------+-------+           +-------+----------------+
                    |   VDOM-CORP (NAT Mode) |           | VDOM-DMZ (Transparent) |
                    |  - port1 (WAN-A)       |           |  - port3 (Core Trunk)  |
                    |  - port2 (Corp LAN)    |           |  - port4 (Server Farm) |
                    |  - Independent OSPF    |           |  - L2 Bridge Inspection|
                    |  - Corp IPsec VPNs     |           |  - Dedicated IPS/WAF   |
                    +------------------------+           +------------------------+
```

### Operational Benefits of VDOMs

1. **Flexible Mixed Operation Modes:** Run one VDOM in **NAT/Route mode** for edge routing while another VDOM runs in **Transparent mode** for inline Layer 2 inspection on the same chassis.
2. **Easier Delegated Administration:** Per-VDOM administrators only view and modify their assigned tenant or business unit.
3. **Continued Security Isolation:** A misconfiguration or routing fault in one VDOM does not compromise another VDOM's forwarding table or security policies.
4. **Hardware, Power & Rack Savings:** Consolidates multiple dedicated firewalls into a single high-throughput hardware pair.
5. **MSSP Multi-Tenancy:** Supports overlapping private RFC1918 subnets (`192.168.1.0/24`) across separate customer VDOMs cleanly.

---

## 3. High Availability (FGCP Cluster)

**FGCP (FortiGate Clustering Protocol)** pairs two (or more) FortiGate units into a synchronized High Availability cluster so hardware, power, or uplink failures trigger sub-second failover.

### FGCP Active-Passive Architecture

```text
                           [ Upstream WAN Switch / Routers ]
                             |                           |
                       port1 (WAN)                 port1 (WAN)
                             |                           |
                 +-----------+-----------+   +-----------+-----------+
                 |  FortiGate-A (Primary)|   | FortiGate-B (Standby) |
                 |  Priority: 200        |   | Priority: 100         |
                 |                       |   |                       |
                 |  HA1 (Heartbeat) <=========> HA1 (Heartbeat)      |
                 |  HA2 (Session Sync) <======> HA2 (Session Sync)   |
                 +-----------+-----------+   +-----------+-----------+
                             |                           |
                       port2 (LAN)                 port2 (LAN)
                             |                           |
                           [ Downstream Core Switch (L2/LACP) ]
```

### Mandatory HA Prerequisites

All cluster members **must** satisfy strict hardware and software parity:
- **Same FortiGate Model** (e.g., two FortiGate 200F units)
- **Same FortiOS Firmware Version** and build
- **Same Hardware Specifications** (identical NICs, disks, RAM, and FortiGuard/UTM licensing)

### Heartbeat Links & Cluster Modes

- **Heartbeat Links (`HA1`, `HA2`):** Dedicated back-to-back physical links carrying cluster health keepalives, configuration synchronization, and stateful session-table replication (always configure redundant heartbeat ports so a single cable fault does not cause split-brain).
- **Cluster Modes:**
  - **Active-Passive (Most Common):** Primary processes all traffic and synchronizes sessions continuously to Secondary; Secondary takes over immediately upon primary failure.
  - **Active-Active:** Primary terminates sessions and distributes UTM/proxy inspection load across cluster members.
  - **Virtual Clustering (Multi-VDOM HA):** Assigns VDOM Group 1 primary to Unit A and VDOM Group 2 primary to Unit B, utilizing both appliances simultaneously while preserving full failover.

### HA CLI Verification

```fortios
get system ha status
show system ha
get system ha
```

---

## 4. Secure SD-WAN Architecture

Modern distributed enterprises rely heavily on cloud/SaaS applications and unified communications, making backhauling all branch traffic over expensive MPLS links inefficient. **FortiGate Secure SD-WAN** combines intelligent multi-WAN path steering with native NGFW security inspection directly at the branch edge:

- **Direct Internet Access (DIA) with NGFW Security:** Inspects SaaS and Internet traffic locally (IPS, SSL inspection, Web Filter, App Control) without backhauling to headquarters.
- **Performance SLA Health Checks:** Continuously probes latency, jitter, and packet loss across broadband, fiber, MPLS, and LTE/5G uplinks.
- **Application-Aware Steering:** Dynamically steers latency-sensitive traffic (VoIP, video conferencing, ERP) to the highest-quality link and automatically fails over mid-session if a circuit degrades.

---

## 5. Policy Routing & Identity-Based Routes

### How FortiGate Policy Routing Works

When FortiGate forwards a packet, it checks the **Policy Route Table** *before* consulting the standard FIB routing table:

```mermaid
flowchart TD
    In["Incoming Packet"] --> PR["Evaluate Policy Route List Top-to-Bottom"]
    PR --> Match{"Packet Matches Policy Criteria?"}
    Match -->|"No"| Next["Continue to Next Policy Route"]
    Next --> EndList{"End of List?"}
    EndList -->|"No"| PR
    EndList -->|"Yes"| FIB["Standard Routing Table Lookup - FIB"]
    Match -->|"Yes"| HasInfo{"Outgoing Interface & Gateway Specified?"}
    HasInfo -->|"Both Specified"| Forward["Forward via Policy Route"]
    HasInfo -->|"One or Both Omitted"| CheckFIB{"Active Matching Route in FIB?"}
    CheckFIB -->|"Yes"| Forward
    CheckFIB -->|"No"| Next
```

1. FortiGate evaluates policy routes strictly **top-to-bottom**.
2. A valid match requires sufficient forwarding information: at minimum, an **outgoing interface** and a **gateway**.
3. If either parameter is omitted, FortiGate checks the active routing table for a matching route. If none exists, that policy route is skipped and evaluation continues down the list.
4. If no policy route matches, FortiGate falls back to a standard routing table lookup.

### Identity-Based Routing

**Identity-Based Routes** extend policy routing to steer traffic based on authenticated **user or directory group identity** (rather than static source IPs alone):
1. Configure the **Identity-Based Route** (mapping user groups to specific gateways/uplinks).
2. Bind the identity-based route within the corresponding **Firewall Policy** so traffic from specific departments (e.g., Engineering vs. Guest Wi-Fi) exits through distinct WAN links.

---

## 6. QoS Traffic Management

FortiGate enforces Quality of Service (QoS) through three complementary techniques:

| QoS Mechanism | Behavior When Traffic Exceeds Configured Rate | Operational Effect |
| :--- | :--- | :--- |
| **Traffic Policing** | **Immediately drops** excess packets above the threshold | Hard bandwidth cap; triggers TCP retransmissions if aggressive |
| **Traffic Shaping** | **Buffers/queues** excess packets and transmits them smoothly | Smooths bursty traffic and reduces packet drops (adds slight latency) |
| **Queueing** | Prioritizes buffered packets into weighted/priority queues | Guarantees low jitter for voice/control traffic during congestion |

FortiGate supports **Shared Shapers** (aggregate bandwidth guarantee/maximum per policy), **Per-IP Shapers** (fair bandwidth cap per host IP), and **Application/DSCP Traffic Shaping Policies**.

---

## 7. IPsec Encryption Suites & Cryptographic Hygiene

FortiGate supports a broad matrix of symmetric encryption and integrity/hash algorithms for IKE/IPsec VPN tunnels. Legacy compatibility suites (such as `des-md5`, `des-sha1`, `des-sha256`, `des-sha384`, `des-sha512`, `aes128-md5`, and `aes128-sha1`) still exist in FortiOS for backwards interoperability with obsolete equipment, **but must never be chosen for new deployments**.

### Legacy vs. Production Cryptographic Guidance

| Suite Category | Examples | Status | Engineering Recommendation |
| :--- | :--- | :---: | :--- |
| **Deprecated / Broken** | `des-md5`, `des-sha1`, `des-sha256`, `3des-md5`, `aes128-md5` | **Avoid** | DES (56-bit) is trivially brute-forced; MD5 and SHA-1 are vulnerable to collision attacks |
| **Transitional Legacy** | `aes128-sha1` | **Legacy Only** | Use solely when forced to interoperate with unpatchable legacy appliances |
| **Modern Production (Recommended)** | `aes256-sha256`, `aes256-sha384`, **`aes256gcm-prfsha384`**, `chacha20poly1305` | **Standard** | Pair with **IKEv2**, **DH Group 14 / 19 / 20 / 21**, and **Perfect Forward Secrecy (PFS)** |

---

## 8. Advanced Diagnostics (Routing, Sessions & Memory)

When operating multi-VDOM or high-throughput HA clusters, use these FortiOS diagnostic commands to isolate dynamic routing, session state, or daemon memory issues:

```fortios
# Dynamic Routing Verification (BGP & OSPF)
get router info bgp summary
get router info bgp neighbors <neighbor-ip>
get router info bgp network 192.168.1.0
execute router clear bgp ip <neighbor-ip> soft in

get router info ospf status
get router info ospf neighbor
get router info ospf database brief
get router info ospf route

# Targeted Session Table Inspection (NEVER run 'clear' without a filter in production!)
diagnose sys session filter src 172.16.0.10
diagnose sys session filter dport 443
diagnose sys session list

# CPU & High Memory Usage Diagnostics
diagnose hardware sysinfo memory
diagnose sys top 2 20           # Press 'c' (CPU sort), 'm' (memory sort), 'q' to quit
diagnose sys top-mem
# Emergency daemon restart (signal 11 writes crashlog for Fortinet TAC; signal 9 force-kills):
# diagnose sys kill 11 <pid>
```

---

## 9. Next Steps

Continue to encrypted site-to-site and remote-access overlays across MikroTik and Cisco platforms in [VPN & Tunneling Technologies](/networking/04-network-security/07-vpn-and-tunneling/).
