---
title: "EIGRP, First-Hop Redundancy (HSRP/VRRP) & Route Redistribution"
linkTitle: "03. EIGRP, HSRP & Redistribution"
description: "EIGRP DUAL algorithm, HSRP/VRRP gateway high availability, and multi-protocol route redistribution with loop prevention."
weight: 3
category: "Routing & Switching"
tags:
  - "routing"
  - "eigrp"
  - "hsrp"
  - "vrrp"
  - "redistribution"
  - "cisco"
  - "mikrotik"
  - "intermediate"
---

## 1. Overview

Enterprise networks frequently combine multiple routing protocols across acquisitions, branch standards, or campus/WAN boundaries while relying on First-Hop Redundancy Protocols (FHRPs) to eliminate single-gateway outages on access VLANs.

This module covers three closely connected enterprise routing topics:
1. **EIGRP (Enhanced Interior Gateway Routing Protocol)** — Cisco's advanced distance-vector IGP powered by DUAL.
2. **First-Hop Redundancy (HSRP & VRRP)** — Active/Standby virtual gateway failover on Cisco IOS (HSRP) and MikroTik RouterOS (VRRP).
3. **Route Redistribution & Loop Prevention** — Safely exchanging prefixes between OSPF, EIGRP, Static, and Connected domains.

---

## 2. EIGRP (Enhanced Interior Gateway Routing Protocol)

**EIGRP** (RFC 7868, originally Cisco-proprietary) is an advanced distance-vector (often called *hybrid*) classless IGP engineered for fast convergence and minimal protocol chatter.

### Key Characteristics

- **Transport:** Encapsulated in **IP Protocol 88** using Cisco's **Reliable Transport Protocol (RTP)** for guaranteed delivery of Updates, Queries, and Replies.
- **Multicast Address:** `224.0.0.10`.
- **Administrative Distance:** `90` (Internal), `170` (External redistributed), `5` (Summary).
- **Routing Table Code:** `D` (Internal EIGRP), `D EX` (External EIGRP).
- **Three Tables:** Neighbor Table, Topology Table, and Routing Table.

### DUAL Algorithm & Loop-Free Backup Paths

EIGRP computes loop-free paths via the **Diffusing Update Algorithm (DUAL)**:
- **Reported Distance (RD) / Advertised Distance (AD):** The neighbor's own metric to reach the destination network.
- **Feasible Distance (FD):** Total metric from the local router to the destination (Local link cost + Neighbor's RD).
- **Successor:** The primary best next-hop router with the lowest **FD** (installed in the RIB).
- **Feasible Successor (FS):** A pre-computed, loop-free backup next hop stored in the Topology Table for sub-second failover without sending DUAL Queries.
- **Feasibility Condition (FC):** A backup path qualifies as a Feasible Successor **only if its `RD < FD` of the current Successor**.

### Composite Metric Formula

By default, EIGRP calculates its metric using **minimum link Bandwidth** and **cumulative Delay** ($K_1 = 1, K_2 = 0, K_3 = 1, K_4 = 0, K_5 = 0$):

$$\text{Metric (Classic)} = 256 \times \left( \frac{10^7}{\text{Min Bandwidth (kbps)}} + \frac{\sum \text{Delay (}\mu\text{s)}}{10} \right)$$

*(Optional K-values can also incorporate Load and Reliability, though Cisco recommends keeping the default K-values matched across all routers in an Autonomous System.)*

### EIGRP Topology

```text
                       [ R1 (AS 100) ]
                   LAN: 10.10.40.1/24 (Gi0/1)
                          | Gi0/0: 172.16.10.1/30
                          |
                          | Gi0/0: 172.16.10.2/30
                       [ R2 (AS 100) ]
                   LAN: 10.10.50.1/24 (Gi0/1)
```

### Cisco IOS Configuration

```cisco
! ==================== R1 (Cisco IOS) ====================
R1(config)# router eigrp 100
R1(config-router)# eigrp router-id 1.1.1.1
R1(config-router)# no auto-summary
R1(config-router)# passive-interface GigabitEthernet0/1
R1(config-router)# network 172.16.10.0 0.0.0.3
R1(config-router)# network 10.10.40.0 0.0.0.255
R1(config-router)# exit

! ==================== R2 (Cisco IOS) ====================
R2(config)# router eigrp 100
R2(config-router)# eigrp router-id 2.2.2.2
R2(config-router)# no auto-summary
R2(config-router)# passive-interface GigabitEthernet0/1
R2(config-router)# network 172.16.10.0 0.0.0.3
R2(config-router)# network 10.10.50.0 0.0.0.255
R2(config-router)# exit
```

**Verification Commands:**
```cisco
R1# show ip eigrp neighbors
R1# show ip eigrp topology
R1# show ip route eigrp
```

> **Multi-Vendor Interoperability Note:** MikroTik RouterOS does **not** implement EIGRP. In mixed Cisco + MikroTik environments, standardize on **OSPF** (or BGP) as the common open-standard routing protocol, or terminate EIGRP on a Cisco border router and redistribute into OSPF.

---

## 3. First-Hop Redundancy Protocols (HSRP & VRRP)

End hosts typically hold a single static or DHCP-assigned **Default Gateway**. If that gateway router fails, hosts lose all off-subnet connectivity even when a redundant router sits on the same VLAN. **First-Hop Redundancy Protocols (FHRPs)** share a **Virtual IP (VIP)** and **Virtual MAC** across two or more routers so failover is transparent to end hosts.

### Active / Standby Gateway Topology

```text
                        [ Upstream Core / WAN ]
                             /           \
                            /             \
             [ R1: Active (Pri 120) ]   [ R2: Standby (Pri 100) ]
             Gi0/1: 172.16.10.2/24      Gi0/1: 172.16.10.3/24
                       \                     /
                        \   Virtual Gateway /
                         \  VIP: 172.16.10.1
                          \ (HSRP Group 10 / VRRP VRID 10)
                           v               v
                     +---------------------------+
                     |       Access Switch       |
                     +-------------+-------------+
                                   |
                         [ LAN Hosts: 172.16.10.0/24 ]
                         Default GW: 172.16.10.1
```

### HSRP Mechanics (Cisco)

- **Roles:** One **Active** router forwards traffic for the Virtual IP; one **Standby** router monitors Hellos and takes over immediately if the Active fails.
- **Priority:** `0–255` (default `100`). **Highest priority wins** Active role (tie-breaker: highest interface IP).
- **Preemption:** Disabled by default in HSRP! Configure `standby <group> preempt` so a recovered higher-priority router reclaims the Active role (optionally with `preempt delay` to let IGP routes converge first).
- **Timers:** Default Hello `3s`, Hold `10s`.
- **Virtual MAC:** `0000.0c07.acXX` (HSRPv1) or `0000.0c9f.fXXX` (HSRPv2), where `XX`/`XXX` is the group number in hex.

### Cisco IOS Configuration (HSRP)

```cisco
! ==================== R1 (Active Router) ====================
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 172.16.10.2 255.255.255.0
R1(config-if)# standby version 2
R1(config-if)# standby 10 ip 172.16.10.1
R1(config-if)# standby 10 priority 120
R1(config-if)# standby 10 preempt delay minimum 30
R1(config-if)# standby 10 timers 3 10
R1(config-if)# no shutdown

! ==================== R2 (Standby Router) ====================
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip address 172.16.10.3 255.255.255.0
R2(config-if)# standby version 2
R2(config-if)# standby 10 ip 172.16.10.1
R2(config-if)# standby 10 priority 100
R2(config-if)# standby 10 preempt
R2(config-if)# standby 10 timers 3 10
R2(config-if)# no shutdown
```

Verify with `show standby` and `show standby brief`.

### MikroTik RouterOS Configuration (VRRP Equivalent)

HSRP is Cisco-proprietary; MikroTik RouterOS implements the open standard **VRRP (Virtual Router Redundancy Protocol — RFC 5798, IP Protocol 112)**, which is also supported by Cisco IOS (`vrrp <group> ip ...`) for cross-vendor gateway redundancy.

VRRP syntax is identical on **RouterOS v6 and RouterOS v7**:

```routeros
# ==================== R1 (Master — Priority 120) — ROS v6 & v7 ====================
/ip address
add address=172.16.10.2/24 interface=ether2

/interface vrrp
add name=vrrp-lan interface=ether2 vrid=10 priority=120 preemption-mode=yes interval=1s

# Assign Virtual IP as /32 on the VRRP interface (MikroTik best practice)
/ip address
add address=172.16.10.1/32 interface=vrrp-lan

# ==================== R2 (Backup — Priority 100) — ROS v6 & v7 ====================
/ip address
add address=172.16.10.3/24 interface=ether2

/interface vrrp
add name=vrrp-lan interface=ether2 vrid=10 priority=100 preemption-mode=yes interval=1s

/ip address
add address=172.16.10.1/32 interface=vrrp-lan
```

Verify with `/interface vrrp print detail` — the active router shows flag **`RM`** (*Running, Master*), while the standby shows **`B`** (*Backup*).

---

## 4. Route Redistribution & Loop Prevention

**Route Redistribution** injects routes learned from one routing domain (e.g., EIGRP, Static, Connected, or BGP) into another (e.g., OSPF) on a border router running both protocols.

### Multi-Protocol Redistribution Topology

```text
  [ OSPF Domain (Area 0) ]             [ Redistribution Router (ASBR) ]             [ EIGRP Domain (AS 100) ]
    192.168.10.0/24  <--------------->  Gi0/0 (OSPF)  |  Gi0/1 (EIGRP)  <------->   10.20.0.0/24
                                        172.16.1.1/30 |  172.16.2.1/30
```

### Seed Metrics & Protocol Requirements

Because routing protocols use incompatible metrics (OSPF Cost vs EIGRP 5-tuple vs RIP hop count), you must provide a **seed metric** when redistributing:
- **Redistributing into EIGRP:** Default seed metric is **infinity** (routes will NOT be advertised unless you specify `metric <bw> <delay> <rel> <load> <mtu>` or `default-metric`).
- **Redistributing into OSPF:** Default seed metric is Cost `20` as External Type 2 (`E2`). On Cisco IOS, **always append the `subnets` keyword** (`redistribute eigrp 100 subnets`), otherwise IOS redistributes only classful `/8`, `/16`, `/24` networks!

### Preventing Redistribution Routing Loops

When **mutual (two-way) redistribution** occurs across **two or more redundant border routers**, a route redistributed from Domain A into Domain B can be re-advertised back into Domain A with a better Administrative Distance (e.g., OSPF AD `110` beating External EIGRP AD `170`), creating a **routing loop** or **sub-optimal forwarding**.

**Three Essential Loop-Prevention Controls:**
1. **Route Tagging:** Tag routes with an integer (e.g., `tag 100` when entering OSPF, `tag 110` when entering EIGRP) via route-maps/filters, and **deny** re-redistributing routes carrying the remote domain's tag back into their origin domain.
2. **Prefix Filtering:** Explicitly permit only each domain's owned address space using prefix lists / routing filters.
3. **Administrative Distance Tuning:** Adjust per-protocol or per-prefix AD where appropriate so native routes are always preferred over redistributed routes.

### Cisco IOS Configuration (Mutual OSPF <-> EIGRP with Route Tags)

```cisco
! 1. Tag-based route-maps to prevent mutual redistribution loops
ASBR(config)# route-map EIGRP-TO-OSPF deny 10
ASBR(config-route-map)# match tag 110
ASBR(config-route-map)# route-map EIGRP-TO-OSPF permit 20
ASBR(config-route-map)# set tag 100
ASBR(config-route-map)# exit

ASBR(config)# route-map OSPF-TO-EIGRP deny 10
ASBR(config-route-map)# match tag 100
ASBR(config-route-map)# route-map OSPF-TO-EIGRP permit 20
ASBR(config-route-map)# set tag 110
ASBR(config-route-map)# exit

! 2. Redistribute EIGRP into OSPF (include 'subnets' and E1 metric type)
ASBR(config)# router ospf 1
ASBR(config-router)# redistribute eigrp 100 subnets metric-type 1 route-map EIGRP-TO-OSPF
ASBR(config-router)# exit

! 3. Redistribute OSPF into EIGRP (5-tuple metric: BW Delay Reliability Load MTU)
ASBR(config)# router eigrp 100
ASBR(config-router)# redistribute ospf 1 metric 1000000 100 255 1 1500 route-map OSPF-TO-EIGRP
ASBR(config-router)# exit
```

### MikroTik RouterOS Configuration (Redistributing Static/Connected into OSPF)

MikroTik redistributes Connected, Static, RIP, or BGP routes into OSPF directly on the OSPF instance, paired with routing filters to prevent leaking unwanted prefixes.

#### RouterOS v6

```routeros
# Redistribute static routes as External Type 1 (E1) with an out-filter
/routing filter
add chain=ospf-out prefix=10.20.0.0/24 action=accept
add chain=ospf-out action=discard

/routing ospf instance
set default redistribute-static=as-type-1 out-filter=ospf-out
```

#### RouterOS v7

```routeros
# RouterOS v7 uses rule-based filter scripts and unified 'redistribute' parameter
/routing filter rule
add chain=ospf-out rule="if (dst in 10.20.0.0/24) { set ospf-ext-type type1; set ospf-ext-metric 20; accept; }"
add chain=ospf-out rule="reject;"

/routing ospf instance
set [find name=ospf-v2] redistribute=static out-filter-chain=ospf-out
```
