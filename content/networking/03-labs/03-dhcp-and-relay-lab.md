---
title: "Lab 03: DHCP Server & Relay Agent"
linkTitle: "03. DHCP & Relay Lab"
weight: 30
description: "Hands-on Cisco IOS lab: configure a DHCP server pool, a router DHCP client, and an intermediate DHCP Relay Agent using ip helper-address."
level: "Intermediate"
tags: ["lab", "cisco", "ios", "dhcp", "dhcp-relay", "intermediate"]
---

## 1. Overview

In this lab, you configure a centralized Cisco IOS router (`DHCP_SERVER`) to lease IPv4 addresses to a remote subnet (`192.168.1.0/24`) separated by a Layer 3 router (`R2`). You will first observe why a DHCP client (`R1`) fails to receive a lease across a routed broadcast boundary, and then resolve the issue by configuring `R2` as a **DHCP Relay Agent** (`ip helper-address`).

> **Conceptual Reference:** Review [04. DNS and DHCP](/networking/02-intermediate/04-dns-and-dhcp/) for the DORA handshake and `giaddr` relay mechanics.

---

## 2. Lab Topology

```mermaid
flowchart LR
    R1["R1 (DHCP Client)<br/>Gi0/1: DHCP"]
    R2["R2 (DHCP Relay Agent)<br/>Gi0/1: 192.168.1.1<br/>Gi0/2: 192.0.2.100<br/>(OSPF Area 0 Pre-configured)"]
    SRV["DHCP_SERVER<br/>Gi0/1: 192.0.2.1<br/>Pool: DEMO"]

    R1 <-->|"192.168.1.0/24"| R2
    R2 <-->|"192.0.2.0/24"| SRV
```

### Addressing Table

| Device | Interface | IPv4 Address / Mask | Role |
| :--- | :--- | :--- | :--- |
| **R1** | `GigabitEthernet0/1` | Assigned via DHCP (expected `192.168.1.100/24`) | DHCP Client |
| **R2** | `GigabitEthernet0/1` | `192.168.1.1/24` | LAN Gateway & DHCP Relay Agent |
| **R2** | `GigabitEthernet0/2` | `192.0.2.100/24` | Transit Link to DHCP Server |
| **DHCP_SERVER** | `GigabitEthernet0/1` | `192.0.2.1/24` | Centralized DHCP Server |

---

## 3. Initial Configuration Commands

Apply these baseline configurations to all three routers before starting the lab tasks.

### R1 Initial Configuration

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
router ospf 1
 network 192.168.1.0 0.0.0.255 area 0
end
copy running-config startup-config
```

### R2 Initial Configuration

```cisco
enable
configure terminal
hostname R2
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
interface GigabitEthernet0/1
 ip address 192.168.1.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/2
 ip address 192.0.2.100 255.255.255.0
 no shutdown
router ospf 1
 network 192.168.1.0 0.0.0.255 area 0
 network 192.0.2.0 0.0.0.255 area 0
end
copy running-config startup-config
```

### DHCP_SERVER Initial Configuration

```cisco
enable
configure terminal
hostname DHCP_SERVER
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
interface GigabitEthernet0/1
 ip address 192.0.2.1 255.255.255.0
 no shutdown
router ospf 1
 network 192.0.2.0 0.0.0.255 area 0
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. Configure `DHCP_SERVER` to serve the `192.168.1.0/24` subnet with an assignable range of **`192.168.1.100 – 192.168.1.199`** by excluding **`192.168.1.1 – 192.168.1.99`** and **`192.168.1.200 – 192.168.1.254`**.
2. On `DHCP_SERVER`, create a DHCP pool named **`DEMO`** for `192.168.1.0/24` with default gateway **`192.168.1.1`** and DNS server **`8.8.8.8`**.
3. On `R1`, configure interface `GigabitEthernet0/1` to obtain its IPv4 address via DHCP and administratively enable it (`no shutdown`).
4. On `R1`, run `show ip interface brief` to check whether `GigabitEthernet0/1` obtained an IP address via DHCP, and diagnose the result.
5. Configure `R2`'s `GigabitEthernet0/1` interface as a **DHCP Relay Agent** pointing to `DHCP_SERVER` (`192.0.2.1`).
6. Bounce `R1`'s `GigabitEthernet0/1` interface to force a fresh `DHCPDISCOVER`, then verify that `R1` receives an IP address from the `DEMO` pool.

---

## 5. Step-by-Step Solution

### Step 1: Exclude Reserved Ranges on `DHCP_SERVER`

```cisco
DHCP_SERVER> enable
DHCP_SERVER# configure terminal
DHCP_SERVER(config)# ip dhcp excluded-address 192.168.1.1 192.168.1.99
DHCP_SERVER(config)# ip dhcp excluded-address 192.168.1.200 192.168.1.254
```

### Step 2: Create the `DEMO` DHCP Pool on `DHCP_SERVER`

```cisco
DHCP_SERVER(config)# ip dhcp pool DEMO
DHCP_SERVER(dhcp-config)# network 192.168.1.0 255.255.255.0
DHCP_SERVER(dhcp-config)# default-router 192.168.1.1
DHCP_SERVER(dhcp-config)# dns-server 8.8.8.8
DHCP_SERVER(dhcp-config)# end
```

### Step 3: Configure `R1` `GigabitEthernet0/1` as a DHCP Client

```cisco
R1> enable
R1# configure terminal
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address dhcp
R1(config-if)# no shutdown
R1(config-if)# end
```

### Step 4: Inspect `R1` Before DHCP Relay Is Configured

```cisco
R1# show ip interface brief
Interface                  IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0         unassigned      YES TFTP   administratively down down
GigabitEthernet0/1         unassigned      YES DHCP   up                    up
GigabitEthernet0/2         unassigned      YES TFTP   administratively down down
GigabitEthernet0/3         unassigned      YES TFTP   administratively down down
```

> **Why did `R1` stay `unassigned`?**
> `R1`'s `DHCPDISCOVER` frame is sent to the limited broadcast address (`255.255.255.255`). Because routers terminate Layer 3 broadcasts by default, `R2` drops the broadcast at `GigabitEthernet0/1`, and the request never reaches `DHCP_SERVER` on `192.0.2.1`.

### Step 5: Enable DHCP Relay Agent on `R2`

Configure `ip helper-address` on the interface facing the DHCP client (`GigabitEthernet0/1`):

```cisco
R2> enable
R2# configure terminal
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip helper-address 192.0.2.1
R2(config-if)# end
```

### Step 6: Bounce `R1` `GigabitEthernet0/1` to Trigger Fresh DORA

Shutting down and re-enabling the interface forces `R1` to immediately transmit a new `DHCPDISCOVER` broadcast, which `R2` relays via unicast to `192.0.2.1` (setting `giaddr = 192.168.1.1`):

```cisco
R1# configure terminal
R1(config)# interface GigabitEthernet0/1
R1(config-if)# shutdown
R1(config-if)# no shutdown
R1(config-if)# end
```

---

## 6. Verification

### Verify Leased IP on `R1`

```cisco
R1# show ip interface brief
Interface                  IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0         unassigned      YES TFTP   administratively down down
GigabitEthernet0/1         192.168.1.100   YES DHCP   up                    up
GigabitEthernet0/2         unassigned      YES TFTP   administratively down down
GigabitEthernet0/3         unassigned      YES TFTP   administratively down down
```

`GigabitEthernet0/1` is now assigned **`192.168.1.100`** (the first unexcluded address in the `DEMO` pool).

### Additional Verification Commands

On `DHCP_SERVER`, inspect the active lease binding and pool utilization:

```cisco
DHCP_SERVER# show ip dhcp binding
DHCP_SERVER# show ip dhcp pool DEMO
```

On `R1`, confirm OSPF reachability and received DHCP options (gateway and DNS):

```cisco
R1# show dhcp lease
R1# ping 192.0.2.1
```

---

## 7. Key Takeaways

- Always place `ip helper-address <dhcp-server-ip>` on the **client-facing router interface**, never on the interface facing the DHCP server.
- Confirm that `DHCP_SERVER` has a valid return route to the client's subnet (`192.168.1.0/24` learned via OSPF in this lab); otherwise, `DHCPOFFER` replies cannot return to the relay agent.
- **Next Lab:** [Lab 04: Multi-Area OSPF Configuration](/networking/03-labs/04-ospf-lab/)
