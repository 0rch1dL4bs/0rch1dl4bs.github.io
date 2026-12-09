---
title: "Lab 02: Extended Named ACL"
linkTitle: "Lab 02: Extended Named ACL"
description: "Hands-on Cisco IOS lab: filter Telnet and HTTP with Extended Named ACLs, insert sequence 15, and verify ports 443, 80, and 23."
weight: 2
category: "Network Security"
tags:
  - "lab"
  - "cisco"
  - "acl"
  - "security"
  - "intermediate"
---

## 1. Overview

Standard ACLs can only permit or deny all IP traffic based on a source address. In this intermediate Cisco IOS lab, you will build an **Extended Named ACL** (`BLOCK_PC1_SERVICES`) on router `R1` to selectively block **Telnet (TCP/23)** and **HTTP (TCP/80)** from `PC1` to `SERVER` while continuing to allow **HTTPS (TCP/443)** and permitting full access for `PC2`. You will also practice **mid-list rule insertion** using sequence number `15`.

**Related Theory Guide:** [Firewalls & ACLs: MikroTik & Cisco](/networking/04-network-security/02-firewalls-and-acls-mikrotik-cisco/)

---

## 2. Lab Topology & IP Plan

```text
+--------------------+
|        PC1         |
| eth0: 10.1.1.2/24  |----+
| GW:   10.1.1.1     |    |
+--------------------+    |    +---------+                      +--------------------+                 +----------------------+
                          +--->|   SW1   |----(Gig0/1)--------->|         R1         |---(Gig0/2)----->|        SERVER        |
+--------------------+    |    |  (L2)   |   10.1.1.1/24        |  OSPF Area 0       |  192.0.2.2/24   | Gig0/1: 192.0.2.1/24 |
|        PC2         |----+    +---------+ [BLOCK_PC1_SERVICES  |  RIPng: ROUTE      |                 | Lo0: 203.0.113.1/24  |
| eth0: 10.1.1.3/24  |                          INBOUND]        +--------------------+                 | TCP 23, 80, 443 Open |
| GW:   10.1.1.1     |                                                                                 +----------------------+
+--------------------+
```

| Device | Interface | IPv4 Address | IPv6 Address | Services / Notes |
| :--- | :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.2/24` | — | Restricted host (Block TCP 23 & 80 to Server; Allow TCP 443) |
| **PC2** | `eth0` | `10.1.1.3/24` | — | Unrestricted host (Allow TCP 23, 80, 443 to Server) |
| **SW1** | Access/Trunk | — | — | Layer 2 switch |
| **R1** | `GigabitEthernet0/1` | `10.1.1.1/24` | `2000:2::1/64` | Closest interface to source (`BLOCK_PC1_SERVICES` **in**) |
| **R1** | `GigabitEthernet0/2` | `192.0.2.2/24` | `2000:1::1/64` | Link to `SERVER` |
| **SERVER** | `GigabitEthernet0/1` | `192.0.2.1/24` | `2000:1::2/64` | Link from `R1` |
| **SERVER** | `Loopback0` | `203.0.113.1/24` | `2000:A::1/64` | Listening on Telnet (`23`), HTTP (`80`), HTTPS (`443`) |

---

## 3. Initial Configuration Commands

### PC1 (Linux Host)

```bash
sudo ifconfig eth0 10.1.1.2 netmask 255.255.255.0 up
sudo route add default gw 10.1.1.1
sudo hostname PC1
```

### PC2 (Linux Host)

```bash
sudo ifconfig eth0 10.1.1.3 netmask 255.255.255.0 up
sudo route add default gw 10.1.1.1
sudo hostname PC2
```

### SW1 (Cisco IOS Switch)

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

### R1 (Cisco IOS Router)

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
 transport input telnet
line con 0
 logging synchronous
exit
no ip domain-lookup
ipv6 unicast-routing
interface GigabitEthernet0/1
 ip address 10.1.1.1 255.255.255.0
 ipv6 address 2000:2::1/64
 no shutdown
interface GigabitEthernet0/2
 ip address 192.0.2.2 255.255.255.0
 ipv6 address 2000:1::1/64
 no shutdown
exit
ipv6 router rip ROUTE
interface GigabitEthernet0/1
 ipv6 rip ROUTE enable
exit
interface GigabitEthernet0/2
 ipv6 rip ROUTE enable
exit
router ospf 1
 network 0.0.0.0 255.255.255.255 area 0
end
copy running-config startup-config
```

### SERVER (Cisco IOS Router Simulating Server)

```cisco
enable
configure terminal
hostname SERVER
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
 exec-timeout 0 0
 transport input telnet
line con 0
 logging synchronous
exit
no ip domain-lookup
ipv6 unicast-routing
interface GigabitEthernet0/1
 ip address 192.0.2.1 255.255.255.0
 ipv6 address 2000:1::2/64
 no shutdown
interface Loopback0
 ip address 203.0.113.1 255.255.255.0
 ipv6 address 2000:A::1/64
exit
ipv6 router rip ROUTE
interface GigabitEthernet0/1
 ipv6 rip ROUTE enable
exit
interface Loopback0
 ipv6 rip ROUTE enable
exit
router ospf 1
 network 0.0.0.0 255.255.255.255 area 0
exit
ip http server
ip http secure-server
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. Ping `203.0.113.1` from both `PC1` and `PC2` to verify baseline connectivity.
2. Create an extended named ACL called **`BLOCK_PC1_SERVICES`** on `R1`.
3. Deny `PC1` (`10.1.1.2`) from contacting `SERVER` (`203.0.113.1`) via **Telnet** (`TCP/23`).
4. Permit all other IP traffic (`permit ip any any`).
5. Apply `BLOCK_PC1_SERVICES` **inbound** on `R1` interface `GigabitEthernet0/1`.
6. Inspect the newly created ACL with `show access-list`.
7. Insert a new rule at **sequence number `15`** to deny `PC1` from contacting `SERVER` via **HTTP** (`TCP/80`).
8. Re-inspect the ACL to confirm sequence `15` sits **above** sequence `20` (`permit ip any any`).
9. From `PC1`, test TCP connectivity to `203.0.113.1` on ports **443** (HTTPS), **80** (HTTP), and **23** (Telnet).
10. From `PC2`, test TCP connectivity to `203.0.113.1` on ports **443**, **80**, and **23**.

---

## 5. Step-by-Step Solution

### Step 1: Verify Baseline Reachability

Confirm ICMP replies from `203.0.113.1` on both `PC1` and `PC2`:
```text
PC1:~$ ping -c 4 203.0.113.1
PC2:~$ ping -c 4 203.0.113.1
```

### Steps 2–5: Create Extended Named ACL & Apply Inbound on Gig0/1

```cisco
R1> enable
R1# configure terminal
R1(config)# ip access-list extended BLOCK_PC1_SERVICES
R1(config-ext-nacl)# deny tcp host 10.1.1.2 host 203.0.113.1 eq 23
R1(config-ext-nacl)# permit ip any any
R1(config-ext-nacl)# interface GigabitEthernet0/1
R1(config-if)# ip access-group BLOCK_PC1_SERVICES in
R1(config-if)# end
```

### Step 6: Inspect the Initial ACL

```text
R1# show access-list
Extended IP access list BLOCK_PC1_SERVICES
    10 deny tcp host 10.1.1.2 host 203.0.113.1 eq telnet
    20 permit ip any any (39 matches)
```

Notice that Cisco IOS automatically assigns sequence numbers in increments of `10` (`10`, `20`), leaving gaps specifically for future mid-list insertions.

### Steps 7–8: Insert Sequence Number 15 (Block HTTP)

If you appended the HTTP deny rule without a sequence number, IOS would assign it sequence `30`—**below** `20 permit ip any any`, where it would never be matched! Specify sequence `15` explicitly:

```cisco
R1# configure terminal
R1(config)# ip access-list extended BLOCK_PC1_SERVICES
R1(config-ext-nacl)# 15 deny tcp host 10.1.1.2 host 203.0.113.1 eq 80
R1(config-ext-nacl)# end
```

Verify the updated rule order:
```text
R1# show access-list
Extended IP access list BLOCK_PC1_SERVICES
    10 deny tcp host 10.1.1.2 host 203.0.113.1 eq telnet
    15 deny tcp host 10.1.1.2 host 203.0.113.1 eq www
    20 permit ip any any (165 matches)
```

---

## 6. Verification & Expected Results

### Step 9: Port Connectivity Tests from PC1 (`10.1.1.2`)

Use the `telnet <ip> <port>` client to test TCP three-way handshakes on ports `443`, `80`, and `23`:

```text
# HTTPS (Port 443) — PERMITTED (matches sequence 20)
PC1:~$ telnet 203.0.113.1 443
Connected to 203.0.113.1

# HTTP (Port 80) — DENIED (matches sequence 15)
PC1:~$ telnet 203.0.113.1 80
telnet: can't connect to remote host (203.0.113.1): Host is unreachable

# Telnet (Port 23) — DENIED (matches sequence 10)
PC1:~$ telnet 203.0.113.1 23
telnet: can't connect to remote host (203.0.113.1): Host is unreachable
```

### Step 10: Port Connectivity Tests from PC2 (`10.1.1.3`)

All three services remain fully reachable from `PC2` because lines `10` and `15` match only source `10.1.1.2`:

```text
# HTTPS (Port 443) — PERMITTED
PC2:~$ telnet 203.0.113.1 443
Connected to 203.0.113.1

# HTTP (Port 80) — PERMITTED
PC2:~$ telnet 203.0.113.1 80
Connected to 203.0.113.1

# Telnet (Port 23) — PERMITTED
PC2:~$ telnet 203.0.113.1 23
Connected to 203.0.113.1
```

### Summary Verification Matrix

| Source Host | Target `203.0.113.1:443` (HTTPS) | Target `203.0.113.1:80` (HTTP) | Target `203.0.113.1:23` (Telnet) |
| :--- | :---: | :---: | :---: |
| **PC1 (`10.1.1.2`)** | **Connected** (Seq 20) | **Blocked** (Seq 15) | **Blocked** (Seq 10) |
| **PC2 (`10.1.1.3`)** | **Connected** (Seq 20) | **Connected** (Seq 20) | **Connected** (Seq 20) |

---

## 7. Next Lab

Move from stateless router ACLs to stateful perimeter firewalling and live DoS flood defense in [Lab 03: pfSense DoS Defense Lab](/networking/04-network-security/labs/03-pfsense-dos-defense-lab/).
