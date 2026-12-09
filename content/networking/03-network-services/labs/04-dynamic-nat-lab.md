---
title: "Lab 04: Dynamic NAT"
linkTitle: "Lab 04: Dynamic NAT"
description: "Configure pool-based Dynamic NAT on Cisco IOS with an ACL and global pool (4.4.4.2–4.4.4.3) for multiple LAN hosts."
weight: 4
category: "Network Services"
tags: ["lab", "cisco", "nat", "dynamic-nat", "intermediate", "network-services"]
---

## 1. Overview

In this lab, you will configure **Dynamic NAT** on `R1` using a standard Access Control List (ACL) to match the entire internal subnet (`10.1.1.0/24`) and dynamically lease Inside Global IPv4 addresses from a two-address pool (`4.4.4.2 – 4.4.4.3`) as `PC1` and `PC2` communicate with the external Web Server (`3.3.3.3`).

> **Conceptual Reference:** Review [04. NAT & PAT Translation](/networking/03-network-services/04-nat-and-pat-translation/) for Dynamic NAT pool allocation and exhaustion behavior.

---

## 2. Lab Topology

```text
             INSIDE (10.1.1.0/24)                          OUTSIDE (4.4.4.0/24)
  +--------------+
  |     PC1      |
  | 10.1.1.101   +---+
  +--------------+   |   +-------+     +--------------------+     +--------------------------+
                     +---+  SW1  +-----+Gi0/0          Gi0/1+-----+Gi0/0                     |
  +--------------+   |   | (L2)  |     |10.1.1.1     4.4.4.4|     |4.4.4.1   Lo0: 3.3.3.3/24 |
  |     PC2      +---+   +-------+     |(inside)   (outside)|     |    INTERNET (Web Srv)    |
  | 10.1.1.102   |                     +--------------------+     +--------------------------+
  +--------------+                               R1
                                     Dynamic NAT Pool "POOL":
                                        4.4.4.2 - 4.4.4.3
```

### Addressing Table

| Device | Interface | IPv4 Address / Mask | NAT Role / Function |
| :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.101/24` (GW `10.1.1.1`) | Inside Local Host 1 |
| **PC2** | `eth0` | `10.1.1.102/24` (GW `10.1.1.1`) | Inside Local Host 2 |
| **SW1** | Access ports | Layer 2 Switch | Connects `PC1` & `PC2` to `R1 Gi0/0` |
| **R1** | `GigabitEthernet0/0` | `10.1.1.1/24` | `ip nat inside` |
| **R1** | `GigabitEthernet0/1` | `4.4.4.4/24` | `ip nat outside` |
| **INTERNET** | `GigabitEthernet0/0` | `4.4.4.1/24` | External Router Link |
| **INTERNET** | `Loopback0` | `3.3.3.3/24` | Simulated External Web Server |

---

## 3. Initial Configuration Commands

Apply these baseline configurations to `PC1`, `PC2`, `SW1`, `R1`, and `INTERNET` before starting the lab tasks.

### PC1 & PC2 Initial Configuration (Linux Hosts)

```bash
# On PC1:
sudo ifconfig eth0 10.1.1.101 netmask 255.255.255.0 up
sudo ip route add default via 10.1.1.1

# On PC2:
sudo ifconfig eth0 10.1.1.102 netmask 255.255.255.0 up
sudo ip route add default via 10.1.1.1
```

### SW1 Initial Configuration

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line con 0
 logging synchronous
 exec-timeout 0 0
exit
hostname SW1
end
copy running-config startup-config
```

### R1 Initial Configuration

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line con 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R1
interface GigabitEthernet0/0
 no shutdown
 ip address 10.1.1.1 255.255.255.0
interface GigabitEthernet0/1
 no shutdown
 ip address 4.4.4.4 255.255.255.0
router ospf 1
 network 10.1.1.0 0.0.0.255 area 0
 network 4.4.4.0 0.0.0.255 area 0
end
copy running-config startup-config
```

### INTERNET Initial Configuration

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line con 0
 logging synchronous
 exec-timeout 0 0
exit
hostname INTERNET
interface GigabitEthernet0/0
 no shutdown
 ip address 4.4.4.1 255.255.255.0
interface Loopback0
 ip address 3.3.3.3 255.255.255.0
router ospf 1
 network 4.4.4.0 0.0.0.255 area 0
 network 3.3.3.0 0.0.0.255 area 0
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. On `R1`, designate **`GigabitEthernet0/0`** as the inside NAT interface and **`GigabitEthernet0/1`** as the outside NAT interface.
2. Identify the inside local network (`10.1.1.0/24`) using a standard Access Control List (**`access-list 1`**).
3. Define an Inside Global NAT pool named **`POOL`** spanning **`4.4.4.2 – 4.4.4.3`** (`netmask 255.255.255.0`) and bind `access-list 1` to `POOL`.
4. Log in to both `PC1` and `PC2` (`username=cisco`, `password=cisco`), ping the Web Server (`3.3.3.3`) from each host, and verify that both dynamic translations appear on `R1`.

---

## 5. Step-by-Step Solution

### Step 1: Designate Inside and Outside NAT Interfaces on `R1`

```cisco
R1> enable
R1# configure terminal
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip nat inside
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip nat outside
R1(config-if)# exit
```

### Step 2: Match the Inside Local Subnet With ACL 1

```cisco
R1(config)# access-list 1 permit 10.1.1.0 0.0.0.255
```

### Step 3: Create the Dynamic NAT Pool & Bind ACL 1

```cisco
R1(config)# ip nat pool POOL 4.4.4.2 4.4.4.3 netmask 255.255.255.0
R1(config)# ip nat inside source list 1 pool POOL
R1(config)# end
```

---

## 6. Verification

### Step 4A: Generate Traffic From Both `PC1` and `PC2`

```bash
# On PC1 (10.1.1.101):
pc1:~$ ping -c 4 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: seq=1 ttl=42 time=3.747 ms
64 bytes from 3.3.3.3: seq=2 ttl=42 time=4.397 ms
64 bytes from 3.3.3.3: seq=3 ttl=42 time=3.903 ms
64 bytes from 3.3.3.3: seq=4 ttl=42 time=4.209 ms

# On PC2 (10.1.1.102):
pc2:~$ ping -c 4 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: seq=1 ttl=42 time=4.105 ms
64 bytes from 3.3.3.3: seq=2 ttl=42 time=3.969 ms
64 bytes from 3.3.3.3: seq=3 ttl=42 time=4.085 ms
64 bytes from 3.3.3.3: seq=4 ttl=42 time=3.814 ms
```

### Step 4B: Inspect Dynamic NAT Translations on `R1`

```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
icmp 4.4.4.2:2         10.1.1.101:2       3.3.3.3:2          3.3.3.3:2
---  4.4.4.2           10.1.1.101         ---                ---
icmp 4.4.4.3:2         10.1.1.102:2       3.3.3.3:2          3.3.3.3:2
---  4.4.4.3           10.1.1.102         ---                ---
```

**Engineering Observation:**
- `PC1` (`10.1.1.101`) dynamically leased the first available pool IP (**`4.4.4.2`**), and `PC2` (`10.1.1.102`) leased the second (**`4.4.4.3`**).
- Because `POOL` contains only **2 public addresses** and `overload` is **not** enabled, a third simultaneous host (`PC3`) would be dropped until one of the existing dynamic entries ages out or is cleared (`clear ip nat translation *`). To overcome pool exhaustion, proceed to [Lab 05: Port Address Translation (PAT)](/networking/03-network-services/labs/05-pat-overload-lab/).
