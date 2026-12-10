---
title: "Routing Fundamentals"
linkTitle: "01. Routing Fundamentals"
weight: 10
description: "Learn how Layer 3 routers forward packets, read routing tables, apply longest prefix match, use default gateways, and evaluate administrative distance vs. metrics."
level: "Intermediate"
tags: ["networking", "intermediate", "routing", "lpm", "administrative-distance"]
---

## Introduction

### What You Will Learn
- How a Layer 3 router strips Layer 2 headers, looks up a destination IP, decrements TTL, and forwards packets hop by hop.
- How **Longest Prefix Match (LPM)** determines which route wins when multiple entries match a destination IP.
- How **Administrative Distance (AD)** and **routing metrics** serve completely different roles in building the routing table.
- How hosts use a **default gateway** and routers use a **default route (`0.0.0.0/0`)**.

### Why It Matters
Routing is how independent subnets become an interconnected enterprise or the global internet. Misunderstanding Longest Prefix Match or Administrative Distance is one of the fastest ways to create asymmetric paths, blackholed traffic, or broken failover links.

### Prerequisites
- [04. Subnetting & CIDR](/networking/01-fundamentals/04-subnetting/)
- [05. Ethernet and Switching](/networking/01-fundamentals/05-ethernet-and-switching/)

---

## Fundamentals

While a switch forwards frames within a single network using MAC addresses, a **router** interconnects distinct IP subnets using **Layer 3 IP addresses**.

When an IPv4 packet arrives on a router's ingress interface, the router performs five operations in microseconds:
1. **De-encapsulate Layer 2:** Verify the Ethernet Frame Check Sequence (FCS) and strip off the incoming Layer 2 frame header.
2. **Validate & Decrement TTL:** Decrease the IPv4 **Time to Live (TTL)** field by `1` (or Hop Limit in IPv6). If TTL reaches `0`, drop the packet and send an ICMP `Time Exceeded` message back to the sender—preventing infinite routing loops.
3. **Routing Table Lookup:** Compare the packet's **Destination IP address** against all prefixes in the routing table (**RIB / FIB**) to pick the best next-hop IP and egress interface.
4. **Resolve Next-Hop Layer 2 Address:** Look up the next-hop router's (or directly attached host's) MAC address via the ARP table.
5. **Re-encapsulate & Transmit:** Wrap the IP packet in a brand-new Layer 2 header (using the router's egress MAC as Source MAC and the next-hop's MAC as Destination MAC) and send it out the egress port.

---

## Core Concepts

### Longest Prefix Match (LPM)

A router's forwarding decision follows **one ironclad rule before anything else: Longest Prefix Match**. Regardless of protocol, metric, or administrative distance, the route with the **most specific subnet mask (longest `/prefix`)** that matches the destination IP always wins.

Suppose a router's routing table holds these four routes, and a packet arrives destined for **`10.10.20.45`**:

| Route Entry | Prefix Length | Matches `10.10.20.45`? | Result |
| :--- | :---: | :---: | :--- |
| `0.0.0.0/0` via `203.0.113.1` | `/0` | Yes (matches everything) | Too broad |
| `10.0.0.0/8` via `172.16.1.1` | `/8` | Yes (`10.x.x.x`) | Less specific |
| `10.10.20.0/24` via `172.16.2.1` | `/24` | Yes (`10.10.20.0`–`.255`) | Less specific |
| **`10.10.20.32/27` via `172.16.3.1`** | **`/27`** | **Yes (`10.10.20.32`–`.63`)** | **WINNER (Longest Match!)** |

Even if `10.10.20.0/24` was a static route and `10.10.20.32/27` was learned via OSPF, **`10.10.20.32/27` wins** because `/27` is more specific than `/24`.

### Administrative Distance vs. Metric

What happens when a router learns the **exact same prefix and mask** (e.g., `10.20.0.0/24`) from two different sources?

```mermaid
flowchart TD
    PKT["Two Candidate Routes for the EXACT Same Prefix<br/>(e.g., 10.20.0.0/24)"]
    Q1{"Same Routing Source / Protocol?"}
    AD["Compare Administrative Distance (AD)<br/>(Lower AD = More Trusted Source)<br/>Winner Installed in Routing Table"]
    MET["Compare Protocol Metric<br/>(Lower Cost / Hop Count = Better Path)<br/>Equal Metric → ECMP Load Balancing"]

    PKT --> Q1
    Q1 -->|"No (e.g., Static vs. OSPF)"| AD
    Q1 -->|"Yes (e.g., Two OSPF Paths)"| MET
```

- **Administrative Distance (AD)** (called **Distance** in MikroTik RouterOS): Rates the *trustworthiness* of different routing sources when they advertise the exact same prefix. **Lower is preferred.**
- **Metric:** Used *inside a single routing protocol* (such as OSPF Cost based on link bandwidth) to choose the fastest path. **Lower is preferred.**

| Route Source | Cisco IOS Default AD | MikroTik RouterOS Default Distance |
| :--- | :---: | :---: |
| Directly Connected | `0` | `0` |
| Static Route | `1` | `1` |
| OSPF (Internal) | `110` | `110` |
| RIP | `120` | `120` |
| Unreachable / Untrusted | `255` | `255` |

### Default Gateway vs. Default Route
- On an **end host** (Linux, Windows, macOS), the **Default Gateway** is simply a local static default route (`0.0.0.0/0` via the local router's LAN IP) telling the host where to send traffic destined outside its own subnet.
- On a **router**, the **Default Route (`0.0.0.0/0` in IPv4, `::/0` in IPv6)** acts as the **Gateway of Last Resort**—used only when no more specific route matches.

---

## Practical Examples

### 1. Inspect the Routing Table on Linux
```bash
ip route show
```
Sample output:
```text
default via 192.168.10.1 dev eth0 proto dhcp src 192.168.10.25 metric 100
10.50.0.0/24 via 192.168.10.254 dev eth0 proto static
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.25
```
Ask Linux directly which route it will pick for a specific IP (testing Longest Prefix Match live):
```bash
ip route get 10.50.0.15
```
Output:
```text
10.50.0.15 via 192.168.10.254 dev eth0 src 192.168.10.25 uid 1000
```

### 2. Inspect a Cisco IOS Routing Table
```cisco
R1# show ip route
Codes: L - local, C - connected, S - static, O - OSPF

Gateway of last resort is 203.0.113.1 to network 0.0.0.0

S*    0.0.0.0/0 [1/0] via 203.0.113.1
      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.1.1.0/24 is directly connected, GigabitEthernet0/0
L        10.1.1.1/32 is directly connected, GigabitEthernet0/0
O     192.168.20.0/24 [110/2] via 10.1.1.2, 00:12:41, GigabitEthernet0/0
```
Reading `[110/2]`:
- **`110`** = Administrative Distance (OSPF)
- **`2`** = OSPF Cost Metric (sum of outgoing interface costs along the path)

### 3. Inspect a MikroTik RouterOS v7 Routing Table
```routeros
/ip route print
```
Look for the **`A`** (Active) flag showing which candidate route won selection, alongside **`D`** (Dynamic), **`S`** (Static), **`C`** (Connected), and **`o`** (OSPF).

---

## Knowledge Check

1. **A router has two routes: a Static route `10.0.0.0/8` (AD 1) via `192.168.1.1`, and an OSPF route `10.10.5.0/24` (AD 110) via `192.168.1.2`. Which next hop is used for a packet addressed to `10.10.5.100`?**
<details>
<summary>Show Answer</summary>
<strong><code>192.168.1.2</code> (the OSPF route)</strong>. Longest Prefix Match always beats Administrative Distance: <code>/24</code> is a more specific match than <code>/8</code>. Administrative Distance is only compared when two routes advertise the <em>exact same prefix and mask</em>.
</details>

2. **Why do routers decrement the IPv4 TTL field on every hop?**
<details>
<summary>Show Answer</summary>
To prevent packets from circulating forever if a routing loop occurs. Once TTL reaches <code>0</code>, the router discards the packet and returns an ICMP <code>Time Exceeded</code> error (which is also how <code>traceroute</code> discovers every hop along a path).
</details>

3. **In Cisco IOS output `O 172.16.4.0/24 [110/21] via 10.0.0.2`, what do `110` and `21` represent?**
<details>
<summary>Show Answer</summary>
<code>110</code> is the <strong>Administrative Distance</strong> of OSPF, and <code>21</code> is the <strong>OSPF path cost metric</strong> to reach <code>172.16.4.0/24</code>.
</details>

---

## Further Reading

- [RFC 1812 — Requirements for IP Version 4 Routers](https://datatracker.ietf.org/doc/html/rfc1812)
- [Cisco — Route Selection in Cisco Routers](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/8651-21.html)
- [MikroTik Documentation — IP Routing](https://help.mikrotik.com/docs/spaces/ROS/pages/328084/IP+Routing)
- **Next Module:** [02. Static and Dynamic Routing](/networking/02-intermediate/02-static-and-dynamic-routing/)
