---
title: "Network Address Translation (NAT)"
linkTitle: "03. NAT & PAT"
weight: 30
description: "Understand why NAT exists, Static NAT, Dynamic NAT, PAT (Overload / Masquerade), Inside/Outside Local and Global terms, and Cisco IOS / RouterOS v7 examples."
level: "Intermediate"
tags: ["networking", "intermediate", "nat", "pat", "masquerade", "cisco", "mikrotik"]
---

## Introduction

### What You Will Learn
- Why **Network Address Translation (NAT)** was introduced to extend IPv4 longevity alongside RFC 1918 private addressing.
- The three NAT types: **Static NAT**, **Dynamic NAT**, and **PAT (Port Address Translation / Overload / Masquerade)**.
- How to read **Inside Local**, **Inside Global**, **Outside Local**, and **Outside Global** addresses accurately.
- How to configure Static NAT and PAT on **Cisco IOS** and `masquerade` / `dst-nat` on **MikroTik RouterOS v7**.

### Why It Matters
Almost every home, branch office, and corporate IPv4 network sits behind NAT. Understanding how edge routers rewrite IP headers and TCP/UDP ports is essential for exposing internal services safely, diagnosing broken return traffic, and reading firewall logs.

### Prerequisites
- [03. IPv4 and IPv6 Fundamentals](/networking/01-fundamentals/03-ipv4-and-ipv6-fundamentals/)
- [01. Routing Fundamentals](/networking/02-intermediate/01-routing-fundamentals/)

---

## Fundamentals

Private IPv4 ranges (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) allow millions of organizations to reuse the exact same internal subnets—but ISPs drop RFC 1918 packets on the public internet.

**NAT (RFC 3022)** bridges that gap at the network edge:
1. When an internal host sends a packet toward the internet, the NAT router **rewrites the private Source IP** to a routable public IP (and, with PAT, tracks or rewrites the Source Port) and stores that mapping in its **NAT translation table**.
2. When the remote server replies to the public IP, the NAT router looks up the active mapping, **restores the private Destination IP (and port)**, and forwards the reply to the internal host.

> **Security Clarification:** NAT is an **address-conservation mechanism, not a firewall**. Although stateful NAT hides private topology and blocks unsolicited inbound connections by default, true access control still requires explicit firewall rules.

---

## Core Concepts

### The Four NAT Address Terms

Cisco and industry exams classify every address in a NAT translation table along two axes: **Inside vs. Outside** (whose host is it?) and **Local vs. Global** (where is it being viewed from?).

| Term | Meaning | Example (PC1 → Web Server) |
| :--- | :--- | :--- |
| **Inside Local** | Private IP assigned to an internal host as seen **inside** the LAN | `10.1.1.101` |
| **Inside Global** | Public IP representing that internal host as seen **outside** on the internet | `203.0.113.10` |
| **Outside Local** | IP of an external host as seen from inside the LAN (usually identical to Outside Global) | `93.184.216.34` |
| **Outside Global** | Real public IP of the external host on the internet | `93.184.216.34` |

### Static NAT vs. Dynamic NAT vs. PAT (Overload)

| NAT Type | Mapping Ratio | How It Works | Common Use Case |
| :--- | :---: | :--- | :--- |
| **Static NAT** | **1 : 1** (fixed) | Permanently maps one private IP to one dedicated public IP | Public-facing servers (web/mail/DMZ hosts) needing consistent inbound access |
| **Dynamic NAT** | **1 : 1** (pooled) | Leases a public IP from a pool to an internal host on a first-come basis; fails if the pool runs dry | Legacy scenarios where dedicated public IPs are pooled among hosts |
| **PAT (NAT Overload / Masquerade)** | **Many : 1** | Maps hundreds or thousands of private hosts onto **one** public IP using unique Layer 4 TCP/UDP source ports | Standard internet access for homes, offices, and enterprise egress gateways |

### How PAT Multiplexes Multiple Internal Hosts

```mermaid
sequenceDiagram
    participant PC1 as PC1 (10.1.1.101)
    participant PC2 as PC2 (10.1.1.102)
    participant R1 as Edge NAT Router<br/>WAN IP: 203.0.113.10
    participant WEB as Web Server (93.184.216.34:443)

    PC1->>R1: Src 10.1.1.101:51000 → Dst 93.184.216.34:443
    Note over R1: PAT Table Entry 1:<br/>203.0.113.10:51000 ↔ 10.1.1.101:51000
    R1->>WEB: Src 203.0.113.10:51000 → Dst 93.184.216.34:443

    PC2->>R1: Src 10.1.1.102:51000 → Dst 93.184.216.34:443
    Note over R1: Port 51000 busy! Rewrite port:<br/>203.0.113.10:51001 ↔ 10.1.1.102:51000
    R1->>WEB: Src 203.0.113.10:51001 → Dst 93.184.216.34:443

    WEB-->>R1: Reply to 203.0.113.10:51001
    R1-->>PC2: Un-translated to 10.1.1.102:51000
```

Notice that even if both `PC1` and `PC2` happen to choose the exact same ephemeral source port (`51000`), the NAT router rewrites one of them (`51001`) so every active session stays unambiguous.

---

## Practical Examples

### 1. Cisco IOS: Static NAT and PAT (Overload)

```cisco
! 1. Designate inside and outside interfaces
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip nat inside
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip nat outside
R1(config-if)# exit

! 2A. 1:1 Static NAT for an internal DMZ server
R1(config)# ip nat inside source static 10.1.1.50 203.0.113.50

! 2B. PAT (Overload) for all internal LAN users sharing Gi0/1's WAN IP
R1(config)# access-list 10 permit 10.1.1.0 0.0.0.255
R1(config)# ip nat inside source list 10 interface GigabitEthernet0/1 overload
R1(config)# end
```

Verify active translations and hit counters on Cisco IOS:
```cisco
R1# show ip nat translations
R1# show ip nat statistics
```

### 2. MikroTik RouterOS v7: Outbound Masquerade (PAT) and Port Forwarding (`dst-nat`)

In RouterOS v7, `action=masquerade` automatically tracks the WAN interface's current IP (ideal for dynamic DHCP/PPPoE WAN uplinks), while `action=src-nat` is preferred when you have a fixed static WAN IP:

```routeros
# Outbound PAT (Masquerade) for all LAN traffic exiting the WAN interface list
/ip firewall nat add chain=srcnat out-interface-list=WAN action=masquerade \
    comment="Default PAT masquerade to WAN"

# Optional: Publish an internal HTTPS server on TCP/443 via Destination NAT (Port Forward)
/ip firewall nat add chain=dstnat in-interface-list=WAN protocol=tcp dst-port=443 \
    action=dst-nat to-addresses=10.1.1.50 to-ports=443 \
    comment="Forward HTTPS to DMZ Web Server"
```

Verify active NAT rules and connection tracking entries on RouterOS v7:
```routeros
/ip firewall nat print stats
/ip firewall connection print where srcnat
```

---

## Knowledge Check

1. **A branch workstation with IP `192.168.10.25` accesses `1.1.1.1` through a router whose public WAN IP is `198.51.100.5`. Match `192.168.10.25` and `198.51.100.5` to the correct NAT terminology.**
<details>
<summary>Show Answer</summary>
<code>192.168.10.25</code> is the <strong>Inside Local</strong> address, and <code>198.51.100.5</code> is the <strong>Inside Global</strong> address.
</details>

2. **How does PAT allow 200 internal office PCs to browse the web simultaneously using only a single public IPv4 address?**
<details>
<summary>Show Answer</summary>
PAT tracks (and rewrites when needed) unique <strong>Layer 4 TCP/UDP source port numbers</strong> alongside the shared public IP in its translation table, allowing return packets to be matched back to the exact internal host and session.
</details>

3. **On a Cisco router, why might a newly configured `ip nat inside source list 10 interface Gi0/1 overload` rule show zero hits in `show ip nat statistics`?**
<details>
<summary>Show Answer</summary>
Common causes include forgetting to apply <code>ip nat inside</code> and <code>ip nat outside</code> on the correct interfaces, reversing inside/outside designations, or writing an ACL that does not match the actual internal source subnet.
</details>

---

## Further Reading

- [RFC 3022 — Traditional IP Network Address Translator (Traditional NAT)](https://datatracker.ietf.org/doc/html/rfc3022)
- [Cisco — Configure Network Address Translation](https://www.cisco.com/c/en/us/support/docs/ip/network-address-translation-nat/13772-12.html)
- [MikroTik Documentation — NAT (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/3211299/NAT)
- **Hands-On Practice:** [Lab 05: Static NAT & PAT Overload](/networking/03-labs/05-nat-and-pat-lab/)
- **Next Module:** [04. DNS and DHCP](/networking/02-intermediate/04-dns-and-dhcp/)
