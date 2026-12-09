---
title: "Lab 04: CDP & LLDP Neighbor Discovery"
linkTitle: "04. CDP & LLDP Lab"
description: "Hands-on Cisco IOS lab: discover Layer 2 neighbors using CDP and LLDP, filter interface advertisements, and inspect TLVs."
weight: 4
category: "Networking Fundamentals"
tags: ["lab", "cisco", "ios", "cdp", "lldp", "discovery", "security", "beginner"]
---

## 1. Overview

Layer 2 neighbor discovery protocols let engineers map physical cabling, interface pairs, IOS versions, and management IP addresses without relying on Layer 3 routing. In this lab, you inspect directly attached devices with Cisco-proprietary **CDP**, enable vendor-neutral **LLDP (IEEE 802.1AB)**, harden an external-facing router port by suppressing LLDP transmit/receive, and inspect configurable **LLDP TLVs (Type-Length-Values)**.

---

## 2. Lab Topology

```text
  +--------------------+                       +-----------------------------+
  |        SW1         |                       |             R1              |
  |   (Gi0/0 shut)     |                       |   LLDP: Enabled globally    |
  |                    | Gi0/1           Gi0/1 |   Gi0/1: 10.1.1.1/24        |
  |                    +-----------------------+                             |
  |                    |                       |   Gi0/0: no shutdown        |
  +--------------------+                       |          (External/Untrusted|
                                               |           port — suppress   |
                                               |           LLDP tx & rx)     |
                                               +-----------------------------+
```

| Device | Interface | IP Address / State | Role |
|--------|-----------|--------------------|------|
| **SW1** | `Gi0/1` | Layer 2 (`up/up`) | Connected to `R1 Gi0/1` |
| **SW1** | `Gi0/0` | `shutdown` | Unused port |
| **R1** | `Gi0/1` | `10.1.1.1/24` (`up/up`) | Internal LAN link to `SW1 Gi0/1` |
| **R1** | `Gi0/0` | `unassigned` (`no shutdown`) | External/untrusted link (disable LLDP tx/rx) |

---

## 3. Initial Configuration Commands

Apply the following baseline configuration to **SW1** and **R1**:

### SW1
```cisco
enable
configure terminal
hostname SW1
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
line con 0
 logging synchronous
 exit
interface GigabitEthernet0/0
 shutdown
 exit
no ip domain-lookup
end
copy running-config startup-config
```

### R1
```cisco
enable
configure terminal
hostname R1
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
 exec-timeout 0 0
line con 0
 logging synchronous
 exit
no ip domain-lookup
lldp run
interface GigabitEthernet0/1
 ip address 10.1.1.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/0
 no shutdown
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. Identify directly connected neighboring devices on **SW1** using `show cdp neighbors`.
2. Retrieve detailed IP address, IOS version, and capability information about **R1** using CDP on **SW1**.
3. Enable **LLDP** globally on **SW1**.
4. Verify that **R1** discovers **SW1** using `show lldp neighbors`.
5. Prevent interface **`GigabitEthernet0/0`** on **R1** from both transmitting and receiving LLDP frames.
6. Inspect which **LLDP TLVs (Type-Length-Values)** can be selectively disabled on **R1**.
7. View detailed LLDP information about **SW1** from **R1**.

---

## 5. Step-by-Step Solution

### Step 1: Discover Neighbors on SW1 Using CDP

```cisco
SW1# show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone,
                  D - Remote, C - CVTA, M - Two-port Mac Relay

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
R1               Gig 0/1           163              R B             Gig 0/1

Total cdp entries displayed : 1
```

### Step 2: Inspect Detailed CDP Information About R1

```cisco
SW1# show cdp neighbors detail
-------------------------
Device ID: R1
Entry address(es):
  IP address: 10.1.1.1
Platform: Cisco , Capabilities: Router Source-Route-Bridge
Interface: GigabitEthernet0/1, Port ID (outgoing port): GigabitEthernet0/1
Holdtime : 159 sec

Version :
Cisco IOS Software, IOSv Software (VIOS-ADVENTERPRISEK9-M), Version 15.9(3)M4, RELEASE SOFTWARE (fc3)
...
advertisement version: 2
Management address(es):
  IP address: 10.1.1.1

Total cdp entries displayed : 1
```

Notice how CDP exposes **R1's Layer 3 IP (`10.1.1.1`)** and exact **Cisco IOS version**—valuable for troubleshooting, but sensitive reconnaissance data if leaked onto untrusted networks.

### Step 3: Enable LLDP Globally on SW1

```cisco
SW1# configure terminal
SW1(config)# lldp run
SW1(config)# end
```

### Step 4: Verify LLDP Discovery on R1

Wait up to 30 seconds (default LLDP advertisement timer) and check on **R1**:

```cisco
R1# show lldp neighbors
Capability codes:
    (R) Router, (B) Bridge, (T) Telephone, (C) DOCSIS Cable Device
    (W) WLAN Access Point, (P) Repeater, (S) Station, (O) Other

Device ID           Local Intf     Hold-time  Capability      Port ID
SW1                 Gi0/1          120        R               Gi0/1

Total entries displayed: 1
```

### Step 5: Suppress LLDP Transmit & Receive on `R1 Gi0/0`

To prevent leaking topology details out an untrusted or WAN-facing interface:

```cisco
R1# configure terminal
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no lldp transmit
R1(config-if)# no lldp receive
R1(config-if)# end
```

### Step 6: Inspect Configurable LLDP TLVs on R1

Use IOS context help (`?`) to see which LLDP Type-Length-Value attributes can be selectively suppressed globally:

```cisco
R1# configure terminal
R1(config)# no lldp tlv-select ?
  mac-phy-cfg         IEEE 802.3 MAC/Phy Configuration/status TLV
  management-address  Management Address TLV
  port-description    Port Description TLV
  port-vlan           Port VLAN ID TLV
  power-management    IEEE 802.3 DTE Power via MDI TLV
  system-capabilities System Capabilities TLV
  system-description  System Description TLV
  system-name         System Name TLV

R1(config)# end
```

### Step 7: View Detailed LLDP Output for SW1

```cisco
R1# show lldp neighbors detail
------------------------------------------------
Local Intf: Gi0/1
Chassis id: 5254.0014.abde
Port id: Gi0/1
Port Description: GigabitEthernet0/1
System Name: SW1

System Description:
Cisco IOS Software, vios_l2 Software (vios_l2-ADVENTERPRISEK9-M), ...

Time remaining: 112 seconds
System Capabilities: B,R
Enabled Capabilities: R

Management Addresses - not advertised
Auto Negotiation - not supported
Physical media capabilities - not advertised
Media Attachment Unit type - not advertised
Vlan ID: - not advertised

Total entries displayed: 1
```

---

## 6. Key Takeaways

- **CDP vs. LLDP:** CDP is enabled by default on Cisco IOS (`60s` timer / `180s` holdtime) and is Cisco-proprietary (though MikroTik MNDP can parse CDP). **LLDP (IEEE 802.1AB)** is open-standard (`30s` timer / `120s` holdtime) and essential in multi-vendor networks.
- **Security Hardening:** Both CDP and LLDP broadcast OS versions, hostnames, VLAN IDs, and management IPs in cleartext at Layer 2. Always disable them on WAN uplinks and untrusted user access ports (`no cdp enable`, `no lldp transmit`, `no lldp receive`), or suppress sensitive TLVs with `no lldp tlv-select system-description`.
- Return to [01. Networking Fundamentals](/networking/01-fundamentals/) to review all guides and labs.
