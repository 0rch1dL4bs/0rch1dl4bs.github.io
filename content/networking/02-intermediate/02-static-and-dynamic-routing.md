---
title: "Static and Dynamic Routing"
linkTitle: "02. Static & Dynamic Routing"
weight: 20
description: "Configure static routes, default routes, floating static failover, and single-area OSPF dynamic routing on Cisco IOS and MikroTik RouterOS v7."
level: "Intermediate"
tags: ["networking", "intermediate", "routing", "static-routing", "ospf", "cisco", "mikrotik"]
---

## Introduction

### What You Will Learn
- How to configure **static routes**, **default routes**, and **floating static routes** for automated WAN failover.
- When to move from static routing to a **dynamic routing protocol**.
- Single-area **OSPFv2 (Open Shortest Path First)** fundamentals: Router ID, Hello/Dead timers, neighbor states, Cost metric, and DR/BDR election.
- Verified **Cisco IOS** and **MikroTik RouterOS v7** OSPF configuration and diagnostic commands.

### Why It Matters
Small stub networks work cleanly with static routes, but as soon as an organization runs multiple campuses, redundant WAN links, or branch routers, manually updating routes during a link outage is slow and error-prone. OSPF automatically discovers topology changes and recalculates loop-free shortest paths in seconds.

### Prerequisites
- [01. Routing Fundamentals](/networking/02-intermediate/01-routing-fundamentals/)

---

## Fundamentals

Routers populate their routing tables in three ways:
1. **Directly Connected Networks:** Automatically learned when an interface is assigned an IP address and brought up.
2. **Static Routes:** Manually typed by an administrator. They consume almost zero CPU/bandwidth and never advertise topology information, making them ideal for stub links and predictable default gateways.
3. **Dynamic Routing Protocols:** Routers exchange network reachability updates automatically and compute optimal paths using an algorithm.

### Floating Static Routes (Simple Failover)
A **floating static route** is a backup static route given a **higher Administrative Distance** than the primary route (for example, AD `10` instead of the default AD `1`). While the primary link is up, the backup route stays hidden ("floating") out of the active routing table. If the primary interface drops or fails a reachability check, the backup route immediately takes over.

---

## Core Concepts

### Static vs. Dynamic Routing

| Characteristic | Static Routing | Dynamic Routing (OSPF) |
| :--- | :--- | :--- |
| **Configuration Effort** | Manual per router; scales poorly past ~5–10 routers | Automated route learning across dozens or hundreds of routers |
| **Failure Recovery** | Requires manual change or floating static + link/health check | Automatically reconverges around cut cables or failed routers |
| **CPU & Bandwidth Overhead** | None | Low-to-moderate (Hello packets + LSA updates on changes) |
| **Best Use Cases** | Stub branches, default routes to ISP, simple dual-WAN failover | Multi-router LANs, redundant campus cores, hub-and-spoke WANs |

### Single-Area OSPF Fundamentals (RFC 2328)

**OSPF (Open Shortest Path First)** is an open-standard **link-state** Interior Gateway Protocol (IGP) using **Dijkstra's Shortest Path First (SPF)** algorithm:
- **Area 0 (Backbone Area):** Every OSPF network starts with Area `0` (`0.0.0.0`). In a single-area deployment, all participating router interfaces belong to Area 0 and share an identical **Link-State Database (LSDB)**.
- **Router ID (RID):** A unique 32-bit identifier (formatted like an IPv4 address, e.g., `1.1.1.1`) chosen in this priority order: (1) manually configured `router-id`, (2) highest active Loopback IP, (3) highest active physical interface IP.
- **Cost Metric:** Calculated from interface bandwidth (`Reference Bandwidth / Interface Bandwidth`, Cisco default reference = `100 Mbps`, so FastEthernet = `1` and GigabitEthernet = `1` unless reference bandwidth is raised). Lower total cost wins.
- **Multicast Addresses:** OSPF routers discover peers on broadcast links using multicast `224.0.0.5` (**AllSPFRouters**) and send updates to the DR/BDR on `224.0.0.6` (**AllDRouters**).

#### OSPF Neighbor State Machine
Before two OSPF routers exchange routes, they progress through seven states:

```mermaid
flowchart LR
    DOWN["1. Down"] --> INIT["2. Init<br/>(Hello received)"]
    INIT --> TWOWAY["3. 2-Way<br/>(DR/BDR elected)"]
    TWOWAY --> EXSTART["4. ExStart<br/>(Master/Slave)"]
    EXSTART --> EXCHANGE["5. Exchange<br/>(DBD headers)"]
    EXCHANGE --> LOADING["6. Loading<br/>(LSR/LSU/LSAck)"]
    LOADING --> FULL["7. Full<br/>(LSDB synced)"]
```

#### DR and BDR Election (Broadcast Multi-Access Links)
On shared Ethernet segments with multiple OSPF routers, forming full peer meshes between every pair would flood duplicate updates. Instead, routers elect:
- **DR (Designated Router):** Central synchronization hub for the Ethernet segment.
- **BDR (Backup Designated Router):** Hot standby ready to take over immediately if the DR fails.
- **DROTHERs:** Non-DR/BDR routers stay in **`2-Way`** state with each other and form **`Full`** adjacencies only with the DR and BDR.
- **Election Tie-Breaker:** Highest OSPF interface priority (`0`–`255`, default `1`; priority `0` opts out), then highest **Router ID**. Election is **non-preemptive**—a newly booted router with a higher Router ID will not steal the DR role until the current DR/BDR fails or OSPF resets.

> **Troubleshooting Tip:** If two OSPF peers stall in `Init` or never form an adjacency, verify matching **Area ID**, **Subnet Mask**, **Hello/Dead timers** (default `10s / 40s` on broadcast links), **Authentication**, and **Interface MTU**.

---

## Practical Examples

### 1. Cisco IOS: Static, Default, and Floating Static Failover
```cisco
! Primary default route via ISP-1 (default AD = 1)
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.1

! Floating backup default route via ISP-2 (higher AD = 10)
R1(config)# ip route 0.0.0.0 0.0.0.0 198.51.100.1 10

! Specific static route to a remote branch subnet
R1(config)# ip route 10.20.0.0 255.255.255.0 10.1.1.2
```

### 2. Cisco IOS: Single-Area OSPF (Area 0)
```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# passive-interface GigabitEthernet0/1
R1(config-router)# network 10.1.1.0 0.0.0.255 area 0
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R1(config-router)# end
```
*(Setting the user-facing LAN port as `passive-interface` advertises the `192.168.10.0/24` subnet into OSPF without sending OSPF Hellos to end-user PCs.)*

Verify on Cisco IOS:
```cisco
R1# show ip ospf neighbor
R1# show ip ospf interface brief
R1# show ip route ospf
```

### 3. MikroTik RouterOS v7: Floating Static + Single-Area OSPF
```routeros
# Primary & floating backup default routes using check-gateway=ping
/ip route add dst-address=0.0.0.0/0 gateway=203.0.113.1 distance=1 check-gateway=ping
/ip route add dst-address=0.0.0.0/0 gateway=198.51.100.1 distance=10

# Single-Area OSPF v2 instance and Area 0
/routing ospf instance add name=ospf-v2 version=2 router-id=1.1.1.1
/routing ospf area add name=backbone area-id=0.0.0.0 instance=ospf-v2

# Attach OSPF to transit link (active) and LAN subnet (passive)
/routing ospf interface-template add area=backbone networks=10.1.1.0/24 type=broadcast
/routing ospf interface-template add area=backbone networks=192.168.10.0/24 passive=yes
```

Verify **active** OSPF interfaces, neighbors, and learned routes on RouterOS v7:
```routeros
/routing ospf interface print
/routing ospf neighbor print
/ip route print where ospf
```
*(Use `/routing ospf interface print` to inspect live operational OSPF interfaces, DR/BDR roles, and timers—not just the configuration template list.)*

---

## Knowledge Check

1. **You configure two default routes on a Cisco router: `ip route 0.0.0.0 0.0.0.0 203.0.113.1` and `ip route 0.0.0.0 0.0.0.0 198.51.100.1 20`. Which route appears in `show ip route` during normal operation, and when does the second route appear?**
<details>
<summary>Show Answer</summary>
Only <code>203.0.113.1</code> (AD <code>1</code>) appears in <code>show ip route</code> during normal operation. The floating static route via <code>198.51.100.1</code> (AD <code>20</code>) enters the routing table only if the primary next hop or exit interface goes down.
</details>

2. **Two OSPF routers on a shared Ethernet link show each other in the `2-Way/DROTHER` state. Is this an error?**
<details>
<summary>Show Answer</summary>
<strong>No—that is completely normal!</strong> On a multi-access Ethernet segment, DROTHER routers intentionally stop at <code>2-Way</code> with other DROTHERs and form <code>Full</code> adjacencies only with the segment's DR and BDR.
</details>

3. **Why is it good practice to mark user-facing LAN interfaces as `passive` in OSPF?**
<details>
<summary>Show Answer</summary>
Marking a LAN interface passive still advertises its IP subnet into OSPF so remote routers can reach it, while stopping OSPF Hello packets from leaving that port—saving bandwidth and preventing a rogue device on the user LAN from forming an unauthorized OSPF neighbor adjacency.
</details>

---

## Further Reading

- [RFC 2328 — OSPF Version 2](https://datatracker.ietf.org/doc/html/rfc2328)
- [MikroTik Documentation — OSPF (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/328135/OSPF)
- [Cisco — OSPF Design Guide](https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/7039-1.html)
- **Hands-On Practice:** [Lab 04: Multi-Area OSPF Configuration](/networking/03-labs/04-ospf-lab/)
- **Next Module:** [03. Network Address Translation (NAT)](/networking/02-intermediate/03-nat/)
