---
title: "Lab 05: Port Address Translation (PAT)"
linkTitle: "Lab 05: PAT Overload"
description: "Configure Cisco IOS NAT Overload (PAT) on Gi0/1 so multiple hosts share a single public IPv4 address via unique TCP ports."
weight: 5
category: "Network Services"
tags: ["lab", "cisco", "nat", "pat", "overload", "intermediate", "network-services"]
---

## 1. Overview

In this lab, you will configure **Port Address Translation (PAT)**—also called **NAT Overload**—on `R1` so that every host in `10.1.1.0/24` shares `R1`'s single outside interface IPv4 address (`4.4.4.4`). You will open simultaneous HTTP (TCP port 80) sessions from both `PC1` and `PC2` to the Web Server (`3.3.3.3`) and observe how `R1` tracks concurrent sessions using distinct Layer 4 source port numbers.

> **Conceptual Reference:** Review [04. NAT & PAT Translation](/networking/03-network-services/04-nat-and-pat-translation/) for PAT/Masquerade multiplexing concepts.

---

## 2. Lab Topology

```text
             INSIDE (10.1.1.0/24)                          OUTSIDE (4.4.4.0/24)
  +--------------+
  |     PC1      |
  | 10.1.1.101   +---+
  +--------------+   |   +-------+     +--------------------+     +--------------------------+
                     +---+  SW1  +-----+Gi0/0          Gi0/1+-----+Gi0/0                     |
  +--------------+   |   | (L2)  |     |10.1.1.1     4.4.4.4|     |4.4.4.5   Lo0: 3.3.3.3/32 |
  |     PC2      +---+   +-------+     |(inside)   (outside)|     |    INTERNET (HTTP:80)    |
  | 10.1.1.102   |                     +--------------------+     +--------------------------+
  +--------------+                               R1
                                       PAT / NAT Overload:
                                  10.1.1.0/24 ---> Gi0/1 (4.4.4.4:<port>)
```

### Addressing Table

| Device | Interface | IPv4 Address / Mask | NAT Role / Function |
| :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.101/24` (GW `10.1.1.1`) | Inside Local Host 1 |
| **PC2** | `eth0` | `10.1.1.102/24` (GW `10.1.1.1`) | Inside Local Host 2 |
| **SW1** | Access ports | Layer 2 Switch | Connects `PC1` & `PC2` to `R1 Gi0/0` |
| **R1** | `GigabitEthernet0/0` | `10.1.1.1/24` | `ip nat inside` |
| **R1** | `GigabitEthernet0/1` | `4.4.4.4/24` | `ip nat outside` (PAT Overload IP) |
| **INTERNET** | `GigabitEthernet0/0` | `4.4.4.5/24` | External Router Link |
| **INTERNET** | `Loopback0` | `3.3.3.3/32` | HTTP / HTTPS Web Server (`ip http server`) |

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
 ip address 4.4.4.5 255.255.255.0
interface Loopback0
 ip address 3.3.3.3 255.255.255.255
router ospf 1
 network 4.4.4.0 0.0.0.255 area 0
 network 3.3.3.3 0.0.0.0 area 0
exit
line vty 0 15
 transport input telnet
exit
ip http server
ip http secure-server
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. On `R1`, designate **`GigabitEthernet0/0`** as the inside NAT interface and **`GigabitEthernet0/1`** as the outside NAT interface.
2. Identify the inside local subnet (`10.1.1.0/24`) using a standard ACL (**`access-list 1`**).
3. Configure **PAT (NAT Overload)** so every host matching `access-list 1` translates to the single IPv4 address of **`GigabitEthernet0/1`** (`4.4.4.4`).
4. Log in to both `PC1` and `PC2` (`username=cisco`, `password=cisco`), establish concurrent TCP port 80 connections to `3.3.3.3`, and inspect the PAT translation table on `R1`.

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

### Step 3: Configure Interface-Based PAT Overload on `R1`

```cisco
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
R1(config)# end
```

---

## 6. Verification

### Step 4A: Open Simultaneous HTTP (TCP/80) Connections From `PC1` and `PC2`

Leave both `telnet 3.3.3.3 80` sessions open while checking `R1`:

```bash
# On PC1 (10.1.1.101):
pc1:~$ telnet 3.3.3.3 80
Connected to 3.3.3.3

# On PC2 (10.1.1.102):
pc2:~$ telnet 3.3.3.3 80
Connected to 3.3.3.3
```

### Step 4B: Inspect Active PAT Translations on `R1`

```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
tcp 4.4.4.4:41348      10.1.1.101:41348   3.3.3.3:80         3.3.3.3:80
tcp 4.4.4.4:60718      10.1.1.102:60718   3.3.3.3:80         3.3.3.3:80
```

*(Note: Ephemeral TCP source ports will vary in your lab environment.)*

**Output Breakdown:**
- Both `PC1` (`10.1.1.101`) and `PC2` (`10.1.1.102`) share the **exact same Inside Global IP (`4.4.4.4`)** while connecting to the same destination (`3.3.3.3:80`).
- `R1` distinguishes return packets for each host using their unique translated TCP source ports (`41348` vs. `60718`). If both hosts happened to choose the exact same ephemeral source port, `R1` would automatically rewrite one of the Inside Global ports to avoid a collision.

### Additional Check

```cisco
R1# show ip nat statistics
```
