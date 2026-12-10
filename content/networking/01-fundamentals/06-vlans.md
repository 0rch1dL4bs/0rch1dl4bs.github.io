---
title: "VLANs and 802.1Q Trunking"
linkTitle: "06. VLANs"
weight: 60
description: "Segment Layer 2 broadcast domains with IEEE 802.1Q VLANs, access vs. trunk ports, native VLANs, inter-VLAN routing, and Cisco IOS / MikroTik RouterOS v7 configs."
level: "Beginner"
tags: ["networking", "beginner", "vlan", "802.1q", "trunking", "cisco", "mikrotik"]
---

## Introduction

### What You Will Learn
- Why **VLANs (Virtual Local Area Networks)** logically divide a single physical switch into multiple isolated broadcast domains.
- How **IEEE 802.1Q** tags frames across **trunk ports** versus untagged **access ports**, and the role of the **Native VLAN**.
- How **Inter-VLAN Routing** (Router-on-a-Stick and Layer 3 SVIs) lets separate VLANs communicate safely.
- How to configure VLANs accurately on **Cisco IOS** and **MikroTik RouterOS v7** (with `ingress-filtering=yes`).

### Why It Matters
Without VLANs, guest Wi-Fi laptops, finance workstations, VoIP phones, IP cameras, and management interfaces all share one flat broadcast domain—creating both unnecessary broadcast noise and severe lateral-movement risk. VLANs are the foundational building block of every segmented enterprise network.

### Prerequisites
- [05. Ethernet and Switching](/networking/01-fundamentals/05-ethernet-and-switching/)

---

## Fundamentals

A **VLAN (Virtual LAN)** groups switch ports into independent logical Layer 2 broadcast domains—even when devices plug into the same physical switch. Two computers plugged side-by-side into ports 1 and 2 of the same switch cannot exchange Layer 2 frames directly if port 1 is in **VLAN 10 (`STAFF`)** and port 2 is in **VLAN 20 (`GUEST`)**.

Key operational benefits:
- **Broadcast Containment:** ARP and DHCP broadcasts stay inside each VLAN rather than interrupting every device on the campus.
- **Security Isolation:** Separating guest Wi-Fi, IoT devices, servers, and switch management enforces clear boundaries where firewalls can inspect traffic.
- **Physical Flexibility:** Moving a user from one department to another requires a single switchport VLAN change rather than rewiring patch panels.

---

## Core Concepts

### Access Ports vs. Trunk Ports (IEEE 802.1Q)

| Port Type | Connects To | Frame Tagging | Number of VLANs |
| :--- | :--- | :--- | :--- |
| **Access Port** | End hosts (PCs, printers, servers, cameras) | **Untagged** on the wire (switch tags internally on ingress and strips tag on egress) | 1 data VLAN (plus optional voice VLAN) |
| **Trunk Port** | Switches, routers, virtualization hypervisors, Wi-Fi APs | **IEEE 802.1Q Tagged** (4-byte tag inserted into the Ethernet header with a 12-bit VLAN ID: `1`–`4094`) | Multiple VLANs carried simultaneously over one cable |

#### Native VLAN
On an 802.1Q trunk, one VLAN—called the **Native VLAN** (VLAN `1` by default)—is sent **untagged**.
- Both ends of a trunk link **must agree on the same Native VLAN**; a mismatch causes traffic leakage between VLANs and triggers Spanning Tree errors.
- **Security Best Practice:** Change the Native VLAN away from VLAN `1` to an unused dedicated VLAN ID (e.g., VLAN `999`) or force all trunk VLANs to be tagged, and never place user hosts in VLAN `1`.

### VLAN Topology & Inter-VLAN Routing Overview

```mermaid
flowchart TB
    R1["Router / Firewall<br/>Gi0/0.10: 10.10.10.1/24 (VLAN 10)<br/>Gi0/0.20: 10.10.20.1/24 (VLAN 20)"]
    SW1["Switch SW1"]
    SW2["Switch SW2"]
    PC1["Staff PC<br/>VLAN 10 · 10.10.10.11"]
    PC2["Guest PC<br/>VLAN 20 · 10.10.20.11"]
    PC3["Staff PC 2<br/>VLAN 10 · 10.10.10.12"]

    R1 <-->|"802.1Q Trunk (VLANs 10, 20)"| SW1
    SW1 <-->|"802.1Q Trunk (VLANs 10, 20)"| SW2
    SW1 ---|"Access VLAN 10"| PC1
    SW1 ---|"Access VLAN 20"| PC2
    SW2 ---|"Access VLAN 10"| PC3
```

Because each VLAN maps to its own IP subnet (`10.10.10.0/24` for VLAN 10, `10.10.20.0/24` for VLAN 20), hosts in **different** VLANs require a Layer 3 device to communicate:
1. **Router-on-a-Stick (ROAS):** A single physical router link configured as an 802.1Q trunk with logical **subinterfaces** (`Gi0/0.10`, `Gi0/0.20`), each acting as the default gateway for one VLAN.
2. **Layer 3 Switch (SVIs):** A multilayer switch hosts virtual interfaces (`interface Vlan10`, `interface Vlan20`) and routes inter-VLAN packets at wire speed inside switch hardware (ASICs).

---

## Practical Examples

### 1. Cisco IOS: VLANs, Access Port, and Static 802.1Q Trunk

```cisco
SW1(config)# vlan 10
SW1(config-vlan)# name STAFF
SW1(config-vlan)# vlan 20
SW1(config-vlan)# name GUEST
SW1(config-vlan)# exit

! Configure an access port for a Staff workstation
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# spanning-tree portfast

! Configure an 802.1Q trunk uplink carrying only VLANs 10 and 20
SW1(config)# interface GigabitEthernet0/24
SW1(config-if)# switchport trunk encapsulation dot1q
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport nonegotiate
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# end
```

Verify on Cisco IOS:
```cisco
SW1# show vlan brief
SW1# show interfaces trunk
```

### 2. MikroTik RouterOS v7: Bridge VLAN Filtering

In RouterOS v7, the modern, hardware-offloadable approach uses a single bridge with **`vlan-filtering=yes`** and per-port **`ingress-filtering=yes`** so untagged/mismatched VLAN frames cannot sneak across port boundaries:

```routeros
# 1. Create the bridge (enable vlan-filtering LAST to avoid locking yourself out)
/interface bridge add name=bridge1 vlan-filtering=no

# 2. Assign bridge ports with explicit frame-types and ingress-filtering=yes
# ether1 = 802.1Q trunk uplink (tagged frames only)
/interface bridge port add bridge=bridge1 interface=ether1 \
    frame-types=admit-only-vlan-tagged ingress-filtering=yes

# ether2 = Access port for VLAN 10 (untagged frames only, PVID=10)
/interface bridge port add bridge=bridge1 interface=ether2 pvid=10 \
    frame-types=admit-only-untagged-and-priority-tagged ingress-filtering=yes

# ether3 = Access port for VLAN 20 (untagged frames only, PVID=20)
/interface bridge port add bridge=bridge1 interface=ether3 pvid=20 \
    frame-types=admit-only-untagged-and-priority-tagged ingress-filtering=yes

# 3. Define the bridge VLAN table (include bridge1 in tagged= if router CPU routes these VLANs)
/interface bridge vlan add bridge=bridge1 vlan-ids=10 tagged=bridge1,ether1 untagged=ether2
/interface bridge vlan add bridge=bridge1 vlan-ids=20 tagged=bridge1,ether1 untagged=ether3

# 4. Create RouterOS VLAN interfaces for inter-VLAN routing (SVIs)
/interface vlan add interface=bridge1 name=vlan10-staff vlan-id=10
/interface vlan add interface=bridge1 name=vlan20-guest vlan-id=20
/ip address add address=10.10.10.1/24 interface=vlan10-staff
/ip address add address=10.10.20.1/24 interface=vlan20-guest

# 5. Activate Bridge VLAN Filtering
/interface bridge set bridge1 vlan-filtering=yes
```

Verify on RouterOS v7:
```routeros
/interface bridge port print
/interface bridge vlan print
```

---

## Knowledge Check

1. **What happens if two Cisco switches connected by an 802.1Q trunk have different Native VLAN IDs (for example, VLAN 1 on SW1 and VLAN 99 on SW2)?**
<details>
<summary>Show Answer</summary>
Untagged frames sent by SW1 (belonging to VLAN 1) arrive untagged at SW2 and are mistakenly placed into VLAN 99—causing cross-VLAN traffic leakage and Spanning Tree / CDP native VLAN mismatch warnings.
</details>

2. **Why should `ingress-filtering=yes` and strict `frame-types` be configured on MikroTik RouterOS v7 bridge ports?**
<details>
<summary>Show Answer</summary>
<code>ingress-filtering=yes</code> enforces that a port drops any incoming frame whose VLAN ID is not explicitly allowed on that port in <code>/interface bridge vlan</code>. Paired with <code>admit-only-untagged-and-priority-tagged</code> on access ports, it prevents clients from injecting spoofed 802.1Q tags (VLAN hopping).
</details>

3. **Can two hosts in VLAN 10 (`10.10.10.11/24`) and VLAN 20 (`10.10.20.11/24`) ping each other if they are connected only to a pure Layer 2 switch?**
<details>
<summary>Show Answer</summary>
<strong>No.</strong> VLANs isolate Layer 2 broadcast domains. Communication between different VLANs always requires a Layer 3 device (such as a router with subinterfaces or a Layer 3 switch with SVIs).
</details>

---

## Further Reading

- [IEEE 802.1Q — Bridges and Bridged Networks](https://1.ieee802.org/tsn/802-1q/)
- [MikroTik Documentation — Bridging and Switching (VLAN Filtering)](https://help.mikrotik.com/docs/spaces/ROS/pages/328068/Bridging+and+Switching)
- [Cisco — Configuring VLANs and Trunks](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-9/configuration_guide/vlan/b_179_vlan_9200_cg.html)
- **Hands-On Practice:** [Lab 01: VLAN Creation & Port Assignment](/networking/03-labs/01-vlan-lab/) and [Lab 02: IEEE 802.1Q Trunking & DTP](/networking/03-labs/02-trunking-lab/)
- **Next Module:** [Part 2: Intermediate Networking — 01. Routing Fundamentals](/networking/02-intermediate/01-routing-fundamentals/)
