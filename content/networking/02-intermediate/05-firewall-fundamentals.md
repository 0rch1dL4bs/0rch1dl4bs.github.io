---
title: "Firewall Fundamentals"
linkTitle: "05. Firewall Fundamentals"
weight: 50
description: "Compare stateless ACLs vs. stateful inspection, apply default-deny security zones (LAN/WAN/DMZ), and build hardened MikroTik RouterOS v7 input and forward firewall rules."
level: "Intermediate"
tags: ["networking", "intermediate", "firewall", "acl", "stateful", "mikrotik", "cisco"]
---

## Introduction

### What You Will Learn
- The operational difference between **stateless packet filtering (Standard & Extended ACLs)** and **stateful inspection firewalls**.
- Why modern firewalls enforce a **Default-Deny (Implicit Deny All)** security posture.
- How **Security Zones (LAN, WAN, DMZ)** control north-south and east-west traffic flows.
- Accurate **Cisco IOS Extended ACL** and **MikroTik RouterOS v7** stateful `input` and `forward` firewall configurations.

### Why It Matters
Routing connects networks together; firewalls decide **who is allowed to talk to whom, over which ports, and in which direction**. A single missing interface condition or overly broad permit rule can expose internal management interfaces directly to the internet.

### Prerequisites
- [01. Networking Fundamentals](/networking/01-fundamentals/01-networking-fundamentals/) (TCP/UDP ports & 3-way handshake)
- [03. Network Address Translation (NAT)](/networking/02-intermediate/03-nat/)

---

## Fundamentals

A **firewall** inspects network traffic against an ordered list of policy rules (evaluated **top to bottom, first match wins**) and performs an action: **Accept (Permit)**, **Drop (Silent Discard)**, or **Reject (Drop + ICMP/TCP Reset)**.

### The Default-Deny Principle
Every secure firewall ends its policy with an explicit or implicit **Drop Everything Else** rule:
- **Allowlist (Default-Deny):** Explicitly permit only required business flows (e.g., LAN → WAN HTTPS/DNS), then drop all remaining traffic. **This is the mandatory best practice.**
- **Blocklist (Default-Allow):** Permit everything except known bad IPs/ports—fragile and trivially bypassed by attackers rotating IPs or ports.

### Stateless vs. Stateful Inspection

| Capability | Stateless Packet Filter (Router ACL) | Stateful Firewall (Connection Tracking) |
| :--- | :--- | :--- |
| **Memory of Connections** | None — evaluates every single packet in isolation | Tracks active sessions (`new`, `established`, `related`, `invalid`) in a state table |
| **Return Traffic Handling** | Requires explicit mirror rules permitting ephemeral return ports | Automatically permits valid return packets belonging to an `established,related` session |
| **Granularity** | Standard ACL: Source IP only; Extended ACL: Src/Dst IP, Protocol, Ports | Full Layer 3/4 session state + interface zones + rate limits |
| **Typical Placement** | Router interfaces, switch VLAN boundaries, simple transit filtering | Perimeter gateways, LAN/DMZ/WAN boundaries, host firewalls (`nftables`/`ufw`) |

---

## Core Concepts

### Security Zones: LAN, WAN, and DMZ

Rather than writing chaotic rules interface by interface, firewalls group interfaces into trust **zones**:

```mermaid
flowchart LR
    WAN["WAN Zone (Untrusted)<br/>Public Internet"]
    FW["Stateful Perimeter Firewall<br/>Default-Deny Policy"]
    DMZ["DMZ Zone (Semi-Trusted)<br/>Public Web / Mail / Reverse Proxy<br/>10.20.0.0/24"]
    LAN["LAN Zone (Trusted)<br/>Staff Workstations & Internal DBs<br/>10.10.0.0/24"]

    WAN <-->|"Permit ONLY TCP/443 to DMZ"| FW
    FW <-->|"Strict Inspection"| DMZ
    LAN -->|"Permit Outbound (HTTP/S, DNS)"| FW
    DMZ -.->|"BLOCK Unsolicited DMZ → LAN"| LAN
```

- **WAN → LAN:** Strictly **blocked** (only established return traffic for LAN-initiated sessions is permitted).
- **WAN → DMZ:** Permitted **only** for specific published services (such as TCP/443 to a reverse proxy).
- **DMZ → LAN:** **Blocked by default** (except narrowly scoped API/database ports if required), ensuring that a compromised public web server cannot freely scan internal workstations.

### Understanding RouterOS Firewall Chains (`input` vs. `forward`)
One of the most common beginner mistakes on Linux `iptables`/`nftables` and MikroTik RouterOS is confusing the two main filter chains:
- **`input` chain:** Traffic **destined TO the router itself** (SSH, Winbox, DNS resolver, ping to the router's own IP, OSPF). Protecting `input` protects the router's management plane!
- **`forward` chain:** Traffic **passing THROUGH the router** between networks (LAN ↔ WAN, LAN ↔ DMZ).

---

## Practical Examples

### 1. Cisco IOS: Extended Named ACL (Stateless Filtering)
Standard ACLs (`1`–`99`) match only the Source IP and should be placed **closest to the destination** to avoid over-blocking. Extended ACLs (`100`–`199` or named) match Source IP, Destination IP, protocol, and port, and should be placed **closest to the source**:

```cisco
! Allow LAN (10.10.0.0/24) to reach DMZ Web Server (10.20.0.10) over HTTPS only;
! block direct LAN access to the rest of DMZ, allow all other outbound traffic.
R1(config)# ip access-list extended LAN_IN
R1(config-ext-nacl)# permit tcp 10.10.0.0 0.0.0.255 host 10.20.0.10 eq 443
R1(config-ext-nacl)# deny ip 10.10.0.0 0.0.0.255 10.20.0.0 0.0.0.255 log
R1(config-ext-nacl)# permit ip 10.10.0.0 0.0.0.255 any
R1(config-ext-nacl)# exit

R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group LAN_IN in
R1(config-if)# end
```

Verify hit counts:
```cisco
R1# show access-lists LAN_IN
```

### 2. MikroTik RouterOS v7: Hardened Stateful `input` and `forward` Firewall

Always define explicit interface lists (`WAN` and `LAN`) and **always include `in-interface-list=WAN`** on WAN protection rules so you never accidentally drop legitimate internal LAN management traffic:

```routeros
# 1. Define interface lists
/interface list add name=WAN
/interface list add name=LAN
/interface list member add list=WAN interface=ether1
/interface list member add list=LAN interface=bridge1

# 2. INPUT CHAIN (Protect the router itself)
/ip firewall filter add chain=input connection-state=established,related,untracked \
    action=accept comment="Accept established/related to router"
/ip firewall filter add chain=input connection-state=invalid \
    action=drop comment="Drop invalid packets to router"
/ip firewall filter add chain=input protocol=icmp \
    action=accept comment="Allow ICMP diagnostics"
/ip firewall filter add chain=input in-interface-list=WAN \
    action=drop comment="Drop all unsolicited traffic from WAN to router"

# 3. FORWARD CHAIN (Protect LAN clients behind the router)
/ip firewall filter add chain=forward action=fasttrack-connection \
    connection-state=established,related hw-offload=yes comment="FastTrack established"
/ip firewall filter add chain=forward connection-state=established,related,untracked \
    action=accept comment="Accept established/related transit"
/ip firewall filter add chain=forward connection-state=invalid \
    action=drop comment="Drop invalid transit packets"
/ip firewall filter add chain=forward in-interface-list=WAN connection-state=new \
    connection-nat-state=!dstnat action=drop \
    comment="Drop all unsolicited WAN traffic not explicitly DST-NATted"
```

Verify active rule counters on RouterOS v7:
```routeros
/ip firewall filter print stats
```

> **Safety Tip:** When editing firewall rules remotely over SSH or Winbox on MikroTik, always activate **Safe Mode (`Ctrl+X`)** first—if a misconfigured rule locks you out, RouterOS automatically rolls back your changes after the session drops.

---

## Knowledge Check

1. **You want to block unsolicited SSH (`TCP/22`) attempts from the internet targeting your MikroTik router's own public IP. Which firewall chain must that rule be placed in?**
<details>
<summary>Show Answer</summary>
The <strong><code>input</code> chain</strong> (with <code>in-interface-list=WAN</code>), because the traffic is destined directly to the router itself rather than passing through it to a LAN host.
</details>

2. **Why does placing `connection-state=established,related action=accept` at the top of a stateful firewall ruleset improve both security and performance?**
<details>
<summary>Show Answer</summary>
It allows valid return packets for already-approved outbound sessions without opening broad inbound port rules, and it immediately matches ~95%+ of packets on rule #1 instead of evaluating the entire ruleset for every packet.
</details>

3. **Why does a stateless Cisco Extended ACL belong as close to the *source* as possible, whereas a Standard ACL belongs as close to the *destination* as possible?**
<details>
<summary>Show Answer</summary>
Extended ACLs filter on both source and destination IP/port, so placing them near the source drops unwanted traffic immediately without wasting upstream bandwidth. Standard ACLs filter <em>only</em> on source IP—if placed near the source, they would block that host from reaching <em>all</em> destinations instead of just the intended target.
</details>

---

## Further Reading

- [MikroTik Documentation — Building Advanced Firewalls (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/328513/Building+Advanced+Firewall)
- [Cisco — Configure Commonly Used IP ACLs](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html)
- [NIST SP 800-41 Rev. 1 — Guidelines on Firewalls and Firewall Policy](https://csrc.nist.gov/pubs/sp/800/41/r1/final)
- **Next Module:** [06. VPN Fundamentals](/networking/02-intermediate/06-vpn-fundamentals/)
