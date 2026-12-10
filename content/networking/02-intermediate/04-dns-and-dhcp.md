---
title: "DNS and DHCP"
linkTitle: "04. DNS & DHCP"
weight: 40
description: "Master the DHCP DORA lease lifecycle, DHCP Relay (ip helper-address), Cisco DHCP Snooping, DNS hierarchy, essential record types, and dig diagnostics."
level: "Intermediate"
tags: ["networking", "intermediate", "dhcp", "dns", "dig", "cisco", "network-services"]
---

## Introduction

### What You Will Learn
- How **DHCP (Dynamic Host Configuration Protocol)** automatically configures endpoints via the **DORA** handshake and lease renewal timers.
- How **DHCP Relay Agents (`ip helper-address`)** forward broadcast requests across Layer 3 routers, and how **Cisco DHCP Snooping** stops rogue DHCP servers (including the Option 82 caveat).
- How the global **DNS (Domain Name System)** hierarchy resolves human-readable domain names into IP addresses.
- Essential DNS record types (`A`, `AAAA`, `CNAME`, `MX`, `PTR`, `TXT`) and live troubleshooting with `dig`.

### Why It Matters
DHCP and DNS are the two silent workhorses behind almost every connection. When DHCP fails, endpoints fall back to unusable APIPA (`169.254.x.x`) addresses; when DNS fails, users report "the internet is down" even when Layer 3 routing is completely healthy.

### Prerequisites
- [01. Routing Fundamentals](/networking/02-intermediate/01-routing-fundamentals/)

---

## Fundamentals

### DHCP: Automatic IP Configuration (RFC 2131)
Instead of manually typing an IP address, subnet mask, default gateway, and DNS server onto every laptop and smartphone, **DHCP** leases them dynamically over **UDP ports 67 (server) and 68 (client)**.

The initial lease negotiation follows four steps remembered as **DORA**:

```mermaid
sequenceDiagram
    participant C as DHCP Client (UDP/68)
    participant S as DHCP Server (UDP/67)

    C->>S: 1. DHCPDISCOVER (Broadcast 255.255.255.255)
    S->>C: 2. DHCPOFFER (Proposed IP, Mask, Gateway, DNS, Lease Time)
    C->>S: 3. DHCPREQUEST (Broadcast accepting the offered IP)
    S->>C: 4. DHCPACK (Lease finalized and bound to client MAC)
```

- **Lease Renewal (`T1` = 50% of lease time):** The client sends a **unicast** `DHCPREQUEST` to the original DHCP server to extend its lease silently.
- **Rebinding (`T2` = 87.5% of lease time):** If the original server did not respond by `T2`, the client broadcasts `DHCPREQUEST` to any available DHCP server before the lease expires.

### DNS: The Internet's Distributed Directory (RFC 1034 / RFC 1035)
**DNS** translates domain names (such as `www.example.com`) into IPv4/IPv6 addresses and service metadata over **UDP/53** (standard queries) and **TCP/53** (zone transfers and large DNSSEC/truncated responses).

DNS is organized as an inverted tree:
1. **Root Servers (`.`):** 13 logical root server identities (`a.root-servers.net`–`m.root-servers.net`) that know where every Top-Level Domain lives.
2. **TLD (Top-Level Domain) Servers:** Manage extensions such as `.com`, `.org`, `.net`, `.id`, and `.gov`.
3. **Authoritative Name Servers:** Hold the actual DNS zone records for a specific domain (e.g., `example.com`).
4. **Recursive Resolver:** Your local ISP, corporate DNS, or public resolver (`1.1.1.1`, `9.9.9.9`) that performs iterative lookups on your behalf and caches results for the record's **TTL (Time to Live)**.

---

## Core Concepts

### DHCP Relay (`ip helper-address`) and Security (DHCP Snooping)

Because `DHCPDISCOVER` is a Layer 2/Layer 3 broadcast (`255.255.255.255`), routers drop it by default. To serve multiple VLANs from one centralized DHCP server, configure a **DHCP Relay Agent** on the client-facing router interface:
- The relay catches the client's broadcast, populates the **`giaddr` (Gateway IP Address)** field with the receiving interface's IP, and forwards a **unicast** packet to the centralized DHCP server.
- The DHCP server inspects `giaddr` to pick the matching subnet pool and unicasts `DHCPOFFER` back to the relay, which delivers it to the client.

#### Preventing Rogue DHCP Servers with DHCP Snooping
If an attacker (or a misconfigured consumer Wi-Fi router) plugs into an office wall jack, it can answer `DHCPDISCOVER` requests with a malicious default gateway and intercept all user traffic (Man-in-the-Middle). **Cisco DHCP Snooping** solves this on Layer 2 switches:
- **Trusted Ports** (uplink to the real DHCP server/router): Allowed to send `DHCPOFFER` and `DHCPACK`.
- **Untrusted Ports** (all user access ports by default): **Drop** any server-side DHCP messages (`OFFER`/`ACK`), permitting only client messages (`DISCOVER`/`REQUEST`).
- **Critical Option 82 Caveat:** On Cisco Catalyst switches, enabling DHCP snooping turns on **Option 82 (Relay Agent Information)** insertion by default—setting `giaddr = 0.0.0.0` while adding Option 82. Many routers and upstream Cisco IOS DHCP servers **drop** packets that carry Option 82 with a zero `giaddr` unless explicitly trusted. In standard enterprise access switches where Option 82 is not required by the DHCP server, disable it with **`no ip dhcp snooping information option`**.

### Essential DNS Record Types

| Record Type | Full Name | Purpose | Example |
| :---: | :--- | :--- | :--- |
| **`A`** | Address (IPv4) | Maps a hostname to a 32-bit IPv4 address | `web.example.com. → 93.184.216.34` |
| **`AAAA`** | Quad-A (IPv6) | Maps a hostname to a 128-bit IPv6 address | `web.example.com. → 2606:2800:220:1::` |
| **`CNAME`** | Canonical Name | Creates an alias pointing one hostname to another canonical hostname | `www.example.com. → example.com.` |
| **`MX`** | Mail Exchanger | Identifies mail servers accepting email for the domain (with priority; lower wins) | `10 mail1.example.com.` |
| **`PTR`** | Pointer | Reverse DNS lookup mapping an IP address back to a hostname (`in-addr.arpa`) | `34.216.184.93.in-addr.arpa. → example.com.` |
| **`TXT`** | Text | Stores arbitrary verification and email-security strings (`SPF`, `DKIM`, `DMARC`) | `"v=spf1 include:_spf.example.com ~all"` |

---

## Practical Examples

### 1. Cisco IOS: DHCP Server Pool & Relay Agent
```cisco
! On centralized DHCP_SERVER (192.0.2.1):
DHCP_SERVER(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.50
DHCP_SERVER(config)# ip dhcp pool OFFICE_LAN
DHCP_SERVER(dhcp-config)# network 192.168.10.0 255.255.255.0
DHCP_SERVER(dhcp-config)# default-router 192.168.10.1
DHCP_SERVER(dhcp-config)# dns-server 1.1.1.1 9.9.9.9
DHCP_SERVER(dhcp-config)# lease 1
DHCP_SERVER(dhcp-config)# end

! On client-facing Router R2 (DHCP Relay):
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip address 192.168.10.1 255.255.255.0
R2(config-if)# ip helper-address 192.0.2.1
R2(config-if)# end
```

### 2. Cisco IOS: Hardening Access Switches with DHCP Snooping
```cisco
SW1(config)# ip dhcp snooping
SW1(config)# ip dhcp snooping vlan 10,20
! Disable Option 82 insertion unless upstream DHCP relay/server explicitly expects it
SW1(config)# no ip dhcp snooping information option

! Mark ONLY the uplink toward the legitimate DHCP server/router as trusted
SW1(config)# interface GigabitEthernet0/24
SW1(config-if)# ip dhcp snooping trust

! Rate-limit DHCP packets on untrusted client ports to prevent starvation attacks
SW1(config)# interface range GigabitEthernet0/1 - 20
SW1(config-if-range)# ip dhcp snooping limit rate 15
SW1(config-if-range)# end
```

Verify active bindings on the switch:
```cisco
SW1# show ip dhcp snooping binding
```

### 3. Inspecting DNS Records Live with `dig`
`dig` (Domain Information Groper) is the standard cross-platform tool for querying DNS directly and inspecting TTLs, flags, and authoritative answers:

```bash
# Query IPv4 (A) and IPv6 (AAAA) records
dig example.com A +short
dig example.com AAAA +short

# Query Mail Exchanger (MX) and SPF/TXT records against a specific resolver (1.1.1.1)
dig @1.1.1.1 example.com MX +noall +answer
dig @1.1.1.1 example.com TXT +noall +answer

# Reverse DNS lookup (PTR record)
dig -x 1.1.1.1 +short

# Trace the full resolution chain from Root → TLD → Authoritative server
dig +trace example.com
```

---

## Knowledge Check

1. **In a relayed DHCP request across a router, how does the centralized DHCP server know which IP subnet pool to lease an address from?**
<details>
<summary>Show Answer</summary>
The DHCP relay router writes its own client-facing interface IP into the packet's <strong><code>giaddr</code> (Gateway IP Address)</strong> field before forwarding the unicast request. The DHCP server matches <code>giaddr</code> against its configured pools.
</details>

2. **Why can enabling `ip dhcp snooping` on a Cisco access switch break legitimate DHCP leases if you forget `no ip dhcp snooping information option`?**
<details>
<summary>Show Answer</summary>
By default, Cisco DHCP Snooping inserts <strong>Option 82</strong> while leaving <code>giaddr</code> set to <code>0.0.0.0</code>. Upstream routers and Cisco IOS DHCP servers treat a non-relayed packet carrying Option 82 as untrusted and drop it unless Option 82 is disabled on the switch or explicitly trusted upstream.
</details>

3. **Which DNS record type maps an IPv4 address back to a hostname, and which `dig` flag queries it automatically?**
<details>
<summary>Show Answer</summary>
A <strong><code>PTR</code> (Pointer)</strong> record provides reverse DNS resolution, queried cleanly with <code>dig -x &lt;ip-address&gt;</code>.
</details>

---

## Further Reading

- [RFC 2131 — Dynamic Host Configuration Protocol (DHCP)](https://datatracker.ietf.org/doc/html/rfc2131)
- [RFC 1035 — Domain Names: Implementation and Specification](https://datatracker.ietf.org/doc/html/rfc1035)
- [Cisco — Configuring DHCP Snooping](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-9/configuration_guide/sec/b_179_sec_9200_cg/configuring_dhcp_snooping.html)
- **Hands-On Practice:** [Lab 03: DHCP Server & Relay Agent](/networking/03-labs/03-dhcp-and-relay-lab/)
- **Next Module:** [05. Firewall Fundamentals](/networking/02-intermediate/05-firewall-fundamentals/)
