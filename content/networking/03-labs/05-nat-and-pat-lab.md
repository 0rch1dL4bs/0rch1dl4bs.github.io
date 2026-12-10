---
title: "Lab 05: Static NAT & PAT Overload"
linkTitle: "05. NAT & PAT Lab"
weight: 50
description: "Hands-on Cisco IOS lab proving genuine 1:1 Static NAT and Many:1 PAT (NAT Overload) without leaking private 10.1.1.0/24 routes into OSPF."
level: "Intermediate"
tags: ["lab", "cisco", "ios", "nat", "static-nat", "pat", "overload", "intermediate"]
---

## 1. Overview

In this consolidated lab, you configure both **1:1 Static NAT** and **Many:1 Port Address Translation (PAT / NAT Overload)** on Cisco IOS router `R1`.

Critically, `R1` advertises **only** its outside WAN subnet (`4.4.4.0/24`) into OSPF toward `INTERNET`—it does **not** advertise the private inside LAN (`10.1.1.0/24`). Because `INTERNET` has zero routing knowledge of `10.1.1.0/24`, packets from `PC1` and `PC2` will **fail before NAT is configured** and succeed **only once NAT/PAT translates them**, giving you authentic proof that address translation is working cleanly.

> **Conceptual Reference:** Review [03. Network Address Translation (NAT)](/networking/02-intermediate/03-nat/) for Inside/Outside Local and Global terminology.

---

## 2. Lab Topology

```mermaid
flowchart LR
    subgraph IN["INSIDE (Private LAN: 10.1.1.0/24 — NOT advertised to INTERNET)"]
        direction LR
        PC1["PC1<br/>eth0: 10.1.1.101/24<br/>GW: 10.1.1.1"]
        PC2["PC2<br/>eth0: 10.1.1.102/24<br/>GW: 10.1.1.1"]
        SW1["SW1 (L2)"]
        PC1 --- SW1
        PC2 --- SW1
    end

    R1["R1 (Edge NAT Router)<br/>Gi0/0 (inside): 10.1.1.1/24<br/>Gi0/1 (outside): 4.4.4.4/24<br/>Part A: Static 10.1.1.101 ↔ 4.4.4.2<br/>Part B: PAT 10.1.1.0/24 → 4.4.4.4:port"]

    subgraph OUT["OUTSIDE (Simulated Public WAN: 4.4.4.0/24)"]
        INET["INTERNET (HTTP:80)<br/>Gi0/0: 4.4.4.5/24<br/>Lo0: 3.3.3.3/32"]
    end

    SW1 --- R1 --- INET
```

### Addressing Table

| Device | Interface | IPv4 Address / Mask | NAT Role / Function |
| :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.101/24` (GW `10.1.1.1`) | Inside Local Host 1 |
| **PC2** | `eth0` | `10.1.1.102/24` (GW `10.1.1.1`) | Inside Local Host 2 |
| **SW1** | Access ports | Layer 2 Switch | Connects `PC1` & `PC2` to `R1 Gi0/0` |
| **R1** | `GigabitEthernet0/0` | `10.1.1.1/24` | `ip nat inside` (Private LAN Gateway) |
| **R1** | `GigabitEthernet0/1` | `4.4.4.4/24` | `ip nat outside` (Public WAN Uplink) |
| **INTERNET** | `GigabitEthernet0/0` | `4.4.4.5/24` | External ISP Router Link |
| **INTERNET** | `Loopback0` | `3.3.3.3/32` | Simulated External Web Server (`HTTP/80`) |

---

## 3. Initial Configuration Commands

Apply these baseline configurations to `PC1`, `PC2`, `SW1`, `R1`, and `INTERNET` before starting the lab tasks.

### PC1 & PC2 Initial Configuration (Linux Hosts)

```bash
# On PC1:
sudo ip addr add 10.1.1.101/24 dev eth0
sudo ip link set eth0 up
sudo ip route add default via 10.1.1.1

# On PC2:
sudo ip addr add 10.1.1.102/24 dev eth0
sudo ip link set eth0 up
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

### R1 Initial Configuration (Notice Private `10.1.1.0/24` Is NOT in OSPF!)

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
 ! Advertise ONLY the outside transit link—never leak private 10.1.1.0/24 to INTERNET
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
ip http server
end
copy running-config startup-config
```

---

## 4. Lab Tasks

### Baseline Proof (Pre-NAT)
1. Confirm on `INTERNET` (`show ip route`) that it has **no route** to `10.1.1.0/24`, and verify that `ping -c 3 3.3.3.3` from `PC1` fails before NAT is configured.

### Part A — 1:1 Static NAT
2. On `R1`, mark `GigabitEthernet0/0` as `ip nat inside` and `GigabitEthernet0/1` as `ip nat outside`.
3. Configure a **1:1 Static NAT** rule mapping `PC1` (`10.1.1.101`) to the dedicated Inside Global address **`4.4.4.2`**.
4. Verify that `PC1` can now `ping 3.3.3.3` (while untranslated `PC2` still fails!) and inspect `show ip nat translations` on `R1`.

### Part B — PAT (NAT Overload)
5. Remove the Static NAT rule and clear the NAT translation table on `R1`.
6. Create standard **`access-list 1`** matching `10.1.1.0/24` and configure interface-based **PAT Overload** using `GigabitEthernet0/1` (`4.4.4.4`).
7. From **both** `PC1` and `PC2`, establish concurrent TCP port 80 connections to `3.3.3.3` and confirm that `R1` multiplexes both hosts behind `4.4.4.4` using distinct TCP source ports.

---

## 5. Step-by-Step Solution

### Step 1: Verify Pre-NAT Isolation

Check `INTERNET`'s routing table first:
```cisco
INTERNET# show ip route
...
      3.0.0.0/32 is subnetted, 1 subnets
C        3.3.3.3 is directly connected, Loopback0
      4.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        4.4.4.0/24 is directly connected, GigabitEthernet0/0
L        4.4.4.5/32 is directly connected, GigabitEthernet0/0
```
`INTERNET` has **no route** to `10.1.1.0/24`. On `PC1`, pinging `3.3.3.3` fails with 100% packet loss because `INTERNET` drops return packets addressed to unroutable `10.1.1.101`:
```bash
pc1:~$ ping -c 3 3.3.3.3
--- 3.3.3.3 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss
```

### Step 2 & Step 3: Designate NAT Interfaces & Configure Part A (1:1 Static NAT)

```cisco
R1> enable
R1# configure terminal
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip nat inside
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip nat outside
R1(config-if)# exit
R1(config)# ip nat inside source static 10.1.1.101 4.4.4.2
R1(config)# end
```

### Step 4: Verify Part A (Static NAT)

Test from `PC1` (`10.1.1.101`) — succeeds immediately via `4.4.4.2`:
```bash
pc1:~$ ping -c 4 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: seq=0 ttl=254 time=2.14 ms
64 bytes from 3.3.3.3: seq=1 ttl=254 time=1.42 ms
64 bytes from 3.3.3.3: seq=2 ttl=254 time=1.51 ms
64 bytes from 3.3.3.3: seq=3 ttl=254 time=1.39 ms
--- 3.3.3.3 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss
```

Meanwhile, `PC2` (`10.1.1.102`) still gets 100% loss because no NAT rule covers `10.1.1.102`. Inspect `R1`:
```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
icmp 4.4.4.2:7         10.1.1.101:7       3.3.3.3:7          3.3.3.3:7
---  4.4.4.2           10.1.1.101         ---                ---
```

### Step 5 & Step 6: Switch to Part B (PAT / NAT Overload)

Remove the static mapping, clear active entries, and configure PAT Overload for the entire `10.1.1.0/24` subnet:

```cisco
R1# configure terminal
R1(config)# no ip nat inside source static 10.1.1.101 4.4.4.2
R1(config)# exit
R1# clear ip nat translation *
R1# configure terminal
R1(config)# access-list 1 permit 10.1.1.0 0.0.0.255
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
R1(config)# end
```

---

## 6. Verification (Part B — PAT Overload)

### Open Concurrent HTTP (TCP/80) Connections From `PC1` and `PC2`

Leave both `nc` (Netcat) TCP sessions open while inspecting `R1`:

```bash
# On PC1 (10.1.1.101):
pc1:~$ nc -v 3.3.3.3 80
Connection to 3.3.3.3 80 port [tcp/http] succeeded!

# On PC2 (10.1.1.102):
pc2:~$ nc -v 3.3.3.3 80
Connection to 3.3.3.3 80 port [tcp/http] succeeded!
```

*(You can also run `curl -I http://3.3.3.3` on both hosts to confirm HTTP responses succeed over PAT.)*

### Inspect Active PAT Translations and Statistics on `R1`

```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
tcp 4.4.4.4:41348      10.1.1.101:41348   3.3.3.3:80         3.3.3.3:80
tcp 4.4.4.4:60718      10.1.1.102:60718   3.3.3.3:80         3.3.3.3:80
```

*(Ephemeral TCP source ports will vary in your lab environment.)*

Confirm hit counts and active interfaces:
```cisco
R1# show ip nat statistics
```

---

## 7. Key Takeaways

1. **Never Leak Private Subnets to External Routers:** Keeping `10.1.1.0/24` out of OSPF ensures `INTERNET` only ever sees routable WAN addresses (`4.4.4.2` in Static NAT, `4.4.4.4` in PAT)—matching real-world ISP peering behavior and proving NAT is genuinely translating traffic.
2. **Static NAT vs. PAT Behavior:** In Part A, `4.4.4.2` stayed permanently installed in the table for `PC1` alone (while `PC2` failed). In Part B, PAT dynamically multiplexed **both** `PC1` and `PC2` onto `R1`'s single `Gi0/1` IP (`4.4.4.4`) by tracking unique TCP source ports (`41348` vs. `60718`).
3. **Proxy ARP on Cisco Outside Links:** In Part A, `INTERNET` reached `4.4.4.2` because `4.4.4.2` belongs to the shared `4.4.4.0/24` link and Cisco IOS automatically responds to ARP for Static NAT Inside Global addresses on that subnet.
- **Return to Curriculum Hub:** [Networking Overview](/networking/)
