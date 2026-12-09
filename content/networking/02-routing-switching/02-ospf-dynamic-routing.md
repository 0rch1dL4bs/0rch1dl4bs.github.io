---
title: "OSPF Dynamic Routing"
linkTitle: "02. OSPF Dynamic Routing"
description: "OSPF link-state concepts, Router ID, neighbor states, multi-area roles, DR/BDR election, and ROS v6/v7 vs Cisco IOS."
weight: 2
category: "Routing & Switching"
tags:
  - "routing"
  - "ospf"
  - "igp"
  - "mikrotik"
  - "cisco"
  - "intermediate"
---

## 1. Overview

**Open Shortest Path First (OSPF)** (RFC 2328 for OSPFv2 / IPv4) is an open-standard, classless **Link-State Interior Gateway Protocol (IGP)** used across multi-vendor enterprise and service-provider backbones. Unlike distance-vector protocols (such as RIP) that only know neighbor hop counts, every OSPF router builds a complete topological map of its area and computes loop-free shortest paths using **Dijkstra's Shortest Path First (SPF)** algorithm.

Key protocol characteristics:
- **Transport:** Encapsulated directly in IP (**IP Protocol 89**) — ensure host/router input firewalls permit Protocol 89.
- **Multicast Addresses:** `224.0.0.5` (**AllSPFRouters**) and `224.0.0.6` (**AllDRouters**).
- **Administrative Distance:** `110` on both Cisco IOS and MikroTik RouterOS.
- **Three Core Tables:**
  1. **Neighbor Table:** Discovered OSPF peers via Hello packets.
  2. **Link-State Database (LSDB):** Identical topological map of all Link-State Advertisements (LSAs) within an area.
  3. **Routing Table (RIB/FIB):** Best loop-free routes selected by running SPF against the LSDB.

---

## 2. Core OSPF Architecture

### Router ID (RID)

Every OSPF router requires a unique 32-bit **Router ID** formatted like an IPv4 address (e.g., `1.1.1.1`). Best practice is to configure a dedicated `/32` **Loopback** interface (Cisco `Loopback0` or MikroTik empty bridge `lo0`) and explicitly assign it as the Router ID so physical interface flaps never destabilize OSPF adjacencies.

If not manually set, automatic election follows:
- **Cisco IOS:** Highest IP address on any active Loopback interface; otherwise highest IP on any active physical interface.
- **MikroTik RouterOS:** Selects an active IP address from the router's interfaces (always configure manually to avoid unpredictable shifts).

### Neighbor Adjacency States

OSPF routers progress through seven Finite State Machine (FSM) states before exchanging full routing topology:

```mermaid
stateDiagram-v2
    [*] --> Down
    Down --> Init: Hello received (own RID not listed)
    Init --> TwoWay: Hello received (own RID listed)
    TwoWay --> ExStart: DR/BDR elected (or P2P link)
    ExStart --> Exchange: Master/Slave & DBD Seq# negotiated
    Exchange --> Loading: DBDs exchanged; LSRs sent for missing LSAs
    Loading --> Full: All LSUs received & acknowledged (LSDB synced)
```

- **2-Way:** Bidirectional communication confirmed. On multi-access (Broadcast) networks, non-DR/BDR routers (`DROTHER`) remain permanently in **`2-Way`** with each other — this is normal.
- **Full:** Complete LSDB synchronization achieved with DR, BDR, or Point-to-Point peers.

### Hierarchical Areas & Router Types

Dividing large OSPF domains into **Areas** (32-bit IDs like `0.0.0.0` or integer `0`) limits LSA flooding and SPF recalculation scope.

```text
                      +--------------------+
                      |    External AS     |
                      | (Internet / BGP)   |
                      +---------+----------+
                                |
                           [  ASBR  ]  (Redistributes external/default routes)
                                |
           +--------------------+--------------------+
           |              Area 0 (Backbone)          |
           |             [ Backbone Router ]         |
           +--------+-----------------------+--------+
                    |                       |
                [  ABR  ]               [  ABR  ]
                    |                       |
          +---------+---------+   +---------+---------+
          |      Area 1       |   |      Area 2       |
          |  [ Internal Rtr ] |   |  [ Internal Rtr ] |
          +-------------------+   +-------------------+
```

**Router Roles:**
- **Internal Router (IR):** All interfaces belong to a single non-backbone area (recommended max ~50–80 routers per area).
- **Backbone Router (BR):** Has at least one interface in Area `0.0.0.0`.
- **Area Border Router (ABR):** Connects one or more non-backbone areas to Area `0.0.0.0`; maintains a separate LSDB per area and injects summary LSAs between areas.
- **Autonomous System Boundary Router (ASBR):** Redistributes external routes (static, connected, BGP, EIGRP) or default routes into OSPF.

**Area Types:**
- **Backbone Area (`0.0.0.0`):** Mandatory transit core. All non-backbone areas must physically connect to Area 0 (or logically via an OSPF **Virtual Link** across a transit non-backbone area as a temporary bridge).
- **Standard Area:** Accepts intra-area, inter-area, and external LSAs.
- **Stub Area:** Blocks external Type 5 LSAs; the ABR injects a default route (`0.0.0.0/0`) to keep edge routing tables small.
- **Not-So-Stubby Area (NSSA):** Blocks Type 5 LSAs from other areas while allowing a local ASBR inside the area to inject external routes as Type 7 LSAs (converted to Type 5 by the ABR).

**Key LSA Types:**
- **Type 1 (Router LSA):** Generated by every router describing its local links; flooded only within its own area.
- **Type 2 (Network LSA):** Generated by the DR on Broadcast/NBMA segments; flooded only within its own area.
- **Type 3 (Summary LSA):** Generated by ABRs to advertise prefixes between areas (`O IA` in Cisco IOS).
- **Type 4 (ASBR Summary LSA):** Generated by ABRs to tell other areas how to reach an ASBR.
- **Type 5 (AS External LSA):** Generated by ASBRs for redistributed external prefixes (`E1` or `E2`).

### Network Types & DR/BDR Election

On multi-access **Broadcast** segments (Ethernet default), forming a full mesh of adjacencies among $N$ routers creates $\frac{N(N-1)}{2}$ adjacencies. To reduce overhead, OSPF elects a **Designated Router (DR)** and **Backup Designated Router (BDR)**. All other routers (`DROTHER`) form Full adjacencies only with the DR and BDR, sending updates to `224.0.0.6` so the DR relays them via `224.0.0.5`.

**DR/BDR Election Rules (RFC 2328):**
1. **Highest OSPF Interface Priority** wins (`0–255`, default `1`). A priority of **`0`** makes a router permanently ineligible to become DR or BDR.
2. Tie-breaker: **Highest Router ID** wins.
3. Election is **non-preemptive** — adding a higher-priority router later will not replace an existing DR until the current DR fails or the OSPF process resets.

> **Important Technical Correction:** Some older MikroTik study materials incorrectly state that the *lowest* priority or *lowest* Router ID wins DR election. Both RFC 2328, Cisco IOS, and MikroTik RouterOS (v6 and v7) strictly elect the **HIGHEST Priority**, then **HIGHEST Router ID**.

| OSPF Network Type | DR/BDR Elected? | Default Hello / Dead | Typical Use Case |
| :--- | :---: | :---: | :--- |
| **Broadcast** | Yes | `10s / 40s` | Multi-router Ethernet LANs / switches |
| **Point-to-Point (`ptp`)** | No | `10s / 40s` | Direct router-to-router links (fastest convergence) |
| **NBMA** | Yes | `30s / 120s` | Non-broadcast multi-access (manual static neighbors) |
| **Point-to-Multipoint (`ptmp`)** | No | `30s / 120s` | Wireless PtMP links where broadcast/multicast is unreliable |

### OSPF Cost & External Metric Types

OSPF selects the path with the **lowest cumulative Cost**:
- **Cisco IOS:** $\text{Cost} = \frac{\text{Reference Bandwidth}}{\text{Interface Bandwidth}}$ (default reference bandwidth = $10^8$ bps = 100 Mbps; thus 100 Mbps, 1 Gbps, and 10 Gbps all default to Cost `1` unless `auto-cost reference-bandwidth` is raised, e.g., to `10000` or `100000`).
- **MikroTik RouterOS:** Defaults to Cost `10` on Ethernet interfaces; tune per interface/template to reflect actual link capacity.
- **External Types (`E1` vs `E2`):**
  - **Type 1 (`E1` / `as-type-1`):** Total metric = External seed cost + Internal OSPF path cost to the ASBR (preferred for multi-ASBR topologies).
  - **Type 2 (`E2` / `as-type-2`):** Evaluates only the external seed cost (ignores internal path cost unless tied).

---

## 3. Lab Topology: 3-Router OSPF Triangle (Area 0)

All three routers operate in Backbone **Area `0.0.0.0`**, using `/30` transit links configured as **Point-to-Point** (eliminating DR/BDR wait timers) and **Passive Interfaces** on user LANs so end hosts cannot inject rogue OSPF Hellos.

```text
                             [ Router 1 (R1) ]
                     Lo0: 1.1.1.1/32  |  LAN: 192.168.1.1/24
                            /                 \
           ether1 / Gi0/0                         ether2 / Gi0/1
           10.12.12.1/30                          10.13.13.1/30
               (Cost 10)                             (Cost 10)
                  /                                     \
           10.12.12.2/30                          10.13.13.2/30
           ether1 / Gi0/0                         ether1 / Gi0/0
      [ Router 2 (R2) ] -------------------------- [ Router 3 (R3) ]
      Lo0: 2.2.2.2/32    ether2/Gi0/1    ether2/Gi0/1  Lo0: 3.3.3.3/32
      LAN: 192.168.2.1/24  10.23.23.1/30  10.23.23.2/30  LAN: 192.168.3.1/24
                                 (Cost 10)
```

---

## 4. Configuration

### MikroTik RouterOS Configuration

OSPF underwent the **largest configuration redesign** between RouterOS v6 and RouterOS v7:

| Feature | RouterOS v6 | RouterOS v7 |
| :--- | :--- | :--- |
| Default Instance & Area | Pre-created (`default` & `backbone`) | **Empty by default** — must manually create Instance & Area |
| Network Activation | `/routing ospf network` (matches subnets) | **`network` menu removed** — replaced by `/routing ospf interface-template` |
| Interface Tuning (`ptp`/`passive`) | Separate `/routing ospf interface` entries | Combined directly inside `interface-template` |
| Default Route Origination | `distribute-default=if-installed-as-type-1` | `originate-default=if-installed` |

#### RouterOS v6

```routeros
# ==================== R1 (RouterOS v6) ====================
/interface bridge add name=lo0
/ip address
add address=1.1.1.1/32 interface=lo0
add address=10.12.12.1/30 interface=ether1
add address=10.13.13.1/30 interface=ether2
add address=192.168.1.1/24 interface=ether3

/routing ospf instance set default router-id=1.1.1.1
/routing ospf network
add network=10.12.12.0/30 area=backbone
add network=10.13.13.0/30 area=backbone
add network=192.168.1.0/24 area=backbone
add network=1.1.1.1/32 area=backbone
/routing ospf interface
add interface=ether1 network-type=point-to-point cost=10
add interface=ether2 network-type=point-to-point cost=10
add interface=ether3 passive=yes

# ==================== R2 (RouterOS v6) ====================
/interface bridge add name=lo0
/ip address
add address=2.2.2.2/32 interface=lo0
add address=10.12.12.2/30 interface=ether1
add address=10.23.23.1/30 interface=ether2
add address=192.168.2.1/24 interface=ether3

/routing ospf instance set default router-id=2.2.2.2
/routing ospf network
add network=10.12.12.0/30 area=backbone
add network=10.23.23.0/30 area=backbone
add network=192.168.2.0/24 area=backbone
add network=2.2.2.2/32 area=backbone
/routing ospf interface
add interface=ether1 network-type=point-to-point cost=10
add interface=ether2 network-type=point-to-point cost=10
add interface=ether3 passive=yes

# ==================== R3 (RouterOS v6) ====================
/interface bridge add name=lo0
/ip address
add address=3.3.3.3/32 interface=lo0
add address=10.13.13.2/30 interface=ether1
add address=10.23.23.2/30 interface=ether2
add address=192.168.3.1/24 interface=ether3

/routing ospf instance set default router-id=3.3.3.3
/routing ospf network
add network=10.13.13.0/30 area=backbone
add network=10.23.23.0/30 area=backbone
add network=192.168.3.0/24 area=backbone
add network=3.3.3.3/32 area=backbone
/routing ospf interface
add interface=ether1 network-type=point-to-point cost=10
add interface=ether2 network-type=point-to-point cost=10
add interface=ether3 passive=yes
```

#### RouterOS v7

```routeros
# ==================== R1 (RouterOS v7) ====================
/interface bridge add name=lo0
/ip address
add address=1.1.1.1/32 interface=lo0
add address=10.12.12.1/30 interface=ether1
add address=10.13.13.1/30 interface=ether2
add address=192.168.1.1/24 interface=ether3

/routing ospf instance add name=ospf-v2 version=2 router-id=1.1.1.1
/routing ospf area add name=backbone area-id=0.0.0.0 instance=ospf-v2
/routing ospf interface-template
add interfaces=ether1,ether2 area=backbone type=ptp cost=10
add interfaces=lo0,ether3 area=backbone passive=yes

# ==================== R2 (RouterOS v7) ====================
/interface bridge add name=lo0
/ip address
add address=2.2.2.2/32 interface=lo0
add address=10.12.12.2/30 interface=ether1
add address=10.23.23.1/30 interface=ether2
add address=192.168.2.1/24 interface=ether3

/routing ospf instance add name=ospf-v2 version=2 router-id=2.2.2.2
/routing ospf area add name=backbone area-id=0.0.0.0 instance=ospf-v2
/routing ospf interface-template
add interfaces=ether1,ether2 area=backbone type=ptp cost=10
add interfaces=lo0,ether3 area=backbone passive=yes

# ==================== R3 (RouterOS v7) ====================
/interface bridge add name=lo0
/ip address
add address=3.3.3.3/32 interface=lo0
add address=10.13.13.2/30 interface=ether1
add address=10.23.23.2/30 interface=ether2
add address=192.168.3.1/24 interface=ether3

/routing ospf instance add name=ospf-v2 version=2 router-id=3.3.3.3
/routing ospf area add name=backbone area-id=0.0.0.0 instance=ospf-v2
/routing ospf interface-template
add interfaces=ether1,ether2 area=backbone type=ptp cost=10
add interfaces=lo0,ether3 area=backbone passive=yes
```

*Tip for ASBR default route propagation:* If R1 connects to an ISP, set `distribute-default=if-installed-as-type-1` (ROS v6) or `originate-default=if-installed` (ROS v7) on R1's OSPF instance.

---

### Cisco IOS Configuration

Cisco IOS supports enabling OSPF via `network <prefix> <wildcard> area <id>` inside router mode **or** directly on interfaces using `ip ospf <process-id> area <id>`.

```cisco
! ==================== R1 (Cisco IOS) ====================
R1(config)# interface Loopback0
R1(config-if)# ip address 1.1.1.1 255.255.255.255
R1(config-if)# interface GigabitEthernet0/0
R1(config-if)# ip address 10.12.12.1 255.255.255.252
R1(config-if)# ip ospf network point-to-point
R1(config-if)# ip ospf cost 10
R1(config-if)# no shutdown
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip address 10.13.13.1 255.255.255.252
R1(config-if)# ip ospf network point-to-point
R1(config-if)# ip ospf cost 10
R1(config-if)# no shutdown
R1(config-if)# interface GigabitEthernet0/2
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit

R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# auto-cost reference-bandwidth 10000
R1(config-router)# passive-interface GigabitEthernet0/2
R1(config-router)# passive-interface Loopback0
R1(config-router)# network 1.1.1.1 0.0.0.0 area 0
R1(config-router)# network 10.12.12.0 0.0.0.3 area 0
R1(config-router)# network 10.13.13.0 0.0.0.3 area 0
R1(config-router)# network 192.168.1.0 0.0.0.255 area 0
! Optional on ASBR with active default route:
! R1(config-router)# default-information originate
R1(config-router)# exit

! ==================== R2 (Cisco IOS — Interface-Level Style) ====================
R2(config)# router ospf 1
R2(config-router)# router-id 2.2.2.2
R2(config-router)# auto-cost reference-bandwidth 10000
R2(config-router)# passive-interface GigabitEthernet0/2
R2(config-router)# exit

R2(config)# interface Loopback0
R2(config-if)# ip address 2.2.2.2 255.255.255.255
R2(config-if)# ip ospf 1 area 0
R2(config-if)# interface GigabitEthernet0/0
R2(config-if)# ip address 10.12.12.2 255.255.255.252
R2(config-if)# ip ospf 1 area 0
R2(config-if)# ip ospf network point-to-point
R2(config-if)# ip ospf cost 10
R2(config-if)# no shutdown
R2(config-if)# interface GigabitEthernet0/1
R2(config-if)# ip address 10.23.23.1 255.255.255.252
R2(config-if)# ip ospf 1 area 0
R2(config-if)# ip ospf network point-to-point
R2(config-if)# ip ospf cost 10
R2(config-if)# no shutdown
R2(config-if)# interface GigabitEthernet0/2
R2(config-if)# ip address 192.168.2.1 255.255.255.0
R2(config-if)# ip ospf 1 area 0
R2(config-if)# no shutdown
```

*(Configure R3 symmetrically with `router-id 3.3.3.3`, `10.13.13.2/30`, `10.23.23.2/30`, and `192.168.3.1/24`.)*

---

## 5. Verification & Troubleshooting

| Check | MikroTik RouterOS (v6 / v7) | Cisco IOS |
| :--- | :--- | :--- |
| Neighbor state (`Full`) | `/routing ospf neighbor print` | `show ip ospf neighbor` |
| Active OSPF interfaces | `/routing ospf interface print` (v6) <br> `/routing ospf interface-template print` (v7) | `show ip ospf interface brief` |
| OSPF routes (`DAo` / `O`) | `/ip route print where ospf` | `show ip route ospf` |
| Link-State Database | `/routing ospf lsa print` | `show ip ospf database` |
| Protocol summary | `/routing ospf instance print` | `show ip protocols` |

### Adjacency Failure Checklist

Two routers **will not reach `Full` adjacency** unless all of the following match on both ends of the link:
1. **Area ID** and **Area Type** (e.g., Stub flag mismatch prevents adjacency).
2. **Subnet Mask** (on multi-access broadcast links) and same IP subnet.
3. **Hello & Dead Intervals** (default `10s / 40s` on Broadcast/PtP).
4. **Authentication type and key** (if enabled).
5. **Interface MTU** — an MTU mismatch causes peers to hang in **`ExStart` / `Exchange`**.
6. **Unique Router IDs** — duplicate Router IDs within the same area cause instability and dropped adjacencies.
7. **Network Type Compatibility** — e.g., `broadcast` on one end and `ptp` on the other will reach `Full`, but SPF will fail to install routes due to mismatched LSA types!

> **Hands-on Practice:** Apply multi-area OSPF concepts directly in [Lab 01: Multi-Area OSPF Configuration](/networking/02-routing-switching/labs/01-ospf-lab/).
