---
title: "IPv4 and IPv6 Fundamentals"
linkTitle: "03. IPv4 & IPv6"
weight: 30
description: "Learn binary-to-decimal conversion, IPv4 structure, RFC 1918 private vs. public addresses, loopback and APIPA, and IPv6 128-bit notation and compression rules."
level: "Beginner"
tags: ["networking", "beginner", "ipv4", "ipv6", "binary", "rfc1918"]
---

## Introduction

### What You Will Learn
- How computers represent IP addresses in binary and how to convert 8-bit octets between binary and decimal.
- The structure of 32-bit **IPv4** addresses, including public vs. RFC 1918 private ranges, loopback, and APIPA.
- Why **IPv6** was created, how 128-bit hexadecimal addresses are written, and the two official IPv6 compression rules.

### Why It Matters
Every routing decision, firewall policy, DNS record, and subnet design rests on IP addressing. Understanding binary bit values makes subnetting effortless, and understanding both IPv4 and IPv6 prepares you for modern dual-stack enterprise and cloud networks.

### Prerequisites
- [02. OSI and TCP/IP Models](/networking/01-fundamentals/02-osi-and-tcpip-models/)

---

## Fundamentals

An **IP (Internet Protocol) address** is a logical Layer 3 identifier assigned to a network interface. Unlike a MAC address—which identifies a network card on a single local link—an IP address is **hierarchical**: the first part identifies the **network**, and the remaining part identifies the **host** inside that network.

### Binary and Decimal Basics

Computers process IP addresses strictly in binary (`0`s and `1`s). An IPv4 address is **32 bits** long, split into four 8-bit groups called **octets**. Each bit position inside an octet represents a power of 2:

| Bit Position | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Decimal Value** | **128** | **64** | **32** | **16** | **8** | **4** | **2** | **1** |

- Minimum value of an octet: `00000000` = `0`
- Maximum value of an octet: `11111111` = `128 + 64 + 32 + 16 + 8 + 4 + 2 + 1` = `255`

#### Worked Conversion Example: `192.168.10.25`
- `192` = `128 + 64` → `11000000`
- `168` = `128 + 32 + 8` → `10101000`
- `10` = `8 + 2` → `00001010`
- `25` = `16 + 8 + 1` → `00011001`

Full 32-bit binary representation: `11000000.10101000.00001010.00011001`.

---

## Core Concepts

### IPv4 Address Structure and Special Ranges

Because 32 bits yield $2^{32} = 4,294,967,296$ total IPv4 addresses—far fewer than the number of connected devices worldwide—IETF standards split IPv4 space into **public (globally routable)** addresses and **special-purpose / private** ranges.

```mermaid
flowchart TD
    IPV4["IPv4 Address Space (32-bit · ~4.29 Billion)"]
    PUB["Public Globally Routable IPs<br/>Assigned by RIRs (ARIN, RIPE, APNIC, etc.)"]
    PRIV["RFC 1918 Private IPs<br/>10.0.0.0/8 · 172.16.0.0/12 · 192.168.0.0/16"]
    SPEC["Special-Use Ranges<br/>Loopback 127.0.0.0/8 · APIPA 169.254.0.0/16<br/>CGNAT 100.64.0.0/10 · Docs TEST-NET"]

    IPV4 --> PUB
    IPV4 --> PRIV
    IPV4 --> SPEC
```

| Range | CIDR | Standard | Purpose |
| :--- | :--- | :--- | :--- |
| `10.0.0.0` – `10.255.255.255` | `10.0.0.0/8` | RFC 1918 | Private enterprise networks (~16.7 million addresses) |
| `172.16.0.0` – `172.31.255.255` | `172.16.0.0/12` | RFC 1918 | Private medium/large networks (~1 million addresses) |
| `192.168.0.0` – `192.168.255.255` | `192.168.0.0/16` | RFC 1918 | Private home and small-office LANs (65,536 addresses) |
| `127.0.0.0` – `127.255.255.255` | `127.0.0.0/8` | RFC 1122 | **Loopback** (`127.0.0.1` tests the host's own TCP/IP stack) |
| `169.254.0.0` – `169.254.255.255` | `169.254.0.0/16` | RFC 3927 | **APIPA / Link-Local** (auto-assigned when DHCP fails) |
| `100.64.0.0` – `100.127.255.255` | `100.64.0.0/10` | RFC 6598 | Carrier-Grade NAT (ISP shared address space) |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | `/24` each | RFC 5737 | Documentation & lab examples (`TEST-NET-1/2/3`) |

> **Important:** Private RFC 1918 addresses are **not routed on the public internet**. Internal hosts reach the internet by translating private IPs to a public IP via **NAT** (covered in [Part 2: NAT](/networking/02-intermediate/03-nat/)).

### IPv6 Structure (128-Bit Addressing)

**IPv6** (RFC 8200) solves IPv4 exhaustion permanently with **128-bit addresses** ($2^{128} \approx 3.4 \times 10^{38}$ addresses). Because writing 128 binary bits is impractical, IPv6 uses **8 groups (hextets) of 4 hexadecimal digits** separated by colons (`:`). Each hex digit represents 4 bits (`0`–`9`, `a`–`f`).

Full uncompressed example:
```text
2001:0db8:0000:0000:0000:0000:0000:0001
```

#### Two Official IPv6 Compression Rules (RFC 5952)
1. **Omit Leading Zeros** in every 16-bit group (`0db8` → `db8`, `0000` → `0`, `0001` → `1`). Never drop trailing zeros (`0100` becomes `100`, not `1`).
2. **Compress One Longest Run of All-Zero Groups with `::`:** Replace the longest consecutive sequence of two or more `:0:` groups with a double colon (`::`). You may use `::` **only once** per address; otherwise, the address becomes ambiguous.

Applying both rules to `2001:0db8:0000:0000:0000:0000:0000:0001`:
1. Drop leading zeros: `2001:db8:0:0:0:0:0:1`
2. Collapse the consecutive zero groups: **`2001:db8::1`**

#### Key IPv6 Address Types

| Type | Prefix | IPv4 Equivalent | Scope / Usage |
| :--- | :--- | :--- | :--- |
| **Global Unicast (GUA)** | `2000::/3` | Public IPv4 | Globally routable on the internet (e.g., `2001:db8::/32` for docs) |
| **Unique Local (ULA)** | `fc00::/7` (`fd00::/8`) | RFC 1918 Private | Private internal routing; not routed on the public internet |
| **Link-Local** | `fe80::/10` | APIPA (`169.254/16`) | Mandatory on every IPv6 interface; used for Neighbor Discovery & gateways |
| **Loopback** | `::1/128` | `127.0.0.1/8` | Local host self-testing |
| **Multicast** | `ff00::/8` | `224.0.0.0/4` | One-to-many delivery (IPv6 has **no broadcast** addresses!) |

---

## Practical Examples

### 1. View Both IPv4 and IPv6 Addresses on Linux
```bash
ip address show
```
Look for `inet` (IPv4) and `inet6` (IPv6):
```text
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500
    link/ether 52:54:00:1a:2b:3c brd ff:ff:ff:ff:ff:ff
    inet 192.168.10.25/24 brd 192.168.10.255 scope global dynamic eth0
    inet6 2001:db8:10::25/64 scope global
    inet6 fe80::5054:ff:fe1a:2b3c/64 scope link
```
Notice that `eth0` holds both a Global Unicast IPv6 address (`scope global`) and an automatic Link-Local address (`fe80::.../64`, `scope link`).

### 2. Test Loopback on IPv4 and IPv6
```bash
ping -c 2 127.0.0.1
ping -6 -c 2 ::1
```

### 3. Quick Binary & Compression Check Using Python
```bash
python3 -c 'import ipaddress; print(ipaddress.IPv6Address("2001:0db8:0000:0000:0042:0000:0000:0001"))'
```
Output:
```text
2001:db8::42:0:0:1
```
Notice how RFC 5952 chooses the **leftmost** tied longest run of zeros (`0:0`) for `::` while leaving the second run compressed only by leading-zero removal (`0:0`).

---

## Knowledge Check

1. **Convert the decimal IPv4 octet `212` into 8-bit binary.**
<details>
<summary>Show Answer</summary>
<code>212 = 128 + 64 + 16 + 4</code> → <strong><code>11010100</code></strong> (128+64=192; +16=208; +4=212).
</details>

2. **A workstation on an office LAN shows an IPv4 address of `169.254.48.19` and cannot reach the internet. What does this address indicate?**
<details>
<summary>Show Answer</summary>
<code>169.254.0.0/16</code> is <strong>APIPA (Automatic Private IP Addressing / link-local)</strong>. The workstation failed to obtain a lease from a DHCP server and self-assigned a link-local IP.
</details>

3. **Compress the IPv6 address `fe80:0000:0000:0000:020c:29ff:fe4a:00b0` using RFC 5952 rules.**
<details>
<summary>Show Answer</summary>
<strong><code>fe80::20c:29ff:fe4a:b0</code></strong> — the three consecutive <code>0000</code> groups collapse to <code>::</code>, and leading zeros are stripped from <code>020c</code> and <code>00b0</code> (keeping the trailing zero in <code>b0</code>).
</details>

4. **Why is `2001:db8::1::2` an invalid IPv6 address?**
<details>
<summary>Show Answer</summary>
The <code>::</code> shorthand may appear <strong>at most once</strong> in an IPv6 address. Using it twice makes it impossible to know how many all-zero 16-bit groups belong in each gap.
</details>

---

## Further Reading

- [RFC 1918 — Address Allocation for Private Internets](https://datatracker.ietf.org/doc/html/rfc1918)
- [RFC 5952 — A Recommendation for IPv6 Address Text Representation](https://datatracker.ietf.org/doc/html/rfc5952)
- [RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification](https://datatracker.ietf.org/doc/html/rfc8200)
- **Next Module:** [04. Subnetting & CIDR](/networking/01-fundamentals/04-subnetting/)
