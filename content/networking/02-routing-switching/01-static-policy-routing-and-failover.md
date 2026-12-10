---
title: "Static Routing, Policy Routing & Failover"
linkTitle: "01. Static, Policy Routing & Failover"
description: "Routing lookup, Administrative Distance, static/default routes, Policy-Based Routing, and recursive WAN failover."
weight: 1
category: "Routing & Switching"
tags:
  - "routing"
  - "static-routing"
  - "failover"
  - "pbr"
  - "mikrotik"
  - "cisco"
  - "beginner"
  - "intermediate"
---

## 1. Overview

IP routing is the Layer 3 process of selecting the optimal path and forwarding packets across distinct IP networks. While dynamic routing protocols automate topology discovery at scale, **static routing**, **policy-based routing (PBR)**, and **deterministic WAN failover** remain essential building blocks in every enterprise edge and ISP access network.

This module covers how routers evaluate the Forwarding Information Base (FIB), compares Administrative Distance across Cisco IOS and MikroTik RouterOS, and implements static routing, policy routing, and recursive multi-WAN failover across both **MikroTik RouterOS (v6 vs v7)** and **Cisco IOS**.

---

## 2. Routing Table Fundamentals & Lookup Logic

Every router maintains a **Routing Information Base (RIB)** containing all candidate routes learned from connected interfaces, static entries, and dynamic protocols. Best routes are installed into the **Forwarding Information Base (FIB)** for high-speed packet forwarding.

### Route Types

- **Connected Route:** Automatically installed when an IP address is assigned to an active (`up/up`) interface. Never configure two interfaces on the same router in the same IP subnet (outside of VRF isolation), as this creates routing ambiguity.
- **Static Route:** Manually programmed by an administrator to reach a remote destination prefix via a next-hop IP address or exit interface.
- **Default Route (`0.0.0.0/0`):** The "gateway of last resort" matching all destination IPv4 addresses not matched by a more specific route.
- **Null / Special Static Routes:** Used to drop traffic to specific prefixes without forwarding it to a next hop:
  - **Blackhole (MikroTik) / `Null0` (Cisco):** Silently drops matching packets.
  - **Prohibit (MikroTik):** Drops packets and replies with ICMP *Administratively Prohibited* (Type 3, Code 13).
  - **Unreachable (MikroTik):** Drops packets and replies with ICMP *Host Unreachable* (Type 3, Code 1).

### Longest Prefix Match (LPM)

When forwarding a packet, a router **always selects the most specific matching route** (longest subnet mask) first, regardless of Administrative Distance or metric.

Consider a router with three active routes:

| Destination Prefix | Mask Length | Next Hop |
| :--- | :---: | :--- |
| `0.0.0.0/0` | `/0` | `192.168.100.1` |
| `10.10.10.0/24` | `/24` | `10.10.10.254` |
| `10.10.10.0/25` | `/25` | `10.10.10.253` |

- A packet destined for **`10.10.10.2`** matches all three prefixes, but **`10.10.10.0/25`** wins because `/25` is more specific than `/24` and `/0`.
- A packet destined for **`10.10.10.200`** falls outside `.0–.127`, so **`10.10.10.0/24`** wins.
- A packet destined for **`8.8.8.8`** falls back to **`0.0.0.0/0`**.

### Administrative Distance (AD) Comparison

When multiple routing sources advertise the **exact same prefix and mask length**, the router compares **Administrative Distance (Distance)** — a trustworthiness score from `0` to `255` where **lower values win**. A distance of `255` means the route is untrusted and rejected from the FIB.

| Route Source | Cisco IOS AD | MikroTik RouterOS Distance |
| :--- | :---: | :---: |
| Directly Connected | `0` | `0` |
| Static Route | `1` | `1` |
| EIGRP Summary Route | `5` | *N/A* |
| External BGP (eBGP) | `20` | `20` |
| Internal EIGRP | `90` | *N/A* |
| OSPF | `110` | `110` |
| IS-IS | `115` | *N/A* |
| RIP | `120` | `120` |
| External EIGRP | `170` | *N/A* |
| Internal BGP (iBGP) | `200` | `200` |
| Unreachable / Rejected | `255` | `255` |

---

## 3. Static & Default Routing

Static routing requires **bidirectional reachability**: R1 must know how to reach R2's LAN, and R2 must have a return route back to R1's LAN.

### Two-Router Static Routing Topology

```mermaid
flowchart LR
    PC1["PC-1<br/>192.168.1.2/24<br/>GW: 192.168.1.1"]
    R1["Router 1 (R1)<br/>LAN: eth2/Gi0/1 (192.168.1.1/24)<br/>WAN: eth1/Gi0/0 (10.10.10.1/30)"]
    R2["Router 2 (R2)<br/>WAN: eth1/Gi0/0 (10.10.10.2/30)<br/>LAN: eth2/Gi0/1 (192.168.2.1/24)"]
    PC2["PC-2<br/>192.168.2.2/24<br/>GW: 192.168.2.1"]

    PC1 <--> R1
    R1 <-->|"10.10.10.0/30 Transit"| R2
    R2 <--> PC2
```

### MikroTik RouterOS Configuration

Basic static route syntax in `/ip route` is identical between RouterOS v6 and v7 (v7 simply defaults to `routing-table=main` instead of an empty `routing-mark`).

```routeros
# ==================== Router 1 (R1) — ROS v6 & v7 ====================
/ip address
add address=10.10.10.1/30 interface=ether1
add address=192.168.1.1/24 interface=ether2

/ip route
add dst-address=192.168.2.0/24 gateway=10.10.10.2 comment="To R2 LAN"

# Optional blackhole route (silent drop)
# ROS v6: /ip route add dst-address=198.51.100.0/24 type=blackhole
# ROS v7: /ip route add dst-address=198.51.100.0/24 blackhole

# ==================== Router 2 (R2) — ROS v6 & v7 ====================
/ip address
add address=10.10.10.2/30 interface=ether1
add address=192.168.2.1/24 interface=ether2

/ip route
add dst-address=192.168.1.0/24 gateway=10.10.10.1 comment="To R1 LAN"
```

Verify with `/ip route print`: connected routes show **`DAC`** (*Dynamic, Active, Connected*), and active static routes show **`AS`** (*Active, Static*).

### Cisco IOS Configuration

```cisco
! ==================== Router 1 (R1) ====================
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 10.10.10.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit

! Static route to R2 LAN via next-hop IP
R1(config)# ip route 192.168.2.0 255.255.255.0 10.10.10.2

! Example default route (stub edge) and blackhole (Null0)
R1(config)# ip route 0.0.0.0 0.0.0.0 10.10.10.2
R1(config)# ip route 198.51.100.0 255.255.255.0 Null0

! ==================== Router 2 (R2) ====================
R2(config)# interface GigabitEthernet0/0
R2(config-if)# ip address 10.10.10.2 255.255.255.252
R2(config-if)# no shutdown
R2(config-if)# interface GigabitEthernet0/1
R2(config-if)# ip address 192.168.2.1 255.255.255.0
R2(config-if)# no shutdown
R2(config-if)# exit

R2(config)# ip route 192.168.1.0 255.255.255.0 10.10.10.1
```

Verify with `show ip route` (look for `C` Connected, `L` Local `/32`, `S` Static, and `S*` Candidate Default).

---

## 4. Policy-Based Routing (PBR)

Standard destination-based routing forwards all traffic solely by destination IP. **Policy-Based Routing (PBR)** overrides the default `main` routing table using additional criteria such as source subnet, incoming interface, protocol, or port.

### Dual-ISP Policy Routing Topology

**Scenario:** Corporate LAN (`192.168.10.0/24`) exits via **ISP-1** (`10.1.1.1`), while Guest Wi-Fi (`192.168.20.0/24`) must always exit via **ISP-2** (`10.2.2.1`).

```mermaid
flowchart LR
    CORP["Corp LAN<br/>192.168.10.0/24"]
    GUEST["Guest LAN<br/>192.168.20.0/24"]
    EDGE["Edge Router<br/>Policy-Based Routing"]
    ISP1["ISP-1 GW<br/>10.1.1.1"]
    ISP2["ISP-2 GW<br/>10.2.2.1"]
    INET["Internet"]

    CORP --> EDGE
    GUEST --> EDGE
    EDGE -->|"WAN1 (10.1.1.2/30)"| ISP1 --> INET
    EDGE -->|"WAN2 (10.2.2.2/30)"| ISP2 --> INET
```

### MikroTik RouterOS Configuration

Policy routing is one of the first areas where **RouterOS v6** and **RouterOS v7** diverge significantly:

| Component | RouterOS v6 | RouterOS v7 |
| :--- | :--- | :--- |
| Custom Routing Table | Created implicitly by typing `routing-mark` | **Must be explicitly declared** in `/routing/table` with `fib` enabled |
| Route Parameter | `routing-mark=to-isp2` | `routing-table=to-isp2` |
| Routing Policy Rules | `/ip route rule` | `/routing rule` |

#### RouterOS v6

```routeros
# Default routes (main table uses ISP-1; custom mark uses ISP-2)
/ip route
add dst-address=0.0.0.0/0 gateway=10.1.1.1 comment="Default ISP-1"
add dst-address=0.0.0.0/0 gateway=10.2.2.1 routing-mark=to-isp2 comment="Guest ISP-2"

# Route rule steers Guest subnet to table to-isp2
/ip route rule
add src-address=192.168.20.0/24 action=lookup table=to-isp2
```

#### RouterOS v7

```routeros
# 1. Explicitly create custom FIB table (mandatory in v7)
/routing table
add name=to-isp2 fib

# 2. Add routes using routing-table instead of routing-mark
/ip route
add dst-address=0.0.0.0/0 gateway=10.1.1.1 routing-table=main comment="Default ISP-1"
add dst-address=0.0.0.0/0 gateway=10.2.2.1 routing-table=to-isp2 comment="Guest ISP-2"

# 3. Create policy rule under /routing rule
/routing rule
add src-address=192.168.20.0/24 action=lookup table=to-isp2
```

> **Engineering Note (Mangle vs Routing Rules):** Use `/routing rule` when matching by source IP, destination IP, or interface — it is lightweight and evaluated directly in the routing engine. Use `/ip firewall mangle` (`action=mark-routing` in `prerouting` for transit traffic or `output` for router-originated traffic) only when you must match Layer 4 ports, protocols, or Per-Connection Classifier (PCC). Whenever using Mangle-based policy routing, **disable FastTrack** for marked traffic so packets do not bypass the Mangle table.

### Cisco IOS Configuration

Cisco IOS implements PBR using an Access Control List (ACL) paired with a `route-map` applied inbound on the LAN interface.

```cisco
! 1. Match Guest Wi-Fi source subnet
R1(config)# ip access-list standard ACL-GUEST
R1(config-std-nacl)# permit 192.168.20.0 0.0.0.255
R1(config-std-nacl)# exit

! 2. Define PBR route-map setting next-hop to ISP-2
R1(config)# route-map PBR-GUEST permit 10
R1(config-route-map)# match ip address ACL-GUEST
R1(config-route-map)# set ip next-hop 10.2.2.1
R1(config-route-map)# exit

! 3. Apply inbound on the Guest LAN interface
R1(config)# interface GigabitEthernet0/2
R1(config-if)# ip policy route-map PBR-GUEST
R1(config-if)# exit

! Default route in main RIB handles Corporate LAN via ISP-1
R1(config)# ip route 0.0.0.0 0.0.0.0 10.1.1.1
```

Verify PBR hits with `show route-map PBR-GUEST` and `show ip policy`.

---

## 5. Multi-WAN Failover (Basic & Recursive)

Multi-WAN failover automatically shifts outbound traffic from a primary ISP to a backup ISP when the primary upstream fails, and preempts back once the primary path recovers.

### Dual-ISP Failover Topology

```mermaid
flowchart LR
    LAN["LAN Clients<br/>192.168.88.0/24"]
    EDGE["Edge Router<br/>Recursive Failover / IP SLA"]
    M1["Modem ISP-1<br/>192.168.100.1"]
    M2["Modem ISP-2<br/>192.168.200.1"]
    P1["Canary Target 1<br/>1.1.1.1"]
    P2["Canary Target 2<br/>8.8.8.8"]

    LAN --> EDGE
    EDGE -->|"WAN1 (192.168.100.2/24)"| M1
    M1 -.-x|"Fiber Cut! (Unreachable)"| P1
    EDGE -->|"WAN2 (192.168.200.2/24)"| M2
    M2 -->|"Active Backup Path"| P2
```

```mermaid
flowchart TD
    A[Probe Primary Target 1.1.1.1 via ISP-1] --> B{ICMP Reply?}
    B -- Yes --> C[Primary Route Distance=1 Active]
    B -- No / Timeout --> D[Mark Primary Route Unreachable]
    D --> E[Backup Route Distance=2 Becomes Active]
    E --> F{Primary Target Recovers?}
    F -- Yes --> C
    F -- No --> E
```

### Level 1 vs Level 2 (Recursive) Failover

- **Level 1 (Basic Check-Gateway / Floating Static):** Probes only the directly connected modem IP (`192.168.100.1`) or link status. If the ISP's upstream fiber fails while the local modem remains powered on, pings to `192.168.100.1` still succeed and **failover never triggers**.
- **Level 2 (Recursive Failover / IP SLA Tracking):** Pins specific Internet probe hosts (`1.1.1.1/32` via ISP-1 and `8.8.8.8/32` via ISP-2) and verifies end-to-end Internet reachability before keeping the primary default route active.

### MikroTik RouterOS Configuration

Ensure NAT Masquerade is configured on both WAN interfaces and `add-default-route=no` is set on any WAN DHCP clients.

#### Level 1: Basic Failover (`check-gateway=ping` — Identical in v6 & v7)

`check-gateway=ping` sends an ICMP probe every 10 seconds and declares the gateway unreachable after 2 consecutive timeouts (~20 seconds).

```routeros
/ip route
add dst-address=0.0.0.0/0 gateway=192.168.100.1 distance=1 check-gateway=ping comment="ISP-1 Primary"
add dst-address=0.0.0.0/0 gateway=192.168.200.1 distance=2 check-gateway=ping comment="ISP-2 Backup"
```

#### Level 2: Recursive Failover (`scope` & `target-scope`)

A recursive route resolves its non-directly-connected gateway through another route whose **`scope` is less than or equal to the recursive route's `target-scope`**.

- **RouterOS v6:** Permitted `target-scope=10` on the recursive default route to resolve via a host route with `scope=10`.
- **RouterOS v7:** Enforces stricter nexthop resolution — the recursive default route **must have `target-scope` strictly greater than the resolving route's `scope`** (e.g., host route `scope=10 target-scope=10`, recursive default route `target-scope=11`).

**RouterOS v6:**

```routeros
/ip route
# 1. Pin Internet health-check hosts to their respective ISP gateways
add dst-address=1.1.1.1/32 gateway=192.168.100.1 scope=10 comment="Probe ISP-1"
add dst-address=8.8.8.8/32 gateway=192.168.200.1 scope=10 comment="Probe ISP-2"

# 2. Recursive default routes (target-scope=10 works in v6)
add dst-address=0.0.0.0/0 gateway=1.1.1.1 distance=1 target-scope=10 check-gateway=ping comment="Recursive ISP-1"
add dst-address=0.0.0.0/0 gateway=8.8.8.8 distance=2 target-scope=10 check-gateway=ping comment="Recursive ISP-2"
```

**RouterOS v7 (Recommended — also backward-compatible with v6):**

```routeros
/ip route
# 1. Pin Internet probe hosts with scope=10 and target-scope=10
add dst-address=1.1.1.1/32 gateway=192.168.100.1 scope=10 target-scope=10 comment="Probe ISP-1"
add dst-address=8.8.8.8/32 gateway=192.168.200.1 scope=10 target-scope=10 comment="Probe ISP-2"

# 2. Recursive default routes MUST use target-scope=11 in ROS v7
add dst-address=0.0.0.0/0 gateway=1.1.1.1 distance=1 target-scope=11 check-gateway=ping comment="Recursive ISP-1"
add dst-address=0.0.0.0/0 gateway=8.8.8.8 distance=2 target-scope=11 check-gateway=ping comment="Recursive ISP-2"
```

> **Load Balancing Note (ECMP in v6 vs v7):** For Active/Active ECMP in RouterOS v6, multiple gateways were comma-separated in one route (`gateway=192.168.100.1,192.168.200.1`). In **RouterOS v7**, create **separate route entries with the same `distance=1`** — RouterOS v7 automatically activates ECMP (`AS+`).

### Cisco IOS Configuration

Cisco IOS accomplishes Level 1 failover using **Floating Static Routes** (higher AD on the backup route) and Level 2 upstream health tracking using **IP SLA** + **Enhanced Object Tracking (`track`)**.

#### Level 1: Floating Static Route

```cisco
! Primary default route (default AD = 1)
R1(config)# ip route 0.0.0.0 0.0.0.0 192.168.100.1

! Backup floating static route (AD = 10; installed only if primary is withdrawn)
R1(config)# ip route 0.0.0.0 0.0.0.0 192.168.200.1 10
```

#### Level 2: Floating Static Route with IP SLA Tracking

```cisco
! 1. Pin probe IP 1.1.1.1 strictly out ISP-1 so it never probes over ISP-2
R1(config)# ip route 1.1.1.1 255.255.255.255 192.168.100.1

! 2. Configure ICMP Echo SLA probe every 5 seconds
R1(config)# ip sla 1
R1(config-ip-sla)# icmp-echo 1.1.1.1 source-interface GigabitEthernet0/0
R1(config-ip-sla-echo)# frequency 5
R1(config-ip-sla-echo)# exit
R1(config)# ip sla schedule 1 life forever start-time now

! 3. Attach SLA probe to a track object with hold-down timers
R1(config)# track 1 ip sla 1 reachability
R1(config-track)# delay down 10 up 15
R1(config-track)# exit

! 4. Track primary default route; fall back to floating route (AD 10) if track 1 goes down
R1(config)# ip route 0.0.0.0 0.0.0.0 192.168.100.1 track 1
R1(config)# ip route 0.0.0.0 0.0.0.0 192.168.200.1 10
```

Verify SLA tracking with `show ip sla statistics` and `show track 1`.

---

## 6. Verification & Troubleshooting Checklist

| Diagnostic Step | MikroTik RouterOS (v6 / v7) | Cisco IOS |
| :--- | :--- | :--- |
| Inspect active routing table | `/ip route print` | `show ip route` |
| Inspect static routes only | `/ip route print where static` | `show ip route static` |
| Inspect policy routing rules | `/ip route rule print` (v6) <br> `/routing rule print` (v7) | `show ip policy` <br> `show route-map` |
| Inspect custom FIB tables | *N/A (v6)* <br> `/routing table print` (v7) | `show ip route vrf *` |
| Verify upstream health check | `/ip route print detail` | `show track` / `show ip sla statistics` |
| Trace active egress path | `/tool traceroute 8.8.8.8` | `traceroute 8.8.8.8` |

**Common Pitfalls:**
1. **Missing Return Route:** Ping fails even though the forward static route is active — verify the remote router has a route back to the source subnet.
2. **Missing NAT on Backup WAN:** Failover switches the active route to ISP-2, but LAN clients still lose Internet because `masquerade` / `ip nat outside` was only configured on ISP-1.
3. **RouterOS v7 `FIB` Flag Unchecked:** Custom routing tables in v7 remain inactive unless created with `fib` enabled in `/routing table`.
4. **RouterOS v7 Recursive `target-scope`:** Recursive routes stay inactive (`US` / unreachable) in v7 if `target-scope` equals `scope` instead of being strictly greater (`11 > 10`).
