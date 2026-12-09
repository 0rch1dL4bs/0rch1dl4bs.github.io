---
title: "IP Addressing, Subnetting & CIDR"
linkTitle: "02. IP Addressing & Subnetting"
description: "IPv4 addressing, RFC 1918 private ranges, CIDR and VLSM subnetting with worked examples, ARP, gateway, DNS, and IPv6 basics."
weight: 2
category: "Networking Fundamentals"
tags: ["fundamentals", "ipv4", "ipv6", "subnetting", "cidr", "vlsm", "beginner"]
---

## 1. Overview

Every networked host requires a logical Layer 3 address to route packets beyond its local broadcast domain. This guide covers **IPv4 binary structure**, **private vs. public address ranges**, **CIDR & VLSM subnetting** with step-by-step calculations, the supporting mechanics of **ARP, Default Gateways, and DNS**, and **IPv6 addressing essentials**.

---

## 2. IPv4 Address Structure

An **IPv4 address** is a **32-bit** binary number divided into **four 8-bit octets** represented in dotted-decimal notation (each octet ranges from `0` to `255`), providing `2^32 = 4,294,967,296` total addresses.

Every IPv4 address consists of two parts separated by the **subnet mask** (or **CIDR prefix length**):
- **Network Portion**: Identifies the subnet (all `1` bits in the subnet mask).
- **Host Portion**: Identifies an individual interface within that subnet (all `0` bits in the subnet mask).

```text
  IPv4 Address :   192     .   168     .    10     .    25
  Binary       : 11000000  . 10101000  . 00001010  . 00011001
  Subnet Mask  : 11111111  . 11111111  . 11111111  . 00000000   (255.255.255.0 = /24)
                 |<--------- Network (24 bits) ------>|<Host>|
  Network ID   :   192     .   168     .    10     .     0      (Host bits = all 0s)
  Broadcast IP :   192     .   168     .    10     .   255      (Host bits = all 1s)
```

### Binary Positional Weights (Single Octet)

Memorizing the 8 bit weights makes mental subnetting effortless:

| Bit Position | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|--------------|---|---|---|---|---|---|---|---|
| **Power of 2** | `2^7` | `2^6` | `2^5` | `2^4` | `2^3` | `2^2` | `2^1` | `2^0` |
| **Decimal Value** | **128** | **64** | **32** | **16** | **8** | **4** | **2** | **1** |
| **Cumulative Mask** | `128` (`/25`) | `192` (`/26`) | `224` (`/27`) | `240` (`/28`) | `248` (`/29`) | `252` (`/30`) | `254` (`/31`) | `255` (`/32`) |

---

## 3. Public, Private (RFC 1918), and Special IPv4 Ranges

### 3.1 Public vs. Private IPv4 Addresses

- **Public IPv4 Addresses** are globally routable on the Internet and allocated by Regional Internet Registries (ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC) or assigned by an ISP.
- **Private IPv4 Addresses (RFC 1918)** are reserved for internal LANs and are **dropped by Internet backbone routers**. Hosts using RFC 1918 addresses require **NAT / PAT (Masquerade)** at the edge router to reach the Internet.

| RFC 1918 Block | Address Range | CIDR Prefix | Total Addresses | Legacy Class |
|----------------|---------------|-------------|-----------------|--------------|
| **10.0.0.0** | `10.0.0.0` – `10.255.255.255` | `10.0.0.0/8` | 16,777,216 | Class A |
| **172.16.0.0** | `172.16.0.0` – `172.31.255.255` | `172.16.0.0/12` | 1,048,576 | Class B |
| **192.168.0.0** | `192.168.0.0` – `192.168.255.255` | `192.168.0.0/16` | 65,536 | Class C |

> **Common Pitfall:** `192.186.0.1` or `172.32.1.1` are **public** IP addresses, NOT private. Double-check the exact boundaries (`172.16–172.31` and `192.168`).

### 3.2 Special-Purpose Reserved Ranges (RFC 6890 / RFC 5735)

| Range | Purpose |
|-------|---------|
| `0.0.0.0/8` | Unspecified / "This network" (`0.0.0.0/0` denotes the **default route**) |
| `100.64.0.0/10` | Carrier-Grade NAT (CGNAT / Shared Address Space, RFC 6598) |
| `127.0.0.0/8` | Loopback (`127.0.0.1` = localhost for testing the local TCP/IP stack) |
| `169.254.0.0/16` | Link-Local / APIPA (self-assigned when DHCP fails) |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | Documentation / TEST-NET-1, 2, 3 (RFC 5737) |
| `198.18.0.0/15` | Inter-network benchmark testing |
| `224.0.0.0/4` | IPv4 Multicast (`224.0.0.0` – `239.255.255.255`, e.g., OSPF `224.0.0.5`) |
| `240.0.0.0/4` | Reserved for future use |
| `255.255.255.255/32` | Limited local broadcast |

---

## 4. CIDR & Subnetting Reference

Modern networks use **CIDR (Classless Inter-Domain Routing)** instead of fixed classful boundaries. A prefix `/x` leaves `h = 32 - x` host bits:

- **Total IPs in subnet:** `2^(32 - x)`
- **Usable Host IPs:** `2^(32 - x) - 2` (subtracting the Network ID and Broadcast address)
- **Block Size (Increment):** `256 - interesting_octet_mask`

### Quick Subnetting Cheat Sheet (`/24` to `/32`)

| CIDR | Subnet Mask | Wildcard Mask | Total IPs | Usable Hosts | Common Use Case |
|:----:|-------------|---------------|:---------:|:------------:|-----------------|
| `/24` | `255.255.255.0` | `0.0.0.255` | 256 | 254 | Standard office / server VLAN |
| `/25` | `255.255.255.128` | `0.0.0.127` | 128 | 126 | Medium department subnet |
| `/26` | `255.255.255.192` | `0.0.0.63` | 64 | 62 | Small office / management VLAN |
| `/27` | `255.255.255.224` | `0.0.0.31` | 32 | 30 | DMZ / small server cluster |
| `/28` | `255.255.255.240` | `0.0.0.15` | 16 | 14 | Small public IP block |
| `/29` | `255.255.255.248` | `0.0.0.7` | 8 | 6 | ISP transit / firewall HA cluster |
| `/30` | `255.255.255.252` | `0.0.0.3` | 4 | 2 | Classic router-to-router P2P link |
| `/31` | `255.255.255.254` | `0.0.0.1` | 2 | 2* | RFC 3021 P2P router links (no broadcast) |
| `/32` | `255.255.255.255` | `0.0.0.0` | 1 | 1* | Host route, router Loopback / OSPF Router-ID |

*\*`/31` is reserved for point-to-point router links per RFC 3021; `/32` identifies a single host or loopback interface.*

### Worked Example 1: Finding Subnet Boundaries

**Question:** Given host IP `192.168.10.137/26`, determine its Network ID, First Usable Host, Last Usable Host, and Broadcast Address.

1. **Mask:** `/26` = `255.255.255.192` (the 4th octet is the interesting octet).
2. **Block Size:** `256 - 192 = 64`. Subnets increment by `64`: `.0`, `.64`, `.128`, `.192`.
3. **Locate `137`:** Falls in the `.128` block (`128` to `191`).
4. **Result:**
   - **Network ID:** `192.168.10.128/26`
   - **First Usable IP:** `192.168.10.129`
   - **Last Usable IP:** `192.168.10.190`
   - **Broadcast IP:** `192.168.10.191`

---

## 5. VLSM (Variable Length Subnet Mask) Design Walkthrough

**VLSM** allows you to carve a single parent network into subnets of different sizes so IP space is not wasted.

**Golden Rule of VLSM:** Always allocate subnets from **largest host requirement to smallest** to avoid overlapping ranges.

### Scenario

You are allocated `192.168.50.0/24` for a branch office with four segments:
- **Staff VLAN:** 100 hosts
- **Guest Wi-Fi VLAN:** 50 hosts
- **Server / DMZ VLAN:** 20 hosts
- **Core-to-Edge P2P Link:** 2 router interfaces

### Step-by-Step Allocation

1. **Staff VLAN (100 hosts):** Needs `2^7 - 2 = 126` hosts → `/25` (block size 128) → `192.168.50.0/25`.
2. **Guest Wi-Fi (50 hosts):** Needs `2^6 - 2 = 62` hosts → `/26` (block size 64) → starts right after `.127` → `192.168.50.128/26`.
3. **Server / DMZ (20 hosts):** Needs `2^5 - 2 = 30` hosts → `/27` (block size 32) → starts right after `.191` → `192.168.50.192/27`.
4. **P2P Router Link (2 hosts):** Needs `2^2 - 2 = 2` hosts → `/30` (block size 4) → starts right after `.223` → `192.168.50.224/30`.

### Final VLSM Addressing Table

| Segment | Required Hosts | Allocated Prefix | Subnet Mask | Network ID | Usable Host Range | Broadcast IP |
|---------|:--------------:|:----------------:|-------------|------------|-------------------|--------------|
| **Staff VLAN** | 100 | `/25` | `255.255.255.128` | `192.168.50.0` | `.1` – `.126` | `192.168.50.127` |
| **Guest Wi-Fi** | 50 | `/26` | `255.255.255.192` | `192.168.50.128` | `.129` – `.190` | `192.168.50.191` |
| **Server / DMZ** | 20 | `/27` | `255.255.255.224` | `192.168.50.192` | `.193` – `.222` | `192.168.50.223` |
| **P2P Uplink** | 2 | `/30` | `255.255.255.252` | `192.168.50.224` | `.225` – `.226` | `192.168.50.227` |
| *Unallocated* | — | — | — | `192.168.50.228` – `.255` | Available for future growth (28 IPs) | — |

---

## 6. How Hosts Communicate: ARP, Default Gateway & DNS

Configuring an IP address alone is not enough for end-to-end communication. Three foundational mechanisms work together on every packet flow:

### 6.1 Local vs. Remote Decision & Default Gateway

When `Host A` (`192.168.10.10/24`) sends a packet to a destination IP:
1. Host A applies its subnet mask (`255.255.255.0`) to both its own IP and the destination IP (bitwise AND).
2. **Same Subnet (Local):** Host A sends the frame **directly** to the destination host's MAC address.
3. **Different Subnet (Remote):** Host A cannot ARP for a remote host across a router boundary. Instead, it addresses the **Layer 2 Destination MAC** to its **Default Gateway** (`192.168.10.1`), while keeping the **Layer 3 Destination IP** set to the remote server.

### 6.2 Address Resolution Protocol (ARP)

**ARP** (EtherType `0x0806`) dynamically maps a known IPv4 address to an unknown Layer 2 MAC address within the local broadcast domain:

```text
  Host A (192.168.10.10)                              Gateway R1 (192.168.10.1)
  MAC: AA:AA:AA:AA:AA:AA                              MAC: BB:BB:BB:BB:BB:BB
         |                                                       |
         |--- 1. ARP Request (Broadcast FF:FF:FF:FF:FF:FF) ----->|
         |       "Who has 192.168.10.1? Tell 192.168.10.10"      |
         |                                                       |
         |<-- 2. ARP Reply (Unicast to AA:AA:AA:AA:AA:AA) -------|
         |       "192.168.10.1 is at BB:BB:BB:BB:BB:BB"          |
         |                                                       |
         |   [Host A caches 192.168.10.1 -> BB:BB:BB:BB:BB:BB]   |
```

> **ARP Security Note:** On MikroTik RouterOS, setting an interface to `arp=reply-only` combined with DHCP static leases (`add-arp=yes`) restricts Layer 2 access solely to IP/MAC pairs explicitly registered in the router's ARP table.

### 6.3 Role of DNS (Domain Name System)

**DNS** (UDP/TCP port `53`) translates human-readable FQDNs (e.g., `docs.orchidlabs.local`) into IPv4 (`A` record) or IPv6 (`AAAA` record) addresses before the TCP/UDP session begins.

**Diagnostic Rule of Thumb:**
- If `ping 1.1.1.1` **fails** → Layer 1/2/3 connectivity, default gateway, routing, or NAT problem.
- If `ping 1.1.1.1` **succeeds**, but `ping example.com` **fails** → **DNS** configuration or UDP/53 firewall issue.

---

## 7. IPv6 Addressing Essentials

To address IPv4 exhaustion and eliminate reliance on NAT, **IPv6** uses **128-bit** addresses (`3.4 × 10^38` addresses), written as **eight 16-bit hexadecimal groups** separated by colons.

### 7.1 Compression Rules (RFC 5952)

1. **Omit leading zeros** within each 16-bit group (`0db8` → `db8`, `0000` → `0`).
2. **Replace a single longest contiguous run** of all-zero groups with `::` (may be used **only once** per address).

```text
Full IPv6       : 2001:0db8:0000:0000:0000:0000:0001:00a0
Drop leading 0s : 2001:db8:0:0:0:0:1:a0
Zero compressed : 2001:db8::1:a0
```

### 7.2 Essential IPv6 Address Types

| Address Type | Prefix | IPv4 Equivalent | Scope & Purpose |
|--------------|--------|-----------------|-----------------|
| **Global Unicast (GUA)** | `2000::/3` | Public IPv4 | Globally routable on the IPv6 Internet (typical LAN subnet is always **`/64`**) |
| **Unique Local (ULA)** | `fc00::/7` (`fd00::/8`) | RFC 1918 Private | Internal private routing; not routed on the public Internet |
| **Link-Local (LLA)** | `fe80::/10` | `169.254.0.0/16` (mandatory) | Automatically configured on **every** IPv6 interface; used as next-hop gateway & for NDP |
| **Loopback** | `::1/128` | `127.0.0.1` | Localhost loopback |
| **Unspecified / Default** | `::/128` / `::/0` | `0.0.0.0` / `0.0.0.0/0` | Unspecified source / IPv6 default route |
| **Multicast** | `ff00::/8` | `224.0.0.0/4` | Replaces IPv4 Broadcast (e.g., `ff02::1` = All Nodes, `ff02::2` = All Routers) |
| **Documentation** | `2001:db8::/32` | TEST-NET | Reserved strictly for documentation and labs |

### 7.3 Key Differences from IPv4

- **No Broadcast & No ARP:** IPv6 eliminates broadcast flooding and replaces ARP with **NDP (Neighbor Discovery Protocol)** using **ICMPv6** multicast messages (Neighbor Solicitation / Neighbor Advertisement).
- **SLAAC (Stateless Address Autoconfiguration):** Routers advertise a `/64` prefix via ICMPv6 Router Advertisements (RA), allowing hosts to self-generate a global IPv6 address automatically without a stateful DHCPv6 server.
- **Standard Subnet Size (`/64`):** Every standard end-user LAN subnet uses a `/64` prefix (64-bit network prefix + 64-bit interface identifier).

---

## 8. Next Steps

Proceed to [03. Ethernet Switching, VLANs & Link Aggregation](/networking/01-fundamentals/03-ethernet-switching-and-vlans/) to learn how switches isolate broadcast domains with 802.1Q VLANs, prevent loops with RSTP, aggregate bandwidth with LACP/PAgP, and deploy on MikroTik and Cisco platforms.
