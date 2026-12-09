---
title: "Lab 01: Standard Numbered ACL"
linkTitle: "Lab 01: Standard Numbered ACL"
description: "Hands-on Cisco IOS lab: configure and verify Standard Numbered ACL 1 to permit PC1 and deny PC2 reaching the server."
weight: 1
category: "Network Security"
tags:
  - "lab"
  - "cisco"
  - "acl"
  - "security"
  - "beginner"
---

## 1. Overview

In this beginner Cisco IOS security lab, you will verify baseline OSPF connectivity between two Linux client hosts (`PC1`, `PC2`) and a remote server (`SERVER`), then configure **Standard Numbered ACL `1`** on router `R1` to permit `PC1` while blocking all IP traffic from `PC2`.

**Related Theory Guide:** [Firewalls & ACLs: MikroTik & Cisco](/networking/04-network-security/02-firewalls-and-acls-mikrotik-cisco/)

---

## 2. Lab Topology & IP Plan

```text
+--------------------+
|        PC1         |
| eth0: 10.1.1.2/24  |----+
| GW:   10.1.1.1     |    |
+--------------------+    |    +---------+                 +--------------------+                 +----------------------+
                          +--->|   SW1   |---(Gig0/1)----->|         R1         |---(Gig0/2)----->|        SERVER        |
+--------------------+    |    |  (L2)   |  10.1.1.1/24    |  OSPF Area 0       |  192.0.2.2/24   | Gig0/1: 192.0.2.1/24 |
|        PC2         |----+    +---------+  [ACL 1 IN]     |  RIPng: ROUTE      |                 | Lo0: 203.0.113.1/24  |
| eth0: 10.1.1.3/24  |                                     +--------------------+                 | HTTP / HTTPS / Telnet|
| GW:   10.1.1.1     |                                                                            +----------------------+
+--------------------+
```

| Device | Interface | IPv4 Address | IPv6 Address | Role / Gateway |
| :--- | :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.2/24` | — | Client host (GW `10.1.1.1`) |
| **PC2** | `eth0` | `10.1.1.3/24` | — | Client host (GW `10.1.1.1`) |
| **SW1** | Access/Trunk | — | — | Layer 2 switch |
| **R1** | `GigabitEthernet0/1` | `10.1.1.1/24` | `2000:2::1/64` | LAN gateway (ACL `1` applied **inbound**) |
| **R1** | `GigabitEthernet0/2` | `192.0.2.2/24` | `2000:1::1/64` | Transit link to `SERVER` |
| **SERVER** | `GigabitEthernet0/1` | `192.0.2.1/24` | `2000:1::2/64` | Transit link from `R1` |
| **SERVER** | `Loopback0` | `203.0.113.1/24` | `2000:A::1/64` | Target server service IP |

---

## 3. Initial Configuration Commands

Apply these baseline configurations before starting the lab tasks.

### PC1 (Linux Host)

```bash
sudo ifconfig eth0 10.1.1.2 netmask 255.255.255.0 up
sudo route add default gw 10.1.1.1
```

### PC2 (Linux Host)

```bash
sudo ifconfig eth0 10.1.1.3 netmask 255.255.255.0 up
sudo route add default gw 10.1.1.1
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

1. **Verify Baseline Connectivity:** Ping `203.0.113.1` (`SERVER` `Loopback0`) from both `PC1` and `PC2` to confirm end-to-end reachability.
2. **Permit PC1:** Configure Standard Numbered ACL `1` on `R1` to permit all IP traffic from `PC1` (`10.1.1.2`).
3. **Deny PC2 & Apply ACL:** Add an explicit deny entry in ACL `1` for `PC2` (`10.1.1.3`) and apply ACL `1` **inbound** on `R1` interface `GigabitEthernet0/1`.
4. **Verify Enforcement:** Ping `203.0.113.1` from `PC1` (must succeed) and from `PC2` (must be denied).

---

## 5. Step-by-Step Solution

### Step 1: Verify Baseline Reachability

Test connectivity from `PC1`:
```text
PC1:~$ ping -c 4 203.0.113.1
PING 203.0.113.1 (203.0.113.1): 56 data bytes
64 bytes from 203.0.113.1: seq=0 ttl=42 time=2.763 ms
64 bytes from 203.0.113.1: seq=1 ttl=42 time=2.643 ms
64 bytes from 203.0.113.1: seq=2 ttl=42 time=2.889 ms
64 bytes from 203.0.113.1: seq=3 ttl=42 time=2.801 ms
--- 203.0.113.1 ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
```

Test connectivity from `PC2`:
```text
PC2:~$ ping -c 3 203.0.113.1
PING 203.0.113.1 (203.0.113.1): 56 data bytes
64 bytes from 203.0.113.1: seq=0 ttl=42 time=4.631 ms
64 bytes from 203.0.113.1: seq=1 ttl=42 time=2.483 ms
64 bytes from 203.0.113.1: seq=2 ttl=42 time=2.738 ms
--- 203.0.113.1 ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
```

### Step 2: Configure Standard Numbered ACL 1 (Permit PC1)

On `R1`, inspect standard ACL number ranges (`1–99` and `1300–1999`) and permit `PC1` (`10.1.1.2`):

```cisco
R1# configure terminal
R1(config)# access-list 1 permit host 10.1.1.2
```

### Step 3: Deny PC2 & Apply ACL 1 Inbound on Gig0/1

Add the explicit deny rule for `PC2` (`10.1.1.3`) and bind ACL `1` inbound on `GigabitEthernet0/1`:

```cisco
R1(config)# access-list 1 deny host 10.1.1.3
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip access-group 1 in
R1(config-if)# end
```

Inspect the configured ACL on `R1`:
```text
R1# show access-list
Standard IP access list 1
    10 permit 10.1.1.2
    20 deny   10.1.1.3
```

---

## 6. Verification & Engineering Takeaways

### Step 4: Test Connectivity After Applying ACL 1

**From PC1 (`10.1.1.2`) — Permitted:**
```text
PC1:~$ ping -c 4 203.0.113.1
PING 203.0.113.1 (203.0.113.1): 56 data bytes
64 bytes from 203.0.113.1: seq=0 ttl=42 time=2.594 ms
64 bytes from 203.0.113.1: seq=1 ttl=42 time=3.088 ms
64 bytes from 203.0.113.1: seq=2 ttl=42 time=2.818 ms
64 bytes from 203.0.113.1: seq=3 ttl=42 time=2.772 ms
--- 203.0.113.1 ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
```

**From PC2 (`10.1.1.3`) — Denied:**
```text
PC2:~$ ping -c 6 203.0.113.1
PING 203.0.113.1 (203.0.113.1): 56 data bytes
--- 203.0.113.1 ping statistics ---
6 packets transmitted, 0 packets received, 100% packet loss
```

Re-run `show access-list` on `R1` to confirm match counters incrementing on both line `10` (PC1 pings) and line `20` (PC2 dropped pings).

### Key Takeaways

- **Implicit `deny any`:** Even without line `20 deny 10.1.1.3`, the invisible `deny any` at the bottom of ACL `1` would drop `PC2` and every other host on `10.1.1.0/24` except `10.1.1.2`. Adding an explicit `deny` line provides explicit match counters for verification.
- **Placement Caveat:** Because standard ACLs only inspect source IP addresses, placing ACL `1` inbound on `R1 Gig0/1` blocks `PC2` from reaching *all* destinations beyond `R1` (not just `SERVER`). In multi-destination topologies, place standard ACLs **closest to the destination** (e.g., `R1 Gig0/2 out`), or use an Extended ACL as demonstrated in [Lab 02: Extended Named ACL Lab](/networking/04-network-security/labs/02-extended-named-acl-lab/).
