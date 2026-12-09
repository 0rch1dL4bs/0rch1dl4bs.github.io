---
title: "DHCP & ARP Services"
linkTitle: "01. DHCP & ARP Services"
description: "Automated IPv4 addressing with DHCP DORA, DHCP Relay, static leases, and ARP security modes on MikroTik and Cisco IOS."
weight: 1
category: "Network Services"
tags: ["dhcp", "arp", "dhcp-relay", "mikrotik", "cisco", "beginner", "network-services"]
---

## 1. Overview

**Dynamic Host Configuration Protocol (DHCP)** (RFC 2131) automates IPv4 host configuration, dynamically delivering an IP address, subnet mask, default gateway, DNS servers, NTP servers, and lease duration without manual intervention. **Address Resolution Protocol (ARP)** (RFC 826) operates right beneath IPv4 to resolve Layer 3 IPv4 addresses into Layer 2 Ethernet MAC addresses on a local broadcast domain.

Together, DHCP and ARP form the foundation of client access control:

- **DHCP** eliminates IP conflicts, speeds up onboarding, and centralizes subnet parameter changes.
- **DHCP Relay** allows a single centralized DHCP server to serve multiple remote VLANs or routed subnets across Layer 3 router boundaries.
- **Static DHCP Leases + Restricted ARP (`reply-only`)** bind IP addresses to specific hardware MAC addresses, preventing unauthorized hosts from self-assigning static IPs to bypass network controls.

---

## 2. The DHCP DORA Lifecycle

DHCP operates over **UDP port 67 (server)** and **UDP port 68 (client)**. Because an unconfigured client does not yet possess an IP address, initial discovery relies on Layer 2/Layer 3 broadcasts (`255.255.255.255` / `FF:FF:FF:FF:FF:FF`). The four-step handshake is known as **DORA** (*Discover, Offer, Request, Acknowledge*).

```mermaid
sequenceDiagram
    autonumber
    participant C as DHCP Client (UDP 68)
    participant S as DHCP Server (UDP 67)

    Note over C: Boots with 0.0.0.0
    C->>S: DHCPDISCOVER (Broadcast: 255.255.255.255)
    Note over S: Selects available IP from pool
    S->>C: DHCPOFFER (IP, Mask, Gateway, DNS, Lease Time)
    Note over C: Accepts first valid offer
    C->>S: DHCPREQUEST (Broadcast: confirms chosen Server ID & IP)
    S->>C: DHCPACK (Lease committed; client binds IP)

    Note over C,S: T1 (50% of lease time) — Unicast Renewal
    C->>S: DHCPREQUEST (Unicast to Server IP)
    S->>C: DHCPACK (Lease timer reset)
```

### Lease Timers & Renewal Mechanics

| Timer | Trigger Point | Transport | Behavior |
| :--- | :--- | :--- | :--- |
| **T1 (Renewal)** | 50% of lease duration | Unicast | Client asks the original DHCP server to extend the current lease. |
| **T2 (Rebinding)** | 87.5% of lease duration | Broadcast | If T1 failed, client broadcasts to *any* available DHCP server to extend or obtain a new lease. |
| **Expiration** | 100% of lease duration | — | Client relinquishes the IP address, falls back to APIPA (`169.254.0.0/16`) on OSes that support it, and restarts DORA. |

---

## 3. DHCP Server, Client & Relay Architecture

Routers do not forward Layer 3 limited broadcasts (`255.255.255.255`) by default. When a DHCP server resides in a centralized server VLAN or remote subnet, the client's default gateway router must act as a **DHCP Relay Agent**.

```text
+--------------------+            +----------------------------+            +----------------------+
|    DHCP Client     |            |    R2 (DHCP Relay Agent)   |            |     DHCP Server      |
|  VLAN 10 / LAN     |            |                            |            |  Central Server LAN  |
|  Needs: 192.168.   |  Broadcast |  Gi0/1 / ether2            |  Unicast   |                      |
|         1.x/24     +----------->+  192.168.1.1/24            +----------->+  192.0.2.1/24        |
|  UDP 68 -> 67      |  DISCOVER  |  (Sets giaddr=192.168.1.1) |  UDP 67    |  Pool: 192.168.1.0/24|
+--------------------+            +----------------------------+            +----------------------+
```

**How DHCP Relay Works Step-by-Step:**

1. The client broadcasts a `DHCPDISCOVER` (`Src: 0.0.0.0`, `Dst: 255.255.255.255`).
2. The relay interface (`192.168.1.1`) intercepts the UDP/67 broadcast, populates the **`giaddr` (Gateway IP Address)** field inside the DHCP payload with `192.168.1.1`, and forwards the packet as a **unicast** to the DHCP server (`192.0.2.1`).
3. The DHCP server inspects `giaddr` (`192.168.1.1`) to match the correct subnet pool (`192.168.1.0/24`) and sends a unicast `DHCPOFFER` back to `192.168.1.1`.
4. The relay router delivers the `DHCPOFFER` back to the client on the local LAN segment.

---

## 4. ARP Fundamentals & Access Security Modes

Before an IPv4 host can send a frame to another host or its default gateway on the same subnet, it must map the target IPv4 address to a 48-bit MAC address:

```text
  Host A (192.168.10.50)                                  Router (192.168.10.1)
    |                                                            |
    |--- ARP Request (Broadcast FF:FF:FF:FF:FF:FF) ------------->|
    |    "Who has 192.168.10.1? Tell 192.168.10.50"              |
    |                                                            |
    |<-- ARP Reply (Unicast to Host A MAC) ----------------------|
    |    "192.168.10.1 is at AA:BB:CC:DD:EE:01"                  |
```

On MikroTik RouterOS, each Layer 3 interface supports configurable **ARP modes** that directly control how the router learns and responds to ARP requests:

| ARP Mode | Dynamic ARP Learning | Router Replies to ARP | Security / Use Case |
| :--- | :---: | :---: | :--- |
| **`enabled`** (Default) | Yes | Yes (all hosts) | Standard dynamic LAN/WAN operation. |
| **`reply-only`** | **No** | Only for entries already in the ARP table | **High security LANs.** Prevents users from configuring unauthorized static IPs. Combine with DHCP Server `add-arp=yes` and static leases. |
| **`disabled`** | No | No | Point-to-point or strict static environments where static ARP entries must be added manually on *both* router and clients (e.g., `arp -s` on Windows/Linux). |
| **`proxy-arp`** | Yes | Replies on behalf of remote subnets | Used for VPN dial-in (L2TP/PPTP) when remote clients share the same subnet range as the local LAN. |

> **Security Pattern — Static Leases + `reply-only` ARP:**
> If you set a LAN interface to `arp=reply-only` and enable `add-arp=yes` on the DHCP Server, *only* hosts that obtain an authorized lease from the DHCP server (or have a manual static ARP entry) can communicate with or through the router. Any rogue device that manually sets a static IP will be unable to resolve the gateway's MAC address and will experience complete packet loss (RTO).

---

## 5. Vendor Configurations

### MikroTik RouterOS Configuration

> **RouterOS v6 vs v7 Note:** DHCP Client, DHCP Server, DHCP Relay, Static Leases, and ARP CLI syntax are **identical** between RouterOS v6 and RouterOS v7. In RouterOS v7, the DHCP Server adds native support for dynamic Lease Scripts, RADIUS attributes, and improved IPv6 Prefix Delegation alignment, while WinBox 4 updates the dialog layout without changing menu paths (`IP -> DHCP Client`, `IP -> DHCP Server`, `IP -> DHCP Relay`, `IP -> ARP`).

#### 1. DHCP Client (WAN Interface)

Most RouterBOARD units ship with a DHCP client preconfigured on `ether1`. To add one manually:

```routeros
/ip dhcp-client add interface=ether1 add-default-route=yes use-peer-dns=yes use-peer-ntp=yes disabled=no

# Verify obtained IP, gateway, and status (bound)
/ip dhcp-client print detail
```

#### 2. DHCP Server (LAN Interface)

Before creating a DHCP server, assign a static IP address to the LAN interface. You can run the interactive wizard (`/ip dhcp-server setup`) or define the pool, network, and server explicitly:

```routeros
# 1. Assign gateway IP to LAN interface
/ip address add address=192.168.10.1/24 interface=ether2 comment="LAN Gateway"

# 2. Define assignable IP pool (excludes .1-.99 for servers/infrastructure)
/ip pool add name=lan-pool ranges=192.168.10.100-192.168.10.199

# 3. Define DHCP network options (gateway, DNS, NTP)
/ip dhcp-server network add address=192.168.10.0/24 gateway=192.168.10.1 dns-server=192.168.10.1,1.1.1.1

# 4. Bind DHCP Server to interface (add-arp=yes populates ARP table automatically)
/ip dhcp-server add name=dhcp-lan interface=ether2 address-pool=lan-pool lease-time=8h add-arp=yes disabled=no
```

#### 3. Static Leases & `reply-only` ARP Hardening

Bind critical devices (printers, servers, admin workstations) to fixed IP addresses by MAC address, or convert an active dynamic lease to static (`IP -> DHCP Server -> Leases -> Make Static`):

```routeros
# Add a manual static lease
/ip dhcp-server lease add address=192.168.10.50 mac-address=AA:BB:CC:11:22:33 server=dhcp-lan comment="Admin-Laptop"

# Or convert an existing dynamic lease to static
/ip dhcp-server lease make-static [find address=192.168.10.100]

# Enforce reply-only ARP on ether2 (ensure your admin PC is in /ip arp or has a DHCP lease first!)
/interface ethernet set ether2 arp=reply-only

# Optional: run a static-only DHCP server (no dynamic pool)
# /ip dhcp-server set dhcp-lan address-pool=static-only
```

#### 4. DHCP Relay (Forwarding to a Central Server)

When MikroTik acts as a relay router on `ether2` forwarding to a central DHCP server at `192.0.2.1`:

```routeros
/ip dhcp-relay add name=relay-lan interface=ether2 dhcp-server=192.0.2.1 local-address=192.168.1.1 disabled=no
```

#### 5. Verification Commands (MikroTik)

```routeros
/ip dhcp-server lease print
/ip arp print
/ip dhcp-relay print detail
```

---

### Cisco IOS Configuration

#### 1. DHCP Server Configuration

On Cisco IOS, excluded addresses are defined **globally** (outside the pool) so the router never hands out its own gateway IP or reserved server addresses.

```cisco
configure terminal

! 1. Exclude gateway and reserved static ranges
ip dhcp excluded-address 192.168.1.1 192.168.1.99
ip dhcp excluded-address 192.168.1.200 192.168.1.254

! 2. Create DHCP pool for the subnet
ip dhcp pool LAN_POOL
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 8.8.8.8 1.1.1.1
 domain-name orchidlabs.local
 lease 0 8 0
exit
```

#### 2. Static Manual Binding (Cisco IOS)

```cisco
ip dhcp pool ADMIN_HOST
 host 192.168.1.50 255.255.255.0
 client-identifier 01aa.bbcc.1122.33
 default-router 192.168.1.1
 dns-server 8.8.8.8
exit
```

> **Note on `client-identifier`:** Windows and Linux DHCP clients typically prepend media type `01` (Ethernet) to the MAC address in Option 61. Cisco IOS also supports `hardware-address aabb.cc11.2233` for BOOTP clients.

#### 3. Router Interface as a DHCP Client

```cisco
interface GigabitEthernet0/1
 ip address dhcp
 no shutdown
exit
```

#### 4. DHCP Relay Agent (`ip helper-address`)

Configure `ip helper-address <DHCP_SERVER_IP>` on the **client-facing Layer 3 interface** (physical interface, router subinterface, or Layer 3 switch SVI):

```cisco
interface GigabitEthernet0/1
 description Client-Facing LAN Gateway
 ip address 192.168.1.1 255.255.255.0
 ip helper-address 192.0.2.1
 no shutdown
exit
```

> **Cisco Default UDP Forwarding Note:** By default, `ip helper-address` forwards 8 UDP broadcast protocols (TFTP 69, DNS 53, Time 37, NetBIOS 137/138, BOOTP/DHCP 67/68, TACACS 49). You can restrict unnecessary forwarding with `no ip forward-protocol udp <port>`.

#### 5. Switch-Level DHCP Security (DHCP Snooping & Static ARP)

On Cisco Catalyst switches, protect the LAN against rogue DHCP servers using **DHCP Snooping**:

```cisco
! Enable globally and per VLAN
ip dhcp snooping
ip dhcp snooping vlan 10

! Trust ONLY uplinks toward legitimate DHCP servers or relay routers
interface GigabitEthernet0/1
 description Uplink-to-DHCP-Server
 ip dhcp snooping trust
exit

! Static ARP entry on a Cisco router (optional hardening)
arp 192.168.1.50 aabb.cc11.2233 arpa
```

#### 6. Verification Commands (Cisco IOS)

```cisco
show ip dhcp binding
show ip dhcp pool
show ip dhcp conflict
show ip interface brief
show ip arp
show ip dhcp snooping binding
```

---

## 6. Client-Side Verification & Troubleshooting

| Platform | Release & Renew Lease | Inspect IP / ARP Table |
| :--- | :--- | :--- |
| **Windows** | `ipconfig /release` then `ipconfig /renew` | `ipconfig /all` / `arp -a` |
| **Linux (dhclient / nmcli)** | `sudo dhclient -r eth0 && sudo dhclient eth0` | `ip addr show` / `ip neigh show` |
| **Cisco IOS Client** | `release dhcp Gi0/1` / `renew dhcp Gi0/1` (or `shut`/`no shut`) | `show dhcp lease` / `show ip int brief` |

### Common Failure Modes

1. **Client stuck on `unassigned` or `169.254.x.x` across a router:** Missing `ip helper-address` (Cisco) or `/ip dhcp-relay` (MikroTik) on the client-facing gateway interface, or missing return route on the DHCP server back to the client subnet.
2. **Router hands out its own IP address:** Missing `ip dhcp excluded-address` (Cisco) or pool range overlaps with the gateway IP (MikroTik).
3. **Host has a valid IP manually set, but ping to gateway returns Request Timed Out:** Check whether the MikroTik LAN interface is set to `arp=reply-only` without a matching entry in `/ip arp`.

---

## 7. Related Hands-on Lab

Put DHCP server pools, exclusions, DHCP client interfaces, and `ip helper-address` relay configuration into practice in [Lab 01: DHCP Server & Relay Agent Lab](/networking/03-network-services/labs/01-dhcp-and-relay-lab/).
