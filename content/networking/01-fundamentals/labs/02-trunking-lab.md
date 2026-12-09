---
title: "Lab 02: IEEE 802.1Q Trunking & DTP"
linkTitle: "02. Trunking Lab"
description: "Hands-on Cisco IOS lab: configure IEEE 802.1Q trunks using DTP dynamic desirable, dynamic auto, and static trunk modes."
weight: 2
category: "Networking Fundamentals"
tags: ["lab", "cisco", "ios", "trunking", "802.1q", "dtp", "switching", "beginner"]
---

## 1. Overview

In this lab, you configure **IEEE 802.1Q** inter-switch trunk links across three Cisco IOS switches (**SW1**, **SW2**, and **SW3**) and test how Cisco's **Dynamic Trunking Protocol (DTP)** negotiates trunking across `dynamic desirable`, `dynamic auto`, and unconditional static `trunk` port modes.

---

## 2. Lab Topology

```text
                       +-----------------------------+
                       |             SW1             |
                       |   Gi0/1-2: dot1q            |
                       |   mode dynamic desirable    |
                       +------+---------------+------+
                              |               |
                         Gi0/1|               |Gi0/2
                              | 802.1Q Trunk  | 802.1Q Trunk
                              | (DTP Active)  | (DTP -> Static)
                         Gi0/1|               |Gi0/1
                 +------------+---+       +---+------------+
                 |      SW2       |       |      SW3       |
                 | Gi0/1: dot1q   |       | Gi0/1: dot1q   |
                 | mode dynamic   |       | mode trunk     |
                 | auto           |       | (static)       |
                 +----------------+       +----------------+
```

| Link | Local End | Remote End | Expected Result |
|------|-----------|------------|-----------------|
| **SW1 ↔ SW2** | `SW1 Gi0/1` (`dynamic desirable`) | `SW2 Gi0/1` (`dynamic auto`) | **802.1Q Trunk** (SW1 initiates DTP) |
| **SW1 ↔ SW3** | `SW1 Gi0/2` (`dynamic desirable`) | `SW3 Gi0/1` (`trunk`) | **802.1Q Trunk** (both sides form trunk) |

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
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. On **SW1**, enter interface-range configuration mode for **`GigabitEthernet0/1`–`GigabitEthernet0/2`** and set IEEE **802.1Q** (`dot1q`) as the trunking encapsulation.
2. Still in interface-range mode on **SW1**, configure the switchport mode to **`dynamic desirable`**.
3. On **SW2**, configure **`GigabitEthernet0/1`** for IEEE **802.1Q** trunking encapsulation and a switchport mode of **`dynamic auto`**.
4. On **SW3**, configure **`GigabitEthernet0/1`** for IEEE **802.1Q** trunking encapsulation and unconditional **`trunk`** mode.
5. On **SW1**, verify that both **`GigabitEthernet0/1`** and **`GigabitEthernet0/2`** are actively trunking with 802.1Q encapsulation.

---

## 5. Step-by-Step Solution

### Step 1 & Step 2: Configure `Gi0/1`–`Gi0/2` on SW1 (`dot1q` + `dynamic desirable`)

```cisco
SW1> enable
SW1# configure terminal
SW1(config)# interface range GigabitEthernet0/1 - 2
SW1(config-if-range)# switchport trunk encapsulation dot1q
SW1(config-if-range)# switchport mode dynamic desirable
SW1(config-if-range)# end
```

### Step 3: Configure `Gi0/1` on SW2 (`dot1q` + `dynamic auto`)

```cisco
SW2> enable
SW2# configure terminal
SW2(config)# interface GigabitEthernet0/1
SW2(config-if)# switchport trunk encapsulation dot1q
SW2(config-if)# switchport mode dynamic auto
SW2(config-if)# end
```

### Step 4: Configure `Gi0/1` on SW3 (`dot1q` + Static `trunk`)

```cisco
SW3> enable
SW3# configure terminal
SW3(config)# interface GigabitEthernet0/1
SW3(config-if)# switchport trunk encapsulation dot1q
SW3(config-if)# switchport mode trunk
SW3(config-if)# end
```

---

## 6. Verification

Inspect active trunk links on **SW1**:

```cisco
SW1# show interfaces trunk

Port        Mode             Encapsulation  Status        Native vlan
Gi0/1       desirable        802.1q         trunking      1
Gi0/2       desirable        802.1q         trunking      1

Port        Vlans allowed on trunk
Gi0/1       1-4094
Gi0/2       1-4094

Port        Vlans allowed and active in management domain
Gi0/1       1
Gi0/2       1

Port        Vlans in spanning tree forwarding state and not pruned
Gi0/1       1
Gi0/2       1
```

Both `Gi0/1` (negotiated with SW2's `dynamic auto`) and `Gi0/2` (connected to SW3's static `trunk`) show **`Status: trunking`** using **`802.1q`** encapsulation.

---

## 7. Key Takeaways & DTP Mode Matrix

| Local Mode \ Peer Mode | `dynamic auto` | `dynamic desirable` | `trunk` | `access` |
|------------------------|----------------|---------------------|---------|----------|
| **`dynamic auto`** | Access *(no trunk!)* | Trunk | Trunk | Access |
| **`dynamic desirable`** | Trunk | Trunk | Trunk | Access |
| **`trunk`** | Trunk | Trunk | **Trunk** *(Best Practice)* | Limited / Broken |
| **`access`** | Access | Access | Limited / Broken | **Access** *(Best Practice)* |

- **Production Security Hardening:** While DTP is useful to understand for exams and troubleshooting, **disable DTP on production trunks** by configuring static `switchport mode trunk` paired with `switchport nonegotiate` on both ends to prevent VLAN-hopping attacks.
- Continue to [Lab 03: EtherChannel Link Aggregation](/networking/01-fundamentals/labs/03-etherchannel-lab/).
