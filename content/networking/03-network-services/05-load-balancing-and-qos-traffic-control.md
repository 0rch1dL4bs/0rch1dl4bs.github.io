---
title: "Load Balancing & QoS Traffic Control"
linkTitle: "05. Load Balancing & QoS"
description: "Multi-WAN ECMP, PCC (ROSv6 vs v7), and Nth load balancing plus Mangle, Simple Queue, Burst, PCQ, HTB Queue Tree, and Cisco MQC."
weight: 5
category: "Network Services"
tags: ["load-balancing", "ecmp", "pcc", "nth", "qos", "htb", "pcq", "mikrotik", "cisco", "intermediate", "advanced", "network-services"]
---

## 1. Overview

Once a network scales beyond a single ISP uplink or serves dozens of competing users, two advanced traffic-engineering disciplines become essential:

1. **Multi-WAN Load Balancing:** Distributing outbound and return connections across two or more ISP links for higher aggregate throughput and automatic failover.
2. **Quality of Service (QoS) & Traffic Control:** Classifying, scheduling, and shaping packets during link congestion so latency-sensitive flows (VoIP, DNS, TCP ACK, interactive HTTPS) remain responsive even when bulk downloads saturate the uplink.

> **Prerequisite Warning (MikroTik RouterOS v6 & v7):**
> Before deploying **PCC**, **Nth**, **Mangle marking**, **Simple Queues**, or **HTB Queue Trees**, you **MUST disable the default `fasttrack-connection` rule** in `/ip firewall filter` (or explicitly exclude mangled/queued traffic from FastTrack). FastTracked packets bypass Firewall Mangle and Queues entirely, silently breaking load balancing and bandwidth limits!
>
> ```routeros
> /ip firewall filter disable [find action=fasttrack-connection]
> ```

---

## 2. Part A — Multi-WAN Load Balancing Architecture

**Core Principle:** Multi-WAN load balancing distributes **multiple independent connections** across ISPs (like opening two checkout lanes at a supermarket). A single-threaded TCP download remains bound to the speed of whichever ISP handles that connection, whereas multi-threaded transfers and concurrent LAN users utilize the combined capacity of all uplinks.

```text
                                 +--> ether1 (192.168.100.2/24) ---> Modem ISP-1 (192.168.100.1) ---> [ Internet ]
  [ LAN Clients ]                |
  192.168.88.0/24 ---> ether3 ---+  [ MikroTik Edge Router ]
  (or Multi-VLAN)                |
                                 +--> ether2 (192.168.200.2/24) ---> Modem ISP-2 (192.168.200.1) ---> [ Internet ]
                                 |
                                 +--> ether3/WAN3 (Optional ISP-3 for 3-WAN Nth setups)
```

*(Prerequisites: Configure NAT `masquerade` on every WAN interface and set `add-default-route=no` on WAN DHCP/PPPoE clients so your custom load-balancing routes control traffic.)*

### Load Balancing Method Comparison

| Method | Mechanism | Session Persistence | Asymmetric Ratios (e.g., 2:1) | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **ECMP** | Equal-cost routing table entries (`distance=1`) | Per src/dst hash (Linux routing cache / L3+L4 hash in v7) | Repeat gateway (v6) or limited (v7) | Fast, simple setups without Mangle overhead |
| **PCC** | Mangle `per-connection-classifier` hash + Policy Routing | **Excellent** (locks flow/client to one ISP via connection-mark) | **Easy** (e.g., `3/0`, `3/1` → ISP-1; `3/2` → ISP-2) | **Production standard** for banking, HTTPS login, gaming, VoIP |
| **Nth** | Mangle packet/connection counter (`nth=every,packet`) | Good when applied on `connection-mark=no-mark` | **Easy** (assign multiple counter slots per ISP) | Even round-robin connection distribution across 2–3+ ISPs |

---

### 2.1 Method 1: ECMP (Equal Cost Multi-Path)

> **MAJOR RouterOS v6 vs v7 Syntax Change:**
> - **RouterOS v6** requires putting multiple gateways in **one single route** separated by commas (`gateway=192.168.100.1,192.168.200.1`).
> - **RouterOS v7** removed comma-separated gateways. Instead, create **separate route entries** with the **same `distance=1`**—RouterOS v7 automatically merges them into an active ECMP group (indicated by flag **`AS+`**). Pair with **Recursive Routing** (`scope=10` on host probes, `target-scope=11` on `0.0.0.0/0` in v7) so failover detects upstream fiber outages even when the local ISP modem stays powered on.

#### MikroTik RouterOS v6 (ECMP)

```routeros
# Single route with comma-separated gateways (repeat ISP-1 twice for a 2:1 ratio)
/ip route
add dst-address=0.0.0.0/0 gateway=192.168.100.1,192.168.200.1 check-gateway=ping comment="ECMP v6"
```

#### MikroTik RouterOS v7 (ECMP + Recursive Failover)

```routeros
/ip route
# 1. Pin external probe hosts to each ISP modem (scope=10, target-scope=10)
add dst-address=1.1.1.1/32 gateway=192.168.100.1 scope=10 target-scope=10 comment="Probe ISP-1"
add dst-address=8.8.8.8/32 gateway=192.168.200.1 scope=10 target-scope=10 comment="Probe ISP-2"

# 2. Separate default routes with IDENTICAL distance=1 -> automatic ECMP (AS+)
#    Note: ROS v7 strictly requires target-scope=11 (> scope 10) for recursive resolution
add dst-address=0.0.0.0/0 gateway=1.1.1.1 distance=1 target-scope=11 check-gateway=ping comment="ECMP ISP-1"
add dst-address=0.0.0.0/0 gateway=8.8.8.8 distance=1 target-scope=11 check-gateway=ping comment="ECMP ISP-2"
```

---

### 2.2 Method 2: PCC (Per-Connection Classifier)

**PCC** hashes packet header fields (most commonly `both-addresses-and-ports`, or `src-address` for strict banking session stickiness) and divides the hash by a denominator to assign each new connection deterministically to `ISP-1` (`2/0`) or `ISP-2` (`2/1`).

> **RouterOS v6 vs v7 PCC Difference:**
> Firewall Mangle and NAT rules are virtually identical. The **two mandatory v7 changes** are:
> 1. Explicitly create custom routing tables under `/routing table add name=... fib` **first** (with the `fib` flag enabled).
> 2. In `/ip route`, replace `routing-mark=` (v6) with `routing-table=` (v7).

#### MikroTik RouterOS v6 (PCC 2-ISP)

```routeros
# 1. Firewall Mangle
/ip firewall mangle
# Skip PCC for direct traffic to WAN modem subnets
add chain=prerouting in-interface=ether3 dst-address=192.168.100.0/24 action=accept
add chain=prerouting in-interface=ether3 dst-address=192.168.200.0/24 action=accept

# Mark inbound connections arriving from each WAN so replies exit the same WAN
add chain=prerouting in-interface=ether1 connection-mark=no-mark action=mark-connection new-connection-mark=conn-isp1 passthrough=yes
add chain=prerouting in-interface=ether2 connection-mark=no-mark action=mark-connection new-connection-mark=conn-isp2 passthrough=yes

# Classify new LAN connections with PCC (2/0 -> ISP-1, 2/1 -> ISP-2)
add chain=prerouting in-interface=ether3 dst-address-type=!local connection-mark=no-mark \
    per-connection-classifier=both-addresses-and-ports:2/0 action=mark-connection new-connection-mark=conn-isp1 passthrough=yes
add chain=prerouting in-interface=ether3 dst-address-type=!local connection-mark=no-mark \
    per-connection-classifier=both-addresses-and-ports:2/1 action=mark-connection new-connection-mark=conn-isp2 passthrough=yes

# Apply routing marks for LAN forwarded traffic and router output traffic
add chain=prerouting in-interface=ether3 connection-mark=conn-isp1 action=mark-routing new-routing-mark=to-isp1 passthrough=no
add chain=prerouting in-interface=ether3 connection-mark=conn-isp2 action=mark-routing new-routing-mark=to-isp2 passthrough=no
add chain=output connection-mark=conn-isp1 action=mark-routing new-routing-mark=to-isp1 passthrough=no
add chain=output connection-mark=conn-isp2 action=mark-routing new-routing-mark=to-isp2 passthrough=no

# 2. Policy Routes + Main Failover Routes (ROS v6 uses routing-mark)
/ip route
add dst-address=0.0.0.0/0 gateway=192.168.100.1 routing-mark=to-isp1 check-gateway=ping
add dst-address=0.0.0.0/0 gateway=192.168.200.1 routing-mark=to-isp2 check-gateway=ping
add dst-address=0.0.0.0/0 gateway=192.168.100.1 distance=1 check-gateway=ping
add dst-address=0.0.0.0/0 gateway=192.168.200.1 distance=2 check-gateway=ping

# 3. NAT Masquerade on both WANs
/ip firewall nat
add chain=srcnat out-interface=ether1 action=masquerade
add chain=srcnat out-interface=ether2 action=masquerade
```

#### MikroTik RouterOS v7 (PCC 2-ISP)

```routeros
# 0. MANDATORY IN ROS v7: Pre-create FIB Routing Tables
/routing table
add name=to-isp1 fib
add name=to-isp2 fib

# 1. Firewall Mangle (Same syntax as v6)
/ip firewall mangle
add chain=prerouting in-interface=ether3 dst-address=192.168.100.0/24 action=accept
add chain=prerouting in-interface=ether3 dst-address=192.168.200.0/24 action=accept

add chain=prerouting in-interface=ether1 connection-mark=no-mark action=mark-connection new-connection-mark=conn-isp1 passthrough=yes
add chain=prerouting in-interface=ether2 connection-mark=no-mark action=mark-connection new-connection-mark=conn-isp2 passthrough=yes

add chain=prerouting in-interface=ether3 dst-address-type=!local connection-mark=no-mark \
    per-connection-classifier=both-addresses-and-ports:2/0 action=mark-connection new-connection-mark=conn-isp1 passthrough=yes
add chain=prerouting in-interface=ether3 dst-address-type=!local connection-mark=no-mark \
    per-connection-classifier=both-addresses-and-ports:2/1 action=mark-connection new-connection-mark=conn-isp2 passthrough=yes

add chain=prerouting in-interface=ether3 connection-mark=conn-isp1 action=mark-routing new-routing-mark=to-isp1 passthrough=no
add chain=prerouting in-interface=ether3 connection-mark=conn-isp2 action=mark-routing new-routing-mark=to-isp2 passthrough=no
add chain=output connection-mark=conn-isp1 action=mark-routing new-routing-mark=to-isp1 passthrough=no
add chain=output connection-mark=conn-isp2 action=mark-routing new-routing-mark=to-isp2 passthrough=no

# 2. Policy Routes + Main Failover Routes (ROS v7 uses routing-table!)
/ip route
add dst-address=0.0.0.0/0 gateway=192.168.100.1 routing-table=to-isp1 check-gateway=ping
add dst-address=0.0.0.0/0 gateway=192.168.200.1 routing-table=to-isp2 check-gateway=ping
add dst-address=0.0.0.0/0 gateway=192.168.100.1 distance=1 check-gateway=ping
add dst-address=0.0.0.0/0 gateway=192.168.200.1 distance=2 check-gateway=ping

# 3. NAT Masquerade
/ip firewall nat
add chain=srcnat out-interface=ether1 action=masquerade
add chain=srcnat out-interface=ether2 action=masquerade
```

> **Asymmetric Bandwidth Tip (PCC):** If ISP-1 is **20 Mbps** and ISP-2 is **10 Mbps** (a 2:1 ratio), configure 3 PCC rules: `both-addresses-and-ports:3/0` and `3/1` → `conn-isp1`, and `3/2` → `conn-isp2`.

---

### 2.3 Method 3: Nth Load Balancing (3-ISP Round-Robin + Subnet Pinning)

**Nth** uses an internal packet/connection counter (`nth=<every>,<packet>`) to distribute new connections evenly in strict round-robin order across uplinks—ideal for multi-ISP routers (such as an **RB5009UG+S** with 3 ISPs). Notice two key production best practices below:

1. **Skip Mangle for Inter-VLAN / Local Traffic:** Place an `accept` rule at the top of `prerouting` matching `src-address-list=LOCAL-NETS dst-address-list=LOCAL-NETS` so LAN-to-LAN traffic never enters policy routing tables.
2. **Optional Dedicated ISP Pinning:** Pin sensitive devices (e.g., a Raspberry Pi server on `ether6`) directly to `ISP2` while balancing general LAN users on `ether8` across `ISP1`, `ISP2`, and `ISP3`.

```routeros
# 0. Address list covering all internal RFC 1918 LAN/VLAN subnets
/ip firewall address-list
add list=LOCAL-NETS address=192.168.5.0/24
add list=LOCAL-NETS address=192.168.10.0/24
add list=LOCAL-NETS address=192.168.88.0/24

# (ROS v7 only: create routing tables first)
/routing table
add name=To-ISP1 fib
add name=To-ISP2 fib
add name=To-ISP3 fib

# 1. Firewall Mangle — Local Bypass + 3-ISP Nth + Pinned Subnet
/ip firewall mangle
# Place at top (position 0): bypass policy routing for all local-to-local traffic
add chain=prerouting src-address-list=LOCAL-NETS dst-address-list=LOCAL-NETS \
    action=accept comment="Skip Mangle for Local Traffic"

# Distribute new connections from ether8 across 3 ISPs via Nth (1 of 3, 2 of 3, 3 of 3)
add chain=prerouting in-interface=ether8 connection-mark=no-mark dst-address-type=!local \
    nth=3,1 action=mark-connection new-connection-mark=ISP1 passthrough=yes
add chain=prerouting in-interface=ether8 connection-mark=no-mark dst-address-type=!local \
    nth=3,2 action=mark-connection new-connection-mark=ISP2 passthrough=yes
add chain=prerouting in-interface=ether8 connection-mark=no-mark dst-address-type=!local \
    nth=3,3 action=mark-connection new-connection-mark=ISP3 passthrough=yes

# Pin a dedicated device subnet (ether6) exclusively to ISP2
add chain=prerouting in-interface=ether6 connection-mark=no-mark dst-address-type=!local \
    action=mark-connection new-connection-mark=ISP2 passthrough=yes

# Translate connection marks into routing marks (prerouting + router output)
add chain=prerouting in-interface=ether8 connection-mark=ISP1 action=mark-routing new-routing-mark=To-ISP1 passthrough=no
add chain=prerouting in-interface=ether8 connection-mark=ISP2 action=mark-routing new-routing-mark=To-ISP2 passthrough=no
add chain=prerouting in-interface=ether8 connection-mark=ISP3 action=mark-routing new-routing-mark=To-ISP3 passthrough=no
add chain=prerouting in-interface=ether6 connection-mark=ISP2 action=mark-routing new-routing-mark=To-ISP2 passthrough=no

add chain=output connection-mark=ISP1 action=mark-routing new-routing-mark=To-ISP1 passthrough=no
add chain=output connection-mark=ISP2 action=mark-routing new-routing-mark=To-ISP2 passthrough=no
add chain=output connection-mark=ISP3 action=mark-routing new-routing-mark=To-ISP3 passthrough=no
```

---

## 3. Part B — QoS & Traffic Control Fundamentals

### The Three Phases of Traffic Control

Traffic control only becomes necessary when demand approaches or saturates your link capacity, and **a router can only effectively queue packets exiting an interface** (outbound on WAN for uploads; outbound on LAN for downloads). Always inform the router of your true available link speed (`max-limit` set to ~90–95% of ISP speed so your router owns the bottleneck rather than the ISP's bloated buffer).

```text
  [ Incoming Packet ]
          |
          v
  +-------------------------+
  | 1. CLASSIFY (Mangle)    |  Inspect headers/ports/DSCP -> apply connection-mark -> packet-mark
  +-------------------------+
          |
          v
  +-------------------------+
  | 2. SCHEDULE (Queue Type)|  Enqueue into temporary buffer ordered by FIFO / SFQ / PCQ / RED
  +-------------------------+
          |
          v
  +-------------------------+
  | 3. SHAPE (HTB Engine)   |  Dequeue packets escorted by tokens according to limit-at, priority & max-limit
  +-------------------------+
          |
          v
  [ Egress Interface ]
```

### Four Operational Stages of Production Traffic Management

1. **Identify:** Separate known latency-critical ("good") traffic (VoIP, DNS, ICMP, SSH, small TCP ACKs, HTTP/HTTPS) from bulk/unknown traffic (P2P, OS updates, large file transfers). Treat unclassified leftover traffic as low-priority bulk.
2. **Mark:** Leverage **Connection Tracking**—match heavy criteria only on `connection-state=new` to assign a `connection-mark`, then stamp a `packet-mark` on all packets carrying that `connection-mark` (dramatically lowering CPU usage).
   - *Layer 7 Optimization:* RouterOS Layer 7 regex inspects the first 10 packets or 2 KB of payload, which is CPU-intensive. Instead of running L7 on every flow, jump unmarked traffic into a custom chain, match L7 once, add the remote server IP to a dynamic **Address List** (e.g., timeout `4w2d`), and match subsequent connections against the fast Address List!
   - *End-to-End Marking with DSCP:* RouterOS packet marks exist *only inside a single router*. To carry priority across internal switches, MPLS cores, and NV2 wireless links, stamp the IP header **DSCP** field (whose 3 Most Significant Bits = IP Precedence `0–7`) at the edge and use `action=set-priority new-priority=from-dscp-high-3-bits` to populate 802.1Q VLAN CoS and MPLS EXP bits automatically.
3. **Manage:** Enforce limits with **Simple Queues** (per-client/subnet limits, PPPoE) or **HTB Queue Trees** (protocol/class prioritization with PCQ/SFQ).
4. **Monitor:** Traffic profiles evolve continuously—use `/tool torch`, Queue statistics, and traffic graphs to refine limits and prevent false slowdowns.

---

## 4. Queue Types, Queue Size & Policing vs. Scheduling

### Queue Types (Linux Queue Disciplines)

| Queue Type | Behavior & Algorithm | Best Use Case |
| :--- | :--- | :--- |
| **FIFO** (`pfifo` / `bfifo`) | Strict First-In First-Out buffer measured in packets (`pfifo`) or bytes (`bfifo`). Drops all new packets once full (tail drop). | Uncongested links or basic policing (`queue-size=1`). Not ideal for congested multi-user links. |
| **RED** (Random Early Detection) | Randomly drops packets *before* the queue completely fills based on min/max thresholds. | Prevents **TCP Global Synchronization** (where all TCP flows collapse to slow-start simultaneously). |
| **SFQ** (Stochastic Fairness Queuing) | Hashes flows into 1,024 sub-streams by src/dst IP & port and dequeues round-robin (max 128 packets total). | Fair sharing among flows on moderate links without per-user speed caps. |
| **PCQ** (Per Connection Queuing) | MikroTik proprietary scheduler creating dynamic sub-queues per `src-address` (upload) or `dst-address` (download) with optional per-user rate cap (`pcq-rate`). | **ISP / Campus fair-share bandwidth distribution** across hundreds of users with a single queue rule. |

### Policing vs. Scheduling & Queue Size Trade-Off

- **Policing (100% Shaper, tiny queue size e.g., `1`–`10` packets):** Drops excess packets immediately once `max-limit` is exceeded. Produces **low latency** (ideal for **VoIP / real-time voice**) at the cost of higher packet drop rates.
- **Scheduling (larger queue size e.g., `50`–`100+` packets):** Buffers excess packets and dequeues them smoothly as bandwidth frees up. Produces **lower packet loss** (good for **video streaming** / bulk TCP) at the cost of added **latency/bufferbloat**.

### PCQ Queue Size Sizing Math

Never leave PCQ at its tiny defaults (`pcq-limit=50`, `pcq-total-limit=2000`) on busy networks:

```text
Max Active Sub-Queues = pcq-total-limit / pcq-limit
```

- With default `2000 / 50`, PCQ supports only **40 concurrent sub-queues** before dropping packets!
- **MikroTik recommendation:** Target ~10–20 packets per active client sub-queue. For example, for 175 active client connections (out of 350 total users), set `pcq-limit=40` and `pcq-total-limit=7000` (`7000 / 40 = 175` sub-queues).

---

## 5. Simple Queues vs. HTB Queue Trees

| Feature | Simple Queues | Queue Tree (HTB) |
| :--- | :--- | :--- |
| **Rule Evaluation** | Processed sequentially (top-to-bottom — order matters!) | All leaf rules evaluated simultaneously in parallel |
| **CPU Scaling** | Multi-core across independent simple queues | Single core per HTB tree (best split into separate Upload & Download trees) |
| **Matching Criteria** | Target IP/subnet/interface (+ optional packet-mark & time schedule) | **Strictly requires `packet-mark`** from Firewall Mangle |
| **Traffic Direction** | Shapes Upload, Download, and Total (`Upload + Download`) in one rule | Unidirectional — build one Parent tree for Download (`LAN`), one for Upload (`WAN`) |
| **Automation** | Auto-generated by PPPoE, Hotspot, and DHCP leases | Manually engineered hierarchy |

### WinBox Queue Utilization Colors

RouterOS color-codes active Simple Queues and Queue Tree items by utilization against `max-limit`:
- **Green:** `0% – 50%` of `max-limit`
- **Yellow:** `51% – 75%` of `max-limit`
- **Red:** `76% – 100%` of `max-limit` (congestion active)

---

## 6. Hierarchical Token Bucket (HTB) Internals

RouterOS implements shaping using **HTB (Hierarchical Token Bucket)**, which organizes queues into a strict **Parent → Child (Leaf)** tree:

```text
                      [ ROOT PARENT: Download-Total ]
                      parent=ether2-LAN  max-limit=10M
                      (Generates tokens at 10 Mbps; priority ignored on parent)
                                     |
          +--------------------------+--------------------------+
          |                          |                          |
  [ Leaf 1: VoIP / DNS ]    [ Leaf 2: Web / HTTPS ]    [ Leaf 3: Bulk / Other ]
  packet-mark=prio-high     packet-mark=prio-med       packet-mark=prio-low
  limit-at=2M (CIR)         limit-at=2M (CIR)          limit-at=2M (CIR)
  max-limit=6M (MIR)        max-limit=8M (MIR)         max-limit=6M (MIR)
  priority=1 (HIGHEST)      priority=3                 priority=8 (LOWEST)
```

### Golden Rules of HTB Bandwidth Distribution

1. **Tokens Escort Packets:** A packet can only dequeue when escorted by a token generated by the root parent at its `max-limit` rate.
2. **`limit-at` (CIR — Committed Information Rate):** Guaranteed minimum bandwidth. The parent **always** satisfies every active child's `limit-at` first—*regardless of priority*.
3. **`max-limit` (MIR — Maximum Information Rate):** Hard ceiling. **Queues and prioritization will NOT work unless `max-limit` is explicitly configured.**
4. **Parent-Child Math Constraints:**
   - `Sum(Children's limit-at) <= Parent max-limit` (In the diagram above: `2M + 2M + 2M = 6M <= 10M`).
   - Every child's `max-limit <= Parent max-limit`.
5. **Priority (`1` = Highest, `8` = Lowest):** Priority is **ignored on parent queues** and applies *only* to leaf queues competing for leftover bandwidth *after* all `limit-at` guarantees are met. In the example above, `10M - 6M = 4M` surplus goes first to **Leaf 1 (Priority 1)**, bringing Leaf 1 up to its full `6M` `max-limit` before lower-priority leaves receive surplus tokens.
6. **HTB Token Buckets & Bursting:**
   - **Bucket Capacity** = `max-limit × bucket-size` (measures a volume of *data transfer* in bits, not sustained bandwidth!). For example, `max-limit=10M` with `bucket-size=10` stores `100 Mb` of burst credit, allowing short web objects to finish instantaneously before dropping back to `10 Mbps` for large downloads.
   - Note that a child with a large bucket (`bucket-size=10`) is still capped by its parent's `max-limit` if the parent's own bucket is small (`bucket-size=0.1`).

---

## 7. Vendor Configurations

### MikroTik RouterOS Configuration

> **RouterOS v6 vs v7 Note:** `/queue simple`, `/queue type`, `/queue tree`, and `/ip firewall mangle` syntax are **identical** between RouterOS v6 and v7. RouterOS v7 additionally introduces modern Active Queue Management (AQM) queue types—**`fq-codel`** and **`cake`**—which dramatically eliminate bufferbloat on home and enterprise WAN links with minimal tuning.

#### 1. Simple Queue with Guaranteed Bandwidth (`limit-at`) & Burst

Ideal for per-client rate limiting where web pages load rapidly via burst while large downloads settle to `max-limit`:

```routeros
# Limit client 192.168.88.10 to 5M up / 10M down, guaranteed 2M/4M, bursting up to 10M/20M
/queue simple add name="Client-Workstation" target=192.168.88.10/32 \
    limit-at=2M/4M max-limit=5M/10M \
    burst-limit=10M/20M burst-threshold=4M/8M burst-time=15s/15s \
    priority=4/4 comment="Workstation with HTTP Burst"
```

#### 2. PCQ Equal Bandwidth Sharing for an Entire Subnet

Automatically divide a `50 Mbps` download / `20 Mbps` upload link equally among all active LAN users (with `pcq-rate=0` for dynamic equal sharing, or e.g. `pcq-rate=10M` to cap each user individually):

```routeros
# 1. Create custom PCQ queue types (sized for up to 200 concurrent clients: 4000 / 20 = 200)
/queue type
add name=pcq-down kind=pcq pcq-rate=0 pcq-classifier=dst-address pcq-limit=20KiB pcq-total-limit=4000KiB
add name=pcq-up   kind=pcq pcq-rate=0 pcq-classifier=src-address pcq-limit=20KiB pcq-total-limit=4000KiB

# 2. Apply to a single Simple Queue covering the whole LAN subnet
/queue simple add name="LAN-Fair-Share" target=192.168.88.0/24 \
    max-limit=20M/50M queue=pcq-up/pcq-down
```

#### 3. Complete Mangle + HTB Queue Tree (Priority Shaping)

Prioritize DNS/ICMP/VoIP (**Priority 1**) and Web HTTP/HTTPS (**Priority 3**) above bulk/other downloads (**Priority 8**) on a `10 Mbps` download link (`ether2-LAN`):

```routeros
# 1. Classify Traffic in Mangle (Mark Connection first, then Packet Mark for low CPU)
/ip firewall mangle
# High-Priority: DNS & ICMP
add chain=forward protocol=udp dst-port=53 connection-state=new action=mark-connection new-connection-mark=conn-high passthrough=yes
add chain=forward protocol=icmp connection-state=new action=mark-connection new-connection-mark=conn-high passthrough=yes
add chain=forward connection-mark=conn-high action=mark-packet new-packet-mark=pkt-high passthrough=no

# Medium-Priority: Interactive HTTP / HTTPS
add chain=forward protocol=tcp dst-port=80,443 connection-state=new action=mark-connection new-connection-mark=conn-web passthrough=yes
add chain=forward connection-mark=conn-web action=mark-packet new-packet-mark=pkt-web passthrough=no

# Low-Priority: Catch-all for remaining unmarked flows (Bulk / P2P / Updates)
add chain=forward packet-mark=no-mark action=mark-packet new-packet-mark=pkt-bulk passthrough=no

# 2. Build HTB Queue Tree on Egress LAN Interface (Download Direction)
/queue tree
add name="DL-Parent" parent=ether2-LAN max-limit=10M queue=default

add name="DL-High-Prio" parent="DL-Parent" packet-mark=pkt-high \
    limit-at=2M max-limit=6M priority=1 queue=default-small

add name="DL-Web" parent="DL-Parent" packet-mark=pkt-web \
    limit-at=2M max-limit=8M priority=3 queue=pcq-down

add name="DL-Bulk" parent="DL-Parent" packet-mark=pkt-bulk \
    limit-at=2M max-limit=6M priority=8 queue=pcq-down
```

#### 4. Verification Commands (MikroTik)

```routeros
/ip firewall mangle print stats
/queue simple print stats
/queue tree print stats
/tool torch interface=ether2-LAN
```

---

### Cisco IOS QoS Concepts Comparison

While MikroTik uses **Firewall Mangle + HTB Queue Trees**, Cisco IOS implements QoS through the **Modular QoS CLI (MQC)** framework, which cleanly mirrors the exact same three-stage pipeline:

| QoS Concept | MikroTik RouterOS | Cisco IOS (MQC) |
| :--- | :--- | :--- |
| **1. Classification** | `/ip firewall mangle` (`mark-connection` / `mark-packet`) | `class-map match-any <NAME>` (matches ACL, DSCP, NBAR protocol) |
| **2. Policy / Queuing** | `/queue tree` (`limit-at`, `max-limit`, `priority 1-8`) | `policy-map <NAME>` (`priority` LLQ, `bandwidth` CBWFQ, `shape average`, `police`) |
| **3. Attachment** | `parent=<egress-interface>` or `global` | `service-policy output <NAME>` applied under `interface` |
| **Strict Real-Time Voice** | Leaf queue `priority=1` + small buffer | **LLQ (Low Latency Queuing):** `priority percent 20` (strict priority + implicit policer) |
| **Guaranteed Bandwidth** | `limit-at` (CIR) | **CBWFQ:** `bandwidth percent 40` (or `bandwidth 4000`) |
| **Congestion Avoidance** | `RED` queue type | **WRED:** `random-detect dscp-based` |

#### Cisco IOS MQC Reference Example (10 Mbps WAN Egress)

```cisco
! 1. Classify traffic into class-maps
class-map match-any CM_VOICE
 match dscp ef
class-map match-any CM_WEB
 match protocol http
 match protocol https

! 2. Define queuing & prioritization policy (LLQ + CBWFQ + Default Fair-Queue)
policy-map PM_WAN_QOS
 class CM_VOICE
  priority percent 20
 class CM_WEB
  bandwidth percent 40
 class class-default
  fair-queue
  random-detect

! 3. Shape parent to 10 Mbps and nest child policy (Hierarchical QoS — Cisco equivalent of HTB)
policy-map PM_PARENT_10M
 class class-default
  shape average 10000000
  service-policy PM_WAN_QOS

! 4. Attach to WAN egress interface
interface GigabitEthernet0/1
 service-policy output PM_PARENT_10M
exit

! Verify
! show policy-map interface GigabitEthernet0/1
```
