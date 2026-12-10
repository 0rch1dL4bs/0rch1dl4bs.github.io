---
title: "Network Diagnostics & Troubleshooting Workflows"
linkTitle: "01. Diagnostics & Troubleshooting"
description: "Structured network troubleshooting methodology and diagnostic commands across MikroTik RouterOS, Cisco IOS, and FortiGate NGFW."
weight: 1
category: "Monitoring & Observability"
tags: ["monitoring", "troubleshooting", "diagnostics", "mikrotik", "cisco", "fortigate", "beginner", "intermediate"]
---

## 1. Overview

When connectivity drops, latency spikes, or a routing protocol fails to converge, guessing wastes time. A disciplined, layer-by-layer troubleshooting workflow combined with each platform's native diagnostic tools isolates faults in minutes rather than hours.

This guide presents a structured **5-step troubleshooting workflow** followed by dedicated diagnostic toolkits for **MikroTik RouterOS**, **Cisco IOS**, and **FortiGate NGFW**.

---

## 2. Diagnostic Topology & Layer-by-Layer Workflow

```mermaid
flowchart LR
    C["Client Host<br/>10.10.10.10"]
    SW["Access Switch<br/>Cisco IOS"]
    FW["Edge Router / NGFW<br/>MikroTik / FortiGate"]
    ISP["ISP / Upstream<br/>203.0.113.1"]
    SRV["Remote Server<br/>8.8.8.8 / DNS"]

    C --> SW --> FW --> ISP --> SRV
```

| Layer | Diagnostic Scope | Devices Checked |
| :---: | :--- | :--- |
| **L1 / L2** | Link UP, VLAN tagging, MAC table, ARP resolution | Client Host ↔ Access Switch |
| **L3** | IP/Mask, Default Gateway, Routing Table, ICMP path | Client Host → Edge Router → ISP |
| **L4** | NAT/PAT translations, Firewall/ACL hits, Session Table, TCP/UDP port state | Edge Router / NGFW ↔ Remote Server |
| **L7** | DNS resolution, NTP sync, TLS handshake, Application response | End-to-End (Client Host ↔ Remote Server) |

### The 5-Step Connectivity Triage Checklist

1. **Physical & Link Layer (L1/L2):** Confirm port state is `up/up` (Cisco) or `R` Running (MikroTik), verify duplex/speed errors, VLAN membership, and ARP resolution (`arp` / `mac address-table`).
2. **Bidirectional Routing (L3):** Confirm active routes exist in **both** directions. A packet reaching the destination still fails if the return route is missing.
3. **NAT, Firewall & Session State (L3/L4):** Verify outbound NAT (`srcnat` / `ip nat inside/outside` / firewall policy NAT) and check whether a filter rule, ACL, or FastTrack bypass is dropping or skipping traffic.
4. **Routing Tables & Policy Rules:** On RouterOS v7, verify custom tables have `fib` enabled; on Cisco/FortiGate, check administrative distance, policy routes, and neighbor adjacency (`Full` / `Established`).
5. **DNS & Application Layer (L7):** Always test by IP first (`ping 8.8.8.8`), then by hostname (`ping example.com`). If IP succeeds and hostname fails, isolate DNS resolvers or firewall UDP/TCP port 53 rules.

---

## 3. MikroTik RouterOS Diagnostics & Monitoring

RouterOS ships with rich built-in diagnostic, real-time traffic inspection, and lightweight graphing utilities accessible from both WinBox (`Tools` menu) and the CLI.

### 3.1 Core Reachability & Path Tools

```routeros
# ICMP reachability test (specify source address or routing table if multi-WAN)
/ping 8.8.8.8 count=5
/ping 1.1.1.1 interface=ether1-WAN count=5

# Trace hop-by-hop path (ICMP or UDP)
/tool traceroute 8.8.8.8
/tool traceroute 8.8.8.8 protocol=icmp

# Inspect ARP and active interface state
/interface print stats
/ip arp print
```

### 3.2 Real-Time Traffic Inspection (`Torch` & Interface Monitor)

**Torch** provides live per-flow visibility (source/destination IPv4/IPv6, protocol, and port) on any interface—ideal for spotting bandwidth hogs, DDoS floods, or unexpected connections.

```routeros
# Monitor live throughput on an interface
/interface monitor-traffic ether1-WAN

# Real-time flow inspection with Torch (protocol + ports)
/tool torch interface=ether1-WAN ip-protocol=any port=any src-address=0.0.0.0/0 dst-address=0.0.0.0/0

# Inspect live CPU breakdown by subsystem (firewall, routing, queueing, management)
/tool profile duration=10
```

### 3.3 Built-in Graphing & Automated Monitoring

RouterOS **Graphing** automatically stores daily, weekly, monthly, and yearly utilization graphs for interfaces, queues, CPU, memory, and disk, served via HTTP at `http://<router-ip>/graphs`.

```routeros
# Enable interface, queue, and system resource graphs (restrict allow-address to admin LAN!)
/tool graphing interface add interface=all allow-address=192.168.88.0/24
/tool graphing queue add simple-queue=all allow-address=192.168.88.0/24
/tool graphing resource add allow-address=192.168.88.0/24

# Automated host availability check with Netwatch
/tool netwatch add host=1.1.1.1 interval=30s timeout=2s \
    down-script=":log warning \"ISP primary unreachable\"" \
    up-script=":log info \"ISP primary restored\""
```

> **Automated Email Backup & Alerts:** RouterOS can export configs and mail them via `/tool e-mail` (paired with `/system scheduler`), or integrate with **The Dude** NMS for visual topology mapping and SNMP/ICMP alerting across larger MikroTik fleets.

### 3.4 RouterOS v6 vs v7 Verification Reference

| Verification Task | RouterOS v6 | RouterOS v7 |
|---|---|---|
| Interfaces & IP addresses | `/ip address print` | `/ip address print` |
| Active routing table | `/ip route print` | `/ip route print` |
| Custom routing tables | *(implicit via routing-mark)* | `/routing table print` |
| Policy routing rules | `/ip route rule print` | `/routing rule print` |
| OSPF neighbors (`Full`) | `/routing ospf neighbor print` | `/routing ospf neighbor print` |
| OSPF interfaces/networks | `/routing ospf network print` | `/routing ospf interface-template print` |
| Bridge ports & VLANs | `/interface bridge vlan print` | `/interface bridge vlan print` |
| Firewall / Mangle counters | `/ip firewall mangle print stats` | `/ip firewall mangle print stats` |
| System logs | `/log print follow` | `/log print follow` |

---

## 4. Cisco IOS Diagnostics & Troubleshooting

Cisco IOS provides deterministic `show` commands for read-only inspection and `debug` commands for live event tracing.

> **Production Warning:** Avoid unrestricted `debug` commands on busy production routers (they consume CPU and flood the console). Always filter with an ACL when debugging and disable immediately with `undebug all` (`u all`).

### 4.1 System Health & Hardware Verification

```cisco
! Software version, uptime, and hardware platform
show version

! Physical hardware modules and serial numbers
show inventory
show module

! CPU utilization and active management sessions
show processes cpu
show users

! System clock and active vs saved configuration
show clock
show running-config
show startup-config
```

### 4.2 Layer 1–3 Interface, Switching & Routing Checks

```cisco
! Connectivity & path verification
ping 172.16.10.10
traceroute 172.16.10.10

! Layer 1/2 interface, MAC table, ARP, and neighbor discovery
show ip interface brief
show interfaces status
show mac address-table
show arp
show cdp neighbors detail
show lldp neighbors

! Layer 3 routing, NAT, ACL, and First-Hop Redundancy (HSRP)
show ip route
show ip route connected
show ip ospf neighbor
show ip nat translations
show access-lists
show standby brief
```

### 4.3 Quick Session & Reset Controls

```cisco
! Clear stale VPN/ISAKMP or NAT state during troubleshooting
clear crypto session
clear ip nat translation *

! Enable IPv4 routing on a Layer 3 switch (common oversight!)
configure terminal
ip routing
end
```

---

## 5. FortiGate NGFW Diagnostics & Performance Testing

FortiOS organizes CLI diagnostics into three command families:
- `show` — displays **configured** settings (only non-default unless using `show full-configuration`)
- `get` — displays **live runtime status** and operational tables
- `diagnose` — displays **deep kernel/engine diagnostics**, session tables, packet traces, and performance tests

### 5.1 Configuration, Hardware & System Health

```fortios
# View configuration (tree-filtered with grep -f)
show full-configuration | grep -f "port3"
show firewall policy
show system interface port3

# Hardware, firmware, BIOS, and CPU/RAM utilization
get hardware status
get system status
get system performance status

# Physical interface link state (Up/Down) and ARP table
get system interface physical
get system arp

# NTP synchronization and system clock
execute time
get system ntp
diagnose sys ntp status
```

### 5.2 Live Session Table & Routing Diagnostics

```fortios
# Filter and inspect live firewall sessions (CRITICAL: always set a filter before clearing!)
diagnose sys session filter dst 203.0.113.10
diagnose sys session list
# Clear only filtered sessions (never run clear without an active filter in production!)
diagnose sys session clear

# Routing table lookup
get router info routing-table all
get router info routing-table details 192.168.1.0

# OSPF diagnostics
get router info ospf status
get router info ospf neighbor
get router info ospf database brief
get router info ospf route

# BGP diagnostics
get router info bgp summary
get router info bgp neighbors
get router info bgp network 192.168.1.0
# Soft reset (route refresh without dropping peering)
execute router clear bgp ip <neighbor-ip> soft in
```

### 5.3 High Availability (FGCP) & High CPU/Memory Triage

```fortios
# High Availability (FGCP) cluster status and config
get system ha status
show system ha

# Real-time process monitoring (press 'c' for CPU sort, 'm' for memory, 'q' to quit)
diagnose hardware sysinfo memory
diagnose sys top 2 20
diagnose sys top-mem

# Terminate a wedged process (signal 11 writes crashlog for TAC analysis; 9 forces kill)
diagnose sys kill 11 <pid>
```

### 5.4 Built-in Bandwidth Testing (`iPerf3` via `diagnose traffictest`)

FortiGate embeds an `iPerf3` client to benchmark WAN or inter-zone throughput directly from the firewall without attaching external test laptops.

```fortios
# Select source interface and remote iPerf3 server port
diagnose traffictest client-intf port1
diagnose traffictest server-intf port1
diagnose traffictest port 5201

# Run TCP upload test to an iPerf3 server
diagnose traffictest run -c <iperf3-server-ip>

# Run reverse direction (download test)
diagnose traffictest run -R -c <iperf3-server-ip> -p 5201

# Run UDP throughput/jitter test
diagnose traffictest run -c <iperf3-server-ip> -u
```

---

## 6. Cross-Vendor Quick Comparison

| Diagnostic Need | MikroTik RouterOS | Cisco IOS | FortiGate (FortiOS) |
|---|---|---|---|
| **Check interfaces** | `/interface print stats` | `show ip int brief` | `get system interface physical` |
| **View ARP table** | `/ip arp print` | `show arp` | `get system arp` |
| **View routing table** | `/ip route print` | `show ip route` | `get router info routing-table all` |
| **View OSPF neighbors** | `/routing ospf neighbor print` | `show ip ospf neighbor` | `get router info ospf neighbor` |
| **View BGP summary** | `/routing bgp session print` (v7) | `show ip bgp summary` | `get router info bgp summary` |
| **Live traffic / sessions** | `/tool torch` | `show ip nat translations` | `diagnose sys session list` |
| **CPU / process load** | `/tool profile` | `show processes cpu` | `diagnose sys top` |
| **Bandwidth benchmark** | `/tool bandwidth-test` | *(external host)* | `diagnose traffictest run` |
| **Safe shutdown / reboot** | `/system shutdown` | `reload` | `execute shutdown` |

---

## 7. Related Guides

- [02. Routing & Switching — CLI Command Reference](/networking/02-routing-switching/06-cli-command-reference/)
- [04. Network Security — FortiGate Advanced VDOM, HA & SD-WAN](/networking/04-network-security/06-fortigate-advanced-vdom-ha-sdwan/)
- [Linux Debian 13 — Troubleshooting Fundamentals](/linux/debian-13/01-fundamentals/10-troubleshooting-fundamentals/)
