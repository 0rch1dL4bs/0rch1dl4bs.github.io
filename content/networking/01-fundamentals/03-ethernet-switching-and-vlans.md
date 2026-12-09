---
title: "Ethernet Switching, VLANs & Link Aggregation"
linkTitle: "03. Switching, VLANs & LAG"
description: "Ethernet switching, VLANs, 802.1Q trunking, Inter-VLAN routing, STP, and EtherChannel on MikroTik RouterOS/SwOS and Cisco IOS."
weight: 3
category: "Networking Fundamentals"
tags: ["fundamentals", "switching", "vlan", "stp", "etherchannel", "mikrotik", "cisco", "intermediate"]
---

## 1. Overview

Layer 2 Ethernet switches form the access and distribution fabric of campus networks and data centers. Rather than forwarding frames blindly like legacy hubs, modern switches learn hardware MAC addresses in silicon (ASICs / Switch Chips), segment broadcast domains with **IEEE 802.1Q VLANs**, eliminate redundant-link loops using **Spanning Tree Protocol (STP/RSTP)**, and aggregate parallel links with **Link Aggregation (LACP / EtherChannel)**.

---

## 2. Ethernet Switching Mechanics

### 2.1 MAC Address Learning & Frame Forwarding

A switch maintains a **MAC Address Table** (also called the Forwarding Database or **FDB** / CAM table) mapping each learned source MAC address to a switch port and VLAN ID (default aging timeout: **300 seconds**).

1. **Learning:** When a frame arrives on a port, the switch records its **Source MAC + Ingress Port + VLAN** in the FDB.
2. **Forwarding (Filtering):** If the **Destination MAC** exists in the FDB, the switch forwards the frame *only* out the corresponding egress port.
3. **Flooding:** If the Destination MAC is unknown (unicast miss) or is a broadcast (`FF:FF:FF:FF:FF:FF`) / multicast frame, the switch floods it out all other ports **in the same VLAN**.

| Forwarding Method | Mechanism | Latency & Integrity |
|-------------------|-----------|---------------------|
| **Store-and-Forward** | Buffers the entire frame, validates the 4-byte CRC/FCS, then forwards | Higher (variable) latency; drops corrupted frames cleanly (industry default) |
| **Cut-Through** | Begins forwarding immediately after reading the 6-byte Destination MAC | Ultra-low constant latency (used in specialized high-frequency DC switches); may propagate runts/CRC errors |

### 2.2 Collision Domains vs. Broadcast Domains

- **Collision Domain:** A physical segment where simultaneous transmissions can collide. Every port on a modern full-duplex Ethernet switch is its own isolated collision domain (eliminating CSMA/CD contention).
- **Broadcast Domain:** The set of devices that receive Layer 2 broadcast frames (e.g., ARP Requests, DHCP Discover). All ports on an unsegmented switch share **one** broadcast domain. **VLANs** and **Routers** break broadcast domains into smaller, isolated segments.

---

## 3. VLANs, IEEE 802.1Q Trunking & Inter-VLAN Routing

### 3.1 IEEE 802.1Q Tagging Mechanics

**Virtual LANs (VLANs)** logically partition one physical switch into multiple isolated Layer 2 broadcast domains identified by a 12-bit **VLAN ID (`1–4094`)**.

When a frame traverses an **802.1Q Trunk** link between switches or to a router, a **4-byte 802.1Q tag** is inserted between the Source MAC and EtherType:

```text
Standard Ethernet Frame:
+-----------+-----------+-----------+--------------------+-------+
| Dest MAC  |  Src MAC  | EtherType |      Payload       |  FCS  |
|  6 Bytes  |  6 Bytes  |  2 Bytes  |   46 - 1500 Bytes  |  4 B  |
+-----------+-----------+-----------+--------------------+-------+

IEEE 802.1Q Tagged Frame (+4 Bytes):
+-----------+-----------+-------------------+-----------+--------------------+-------+
| Dest MAC  |  Src MAC  |  802.1Q Tag (4B)  | EtherType |      Payload       |  FCS  |
+-----------+-----------+-------------------+-----------+--------------------+-------+
                         |                  |
                         +--- TPID: 0x8100 (2B)
                         +--- PCP (3b) | DEI (1b) | VID: 1-4094 (12b)
```

- **Access Port (Untagged):** Connects to end devices (PCs, servers, printers). Strips the 802.1Q tag on egress and assigns the port's **PVID (Port VLAN ID)** on ingress.
- **Trunk Port (Tagged):** Carries traffic for multiple VLANs between switches, routers, hypervisors, or multi-SSID APs.
- **Native VLAN:** The single VLAN carried **untagged** across a trunk (defaults to VLAN `1`; best practice is to move it to a dedicated unused VLAN or enforce `admit-only-vlan-tagged` on trunk links).

### 3.2 VLAN & Inter-VLAN Routing Architecture

Because each VLAN is an independent Layer 3 subnet, hosts in different VLANs cannot communicate directly at Layer 2. Traffic must pass through a Layer 3 gateway using either:
- **Router-on-a-Stick (RoAS):** A single physical trunk connects an L2 switch to a router configured with one logical 802.1Q subinterface/VLAN interface per VLAN.
- **Layer 3 Switch SVI (Switch Virtual Interface):** Routing occurs inside the switch ASIC via virtual `interface vlan <id>` gateways—far faster than RoAS for heavy east-west traffic.

```text
                        +-----------------------------------+
                        |     Core Router / L3 Gateway      |
                        |  VLAN 10 (MGMT): 192.168.10.1/24  |
                        |  VLAN 20 (PROD): 192.168.20.1/24  |
                        |  VLAN 30 (DB)  : 192.168.30.1/24  |
                        +-----------------+-----------------+
                                          |
                              802.1Q Trunk (Tagged 10, 20, 30)
                                          |
                        +-----------------+-----------------+
                        |      Access / Distribution SW     |
                        +-----+-----------+-----------+-----+
                              |           |           |
                      Access VLAN 10  Access VLAN 20  Access VLAN 30
                      (Untagged)      (Untagged)      (Untagged)
                              |           |           |
                         +----+----+ +----+----+ +----+----+
                         | Admin   | | App Srv | | DB Srv  |
                         | .10.10  | | .20.10  | | .30.10  |
                         +---------+ +---------+ +---------+
```

---

## 4. Loop Prevention (STP/RSTP) & Link Aggregation

### 4.1 Spanning Tree Protocol (STP / RSTP / MSTP)

Redundant Layer 2 links protect against cable or switch failures, but without loop prevention they immediately cause **broadcast storms**, **MAC table flapping**, and **duplicate frames** (unlike IP, Ethernet has no TTL field).

**STP (IEEE 802.1D)** and its modern fast-converging successor **RSTP (IEEE 802.1w, ~1–2s convergence)** exchange **BPDUs** to elect a loop-free logical tree:

1. **Root Bridge Election:** Switches compare their 8-byte **Bridge ID** (`16-bit Priority` + `48-bit MAC`). The **lowest** Bridge ID wins (default priority = `32768`, configurable in increments of `4096`). Always configure the core switch manually as Root Bridge (`priority 4096` or `8192`).
2. **Root Port (RP):** Every non-root switch selects **one** port with the lowest cumulative **Root Path Cost** toward the Root Bridge.
3. **Designated Port (DP):** Every network segment selects **one** forwarding port (all ports on the Root Bridge are Designated).
4. **Alternate / Blocking Port:** Remaining redundant ports are placed in **Discarding** state (block data frames, still listen to BPDUs) to break the loop.

| Link Speed | IEEE 802.1D Short Path Cost | IEEE 802.1t Long Path Cost |
|------------|:---------------------------:|:--------------------------:|
| **10 Mbps** | 100 | 2,000,000 |
| **100 Mbps** | 19 | 200,000 |
| **1 Gbps** | 4 | 20,000 |
| **10 Gbps** | 2 | 2,000 |

**RSTP Port States:** `Discarding` (replaces legacy Disabled/Blocking/Listening) → `Learning` (builds FDB) → `Forwarding` (normal traffic).

> **Edge Port Hardening:** On ports facing end-user PCs or servers, enable **PortFast / Edge** (transitions immediately to Forwarding) paired with **BPDU Guard** (automatically shuts down/blocks the port if a rogue switch plugs in and sends BPDUs).

### 4.2 Link Aggregation (LACP / EtherChannel)

**Link Aggregation (LAG / Bonding / EtherChannel)** bundles 2 to 8 parallel physical ports into **one logical interface**. STP treats the entire bundle as a single link—providing both **aggregate throughput** and **sub-second link failover** without STP blocking the redundant cables.

| Protocol | Standard | Active / Passive Modes | Valid Pairings |
|----------|----------|------------------------|----------------|
| **LACP** *(Recommended)* | IEEE 802.3ad / 802.1AX (open standard, multi-vendor) | `active` (initiates) / `passive` (responds) | `active–active`, `active–passive` |
| **PAgP** | Cisco Proprietary | `desirable` (initiates) / `auto` (responds) | `desirable–desirable`, `desirable–auto` |
| **Static LAG** | Manual (no negotiation) | `on` / `balance-xor` | `on–on` (risk of loops if miswired) |

*Requirement:* All member ports in a bundle must match in **speed, duplex, VLAN/trunk configuration, and MTU**.

---

## 5. Vendor Implementation Guides

### MikroTik RouterOS Configuration

MikroTik supports three Layer 2 VLAN/switching architectures depending on hardware platform and OS mode.

#### 5.1 Unified Bridge VLAN Filtering (RouterOS v6.41+ & RouterOS v7)

Starting with **RouterOS v6.41** and continuing identically in **RouterOS v7**, **Bridge VLAN Filtering** is the standard method across MikroTik routers and CRS3xx/CRS5xx switches. **RouterOS v7** greatly expands **Hardware Offload (`H` flag)** so VLAN switching executes at wire speed in the switch ASIC rather than CPU.

> **Safety Rule:** Always keep one management port (e.g., `ether5`) outside the bridge—or enable **Safe Mode (`Ctrl+X`)**—before setting `vlan-filtering=yes` as the final step!

```routeros
# 1. Create the bridge with RSTP and vlan-filtering=no initially
/interface bridge
add name=bridge1 protocol-mode=rstp priority=0x2000 vlan-filtering=no

# 2. Assign Bridge Ports (ether2 = Trunk, ether3 = Access VLAN 10, ether4 = Access VLAN 20)
/interface bridge port
add bridge=bridge1 interface=ether2 frame-types=admit-only-vlan-tagged edge=no comment="Trunk-Uplink"
add bridge=bridge1 interface=ether3 pvid=10 frame-types=admit-only-untagged-and-priority-tagged edge=yes bpdu-guard=yes comment="Staff-Access"
add bridge=bridge1 interface=ether4 pvid=20 frame-types=admit-only-untagged-and-priority-tagged edge=yes bpdu-guard=yes comment="Guest-Access"

# 3. Populate Bridge VLAN Table
#    NOTE: Include bridge1 in 'tagged=' whenever the router CPU hosts L3 VLAN gateways (SVIs)!
/interface bridge vlan
add bridge=bridge1 vlan-ids=10 tagged=bridge1,ether2 untagged=ether3
add bridge=bridge1 vlan-ids=20 tagged=bridge1,ether2 untagged=ether4

# 4. Create L3 VLAN Interfaces (SVIs) & IP Gateways on bridge1
/interface vlan
add name=vlan10-staff vlan-id=10 interface=bridge1
add name=vlan20-guest vlan-id=20 interface=bridge1

/ip address
add address=192.168.10.1/24 interface=vlan10-staff
add address=192.168.20.1/24 interface=vlan20-guest

# 5. (Optional) LACP 802.3ad Link Aggregation between switches/routers
/interface bonding
add name=bond-uplink mode=802.3ad slaves=sfp-sfpplus1,sfp-sfpplus2 lacp-rate=1sec transmit-hash-policy=layer-2-and-3

# 6. FINAL STEP: Activate VLAN Filtering (enable Safe Mode first!)
/interface bridge set bridge1 vlan-filtering=yes
```

**Verification (Identical in ROS v6.41+ & v7):**
```routeros
/interface bridge port print
/interface bridge vlan print where bridge=bridge1
/interface bridge host print where bridge=bridge1
```

#### 5.2 Hardware Switch-Chip VLANs (Legacy / Budget Atheros & QCA Chips)

On older or entry-level RouterBOARD models with **AR8327 / QCA8337** switch chips (e.g., hEX PoE, RB2011, RB3011), enabling Bridge VLAN Filtering in software forces traffic through the CPU. To keep wire-speed switching on those chips, keep `vlan-filtering=no` on the hardware-offloaded bridge (`hw=yes`) and configure `/interface ethernet switch` directly:

- **Switch Port VLAN Modes:**
  - `disabled`: Ignores the switch VLAN table completely.
  - `fallback` *(default)*: Checks the VLAN table, but does **not** drop frames if the port is missing from the entry.
  - `check`: Drops frames whose VLAN ID does not exist in the table, but permits mismatched port membership.
  - `secure` *(recommended)*: Strictly drops frames if the VLAN ID is absent **or** the ingress port is not a member of that VLAN.
- **Switch Port VLAN Header Actions:** `leave-as-is` (preserve tag on egress), `add-if-missing` (tag untagged frames on trunk egress), `always-strip` (strip 802.1Q tag on access port egress).

```routeros
# Modern ROS v6.41+ / v7 bridge (replaces legacy pre-6.41 master-port)
/interface bridge add name=bridge-sw vlan-filtering=no
/interface bridge port
add bridge=bridge-sw interface=ether1 hw=yes
add bridge=bridge-sw interface=ether2 hw=yes
add bridge=bridge-sw interface=ether3 hw=yes

# Configure Switch-Chip VLAN table (ether1=Trunk, ether2=VLAN10, ether3=VLAN20)
/interface ethernet switch vlan
add switch=switch1 vlan-id=10 ports=ether1,ether2
add switch=switch1 vlan-id=20 ports=ether1,ether3

/interface ethernet switch port
set ether1 vlan-mode=secure vlan-header=add-if-missing
set ether2 vlan-mode=secure vlan-header=always-strip default-vlan-id=10
set ether3 vlan-mode=secure vlan-header=always-strip default-vlan-id=20
```

#### 5.3 Data Center Switching: MikroTik CSS (SwOS) vs. CRS vs. CCR

In co-location racks and small-to-medium data centers, MikroTik divides routing and switching cleanly across three hardware families in a **Top-of-Rack (ToR)** or **End-of-Row (EoR)** architecture:

```text
  [ Internet / Upstream ]
             |
   +---------+---------+
   |   MikroTik CCR    |  <-- Core/Edge Router (BGP, Firewall, NAT, Inter-VLAN L3)
   +---------+---------+
             |  802.3ad LACP Trunk (VLAN 10 Mgmt, VLAN 20 Prod, VLAN 30 Storage/DB)
   +---------+---------+
   | MikroTik CRS/CSS  |  <-- ToR L2 Switch (Wire-speed Switching, VLANs, RSTP, Port Isolation)
   +----+----+----+----+
        |    |    |
     [Node1][Node2][Node3]  (Bare Metal / Hypervisors / Containers)
```

| Feature | CSS Series (Cloud Smart Switch) | CRS3xx / CRS5xx (Cloud Router Switch) | CCR Series (Cloud Core Router) |
|---------|---------------------------------|---------------------------------------|--------------------------------|
| **Operating System** | **SwOS / SwOS Lite** (Web-only) | **Dual Boot:** RouterOS (Full) or SwOS | **RouterOS** (Full) |
| **Primary Role** | Pure wire-speed L2 switching | Wire-speed L2 switching + L3 HW offload | High-throughput L3 routing, BGP, VPN, Firewall |
| **Example Models** | CSS326-24G-2S+RM, CSS610-8G-2S+IN | CRS317-1G-16S+RM, CRS326, CRS354-48G-2S+2Q+RM | CCR2004, CCR2116, CCR2216 |
| **Management** | Web GUI (`http://192.168.88.1`), SNMP | WinBox, SSH, CLI, REST API, Ansible, SNMP, Syslog | WinBox, SSH, CLI, REST API, Ansible, SNMP, Syslog |

**Key SwOS Capabilities for Co-Location Racks:**
- **VLAN Tab:** Configure per-port **VLAN Mode** (`strict` / `optional` / `enabled`), **VLAN Receive** (`any`, `only tagged` for trunks, `only untagged` for access ports), and **Default VLAN ID (PVID)**.
- **LAG Tab:** Configure Static LAG or Dynamic **LACP (802.3ad)** uplinks to the Core CCR.
- **Forwarding & Port Isolation:** Restrict server ports so they can communicate *only* with the uplink port—blocking lateral East-West Layer 2 traffic between co-located tenants within the same VLAN.
- **Security & Diagnostics:** MAC Locking (static FDB bindings), Storm Control (broadcast/multicast rate limits), **Port Mirroring** (duplicate uplink traffic to an IDS/packet sniffer), **SFP DDM** (monitor optical Rx/Tx dBm power & transceiver temperature), SNMP polling (Zabbix/Prometheus), and `swos.cfg` binary backup.

> **Production Recommendation:** On dual-boot **CRS** switches in a data center, boot into **RouterOS** rather than SwOS whenever you need unified WinBox/SSH/Ansible automation, centralized Syslog, granular Bridge VLAN Filtering, or scripting. Use **CSS (SwOS)** for ultra-low-power, budget pure-L2 access switching.

---

### Cisco IOS Configuration

#### 5.4 Creating VLANs & Assigning Access Ports

```cisco
SW1(config)# vlan 10
SW1(config-vlan)# name MGMT
SW1(config-vlan)# vlan 20
SW1(config-vlan)# name PROD
SW1(config-vlan)# exit

SW1(config)# interface range GigabitEthernet0/2 - 3
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 20
SW1(config-if-range)# spanning-tree portfast
SW1(config-if-range)# spanning-tree bpduguard enable
SW1(config-if-range)# no shutdown
SW1(config-if-range)# exit
```

#### 5.5 Configuring IEEE 802.1Q Trunks

On multi-layer switches supporting both legacy ISL and 802.1Q, explicitly set `dot1q` encapsulation before enabling trunk mode, disable DTP negotiation (`switchport nonegotiate`), and prune allowed VLANs:

```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# description TRUNK-TO-CORE
SW1(config-if)# switchport trunk encapsulation dot1q
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport nonegotiate
SW1(config-if)# switchport trunk native vlan 99
SW1(config-if)# switchport trunk allowed vlan 10,20,30
SW1(config-if)# no shutdown
```

#### 5.6 Inter-VLAN Routing (RoAS vs. Layer 3 Switch SVI)

**Option A — Router-on-a-Stick (Cisco Router):**
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no ip address
R1(config-if)# no shutdown

R1(config)# interface GigabitEthernet0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0

R1(config)# interface GigabitEthernet0/0.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
```

**Option B — Layer 3 Switch SVI (Catalyst / IOSv-L2):**
```cisco
CORE-SW(config)# ip routing
CORE-SW(config)# interface Vlan10
CORE-SW(config-if)# ip address 192.168.10.1 255.255.255.0
CORE-SW(config-if)# no shutdown

CORE-SW(config)# interface Vlan20
CORE-SW(config-if)# ip address 192.168.20.1 255.255.255.0
CORE-SW(config-if)# no shutdown
```

#### 5.7 Spanning Tree Protocol (Rapid-PVST+)

```cisco
CORE-SW(config)# spanning-tree mode rapid-pvst
! Set deterministic Root Bridge (priority must be a multiple of 4096)
CORE-SW(config)# spanning-tree vlan 10,20 root primary
! Or explicitly set priority:
CORE-SW(config)# spanning-tree vlan 10,20 priority 4096

! Protect distribution ports from downstream switches claiming Root Bridge
CORE-SW(config)# interface GigabitEthernet0/1
CORE-SW(config-if)# spanning-tree guard root
```

#### 5.8 EtherChannel (LACP 802.3ad & PAgP)

```cisco
! LACP 802.3ad (Industry Standard — Active on SW1, Active or Passive on SW2)
SW1(config)# interface range GigabitEthernet0/2 - 3
SW1(config-if-range)# channel-protocol lacp
SW1(config-if-range)# channel-group 1 mode active
SW1(config-if-range)# exit

! Configure trunk parameters on the logical Port-channel interface
SW1(config)# interface Port-channel 1
SW1(config-if)# switchport trunk encapsulation dot1q
SW1(config-if)# switchport mode trunk
```
*(For Cisco-proprietary **PAgP**, use `channel-protocol pagp` with `mode desirable` on one end and `mode desirable` or `mode auto` on the peer.)*

#### 5.9 Cisco IOS Layer 2 Verification Commands

```cisco
SW1# show vlan brief
SW1# show interfaces trunk
SW1# show mac address-table
SW1# show spanning-tree
SW1# show etherchannel summary
SW1# show interfaces port-channel 1
```

---

## 6. Hands-on Practice

Reinforce every concept in this guide with the dedicated Cisco IOS laboratories:
- [Lab 01: VLAN Creation & Port Assignment](/networking/01-fundamentals/labs/01-vlan-lab/)
- [Lab 02: IEEE 802.1Q Trunking & DTP](/networking/01-fundamentals/labs/02-trunking-lab/)
- [Lab 03: EtherChannel Link Aggregation](/networking/01-fundamentals/labs/03-etherchannel-lab/)
- Next Guide: [04. Router & Switch Administration Basics](/networking/01-fundamentals/04-router-and-switch-basics/)
