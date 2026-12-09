---
title: "Lab 01: VLAN Creation & Port Assignment"
linkTitle: "01. VLAN Lab"
description: "Hands-on Cisco IOS lab: create VLANs, assign access ports, observe orphaned ports on VLAN deletion, and verify with show vlan."
weight: 1
category: "Networking Fundamentals"
tags: ["lab", "cisco", "ios", "vlan", "switching", "beginner"]
---

## 1. Overview

In this lab, you inspect the default VLAN database on a Cisco IOS switch, discover directly attached switches via CDP, create a new named VLAN (`100` — `ENGINEERING`), assign an access port to it, and observe a critical operational pitfall: **what happens to an assigned switch port when its VLAN is deleted**.

---

## 2. Lab Topology

```text
                       +---------------------+
                       |         SW1         |
       (Unused) Gi0/0 -|  Default VLAN 1:    |- Gi0/3  (Target access port
                       |  Gi0/0 - Gi0/3      |          for VLAN 100 test)
                       +----+-----------+----+
                            |           |
                       Gi0/1|           |Gi0/2
                            |           |
                       Gi0/1|           |Gi0/1
                   +--------+---+   +---+--------+
                   |    SW2     |   |    SW3     |
                   +------------+   +------------+
```

| Device | Interface | Connected To / Role |
|--------|-----------|---------------------|
| **SW1** | `Gi0/1` | `SW2 Gi0/1` |
| **SW1** | `Gi0/2` | `SW3 Gi0/1` |
| **SW1** | `Gi0/3` | Test access port (assigned to VLAN 100, then restored to VLAN 1) |
| **SW1** | `Gi0/0` | Unused port in default VLAN 1 |

---

## 3. Initial Configuration Commands

Apply the following baseline configuration to each switch before starting the lab tasks:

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

1. View the VLANs that already exist on switch **SW1**.
2. Use `show cdp neighbors` on **SW1** to verify which local ports connect to **SW2** and **SW3**.
3. Create VLAN **`100`** on **SW1** and name it **`ENGINEERING`**.
4. Assign interface **`GigabitEthernet0/3`** on **SW1** to VLAN **`100`**.
5. Confirm that interface **`GigabitEthernet0/3`** resides in VLAN **`100`**.
6. Delete VLAN **`100`** from **SW1**.
7. Determine which VLAN interface **`GigabitEthernet0/3`** now belongs to.
8. Reassign interface **`GigabitEthernet0/3`** back to VLAN **`1`**.
9. Confirm that interface **`GigabitEthernet0/3`** once again appears in VLAN **`1`**.

---

## 5. Step-by-Step Solution

### Step 1: View Existing VLANs on SW1

```cisco
SW1> enable
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2, Gi0/3
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

All four ports (`Gi0/0`–`Gi0/3`) belong to VLAN `1` (`default`) out of the box.

### Step 2: Check Connected Switches Using CDP

```cisco
SW1# show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone,
                  D - Remote, C - CVTA, M - Two-port Mac Relay

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW2              Gig 0/1           135             R S I            Gig 0/1
SW3              Gig 0/2           125             R S I            Gig 0/1
```

This confirms `Gi0/1` and `Gi0/2` are inter-switch links, leaving `Gi0/3` free for our access port test.

### Step 3: Create VLAN 100 (`ENGINEERING`)

```cisco
SW1# configure terminal
SW1(config)# vlan 100
SW1(config-vlan)# name ENGINEERING
SW1(config-vlan)# exit
```

### Step 4: Assign `GigabitEthernet0/3` to VLAN 100

```cisco
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 100
SW1(config-if)# end
```

### Step 5: Confirm `GigabitEthernet0/3` Resides in VLAN 100

```cisco
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2
100  ENGINEERING                      active    Gi0/3
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

### Step 6: Delete VLAN 100

```cisco
SW1# configure terminal
SW1(config)# no vlan 100
SW1(config)# end
```

### Step 7: Observe Orphaned Port Behavior

```cisco
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

> **Critical Observation:** Notice that **`Gi0/3` completely disappeared** from `show vlan brief`! Deleting a VLAN does **not** automatically move its member ports back to VLAN 1. Instead, `Gi0/3` remains configured with `switchport access vlan 100` (pointing to a non-existent VLAN) and enters an **inactive / orphaned** state where it drops all traffic.

### Step 8: Reassign `GigabitEthernet0/3` Back to VLAN 1

```cisco
SW1# configure terminal
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# switchport access vlan 1
SW1(config-if)# end
```

### Step 9: Confirm Restoration

```cisco
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2, Gi0/3
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

---

## 6. Key Takeaways

- **Always reassign or shut down member ports before executing `no vlan <id>`** in production; otherwise, those ports become silently orphaned (`inactive`) and stop passing traffic until reassigned or until the VLAN is recreated.
- Verify Layer 2 uplink topology with `show cdp neighbors` before changing port VLAN membership so you never accidentally disconnect an inter-switch link.
- Continue to [Lab 02: IEEE 802.1Q Trunking & DTP](/networking/01-fundamentals/labs/02-trunking-lab/).
