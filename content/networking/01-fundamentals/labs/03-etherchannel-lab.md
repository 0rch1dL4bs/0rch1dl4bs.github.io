---
title: "Lab 03: EtherChannel Link Aggregation"
linkTitle: "03. EtherChannel Lab"
description: "Hands-on Cisco IOS lab: bundle parallel switch links into a 2 Gbps PAgP EtherChannel trunk, with LACP 802.3ad comparison."
weight: 3
category: "Networking Fundamentals"
tags: ["lab", "cisco", "ios", "etherchannel", "pagp", "lacp", "switching", "intermediate"]
---

## 1. Overview

When two switches are connected by parallel Ethernet links, Spanning Tree Protocol blocks one of the links to prevent Layer 2 loops—leaving half the available bandwidth idle. In this lab, you bundle two 1 Gbps interfaces (`Gi0/2` and `Gi0/3`) between **SW2** and **SW3** into a single logical **2 Gbps** `Port-channel1` trunk using **PAgP**, verify full-duplex speed alignment, and review the equivalent vendor-neutral **LACP (IEEE 802.3ad)** configuration.

---

## 2. Lab Topology

```text
                       +---------------------+
                       |         SW1         |
                       | (Gi0/0, Gi0/3 shut) |
                       +----+-----------+----+
                            |           |
                       Gi0/1|           |Gi0/2
                            |           |
                       Gi0/1|           |Gi0/1
             +--------------+--+     +--+--------------+
             |       SW2       |     |       SW3       |
             |  (Gi0/0 shut)   |     |  (Gi0/0 shut)   |
             |                 |     |                 |
             |     Gi0/2 ======+=====+====== Gi0/2     |
             |     Gi0/3 ======+=====+====== Gi0/3     |
             |  [Port-channel1]|     |[Port-channel1]  |
             |  PAgP desirable |     |   PAgP auto     |
             |  802.1Q Trunk   |     |  802.1Q Trunk   |
             +-----------------+     +-----------------+
                    |<------ 2 Gbps Logical ------>|
```

| Device | Active Interfaces | Shut Interfaces | EtherChannel Role |
|--------|-------------------|-----------------|-------------------|
| **SW1** | `Gi0/1` (to SW2), `Gi0/2` (to SW3) | `Gi0/0`, `Gi0/3` | Distribution/Upstream switch |
| **SW2** | `Gi0/1` (to SW1), `Gi0/2`–`Gi0/3` (`Po1`) | `Gi0/0` | PAgP **`desirable`** (initiates bundle), 802.1Q Trunk |
| **SW3** | `Gi0/1` (to SW1), `Gi0/2`–`Gi0/3` (`Po1`) | `Gi0/0` | PAgP **`auto`** (responds to SW2), 802.1Q Trunk |

---

## 3. Initial Configuration Commands

Apply the following baseline configuration to each switch:

### SW1
```cisco
enable
configure terminal
no ip domain-lookup
line con 0
 logging synchronous
 exec-timeout 0 0
hostname SW1
interface GigabitEthernet0/0
 shutdown
interface GigabitEthernet0/3
 shutdown
end
copy running-config startup-config
```

### SW2
```cisco
enable
configure terminal
no ip domain-lookup
line con 0
 logging synchronous
 exec-timeout 0 0
hostname SW2
interface GigabitEthernet0/0
 shutdown
end
copy running-config startup-config
```

### SW3
```cisco
enable
configure terminal
no ip domain-lookup
line con 0
 logging synchronous
 exec-timeout 0 0
hostname SW3
interface GigabitEthernet0/0
 shutdown
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. Bundle interfaces **`GigabitEthernet0/2`** and **`GigabitEthernet0/3`** between **SW2** and **SW3** into logical **`Port-channel1`** using **PAgP** (`desirable` on SW2, `auto` on SW3) with matching static speed (`1000`) and duplex (`full`).
2. Configure **`Port-channel1`** on both **SW2** and **SW3** as an **IEEE 802.1Q** trunk port.
3. Verify the logical interface state, trunk status, and aggregate **`2000000 Kbit/sec` (2 Gbps)** bandwidth on both switches.

---

## 5. Step-by-Step Solution

### Step 1: Bundle `Gi0/2`–`Gi0/3` into `Port-channel1` Using PAgP

> **Matching Requirements:** Every physical member in an EtherChannel must share identical **speed, duplex, VLAN/trunk mode, and native/allowed VLANs**. Using `no negotiation auto` lets you statically lock `speed 1000` and `duplex full` where supported by the virtual/hardware NIC.

**On SW2 (PAgP Initiator — `desirable`):**
```cisco
SW2> enable
SW2# configure terminal
SW2(config)# interface range GigabitEthernet0/2 - 3
SW2(config-if-range)# no negotiation auto
SW2(config-if-range)# speed 1000
SW2(config-if-range)# duplex full
SW2(config-if-range)# channel-group 1 mode desirable
```

**On SW3 (PAgP Responder — `auto`):**
```cisco
SW3> enable
SW3# configure terminal
SW3(config)# interface range GigabitEthernet0/2 - 3
SW3(config-if-range)# no negotiation auto
SW3(config-if-range)# speed 1000
SW3(config-if-range)# duplex full
SW3(config-if-range)# channel-group 1 mode auto
```

### Step 2: Configure `Port-channel1` as an 802.1Q Trunk

Apply Layer 2 trunk parameters directly to the logical **`Port-channel 1`** interface so IOS propagates them consistently to all member links:

**On SW2:**
```cisco
SW2(config-if-range)# interface Port-channel 1
SW2(config-if)# switchport trunk encapsulation dot1q
SW2(config-if)# switchport mode trunk
SW2(config-if)# end
```

**On SW3:**
```cisco
SW3(config-if-range)# interface Port-channel 1
SW3(config-if)# switchport trunk encapsulation dot1q
SW3(config-if)# switchport mode trunk
SW3(config-if)# end
```

---

## 6. Verification

### 6.1 Interface & Trunk Status on SW2

```cisco
SW2# show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     unassigned      YES unset  administratively down down
GigabitEthernet0/1     unassigned      YES unset  up                    up
GigabitEthernet0/2     unassigned      YES unset  up                    up
GigabitEthernet0/3     unassigned      YES unset  up                    up
Port-channel1          unassigned      YES unset  up                    up

SW2# show interfaces trunk
Port        Mode             Encapsulation  Status        Native vlan
Po1         on               802.1q         trunking      1

Port        Vlans allowed on trunk
Po1         1-4094

Port        Vlans allowed and active in management domain
Po1         1

Port        Vlans in spanning tree forwarding state and not pruned
Po1         1
```

### 6.2 Confirm Aggregate 2 Gbps Bandwidth (`BW 2000000 Kbit/sec`)

```cisco
SW2# show interfaces port-channel 1
Port-channel1 is up, line protocol is up (connected)
  Hardware is EtherChannel, address is 5254.0005.02e2 (bia 5254.0005.02e2)
  MTU 1500 bytes, BW 2000000 Kbit/sec, DLY 10 usec,
     reliability 255/255, txload 1/255, rxload 1/255
  Encapsulation ARPA, loopback not set
  ...
```

Run the same commands (`show ip interface brief`, `show interfaces trunk`, `show interfaces port-channel 1`, and `show etherchannel summary`) on **SW3** to confirm `Po1` is **`SU`** (Layer 2, in-use) with both `Gi0/2(P)` and `Gi0/3(P)` bundled.

---

## 7. Production Comparison: LACP (IEEE 802.3ad) vs. PAgP

> **Using LACP in Multi-Vendor Networks (Cisco ↔ MikroTik / Linux / Arista):**
> PAgP is **Cisco-proprietary**. In real-world multi-vendor enterprise and data center deployments, always prefer open-standard **LACP (IEEE 802.3ad)**. Converting this exact lab to LACP requires changing only one keyword per switch:
>
> ```cisco
> ! SW2 (LACP Initiator)
> SW2(config-if-range)# channel-group 1 mode active
>
> ! SW3 (LACP Responder — or 'active' on both ends)
> SW3(config-if-range)# channel-group 1 mode passive
> ```
>
> | Feature | PAgP (Cisco Only) | LACP (IEEE 802.3ad) | Static (`on`) |
> |---------|-------------------|---------------------|---------------|
> | **Negotiation Modes** | `desirable` / `auto` | `active` / `passive` | `on` (none) |
> | **Multi-Vendor Support** | No | **Yes** (Cisco, MikroTik, Linux) | Yes (error-prone) |
> | **Misconfiguration Guard** | Yes | Yes | No (risk of loops) |

---

## 8. Key Takeaways

- `Port-channel1` merges two 1 Gbps physical links into a single logical **2 Gbps** interface (`BW 2000000 Kbit/sec`) that Spanning Tree treats as one path—preventing STP from blocking the second link.
- Configure trunking and VLAN parameters on `interface Port-channel <id>` after creating the channel-group so all member interfaces stay synchronized.
- Continue to [Lab 04: CDP & LLDP Neighbor Discovery](/networking/01-fundamentals/labs/04-cdp-and-lldp-lab/).
