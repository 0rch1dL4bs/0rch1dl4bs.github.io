---
title: "Subnetting and CIDR"
linkTitle: "04. Subnetting"
weight: 40
description: "Master CIDR notation, subnet masks, block-size calculations, worked step-by-step /24, /26, /28, and /30 examples, and an introduction to VLSM."
level: "Beginner"
tags: ["networking", "beginner", "subnetting", "cidr", "vlsm", "ipv4"]
---

## Introduction

### What You Will Learn
- How subnet masks and **CIDR** (Classless Inter-Domain Routing) prefixes split an IPv4 address into network and host portions.
- How to calculate the **network address**, **broadcast address**, **first/last usable host**, and **usable host count** for any prefix.
- Step-by-step worked calculations for `/24`, `/26`, `/28`, and `/30` subnets.
- How **VLSM** (Variable Length Subnet Masking) allocates right-sized subnets without wasting IPv4 space.

### Why It Matters
Subnetting is one of the most practical skills in IT and networking. Cloud VPCs, Kubernetes pods, office VLANs, VPN tunnels, and firewall rules all rely on accurate CIDR boundaries. A single miscalculated prefix can accidentally overlap two networks or expose a wider range of hosts than intended in an access rule.

### Prerequisites
- [03. IPv4 and IPv6 Fundamentals](/networking/01-fundamentals/03-ipv4-and-ipv6-fundamentals/) (especially 8-bit binary values: 128, 64, 32, 16, 8, 4, 2, 1)

---

## Fundamentals

An IPv4 address on its own (`192.168.10.150`) does not tell a computer where the network portion ends and the host portion begins. That boundary is defined by a **32-bit subnet mask** (or its shorthand **CIDR prefix length**, written `/n`, introduced in RFC 4632):

- Every **`1` bit** in the subnet mask identifies the **network prefix**.
- Every **`0` bit** in the subnet mask identifies the **host portion**.

For example, `/26` means twenty-six consecutive `1` bits followed by six `0` bits:
```text
Binary Mask:  11111111.11111111.11111111.11000000
Decimal Mask: 255     .255     .255     .192
```

### Three Formulas Every Engineer Needs
Let $n$ be the CIDR prefix length (network bits) and $h = 32 - n$ be the number of host bits:
1. **Total Addresses in Subnet:** $2^h$
2. **Usable Host Addresses:** $2^h - 2$ (subtracting the **Network ID**—all host bits `0`—and the **Broadcast Address**—all host bits `1`)
3. **Block Size (Increment) in the Interesting Octet:** $256 - (\text{mask value in that octet})$

---

## Core Concepts

### Quick Reference Table (`/24` through `/30`)

| CIDR | Subnet Mask | Host Bits ($h$) | Block Size | Total IPs ($2^h$) | Usable Hosts ($2^h - 2$) | Typical Use Case |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `/24` | `255.255.255.0` | 8 | 256 (1 whole `/24`) | 256 | **254** | Standard office or lab VLAN |
| `/25` | `255.255.255.128` | 7 | 128 | 128 | **126** | Medium department VLAN |
| `/26` | `255.255.255.192` | 6 | 64 | 64 | **62** | Small office or Wi-Fi floor |
| `/27` | `255.255.255.224` | 5 | 32 | 32 | **30** | Small server or DMZ segment |
| `/28` | `255.255.255.240` | 4 | 16 | 16 | **14** | Dedicated management or small DMZ |
| `/29` | `255.255.255.248` | 3 | 8 | 8 | **6** | ISP public IP block for edge devices |
| `/30` | `255.255.255.252` | 2 | 4 | 4 | **2** | Point-to-point router transit link |

> **Note:** For router-to-router links, RFC 3021 also allows `/31` prefixes (2 total addresses, 0 broadcast) on modern equipment, though `/30` remains universal across beginner and enterprise labs.

### Worked Step-by-Step Examples

#### Example 1: `/24` — `192.168.10.42/24`
1. **Mask:** `255.255.255.0` ($h = 32 - 24 = 8$ host bits)
2. **Usable Hosts:** $2^8 - 2 = 256 - 2 = 254$
3. **Network Address:** `192.168.10.0` (all 8 host bits set to `0`)
4. **Broadcast Address:** `192.168.10.255` (all 8 host bits set to `1`)
5. **Usable Host Range:** `192.168.10.1` – `192.168.10.254`

#### Example 2: `/26` — `192.168.10.150/26`
1. **Mask:** `255.255.255.192` ($h = 32 - 26 = 6$ host bits)
2. **Block Size:** $256 - 192 = 64$ in the 4th octet.
   Valid network boundaries are multiples of 64: **`0`, `64`, `128`, `192`**.
3. **Locate `150`:** `150` falls between `128` and `192`.
4. **Network Address:** `192.168.10.128`
5. **Broadcast Address:** Next subnet minus 1 → $192 - 1 = 191$ → **`192.168.10.191`**
6. **Usable Host Range:** **`192.168.10.129` – `192.168.10.190`** ($2^6 - 2 = 62$ hosts)

#### Example 3: `/28` — `10.20.30.55/28`
1. **Mask:** `255.255.255.240` ($h = 32 - 28 = 4$ host bits)
2. **Block Size:** $256 - 240 = 16$ in the 4th octet.
   Multiples of 16: `0`, `16`, `32`, **`48`**, `64`, …
3. **Locate `55`:** `55` falls between `48` and `64`.
4. **Network Address:** **`10.20.30.48`**
5. **Broadcast Address:** $64 - 1 = 63$ → **`10.20.30.63`**
6. **Usable Host Range:** **`10.20.30.49` – `10.20.30.62`** ($2^4 - 2 = 14$ hosts)

#### Example 4: `/30` — `172.16.1.14/30`
1. **Mask:** `255.255.255.252` ($h = 32 - 30 = 2$ host bits)
2. **Block Size:** $256 - 252 = 4$ in the 4th octet.
   Multiples of 4: `0`, `4`, `8`, **`12`**, `16`, …
3. **Locate `14`:** `14` falls between `12` and `16`.
4. **Network Address:** **`172.16.1.12`**
5. **Broadcast Address:** $16 - 1 = 15$ → **`172.16.1.15`**
6. **Usable Host Range:** **`172.16.1.13` – `172.16.1.14`** ($2^2 - 2 = 2$ hosts; `.14` is the second usable host)

### Introduction to VLSM (Variable Length Subnet Masking)

Instead of dividing a `192.168.50.0/24` block into equal-sized subnets—which wastes dozens of addresses on small point-to-point router links—**VLSM** lets you carve different prefix lengths from the same parent block. Always allocate from **largest requirement to smallest requirement** so every subnet starts on a clean multiple of its block size:

```mermaid
flowchart LR
    PARENT["Parent Block<br/>192.168.50.0/24 (256 IPs)"]
    S1["Office LAN (50 hosts)<br/>192.168.50.0/26<br/>.0–.63 (62 usable)"]
    S2["Server VLAN (12 hosts)<br/>192.168.50.64/28<br/>.64–.79 (14 usable)"]
    S3["WAN Link (2 hosts)<br/>192.168.50.80/30<br/>.80–.83 (2 usable)"]
    FREE["Unallocated Space<br/>.84–.255 (172 IPs free)"]

    PARENT --> S1
    PARENT --> S2
    PARENT --> S3
    PARENT --> FREE
```

| Segment | Needed Hosts | Chosen Prefix | Network / CIDR | Usable Range | Broadcast |
| :--- | :---: | :---: | :--- | :--- | :--- |
| Office LAN | 50 | `/26` (62 usable) | `192.168.50.0/26` | `.1` – `.62` | `.63` |
| Server VLAN | 12 | `/28` (14 usable) | `192.168.50.64/28` | `.65` – `.78` | `.79` |
| Router Link | 2 | `/30` (2 usable) | `192.168.50.80/30` | `.81` – `.82` | `.83` |

---

## Practical Examples

### Verify Your Hand Calculations with Python's `ipaddress` Module

Never guess in production—after calculating by hand, verify any CIDR block in one command:

```bash
python3 -c '
import ipaddress
net = ipaddress.IPv4Interface("192.168.10.150/26").network
hosts = list(net.hosts())
print("Network:  ", net.network_address)
print("Netmask:  ", net.netmask)
print("First:    ", hosts[0])
print("Last:     ", hosts[-1])
print("Broadcast:", net.broadcast_address)
print("Usable:   ", len(hosts))
'
```

Expected output:
```text
Network:   192.168.10.128
Netmask:   255.255.255.192
First:     192.168.10.129
Last:      192.168.10.190
Broadcast: 192.168.10.191
Usable:    62
```

### Checking Overlap Between Two Candidate Subnets
```bash
python3 -c '
import ipaddress
a = ipaddress.IPv4Network("192.168.50.0/26")
b = ipaddress.IPv4Network("192.168.50.64/28")
print("Overlaps?", a.overlaps(b))
'
```
Output: `Overlaps? False`.

---

## Knowledge Check

1. **What are the network address, broadcast address, and usable host range for `192.168.20.200/26`?**
<details>
<summary>Show Answer</summary>
A <code>/26</code> mask (<code>255.255.255.192</code>) has a block size of 64 (<code>0, 64, 128, 192</code>). Because 200 falls in the <code>192–255</code> block:
<ul>
<li><strong>Network:</strong> <code>192.168.20.192</code></li>
<li><strong>Usable Hosts:</strong> <code>192.168.20.193</code> – <code>192.168.20.254</code> (62 hosts)</li>
<li><strong>Broadcast:</strong> <code>192.168.20.255</code></li>
</ul>
</details>

2. **You need a subnet that supports at least 25 usable hosts with minimal wasted addresses. Which CIDR prefix should you choose, and how many usable hosts does it provide?**
<details>
<summary>Show Answer</summary>
Choose <strong><code>/27</code></strong> (<code>255.255.255.224</code>). It has 5 host bits, providing <code>2^5 - 2 = 30</code> usable host addresses (a <code>/28</code> only provides 14).
</details>

3. **Can `10.0.1.8/30` be assigned to a router's interface as a host IP?**
<details>
<summary>Show Answer</summary>
<strong>No.</strong> With a block size of 4 (<code>0, 4, 8, 12</code>), <code>10.0.1.8</code> is the <strong>network address</strong> of <code>10.0.1.8/30</code>. Valid host IPs for that subnet are <code>10.0.1.9</code> and <code>10.0.1.10</code>, with broadcast <code>10.0.1.11</code>.
</details>

4. **Why should VLSM subnets always be allocated from largest to smallest?**
<details>
<summary>Show Answer</summary>
Larger subnets require stricter binary alignment (larger block-size boundaries, such as multiples of 64 or 128). Allocating largest first guarantees clean, contiguous alignment with no wasted gaps or accidental overlaps.
</details>

---

## Further Reading

- [RFC 4632 — Classless Inter-Domain Routing (CIDR): The Internet Address Assignment and Aggregation Plan](https://datatracker.ietf.org/doc/html/rfc4632)
- [RFC 3021 — Using 31-Bit Prefixes on IPv4 Point-to-Point Links](https://datatracker.ietf.org/doc/html/rfc3021)
- [Cisco — IP Addressing and Subnetting for New Users](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)
- **Next Module:** [05. Ethernet and Switching](/networking/01-fundamentals/05-ethernet-and-switching/)
