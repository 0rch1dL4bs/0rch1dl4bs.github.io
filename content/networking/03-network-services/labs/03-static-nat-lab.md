---
title: "Lab 03: Static NAT"
linkTitle: "Lab 03: Static NAT"
description: "Configure 1:1 Static NAT on Cisco IOS to map inside local host 10.1.1.100 to inside global 4.4.4.2 and verify translations."
weight: 3
category: "Network Services"
tags: ["lab", "cisco", "nat", "static-nat", "beginner", "network-services"]
---

## 1. Overview

In this lab, you will configure **1:1 Static NAT** on Cisco router `R1` to permanently translate the private Inside Local IPv4 address of `PC1` (`10.1.1.100`) to a dedicated public Inside Global IPv4 address (`4.4.4.2`). You will then verify end-to-end connectivity to the simulated external Web Server (`3.3.3.3` on `INTERNET`) and inspect the live NAT translation table.

> **Conceptual Reference:** Review [04. NAT & PAT Translation](/networking/03-network-services/04-nat-and-pat-translation/) for Inside/Outside Local and Global terminology.

---

## 2. Lab Topology

```text
           INSIDE (10.1.1.0/24)                        OUTSIDE (4.4.4.0/24)
  +--------------+     +-------+     +--------------------+     +--------------------------+
  |     PC1      |     |       |     |         R1         |     |    INTERNET (Web Srv)    |
  | eth0:        +-----+  SW1  +-----+Gi0/0          Gi0/1+-----+Gi0/0                     |
  | 10.1.1.100   |     | (L2)  |     |10.1.1.1     4.4.4.4|     |4.4.4.3   Lo0: 3.3.3.3/24 |
  | GW: 10.1.1.1 |     +-------+     |(inside)   (outside)|     +--------------------------+
  +--------------+                   +--------------------+
                                       Static NAT Mapping:
                                       10.1.1.100 <==> 4.4.4.2
```

### Addressing Table

| Device | Interface | IPv4 Address / Mask | NAT Role / Function |
| :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.100/24` (GW `10.1.1.1`) | Inside Local host |
| **SW1** | Access ports | Layer 2 Switch | Connects `PC1` to `R1 Gi0/0` |
| **R1** | `GigabitEthernet0/0` | `10.1.1.1/24` | `ip nat inside` (LAN Gateway + DHCP) |
| **R1** | `GigabitEthernet0/1` | `4.4.4.4/24` | `ip nat outside` (WAN Uplink) |
| **INTERNET** | `GigabitEthernet0/0` | `4.4.4.3/24` | External Router Link |
| **INTERNET** | `Loopback0` | `3.3.3.3/24` | Simulated External Web Server |

---

## 3. Initial Configuration Commands

Apply these baseline configurations to `PC1`, `R1`, and `INTERNET` before starting the lab tasks.

### PC1 Initial Configuration (Linux Host)

```bash
sudo ifconfig eth0 10.1.1.100 netmask 255.255.255.0 up
sudo ip route add default via 10.1.1.1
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
ip dhcp excluded-address 10.1.1.2 10.1.1.99
ip dhcp excluded-address 10.1.1.101 10.1.1.254
ip dhcp pool POOL
 network 10.1.1.0 255.255.255.0
 default-router 10.1.1.1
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
 ip address 4.4.4.3 255.255.255.0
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

1. On `R1`, designate which interface is the **inside NAT interface** (`GigabitEthernet0/0`) and which is the **outside NAT interface** (`GigabitEthernet0/1`).
2. Add a **Static NAT** statement on `R1` mapping the Inside Local address of `PC1` (**`10.1.1.100`**) to the Inside Global address (**`4.4.4.2`**).
3. Log in to `PC1` (`username=cisco`, `password=cisco`), verify ICMP reachability to the external Web Server at **`3.3.3.3`**, and confirm the active static translation on `R1`.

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

### Step 2: Configure the 1:1 Static NAT Statement on `R1`

```cisco
R1(config)# ip nat inside source static 10.1.1.100 4.4.4.2
R1(config)# end
```

---

## 6. Verification

### Step 3A: Test Connectivity From `PC1` to `3.3.3.3`

```bash
pc1:~$ ping 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: seq=0 ttl=42 time=2.357 ms
64 bytes from 3.3.3.3: seq=1 ttl=42 time=1.405 ms
64 bytes from 3.3.3.3: seq=2 ttl=42 time=1.676 ms
64 bytes from 3.3.3.3: seq=3 ttl=42 time=1.497 ms
^C
--- 3.3.3.3 ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
```

### Step 3B: Inspect the NAT Translation Table on `R1`

```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
icmp 4.4.4.2:3         10.1.1.100:3       3.3.3.3:3          3.3.3.3:3
---  4.4.4.2           10.1.1.100         ---                ---
```

**Output Breakdown:**
- The permanent `---` row shows the static 1:1 mapping (`10.1.1.100` ↔ `4.4.4.2`) remains installed in the translation table even when no active traffic is flowing.
- The `icmp` row confirms that packets from `PC1` (`10.1.1.100`) destined for the Web Server (`3.3.3.3`) exited `R1` with a translated source IP of **`4.4.4.2`**.

### Additional Check

```cisco
R1# show ip nat statistics
```
