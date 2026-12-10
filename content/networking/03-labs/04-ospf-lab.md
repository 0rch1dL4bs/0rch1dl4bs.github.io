---
title: "Lab 04: Multi-Area OSPF Configuration (Cisco IOS)"
linkTitle: "04. OSPF Lab"
weight: 40
description: "Hands-on 3-router Cisco IOS lab configuring 2-area OSPF (Area 0 & Area 1) and analyzing LSDB Types 1, 2, and 3."
level: "Intermediate"
tags: ["lab", "ospf", "routing", "cisco", "ios", "intermediate"]
---

## 1. Overview

In this lab, you configure a three-router, two-area **OSPFv2** network on Cisco IOS spanning **Area 1** and **Area 0 (Backbone)**. Router **R2** serves as the **Area Border Router (ABR)** linking both areas.

To master Cisco IOS's multiple OSPF interface-matching techniques, each router intentionally uses a different activation method:
- **R1:** Two specific `network` statements.
- **R2 (ABR):** One `network` statement (Area 1) plus one interface-level `ip ospf 1 area 0` command (Area 0).
- **R3:** One catch-all `network 0.0.0.0 255.255.255.255 area 0` statement.

> **Conceptual Reference:** Review [02. Static and Dynamic Routing](/networking/02-intermediate/02-static-and-dynamic-routing/) before starting this lab.

---

## 2. Lab Topology

```mermaid
flowchart LR
    subgraph A1["OSPF Area 1"]
        direction LR
        LAN1["Stub LAN<br/>192.0.2.0/24"]
        R1["R1<br/>Gi0/1: 192.0.2.1/24<br/>Gi0/0: 10.1.1.1/24"]
    end

    R2["R2 (ABR)<br/>Gi0/0 (Area 1): 10.1.1.2/24<br/>Gi0/1 (Area 0): 172.16.1.1/24"]

    subgraph A0["OSPF Area 0 (Backbone)"]
        direction LR
        R3["R3<br/>Gi0/0: 172.16.1.2/24<br/>Gi0/1: 192.168.1.1/24"]
        LAN3["Stub LAN<br/>192.168.1.0/24"]
    end

    LAN1 --- R1
    R1 <-->|"10.1.1.0/24 Transit"| R2
    R2 <-->|"172.16.1.0/24 Transit"| R3
    R3 --- LAN3
```

| Router | Role | Interface | IP Address / Mask | OSPF Area |
| :--- | :--- | :--- | :--- | :---: |
| **R1** | Internal Router | `GigabitEthernet0/1` | `192.0.2.1 /24` | `Area 1` |
| **R1** | Internal Router | `GigabitEthernet0/0` | `10.1.1.1 /24` | `Area 1` |
| **R2** | Area Border Router (ABR) | `GigabitEthernet0/0` | `10.1.1.2 /24` | `Area 1` |
| **R2** | Area Border Router (ABR) | `GigabitEthernet0/1` | `172.16.1.1 /24` | `Area 0` |
| **R3** | Backbone Router | `GigabitEthernet0/0` | `172.16.1.2 /24` | `Area 0` |
| **R3** | Backbone Router | `GigabitEthernet0/1` | `192.168.1.1 /24` | `Area 0` |

---

## 3. Initial Configuration Commands

Load the following baseline interface configurations on R1, R2, and R3 (no routing protocols configured yet).

### R1 Initial Configuration

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line console 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R1
interface GigabitEthernet0/1
 no shutdown
 ip address 192.0.2.1 255.255.255.0
interface GigabitEthernet0/0
 no shutdown
 ip address 10.1.1.1 255.255.255.0
end
copy running-config startup-config
```

### R2 Initial Configuration

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line console 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R2
interface GigabitEthernet0/0
 no shutdown
 ip address 10.1.1.2 255.255.255.0
interface GigabitEthernet0/1
 no shutdown
 ip address 172.16.1.1 255.255.255.0
end
copy running-config startup-config
```

### R3 Initial Configuration

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line console 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R3
interface GigabitEthernet0/0
 no shutdown
 ip address 172.16.1.2 255.255.255.0
interface GigabitEthernet0/1
 no shutdown
 ip address 192.168.1.1 255.255.255.0
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. Configure **R1** so both interfaces participate in **OSPF Process 1, Area 1**, using **two `network` commands**.
2. Configure **R2** as an ABR in **OSPF Process 1** so `Gi0/0` participates in **Area 1** using **one `network` command**, and `Gi0/1` participates in **Area 0** using **one interface-level `ip ospf <process-id> area <area-number>` command**.
3. Configure **R3** so both interfaces participate in **OSPF Process 1, Area 0**, using **only one `network` command**.
4. Verify full end-to-end reachability across all four subnets (`192.0.2.0/24`, `10.1.1.0/24`, `172.16.1.0/24`, `192.168.1.0/24`) using `show ip route`, `show ip ospf database`, and `ping`.

---

## 5. Step-by-Step Solution

### Step 1: Configure OSPF on R1 (Two `network` Commands)

```cisco
R1> enable
R1# configure terminal
R1(config)# router ospf 1
R1(config-router)# network 192.0.2.0 0.0.0.255 area 1
R1(config-router)# network 10.1.1.0 0.0.0.255 area 1
R1(config-router)# end
```

### Step 2: Configure OSPF on R2 (Hybrid `network` + Interface-Level Command)

```cisco
R2> enable
R2# configure terminal
R2(config)# router ospf 1
R2(config-router)# network 10.1.1.0 0.0.0.255 area 1
R2(config-router)# interface GigabitEthernet0/1
R2(config-if)# ip ospf 1 area 0
R2(config-if)# end
```

### Step 3: Configure OSPF on R3 (Single Catch-All `network` Command)

```cisco
R3> enable
R3# configure terminal
R3(config)# router ospf 1
R3(config-router)# network 0.0.0.0 255.255.255.255 area 0
R3(config-router)# end
```

---

## 6. Verification & Expected Outputs

### R1 Verification (`show ip route` & `show ip ospf database`)

```text
R1# show ip route
...
Gateway of last resort is not set

      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.1.1.0/24 is directly connected, GigabitEthernet0/0
L        10.1.1.1/32 is directly connected, GigabitEthernet0/0
      172.16.0.0/24 is subnetted, 1 subnets
O IA     172.16.1.0 [110/2] via 10.1.1.2, 00:05:14, GigabitEthernet0/0
      192.0.2.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.0.2.0/24 is directly connected, GigabitEthernet0/1
L        192.0.2.1/32 is directly connected, GigabitEthernet0/1
O IA  192.168.1.0/24 [110/3] via 10.1.1.2, 00:02:45, GigabitEthernet0/0
```

```text
R1# show ip ospf database

            OSPF Router with ID (192.0.2.1) (Process ID 1)

                Router Link States (Area 1)              <-- Type 1 LSAs (Intra-Area)

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      381         0x80000003 0x00B5E1 1
192.0.2.1       192.0.2.1       390         0x80000005 0x001C9D 2

                Net Link States (Area 1)                 <-- Type 2 LSA (DR on 10.1.1.0/24)

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.1        192.0.2.1       390         0x80000001 0x00C91D

                Summary Net Link States (Area 1)         <-- Type 3 LSAs (Injected by ABR R2)

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.0      172.16.1.1      381         0x80000001 0x00635C
192.168.1.0     172.16.1.1      225         0x80000001 0x0041D0
```

### R2 (ABR) Verification (`show ip route` & `show ip ospf database`)

Because R2 has interfaces in **both Area 0 and Area 1**, it learns both remote LANs (`192.0.2.0/24` and `192.168.1.0/24`) as intra-area **`O`** routes and maintains **two separate LSDB tables** (one for Area 0 and one for Area 1):

```text
R2# show ip route
...
Gateway of last resort is not set

      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.1.1.0/24 is directly connected, GigabitEthernet0/0
L        10.1.1.2/32 is directly connected, GigabitEthernet0/0
      172.16.0.0/16 is variably subnetted, 2 subnets, 2 masks
C        172.16.1.0/24 is directly connected, GigabitEthernet0/1
L        172.16.1.1/32 is directly connected, GigabitEthernet0/1
O     192.0.2.0/24 [110/2] via 10.1.1.1, 00:08:45, GigabitEthernet0/0
O     192.168.1.0/24 [110/2] via 172.16.1.2, 00:06:09, GigabitEthernet0/1
```

```text
R2# show ip ospf database

            OSPF Router with ID (172.16.1.1) (Process ID 1)

                Router Link States (Area 0)              <-- Area 0 Type 1 LSAs

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      431         0x80000003 0x0044F0 1
192.168.1.1     192.168.1.1     393         0x80000004 0x00AAB4 2

                Net Link States (Area 0)                 <-- Area 0 Type 2 LSA

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.1      172.16.1.1      431         0x80000001 0x00FC95

                Summary Net Link States (Area 0)         <-- Area 1 prefixes summarized into Area 0

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.0        172.16.1.1      583         0x80000001 0x005A17
192.0.2.0       172.16.1.1      583         0x80000001 0x001E9B

                Router Link States (Area 1)              <-- Area 1 Type 1 LSAs

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      583         0x80000003 0x00B5E1 1
192.0.2.1       192.0.2.1       594         0x80000005 0x001C9D 2

                Net Link States (Area 1)                 <-- Area 1 Type 2 LSA

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.1        192.0.2.1       594         0x80000001 0x00C91D

                Summary Net Link States (Area 1)         <-- Area 0 prefixes summarized into Area 1

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.0      172.16.1.1      583         0x80000001 0x00635C
192.168.1.0     172.16.1.1      427         0x80000001 0x0041D0
```

### R3 Verification (`show ip route` & `show ip ospf database`)

```text
R3# show ip route
...
Gateway of last resort is not set

      10.0.0.0/24 is subnetted, 1 subnets
O IA     10.1.1.0 [110/2] via 172.16.1.1, 00:08:42, GigabitEthernet0/0
      172.16.0.0/16 is variably subnetted, 2 subnets, 2 masks
C        172.16.1.0/24 is directly connected, GigabitEthernet0/0
L        172.16.1.2/32 is directly connected, GigabitEthernet0/0
O IA  192.0.2.0/24 [110/3] via 172.16.1.1, 00:08:42, GigabitEthernet0/0
      192.168.1.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.168.1.0/24 is directly connected, GigabitEthernet0/1
L        192.168.1.1/32 is directly connected, GigabitEthernet0/1
```

```text
R3# show ip ospf database

            OSPF Router with ID (192.168.1.1) (Process ID 1)

                Router Link States (Area 0)              <-- Type 1 LSAs

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      581         0x80000003 0x0044F0 1
192.168.1.1     192.168.1.1     540         0x80000004 0x00AAB4 2

                Net Link States (Area 0)                 <-- Type 2 LSA (DR on 172.16.1.0/24)

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.1      172.16.1.1      581         0x80000001 0x00FC95

                Summary Net Link States (Area 0)         <-- Type 3 LSAs from ABR R2

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.0        172.16.1.1      732         0x80000001 0x005A17
192.0.2.0       172.16.1.1      732         0x80000001 0x001E9B
```

---

## 7. Key Takeaways

1. **Intra-Area (`O`) vs Inter-Area (`O IA`) Routes:** R1 and R3 see routes from the opposite area tagged **`O IA`** (*OSPF Inter-Area*) because they were learned via **Type 3 Summary LSAs** originated by ABR R2 (`ADV Router 172.16.1.1`). R2 sees both `192.0.2.0/24` and `192.168.1.0/24` as **`O`** (*Intra-Area*) because it directly participates in both areas.
2. **Automatic Router ID Election:** Since no manual `router-id` or Loopback was configured, each router elected its highest active physical IP: R1 (`192.0.2.1`), R2 (`172.16.1.1`), and R3 (`192.168.1.1`). In production, always configure a dedicated Loopback or explicit `router-id`.
3. **LSDB Containment Across Areas:** R1's LSDB only stores Area 1 Type 1/2 topology details and sees Area 0 networks purely as Type 3 summaries. A link flap in Area 0 will not force R1 to run a full SPF topology recalculation for Area 1.
4. **Activation Method Equivalence:** Whether OSPF is enabled via specific `network` statements (R1), interface-level `ip ospf 1 area 0` (R2), or a catch-all `network 0.0.0.0 255.255.255.255 area 0` (R3), the resulting LSAs and adjacencies are identical. Interface-level configuration (`ip ospf <pid> area <area>`) is widely preferred in modern production networks for clarity and precision.
- **Next Lab:** [Lab 05: Static NAT & PAT Overload](/networking/03-labs/05-nat-and-pat-lab/)
