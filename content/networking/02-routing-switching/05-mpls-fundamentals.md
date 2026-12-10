---
title: "MPLS Fundamentals & Label Switching"
linkTitle: "05. MPLS Fundamentals"
description: "MPLS shim header, LER/LSR forwarding, LDP label distribution, PHP, MTU sizing, VPLS/L3VPN, and MPLS-TE."
weight: 5
category: "Routing & Switching"
tags:
  - "routing"
  - "mpls"
  - "ldp"
  - "vpls"
  - "mtcine"
  - "mikrotik"
  - "cisco"
  - "advanced"
---

## 1. Overview

**Multiprotocol Label Switching (MPLS)** (RFC 3031) is a high-performance packet-forwarding architecture deployed in service-provider and large enterprise backbones.

In **traditional IP routing**, every hop along a transit path performs a computationally expensive **Longest Prefix Match (LPM)** lookup against a full IP routing table (potentially >950,000 BGP routes in an ISP core). **MPLS** decouples forwarding from IP lookup: edge routers classify incoming packets once into a **Forwarding Equivalence Class (FEC)** and attach a fixed-length **label**. Core routers simply switch packets by exact-match label lookup — enabling BGP-free cores, Layer 2 VPNs (VPLS), Layer 3 VPNs (VRF/MP-BGP), and Traffic Engineering (MPLS-TE).

---

## 2. MPLS Shim Header & MTU Engineering

Because MPLS inserts a **32-bit (4-byte) shim header** between Layer 2 (Ethernet) and Layer 3 (IP), it is commonly referred to as a **Layer 2.5** protocol. Multiple labels can be stacked (e.g., an outer Transport LDP label + an inner Service VPN/VPLS label).

### 32-Bit MPLS Shim Header Format

| Bit Range | 0 – 19 (20 bits) | 20 – 22 (3 bits) | 23 (1 bit) | 24 – 31 (8 bits) |
| :--- | :---: | :---: | :---: | :---: |
| **Field** | **Label** | **TC / EXP** | **S (BoS)** | **TTL** |
| **Purpose** | 20-bit MPLS label value | QoS / Traffic Class (CoS) | Bottom of Stack flag (`1` = last label) | Time to Live (loop prevention) |

- **Label (20 bits):** Identifies the FEC / next-hop forwarding entry (values `0–1,048,575`). Values **`0–15`** are reserved:
  - **`0`**: IPv4 Explicit Null
  - **`2`**: IPv6 Explicit Null
  - **`3`**: **Implicit Null** (triggers Penultimate Hop Popping)
- **EXP / TC (3 bits):** Experimental / Traffic Class field used for MPLS Quality of Service (QoS / DiffServ marking).
- **S — Bottom of Stack (1 bit):** Set to `1` on the innermost (last) label in the stack, and `0` on all outer stacked labels.
- **TTL (8 bits):** Time To Live (copied from IP TTL by default), decremented at each LSR hop to prevent label loops.

### L2MTU & MPLS MTU Sizing

Every MPLS label adds **4 bytes** to the frame. If transit interfaces keep a strict 1500-byte L2/MPLS MTU, labeled 1500-byte IP packets will be fragmented or silently dropped (*blackholed*).

| Transport Scenario | Header Overhead Beyond 1500B IP | Minimum Recommended MPLS MTU |
| :--- | :--- | :---: |
| Single-label MPLS IPv4 | +4 bytes (1 MPLS label) | `1504` (use `1508`+ for safety) |
| MPLS L3VPN (Transport + VPN label) | +8 bytes (2 MPLS labels) | `1508` (use `1526`+ for VLANs) |
| MPLS VPLS (EoMPLS + Control Word + L2 Eth) | +26 bytes (2 labels + 4B CW + 14B inner Eth) | `1526` (`1530` with single 802.1Q tag; `1534` for Q-in-Q) |

> **Best Practice:** Standardize backbone transit interfaces at **`L2MTU >= 1580`** (or jumbo `9000`) and **`MPLS MTU = 1526–1550`** consistently across all core links.

---

## 3. MPLS Architecture & Packet Forwarding

### MPLS Backbone Topology & Label Operations

```mermaid
flowchart LR
    CEA["CE-A<br/>IP Packet → 192.168.2.0/24"]

    subgraph MPLS["MPLS Domain (Label Switched Path / LSP)"]
        direction LR
        PE1["PE-1 (Ingress LER)<br/>Lo0: 1.1.1.1/32<br/>1. Lookup IP FIB<br/>PUSH Label 21"]
        P1["P-1 (LSR)<br/>Lo0: 2.2.2.2/32<br/>2. Label SWAP<br/>In: 21 → Out: 22"]
        P2["P-2 (LSR)<br/>Lo0: 3.3.3.3/32<br/>3. PHP POP!<br/>In: 22 → Impl-Null"]
        PE2["PE-2 (Egress LER)<br/>Lo0: 4.4.4.4/32<br/>4. Lookup IP FIB<br/>(Receives Pure IP)"]
        PE1 --> P1 --> P2 --> PE2
    end

    CEB["CE-B<br/>IP Packet → 192.168.2.0/24"]

    CEA --> PE1
    PE2 --> CEB
```

**Router Roles:**
- **Customer Edge (CE):** Standard IP router outside the MPLS domain; unaware of MPLS labels.
- **Label Edge Router (LER) / Provider Edge (PE):** Sits at the boundary of the MPLS domain. **Ingress LER** classifies packets and **PUSHes** labels; **Egress LER** strips remaining labels (**POP**) and forwards pure IP/Ethernet frames to CE devices.
- **Label Switch Router (LSR) / Provider (P) Router:** Transit core router that **SWAPs** incoming labels to outgoing labels using only the **LFIB** — no full BGP routing table required!

**Control Plane vs Data Plane Tables:**
- **Control Plane:** An underlying IGP (**OSPF** or IS-IS) advertises `/32` Loopback reachability; **LDP** exchanges label bindings to populate the **LIB (Label Information Base)**.
- **Data Plane:** The router combines the IGP's FIB with the LIB to program the **LFIB (Label Forwarding Information Base)** for wire-speed label switching.

### Penultimate Hop Popping (PHP)

Without PHP, Egress PE-2 would have to perform **two lookups**: first popping the outer transport label in the LFIB, then looking up the inner IP packet in the FIB.

With **Penultimate Hop Popping (PHP)** (enabled by default in both MikroTik and Cisco):
1. Egress PE-2 advertises **Label `3` (Implicit Null)** for its own locally connected/Loopback prefix (`4.4.4.4/32`) to its upstream neighbor **P-2** (the *penultimate* — second-to-last — hop).
2. When P-2 receives a packet labeled `22` bound for `4.4.4.4/32`, P-2 sees outgoing label `impl-null`, **POPs the outer label early**, and forwards the unlabeled IP packet (or inner VPN label) directly to PE-2.
3. PE-2 performs only a single lookup, significantly reducing edge CPU load.

---

## 4. Label Distribution: Static vs LDP

### Static Labeling
Administrators manually configure `/mpls local-bindings` and `/mpls remote-bindings` on every hop (useful for lab learning, impractical in production). Reserve a static range (e.g., `16–199`) separate from dynamic labels (`200–1048575`).

### Label Distribution Protocol (LDP — RFC 5036)
**LDP** automates label binding exchange across MPLS routers:
1. **Discovery (UDP Port 646):** Routers send multicast Hellos to `224.0.0.2` on LDP-enabled interfaces to discover neighbors.
2. **Session Establishment (TCP Port 646):** Neighbors build a reliable TCP session between their **Transport Addresses** (always set both **LSR ID** and **Transport Address** to the router's `/32` Loopback!).
3. **Label Exchange:** Routers dynamically allocate and advertise labels for IGP prefixes, building end-to-end **Label Switched Paths (LSPs)**.
4. **Targeted LDP:** Establishes LDP sessions between non-adjacent PE routers (e.g., PE-1 <-> PE-2) to signal Layer 2 VPLS pseudowires.
5. **LDP Filtering:** Use **Advertise Filters** and **Accept Filters** to distribute labels *only* for PE `/32` Loopbacks — minimizing LIB/LFIB memory overhead.

---

## 5. MPLS Services Overview: VPLS, L3VPN & Traffic Engineering

### L2VPN: VPLS (Virtual Private LAN Service)
VPLS emulates a multi-point Layer 2 Ethernet switch across an MPLS backbone using **Pseudowires** (similar to EoIP, but hardware-friendly and standards-based):
- **LDP-Based VPLS:** Manually defines peer PE Loopbacks and unique `vpls-id` values on each PE, signaling pseudowires over Targeted LDP.
- **BGP-Based VPLS (RFC 4761):** Uses MP-BGP (`address-family l2vpn`) for automatic **Auto-Discovery** and **Signaling** using Route Distinguishers (RD), Route Targets (RT), and Site IDs — eliminating manual full-mesh tunnel provisioning.

### L3VPN: VRF & MP-BGP VPNv4
MPLS L3VPN provides isolated Layer 3 routing tables for multi-tenant customers over a shared core:
- **VRF (Virtual Routing and Forwarding):** Independent per-customer routing tables on PE routers (allowing overlapping RFC 1918 subnets across customers).
- **Route Distinguisher (RD):** 64-bit prefix (`ASN:num` or `IP:num`) prepended to IPv4 prefixes to create globally unique **VPNv4** routes (`RD + IPv4 = VPNv4`).
- **Route Target (RT):** Extended BGP Community (`export-route-target` / `import-route-target`) controlling which VRFs exchange routes (Intranet or Extranet VPNs).
- **CE-PE Routing:** Customer sites peer with PE VRFs using Static routes, OSPF, or eBGP; PEs transport customer prefixes across the MPLS core via MP-BGP (`vpnv4`).

### MPLS Traffic Engineering (MPLS-TE)
Standard IGPs send all traffic down the single lowest-cost path, leaving alternate links idle while primary links saturate. **MPLS-TE (RSVP-TE)** builds explicit unidirectional tunnels steered around congestion:
- **Explicit Paths:** Defined with **`strict`** hops (must be directly connected next-hop) or **`loose`** hops (any intermediate waypoint reachable via IGP).
- **CSPF (Constrained Shortest Path First):** Dynamically computes paths satisfying bandwidth and affinity constraints advertised via OSPF-TE.
- **High Availability:** Configure both a `primary-path` and `secondary-path` for automatic tunnel failover.

---

## 6. Configuration

*Prerequisite:* All PE and P routers must already have `/32` Loopbacks reachable via OSPF (e.g., `1.1.1.1/32` through `4.4.4.4/32` on `lo0`/`Loopback0`).

### MikroTik RouterOS Configuration

MPLS/LDP menu structures were modernized in **RouterOS v7** (introducing explicit `/mpls/ldp` instance rows and moving interface MTU/LDP settings cleanly):

| Component | RouterOS v6 | RouterOS v7 |
| :--- | :--- | :--- |
| MPLS Interface MTU | `/mpls interface set 0 mpls-mtu=1526` | `/mpls interface add interface=all mpls-mtu=1526` |
| Enable LDP | `/mpls ldp set enabled=yes lsr-id=... transport-address=...` | `/mpls ldp add lsr-id=... transport-addresses=... disabled=no` |
| LDP Interfaces | `/mpls ldp interface add interface=ether1` | `/mpls ldp interface add interface=ether1` |
| Static Bindings | `/mpls local-bindings` & `/mpls remote-bindings` | `/mpls local-bindings` & `/mpls remote-bindings` |
| LDP Filters | `/mpls ldp advertise-filter` / `accept-filter` | `/mpls ldp advertise-filter` / `accept-filter` |

#### RouterOS v6 (MPLS LDP + Filter + Optional LDP-VPLS on PE-1)

```routeros
# 1. Set MPLS MTU on transit interfaces
/mpls interface
set [find default=yes] mpls-mtu=1526

# 2. Enable LDP using Loopback IP (1.1.1.1) as LSR-ID and Transport Address
/mpls ldp
set enabled=yes lsr-id=1.1.1.1 transport-address=1.1.1.1

# 3. Activate LDP on core-facing interfaces
/mpls ldp interface
add interface=ether1

# 4. (Optional) Filter LDP to advertise only Loopback /32 range (1.1.1.0/24 -> example 10.255.0.0/24)
/mpls ldp advertise-filter
add prefix=10.255.0.0/24 advertise=yes
add prefix=0.0.0.0/0 advertise=no

# 5. (Optional) LDP-based VPLS tunnel from PE-1 to PE-2 (4.4.4.4)
/interface vpls
add name=vpls-custA remote-peer=4.4.4.4 vpls-id=100:1 cisco-style=no disabled=no
```

#### RouterOS v7 (MPLS LDP + Filter + LDP-VPLS on PE-1)

```routeros
# 1. Configure MPLS MTU on transit interfaces
/mpls interface
add interface=ether1 mpls-mtu=1526

# 2. Create and enable LDP instance using Loopback 1.1.1.1
/mpls ldp
add lsr-id=1.1.1.1 transport-addresses=1.1.1.1 afi=ip disabled=no

# 3. Enable LDP on core-facing interfaces
/mpls ldp interface
add interface=ether1

# 4. (Optional) Restrict LDP label distribution to Loopbacks only
/mpls ldp advertise-filter
add prefix=10.255.0.0/24 advertise=yes
add prefix=0.0.0.0/0 advertise=no

# 5. (Optional) LDP-based VPLS tunnel to PE-2 (4.4.4.4)
/interface vpls
add name=vpls-custA peer=4.4.4.4 vpls-id=100:1 disabled=no
```

**Verifying MPLS Label Switching via Traceroute (MikroTik):**
```text
[admin@CE-A] > /tool traceroute 4.4.4.4
 # ADDRESS         RT1 RT2 RT3 STATUS
 1 15.15.15.1      1ms 1ms 1ms
 2 12.12.12.2      3ms 3ms 3ms <MPLS:L=21,E=0>
 3 23.23.23.3      3ms 2ms 2ms <MPLS:L=22,E=0>
 4 4.4.4.4         4ms 2ms 2ms
```
*(Notice Hop 4 arrives unlabeled because Hop 3 performed Penultimate Hop Popping!)*

---

### Cisco IOS Configuration

Cisco IOS requires **Cisco Express Forwarding (`ip cef`)** to be active before enabling MPLS.

```cisco
! ==================== PE-1 (Cisco IOS) ====================
PE1(config)# ip cef
PE1(config)# mpls ip
PE1(config)# mpls label protocol ldp
PE1(config)# mpls ldp router-id Loopback0 force

! Enable MPLS LDP and tune MTU on core-facing interface
PE1(config)# interface GigabitEthernet0/0
PE1(config-if)# ip address 12.12.12.1 255.255.255.252
PE1(config-if)# mpls ip
PE1(config-if)# mpls mtu 1526
PE1(config-if)# no shutdown
PE1(config-if)# exit

! Optional: Advertise LDP labels only for PE/P Loopbacks
PE1(config)# access-list 10 permit 10.255.0.0 0.0.0.255
PE1(config)# no mpls ldp advertise-labels
PE1(config)# mpls ldp advertise-labels for 10
```

### Verification Commands

| Check | MikroTik RouterOS (v6 / v7) | Cisco IOS |
| :--- | :--- | :--- |
| LDP Neighbors | `/mpls ldp neighbor print` | `show mpls ldp neighbor` |
| LFIB (Forwarding Table) | `/mpls forwarding-table print` | `show mpls forwarding-table` |
| LIB (Local/Remote Bindings) | `/mpls local-bindings print` <br> `/mpls remote-bindings print` | `show mpls ldp bindings` |
| MPLS Interfaces & MTU | `/mpls interface print` | `show mpls interfaces` |
| Label-aware Traceroute | `/tool traceroute <dst>` | `traceroute <dst> mpls` |
