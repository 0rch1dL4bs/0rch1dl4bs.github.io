---
title: "BGP Routing & Path Selection"
linkTitle: "04. BGP & Path Selection"
description: "MTCINE-grade BGP guide: ASNs, TCP 179, eBGP/iBGP, attributes, best-path selection, filtering, RR, and confederations."
weight: 4
category: "Routing & Switching"
tags:
  - "routing"
  - "bgp"
  - "egp"
  - "mtcine"
  - "mikrotik"
  - "cisco"
  - "advanced"
---

## 1. Overview

**Border Gateway Protocol version 4 (BGP-4)** (RFC 4271) is the sole **Exterior Gateway Protocol (EGP)** powering global Internet inter-domain routing. Unlike IGPs (OSPF, EIGRP) that optimize for link speed within a single organization, BGP is a **policy-driven Path Vector protocol** designed to exchange reachability between independent **Autonomous Systems (AS)** with granular administrative control.

### Autonomous Systems (AS) & RIR Governance

An **Autonomous System** is a collection of IP prefixes and routers under a single administrative policy, uniquely identified by an **Autonomous System Number (ASN)**:
- **16-bit ASN (`1–65535`):**
  - Public ASNs: `1–64511`
  - Private ASNs: `64512–65534` (RFC 6996 — must never leak onto the public Internet)
- **32-bit (4-byte) ASN (RFC 6793):** Expands public space up to `4,294,967,294` (Private 32-bit range: `4200000000–4294967294`).
- **Regional Internet Registries (RIRs):** Public IP blocks and ASNs are delegated by IANA through five RIRs: **APNIC** (Asia-Pacific), **ARIN** (North America), **RIPE NCC** (Europe/Middle East/Central Asia), **LACNIC** (Latin America/Caribbean), and **AFRINIC** (Africa).

**When to Use BGP:**
- **Multi-homed Networks (Non-Stub / Transit):** Connecting to two or more upstream ISPs or Internet Exchanges (IXPs) with public PI/PA space and a public ASN to perform inbound/outbound traffic engineering and failover.
- **When NOT Needed (Single-Homed Stub):** A single upstream ISP connection rarely needs BGP — a static default route suffices (unless using a Private AS for redundant dual links to the same ISP).

> **Multi-Protocol BGP (MP-BGP — RFC 4760):** Modern BGP extends beyond IPv4 unicast via **Address Families** (`ip`/`ipv4`, `ipv6`, `l2vpn`, `vpnv4`, `evpn`), serving as the control plane for MPLS L3VPNs and BGP-signaled VPLS.

---

## 2. BGP Architecture: Transport, Packets & FSM

### Path Vector Algorithm & Loop Prevention

BGP treats each Autonomous System as a single hop. Every advertised prefix — called **NLRI (Network Layer Reachability Information)** — carries an **`AS_PATH`** list of every AS traversed (e.g., `202.65.112.0/24 -> AS-Path: 300, 200, 100`).

If an eBGP speaker receives an update whose `AS_PATH` **already contains its own ASN**, it immediately discards the route to guarantee loop-free inter-AS routing.

```text
  [ AS 100 ] ---(10.10.10.0/24, AS_PATH: 100)---> [ AS 200 ]
       ^                                               |
       |                                    (AS_PATH: 200, 100)
   DROPPED! (AS 100 already in path)                   v
       +-------(AS_PATH: 300, 200, 100)----------- [ AS 300 ]
```

### Transport & Message Types

BGP runs over **TCP Port 179** (peers must be explicitly configured; BGP has no multicast neighbor discovery). After the TCP 3-way handshake, BGP exchanges an initial full table followed by **incremental updates** only when topology changes occur.

**BGP Header Format:** `Marker (16 bytes)` | `Length (2 bytes)` | `Type (1 byte)` | `Message Body`

| Type | Message | Role |
| :---: | :--- | :--- |
| `1` | **OPEN** | Negotiates BGP version (`4`), My AS, Hold Time (lowest proposed value wins; default `180s`), BGP Identifier (Router ID), and optional Capabilities (4-byte ASN, Route Refresh, MP-BGP). |
| `2` | **UPDATE** | Advertises feasible routes (**NLRI + Path Attributes**) and withdraws unreachable routes (**Withdrawn Routes**). |
| `3` | **NOTIFICATION** | Reports fatal protocol errors (Error Code + Subcode) and immediately tears down the BGP session. |
| `4` | **KEEPALIVE** | Empty 19-byte heartbeat (default every `60s`, 1/3 of Hold Time) keeping the session alive. |

### BGP Finite State Machine (FSM)

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Connect: Start event / initiate TCP 179
    Connect --> OpenSent: TCP established, OPEN sent
    Connect --> Active: TCP failed, retry listening
    Active --> OpenSent: TCP established, OPEN sent
    Active --> Connect: ConnectRetry timer expires
    OpenSent --> OpenConfirm: Valid OPEN received, KEEPALIVE sent
    OpenConfirm --> Established: KEEPALIVE received
    Established --> Idle: Hold Timer expires / NOTIFICATION
```

---

## 3. eBGP vs iBGP Design & Topologies

```text
                             +---------------------------+
                             |        AS 200 (ISP)       |
                             |                           |
  [ AS 100 ] ==== eBGP ====> | [ R1 ] <-- iBGP --> [ R2 ]| ==== eBGP ====> [ AS 300 ]
  192.0.2.0/24               |   ^                   ^   |                 198.51.100.0/24
                             |    \                 /    |
                             |     iBGP (Full Mesh)      |
                             |      v             v      |
                             |         [ R3 ]            |
                             +---------------------------+
```

| Characteristic | External BGP (eBGP) | Internal BGP (iBGP) |
| :--- | :--- | :--- |
| **Peering Scope** | Between **different** ASNs | Within the **same** ASN |
| **Default TTL** | `1` (requires directly connected link unless **eBGP Multihop** is enabled) | `255` (typically peered via **Loopback `/32`** reachable over OSPF/IGP) |
| **Administrative Distance** | `20` | `200` |
| **AS_PATH Modification** | Prepends own ASN when advertising | Does **not** modify AS_PATH |
| **NEXT_HOP Behavior** | Rewrites `NEXT_HOP` to its own peering IP | Preserves original eBGP `NEXT_HOP` — requires **`next-hop-self` / `force-self`** on edge routers |
| **Loop Prevention Rule** | Rejects updates containing own ASN | **iBGP Split-Horizon:** Never re-advertises a route learned via iBGP to another iBGP peer (requires **Full Mesh**, **Route Reflector**, or **Confederation**) |

### Stub vs Non-Stub Networks & Private AS Removal

- **Stub Network:** Single-homed or dual-homed to a single upstream ISP, often using a Private ASN (`64512–65534`). The ISP advertises a default route downward and aggregates the customer's prefixes upstream.
- **Private AS Removal:** When an ISP peers with a customer using a Private ASN (e.g., `AS 65001`), the ISP enables `remove-private-as` on its outbound eBGP sessions toward public peers so private ASNs are stripped before entering the global routing table.
- **Non-Stub (Transit / Multi-homed) Network:** Holds its own Public ASN and Public IP space, peering with multiple independent upstream ASNs for full redundancy and policy control.

> **Firewall / Connection Tracking Warning:** On multi-homed BGP border routers, asymmetric routing is normal (outbound traffic may leave ISP-A while return packets enter ISP-B). **Disable stateful Connection Tracking** (or bypass `drop invalid` firewall rules for transit BGP traffic) on MikroTik border routers to prevent legitimate asymmetric flows from being dropped.

---

## 4. BGP Path Attributes & Best-Path Selection

BGP carries **Path Attributes** inside `UPDATE` messages divided into four RFC categories (plus the locally significant **Weight**):

| Category | Attributes | Scope & Behavior |
| :--- | :--- | :--- |
| **Local (Non-Advertised)** | **Weight** (Cisco & MikroTik) | Local to the single router only; never sent in BGP updates. Default `0` (Cisco `32768` for locally originated). **Highest wins.** |
| **Well-Known Mandatory** | `AS_PATH`, `NEXT_HOP`, `ORIGIN` | Must be recognized and present in every BGP `UPDATE`. |
| **Well-Known Discretionary** | `LOCAL_PREF`, `ATOMIC_AGGREGATE` | Recognized by all BGP speakers; optional in updates. `LOCAL_PREF` stays inside the local AS (default `100`). **Highest wins.** |
| **Optional Transitive** | `COMMUNITY`, `AGGREGATOR` | Passed untouched to other ASNs even if a router does not understand them. |
| **Optional Non-Transitive** | `MED` (Multi-Exit Discriminator) | Metric sent to an adjacent AS to suggest the preferred entry point (default `0`). **Lowest wins**; only compared for routes from the **same neighboring AS** unless overridden. |

### Best-Path Selection Decision Order

BGP installs only **one best path** per prefix into the FIB (unless BGP Multipath is explicitly enabled), evaluating candidates strictly top-to-bottom:

| Order | Criterion | Preference Rule | Primary Traffic Engineering Use |
| :---: | :--- | :--- | :--- |
| **0** | **Next-Hop Reachability** | Must resolve in RIB/FIB | Invalid/unreachable next-hops are ignored |
| **1** | **Weight** | **Highest** wins (default `0`) | Outbound exit control on a **single router** |
| **2** | **Local Preference (`LOCAL_PREF`)** | **Highest** wins (default `100`) | Outbound exit control across the **entire AS** |
| **3** | **Locally Originated** | Prefer locally originated (`network` / `aggregate`) | Keeps local routes preferred over learned paths |
| **4** | **AS_PATH Length** | **Shortest** ASN hop count wins | **Inbound** traffic engineering via **AS-Path Prepending** |
| **5** | **Origin Type** | Lowest wins: `IGP (i)` < `EGP (e)` < `Incomplete (?)` | Prefer `network`-originated over redistributed routes |
| **6** | **MED (Metric)** | **Lowest** wins (default `0`) | **Inbound** entry preference between dual links to the **same peer AS** |
| **7** | **eBGP over iBGP** | Prefer eBGP (`AD 20`) over iBGP (`AD 200`) | Hot-potato routing (exit local AS earliest) |
| **8** | **IGP Cost to Next-Hop** | Lowest internal IGP cost to `NEXT_HOP` | Nearest exit point inside AS |
| **9** | **Lowest Router ID / Originator ID** | Lowest 32-bit RID wins | Deterministic tie-breaker |
| **10** | **Shortest Cluster List** | Shortest Route Reflector cluster list | Prevents suboptimal RR loops |
| **11** | **Lowest Neighbor IP** | Lowest peer IP address wins | Final tie-breaker |

### BGP Communities

A **BGP Community** (RFC 1997) is a 32-bit tag (`ASN:VALUE`, e.g., `100:500`) attached to prefixes to trigger automated upstream policies (geo-restrictions, selective prepending, or **Remote Triggered Black Hole — RTBH** DDoS mitigation such as tagging a `/32` victim IP with `100:444`).

Well-known communities:
- `no-export`: Do not advertise outside the local AS (or Confederation).
- `no-advertise`: Do not advertise to any BGP peer (iBGP or eBGP).
- `local-as`: Do not advertise outside the local Confederation Sub-AS.
- `internet`: Advertise freely to all peers (default).

---

## 5. Scaling BGP: Aggregation, Filtering, Route Reflection & Confederations

### Route Aggregation & Filtering

- **Route Aggregation (Summarization):** Collapses multiple contiguous subnets (e.g., `192.168.1.0/24` and `192.168.2.0/24`) into a single summary (`192.168.0.0/16` with `summary-only`), reducing global DFZ routing table bloat and hiding internal flaps.
- **Route Filtering Best Practices:**
  - **Inbound from IXP/Upstream:** Accept only valid global prefix lengths (`/8` through `/24`), discard **Bogon** & RFC 1918 private prefixes, and filter unwanted default routes.
  - **Outbound:** Advertise **only** your own registered IP blocks (preventing accidental transit leaks).
  - **Direction Note:** Outbound traffic engineering uses **`in-filter`** (modifying received routes' Local-Pref/Weight); inbound traffic engineering uses **`out-filter`** (prepending AS-Path or setting MED on advertised prefixes).
  - **AS-Path Regular Expressions:** `^` (start of path), `$` (end / originating AS), `_` (delimiter: start, end, comma, or space), `.` (any character). Example: `_50$` matches prefixes originated by AS 50; `^400_` matches prefixes directly received from neighbor AS 400.
  - **Discard vs Reject (MikroTik):** `discard` drops the prefix from memory completely; `reject` keeps it inactive in memory for soft reconfiguration if filters change.

### Solving the iBGP Full-Mesh Problem

A full mesh of $N$ iBGP routers requires $\frac{N(N-1)}{2}$ peering sessions (for 50 routers, 1,225 sessions!). Two RFC mechanisms eliminate full-mesh scaling limits:

#### 1. Route Reflection (RFC 4456)

```text
          [ RR Client 1 ]                  [ RR Client 3 ]
                 \                                /
                  +--> [ Route Reflector 1 ] <---+
                              ^
                              | (iBGP Full Mesh between RRs)
                              v
                  +--> [ Route Reflector 2 ] <---+
                 /                                \
          [ RR Client 2 ]                  [ RR Client 4 ]
```

- **Reflection Rules:**
  - Route learned from a **Client** -> Reflected to **other Clients, Non-Clients, and eBGP peers**.
  - Route learned from a **Non-Client** -> Reflected to **Clients and eBGP peers** only (not other Non-Clients).
  - All Route Reflectors (and Non-Clients) must remain **full-mesh** with each other.
  - Loop prevention uses `ORIGINATOR_ID` and `CLUSTER_LIST`.

#### 2. BGP Confederations (RFC 5065)

```text
                +-------------------------------------------+
                |          Public AS 100 (External)         |
                |                                           |
  [ AS 200 ] == | [ Sub-AS 65001 ] <---eBGP---> [ Sub-AS 65002 ] | == [ AS 300 ]
                |    (R1 - R2)                   (R3 - R4)  |
                +-------------------------------------------+
                  Internal AS-Path: (65001 65002) -> Stripped to "100" externally!
```

- Splits one large public AS into multiple private **Sub-AS (Mini-AS)** domains peered using Confederation eBGP.
- External peers only see the main public AS (`100`); internal sub-AS paths appear in parentheses `(65001 65002)` and are stripped on exit.

---

## 6. Configuration

### MikroTik RouterOS Configuration

BGP syntax was **completely rewritten in RouterOS v7** for multi-core performance:

| Component | RouterOS v6 | RouterOS v7 |
| :--- | :--- | :--- |
| Peering & Instance | `/routing bgp instance` + `/routing bgp peer` | `/routing bgp template` + `/routing bgp connection` |
| Network Advertisement | `/routing bgp network add network=...` | Firewall Address-List referenced via `output.network=<list-name>` |
| Route Filtering | `/routing filter` (parameterized rules) | `/routing filter rule` (script-like `if (...) { ...; accept }` syntax) |
| Private AS Removal | `remove-private-as=yes` on peer | `output.remove-private-as=yes` on connection |
| Next-Hop Self | `nexthop-choice=force-self` | `nexthop-choice=force-self` (same) |

#### RouterOS v6 (eBGP, iBGP Loopback, Filtering, Traffic Engineering & RR)

```routeros
# 1. BGP Instance (AS 1000, Loopback RID 172.16.1.1, Route Reflection enabled)
/routing bgp instance
set default as=1000 router-id=172.16.1.1 client-to-client-reflection=yes

# 2. Advertise local prefix (synchronize=no avoids legacy IGP sync wait)
/routing bgp network
add network=203.0.113.0/24 synchronize=no

# 3. Route Aggregation (summary-only)
/routing bgp aggregate
add instance=default prefix=203.0.112.0/23 summary-only=yes inherit-attributes=no

# 4. Route Filters (Inbound Local-Pref + Prefix length /8-/24; Outbound AS-Prepend + MED)
/routing filter
add chain=isp1-in prefix=0.0.0.0/0 prefix-length=8-24 set-bgp-local-pref=200 action=accept
add chain=isp1-in action=discard

add chain=isp1-out prefix=203.0.113.0/24 set-bgp-prepend=2 set-bgp-med=50 set-bgp-communities=100:500 action=accept
add chain=isp1-out action=discard

# 5. eBGP Peer to ISP-1 (AS 100) + Private AS Removal
/routing bgp peer
add name=eBGP-ISP1 remote-address=10.10.10.100 remote-as=100 \
    in-filter=isp1-in out-filter=isp1-out remove-private-as=yes tcp-md5-key="S3cr3tBGP!"

# 6. iBGP Peer to Internal Router R2 (Loopback peering, Next-Hop-Self, RR Client)
/routing bgp peer
add name=iBGP-R2 remote-address=172.16.1.2 remote-as=1000 \
    update-source=bridge-LO nexthop-choice=force-self route-reflect=yes
```

#### RouterOS v7 (Modern Connection, Address-List & Filter Rule Syntax)

```routeros
# 1. Define prefixes to advertise using a Firewall Address-List
/ip firewall address-list
add list=bgp-networks address=203.0.113.0/24

# 2. Route Filter Rules (v7 script syntax — default action is implicit reject!)
/routing filter rule
add chain=isp1-in rule="if (dst-len >= 8 && dst-len <= 24) { set bgp-local-pref 200; accept; }"
add chain=isp1-in rule="reject;"

add chain=isp1-out rule="if (dst == 203.0.113.0/24) { set bgp-path-prepend 2; set bgp-med 50; append bgp-communities 100:500; accept; }"
add chain=isp1-out rule="reject;"

# 3. BGP Template (shared AS, Router ID, Cluster ID)
/routing bgp template
add name=as1000-tpl as=1000 router-id=172.16.1.1 cluster-id=172.16.1.1

# 4. eBGP Connection to ISP-1 (AS 100)
/routing bgp connection
add name=eBGP-ISP1 templates=as1000-tpl \
    remote.address=10.10.10.100 .as=100 \
    local.role=ebgp tcp-md5-key="S3cr3tBGP!" \
    input.filter=isp1-in output.filter-chain=isp1-out \
    output.network=bgp-networks output.remove-private-as=yes

# 5. iBGP Connection to R2 (Loopback peering, Next-Hop-Self, Route Reflector Client)
/routing bgp connection
add name=iBGP-R2 templates=as1000-tpl \
    remote.address=172.16.1.2 .as=1000 \
    local.address=172.16.1.1 .role=ibgp-rr \
    nexthop-choice=force-self output.network=bgp-networks
```

*(Note: For BGP Confederations in v6 use `/routing bgp instance set default as=65001 confederation=100 confederation-peers=65002`; in v7 set `confederation=100` on the template and `local.role=ebgp-confed` on sub-AS connections.)*

---

### Cisco IOS Configuration

```cisco
! 1. Prefix-Lists for Inbound/Outbound Filtering
R1(config)# ip prefix-list PL-GLOBAL-IN seq 10 permit 0.0.0.0/0 ge 8 le 24
R1(config)# ip prefix-list PL-OWN-PREFIX seq 10 permit 203.0.113.0/24

! 2. Route-Maps for Local-Pref (Outbound TE) & AS-Path Prepend / MED / Community (Inbound TE)
R1(config)# route-map RM-ISP1-IN permit 10
R1(config-route-map)# match ip address prefix-list PL-GLOBAL-IN
R1(config-route-map)# set local-preference 200
R1(config-route-map)# set weight 100
R1(config-route-map)# exit

R1(config)# route-map RM-ISP1-OUT permit 10
R1(config-route-map)# match ip address prefix-list PL-OWN-PREFIX
R1(config-route-map)# set as-path prepend 1000 1000
R1(config-route-map)# set metric 50
R1(config-route-map)# set community 100:500
R1(config-route-map)# exit

! 3. BGP Process: eBGP + iBGP (Loopback, Next-Hop-Self, RR Client, Aggregation)
R1(config)# router bgp 1000
R1(config-router)# bgp router-id 172.16.1.1
R1(config-router)# bgp log-neighbor-changes
R1(config-router)# network 203.0.113.0 mask 255.255.255.0
R1(config-router)# aggregate-address 203.0.112.0 255.255.254.0 summary-only

! eBGP Peer to ISP-1 (AS 100)
R1(config-router)# neighbor 10.10.10.100 remote-as 100
R1(config-router)# neighbor 10.10.10.100 password S3cr3tBGP!
R1(config-router)# neighbor 10.10.10.100 remove-private-as
R1(config-router)# neighbor 10.10.10.100 send-community
R1(config-router)# neighbor 10.10.10.100 route-map RM-ISP1-IN in
R1(config-router)# neighbor 10.10.10.100 route-map RM-ISP1-OUT out
! Optional for non-direct eBGP Loopback peering:
! R1(config-router)# neighbor 10.10.10.100 ebgp-multihop 2

! iBGP Peer to R2 (Loopback0, Next-Hop-Self, Route Reflector Client)
R1(config-router)# neighbor 172.16.1.2 remote-as 1000
R1(config-router)# neighbor 172.16.1.2 update-source Loopback0
R1(config-router)# neighbor 172.16.1.2 next-hop-self
R1(config-router)# neighbor 172.16.1.2 route-reflector-client
R1(config-router)# exit

! Optional Confederation snippet (replace router bgp 1000 with sub-AS 65001):
! router bgp 65001
!   bgp confederation identifier 1000
!   bgp confederation peers 65002
```

### Verification Commands

| Check | MikroTik RouterOS (v6 / v7) | Cisco IOS |
| :--- | :--- | :--- |
| Session status (`Established`) | `/routing bgp peer print status` (v6) <br> `/routing bgp session print` (v7) | `show ip bgp summary` |
| BGP Table & Attributes | `/ip route print detail where bgp` (v6) <br> `/routing route print detail where bgp` (v7) | `show ip bgp` <br> `show ip bgp <prefix>` |
| Advertised prefixes | `/routing bgp advertisements print` (v6/v7) | `show ip bgp neighbors <ip> advertised-routes` |
| Received prefixes | `/routing bgp peer print` (v6) <br> `/routing bgp session print` (v7) | `show ip bgp neighbors <ip> received-routes` |
| Soft reset after policy edit | `/routing bgp peer refresh-all` (v6) <br> `/routing bgp session refresh` (v7) | `clear ip bgp * soft` |
