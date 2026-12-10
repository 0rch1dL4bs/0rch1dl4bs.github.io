---
title: "Network Troubleshooting"
linkTitle: "07. Troubleshooting"
weight: 70
description: "Apply structured bottom-up and divide-and-conquer troubleshooting workflows using modern Linux tools (ip, ss, dig, tcpdump), Cisco IOS show commands, and MikroTik RouterOS v7 diagnostics."
level: "Intermediate"
tags: ["networking", "intermediate", "troubleshooting", "linux", "tcpdump", "cisco", "mikrotik"]
---

## Introduction

### What You Will Learn
- How to apply structured **Bottom-Up** and **Divide-and-Conquer** methodologies instead of random trial-and-error.
- Modern Linux diagnostic commands (`ip a`, `ip r`, `ss`, `ping`, `traceroute`, `dig`, `tcpdump`) without relying on deprecated legacy utilities.
- Essential read-only verification commands on **Cisco IOS** and **MikroTik RouterOS v7** (including `/tool torch`).

### Why It Matters
Anyone can copy a configuration template; skilled network engineers distinguish themselves when something breaks at 2:00 AM. A disciplined diagnostic workflow narrows down a complex outage from "the network is down" to the exact failing layer and hop in minutes.

### Prerequisites
- [02. OSI and TCP/IP Models](/networking/01-fundamentals/02-osi-and-tcpip-models/)
- [04. DNS and DHCP](/networking/02-intermediate/04-dns-and-dhcp/)
- [05. Firewall Fundamentals](/networking/02-intermediate/05-firewall-fundamentals/)

---

## Fundamentals

Effective troubleshooting follows two proven OSI-aligned methods:
1. **Bottom-Up (Layer 1 → Layer 7):** Start at physical link status, verify MAC/ARP, check IP/routes, test TCP/UDP ports, and finally test DNS/application responses. Best when a host has **zero connectivity** (e.g., new cable or workstation).
2. **Divide-and-Conquer (Start at Layer 3):** Run `ping` immediately.
   - If `ping` to a remote IP **succeeds**, Layers 1–3 are healthy—move **up** to Layer 4–7 (firewalls, listening ports, DNS, TLS).
   - If `ping` **fails**, move **down** to Layer 3→2→1 (routing table, default gateway, ARP, VLAN, link status).

> **Golden Rule of Troubleshooting:** Change **only one thing at a time**, document the baseline before touching anything, and verify your hypothesis with evidence (counters, packet captures, or logs) before editing production configs.

---

## Core Concepts

### Divide-and-Conquer Diagnostic Decision Flow

```mermaid
flowchart TD
    START["Symptom: Cannot Reach https://app.example.com"]
    L3A{"1. Does `ip a` show valid IP<br/>(not 169.254.x.x) & Link UP?"}
    L2FIX["Investigate Layer 1/2 & DHCP<br/>Check cable, VLAN, switch port, `ip link`"]
    L3B{"2. Can you `ping` Default Gateway?"}
    ARPFIX["Investigate Local Subnet / ARP<br/>Check subnet mask, `ip neigh`, switch ACL"]
    L3C{"3. Can you `ping` Remote IP<br/>(e.g., 1.1.1.1)?"}
    RTFIX["Investigate Routing / NAT / WAN<br/>Run `ip r` and `traceroute -n 1.1.1.1`"]
    DNS{"4. Does `dig app.example.com`<br/>return the expected IP?"}
    DNSFIX["Investigate DNS Resolver<br/>Check `/etc/resolv.conf`, UDP/53 firewall"]
    L4{"5. Can TCP port connect &<br/>is server listening (`ss -tulnp`)?"}
    FWFIX["Investigate Firewall / Service<br/>Check firewall rules, `tcpdump`, app logs"]
    OK["Layers 1–4 Healthy → Inspect App/TLS/HTTP Logs"]

    START --> L3A
    L3A -->|No| L2FIX
    L3A -->|Yes| L3B
    L3B -->|No| ARPFIX
    L3B -->|Yes| L3C
    L3C -->|No| RTFIX
    L3C -->|Yes| DNS
    DNS -->|No| DNSFIX
    DNS -->|Yes| L4
    L4 -->|No| FWFIX
    L4 -->|Yes| OK
```

### Modern Linux Network Diagnostic Toolkit

Always use the modern `iproute2` and `ss` toolset available across current Linux distributions:

| Layer | Command | What It Checks |
| :---: | :--- | :--- |
| **L1–L3** | `ip -brief a` / `ip a` | Interface carrier state (`UP`), MAC address, IPv4/IPv6 addresses and CIDR masks |
| **L2** | `ip neigh show` | Local ARP (IPv4) and Neighbor Discovery (IPv6) cache |
| **L3** | `ip r` / `ip route get <ip>` | Active routing table and exact next-hop selection for a destination IP |
| **L3** | `ping -c 4 <ip>` | Bidirectional ICMP reachability, packet loss, and round-trip latency (RTT) |
| **L3** | `traceroute -n <ip>` | Hop-by-hop Layer 3 path discovery (reveals where packets drop or loop) |
| **L4** | `ss -tulnp` | Active listening TCP/UDP sockets and owning processes on a server |
| **L4** | `nc -vz <host> <port>` | Fast, non-intrusive TCP port reachability test |
| **L7** | `dig @1.1.1.1 <domain> A` | Authoritative/recursive DNS lookup with TTL and response code (`NOERROR`, `NXDOMAIN`, `SERVFAIL`) |
| **L2–L7** | `sudo tcpdump -i eth0 -n ...` | Live read-only packet capture to confirm packets actually arrive and leave |

---

## Practical Examples

### 1. Linux Read-Only `tcpdump` Diagnostic Filters
Packet captures settle arguments instantly by showing the exact packets on the wire:

```bash
# Watch ICMP echo requests/replies on eth0 without slow DNS reverse lookups (-n)
sudo tcpdump -i eth0 -n icmp

# Watch traffic to/from a specific server on HTTPS (TCP/443), limit to 20 packets
sudo tcpdump -i eth0 -n -c 20 host 93.184.216.34 and tcp port 443

# Watch DNS queries and replies (UDP/TCP 53)
sudo tcpdump -i eth0 -n port 53

# Inspect ARP requests to verify Layer 2 visibility on a VLAN
sudo tcpdump -i eth0 -n -e arp
```

### 2. Essential Cisco IOS Read-Only Diagnostic Commands
```cisco
! Layer 1 & Layer 2 health
SW1# show interfaces status
SW1# show interfaces GigabitEthernet0/1
SW1# show vlan brief
SW1# show interfaces trunk
SW1# show mac address-table dynamic

! Layer 3 routing, ARP, and NAT health
R1# show ip interface brief
R1# show ip arp
R1# show ip route
R1# show ip ospf neighbor
R1# show ip nat translations
R1# show access-lists
```
Look closely at `show ip interface brief` status pairs:
- **`administratively down / down`**: Port is shut down (`no shutdown` needed).
- **`down / down`**: Physical Layer 1 fault (unplugged cable, dead SFP, speed/duplex issue).
- **`up / down`**: Layer 1 carrier is present, but Layer 2 framing/protocol failed.
- **`up / up`**: Both Layer 1 and Layer 2 are operational.

### 3. MikroTik RouterOS v7 Diagnostics (`/tool torch` & Live Monitoring)
MikroTik includes built-in real-time packet inspection without needing an external capture host:

```routeros
# Verify interface status, link counters, IP addresses, and active routes
/interface print stats
/ip address print
/ip route print
/ip arp print

# Inspect live real-time traffic flows per source/destination IP & port on ether1
/tool torch interface=ether1 src-address=0.0.0.0/0 dst-address=0.0.0.0/0 port=any protocol=any

# Trace path and test reachability directly from the router
/tool traceroute 1.1.1.1
/ping 1.1.1.1 count=4
```
*(In RouterOS v7, use **`protocol=any`** in `/tool torch` to inspect TCP, UDP, and ICMP flows together.)*

---

## Knowledge Check

1. **A Linux server cannot connect to a remote database at `10.20.0.50:5432`. You run `ping -c 3 10.20.0.50` and get 0% loss, then run `nc -vz 10.20.0.50 5432` and get `Connection refused`. What does `Connection refused` (TCP RST) tell you?**
<details>
<summary>Show Answer</summary>
Layers 1–3 are healthy and the packet reached the server, which actively replied with a TCP <code>RST</code>. This usually means either the database daemon is <strong>not listening</strong> on port 5432 (verify with <code>ss -tulnp</code> on the DB server), it is bound only to <code>127.0.0.1</code>, or a firewall explicitly sent a <code>reject</code>.
</details>

2. **On a Cisco router, `show ip interface brief` displays `GigabitEthernet0/1   10.1.1.1   YES manual   administratively down   down`. What is the exact cause and fix?**
<details>
<summary>Show Answer</summary>
<code>administratively down</code> means the interface is disabled in configuration. Enter interface configuration mode (<code>interface GigabitEthernet0/1</code>) and issue <code>no shutdown</code>.
</details>

3. **Why should you include the `-n` flag when running `tcpdump` or `traceroute` during a network outage?**
<details>
<summary>Show Answer</summary>
The <code>-n</code> flag disables reverse DNS lookups. If DNS itself is broken or slow during an outage, omitting <code>-n</code> causes <code>tcpdump</code> and <code>traceroute</code> to stall for seconds on every hop or packet while waiting for DNS timeouts.
</details>

---

## Further Reading

- [tcpdump Official Man Page](https://www.tcpdump.org/manpages/tcpdump.1.html)
- [Linux `iproute2` Documentation (`ip` & `ss`)](https://man7.org/linux/man-pages/man8/ip.8.html)
- [MikroTik Documentation — Torch (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/8323209/Torch)
- **Next Module:** [08. Network Security and Segmentation](/networking/02-intermediate/08-network-security-and-segmentation/)
