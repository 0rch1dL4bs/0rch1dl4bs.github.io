---
title: "CLI Command Reference (Cisco IOS & MikroTik RouterOS)"
linkTitle: "06. CLI Command Reference"
description: "Side-by-side quick-reference cheat sheet for Cisco IOS (CCNA), MikroTik RouterOS (v6 vs v7), and common ports."
weight: 6
category: "Routing & Switching"
tags:
  - "cli"
  - "reference"
  - "cisco"
  - "mikrotik"
  - "routing"
  - "switching"
  - "beginner"
  - "intermediate"
---

## 1. Overview

This engineering cheat sheet consolidates day-to-day configuration and troubleshooting commands across **Cisco IOS** (aligned with CCNA routing & switching workflows) and **MikroTik RouterOS** (explicitly contrasting **v6** vs **v7** CLI syntax), followed by a master table of common TCP/UDP ports and IP protocol numbers.

---

## 2. Cisco IOS Command Reference

### Basic Setup & Management

| Command | Purpose |
| :--- | :--- |
| `enable` | Enter Privileged EXEC mode (`#`) |
| `configure terminal` | Enter Global Configuration mode (`(config)#`) |
| `hostname SW-01` | Set router or switch hostname |
| `enable secret <password>` | Set encrypted Privileged EXEC password |
| `username admin secret <password>` | Create local user with salted hash secret |
| `service password-encryption` | Encrypt plaintext passwords in running config |
| `no ip domain-lookup` | Prevent mistyped commands from triggering DNS lookups |
| `banner motd #Authorized Only#` | Configure login Message of the Day banner |
| `line console 0` -> `logging synchronous` | Keep console logs from interrupting CLI typing |
| `copy running-config startup-config` (`wr`) | Save active configuration to NVRAM |

### Interface & Loopback Configuration

| Command | Purpose |
| :--- | :--- |
| `interface GigabitEthernet0/1` | Select a single interface for configuration |
| `interface range FastEthernet0/1 - 6` | Configure multiple ports simultaneously |
| `description UPLINK-CORE` | Assign human-readable interface label |
| `ip address 192.168.1.1 255.255.255.0` | Configure IPv4 address and subnet mask |
| `speed auto \| 100 \| 1000` | Configure link speed |
| `duplex auto \| full \| half` | Configure duplex mode |
| `no shutdown` | Administratively enable the interface |
| `interface Loopback0` | Create always-up logical Loopback interface |
| `show ip interface brief` | Summary of all interfaces, IPs, and L1/L2 status |
| `show interfaces status` | Switch port status, VLAN, duplex, and speed |
| `show interface GigabitEthernet0/1` | Detailed counters, MTU, and error statistics |

### SSH & Secure Remote Access

| Command | Purpose |
| :--- | :--- |
| `ip domain-name orchidlabs.local` | Required domain name before generating RSA keys |
| `crypto key generate rsa modulus 2048` | Generate RSA key pair (minimum 1024/2048 bits for SSHv2) |
| `ip ssh version 2` | Enforce SSH version 2 only |
| `line vty 0 15` | Enter virtual terminal lines for remote access |
| `login local` | Authenticate VTY sessions against local user database |
| `transport input ssh` | Allow SSH inbound only (disables plaintext Telnet) |
| `transport output ssh` | Restrict outbound VTY sessions to SSH |

### Switch Port Security & L2 Hardening

| Command | Purpose |
| :--- | :--- |
| `switchport mode access` | Hardcode port as an access port (disable DTP trunking) |
| `switchport port-security` | Enable Layer 2 Port Security on the access port |
| `switchport port-security maximum 2` | Limit allowed MAC addresses on the port |
| `switchport port-security mac-address sticky` | Dynamically learn and save MAC addresses to config |
| `switchport port-security violation protect \| restrict \| shutdown` | Define violation response (`shutdown` = err-disable) |
| `spanning-tree bpduguard enable` | Err-disable port immediately if a rogue BPDU arrives |
| `ip dhcp snooping` | Enable DHCP Snooping globally to block rogue DHCP servers |
| `ip dhcp snooping trust` | Mark legitimate uplink/server interface as trusted |
| `no cdp run` | Disable Cisco Discovery Protocol globally |

### VLANs, VTP, Trunking & EtherChannel

| Command | Purpose |
| :--- | :--- |
| `vlan 10` -> `name IT` | Create and name VLAN 10 |
| `switchport access vlan 10` | Assign access port to VLAN 10 |
| `show vlan brief` | Display VLAN database and assigned access ports |
| `vtp mode server \| client \| transparent` | Configure VLAN Trunking Protocol role |
| `vtp domain CORP` / `vtp version 3` | Configure VTP domain and version |
| `show vtp status` | Verify VTP revision, domain, and operating mode |
| `switchport trunk encapsulation dot1q` | Select IEEE 802.1Q trunking (required on older Catalyst L3 switches) |
| `switchport mode trunk` | Unconditionally set port as 802.1Q trunk |
| `switchport nonegotiate` | Suppress DTP negotiation frames |
| `switchport trunk native vlan 99` | Change untagged Native VLAN away from VLAN 1 |
| `switchport trunk allowed vlan 10,20,99` | Restrict permitted VLANs across the trunk |
| `show interfaces trunk` | Verify active trunks, native VLAN, and allowed VLANs |
| `channel-group 10 mode active \| passive` | Bundle interfaces into EtherChannel using **LACP** (IEEE 802.3ad) |
| `channel-group 10 mode desirable \| auto` | Bundle interfaces into EtherChannel using **PAgP** (Cisco) |
| `channel-group 10 mode on` | Static EtherChannel (no negotiation protocol) |
| `interface Port-channel10` | Configure logical trunk/access settings on the bundle |
| `show etherchannel summary` | Verify port-channel flags (`SU` = Layer 2 Up, `P` = Bundled) |

### Inter-VLAN Routing (SVI & Router-on-a-Stick)

| Command | Purpose |
| :--- | :--- |
| `ip routing` | Enable Layer 3 IPv4 routing globally on a multilayer switch |
| `interface Vlan10` -> `ip address 192.168.10.1 255.255.255.0` -> `no shut` | Create SVI default gateway on a Layer 3 switch |
| `interface GigabitEthernet0/0.10` | Create Router-on-a-Stick sub-interface for VLAN 10 |
| `encapsulation dot1Q 10` | Bind sub-interface to 802.1Q VLAN tag 10 |
| `ip address 10.0.10.1 255.255.255.0` | Assign gateway IP to the router sub-interface |

### DHCP Server & DHCP Relay Agent

| Command | Purpose |
| :--- | :--- |
| `ip dhcp excluded-address 192.168.10.1 192.168.10.10` | Exclude static infrastructure IPs from DHCP lease pool |
| `ip dhcp pool VLAN-10` | Create DHCP scope and enter pool configuration mode |
| `network 192.168.10.0 255.255.255.0` | Define subnet to lease |
| `default-router 192.168.10.1` | Specify Option 3 default gateway |
| `dns-server 192.168.10.2 8.8.8.8` | Specify Option 6 DNS resolvers |
| `show ip dhcp binding` | Display active DHCP leases and client MACs |
| `ip helper-address 192.168.100.1` | Applied on client SVI/interface to relay DHCP broadcasts as unicast |

### Spanning Tree Protocol (STP / Rapid-PVST+)

| Command | Purpose |
| :--- | :--- |
| `spanning-tree mode rapid-pvst` | Enable Rapid Per-VLAN Spanning Tree+ (IEEE 802.1w) |
| `spanning-tree vlan 10,20 root primary` | Automatically lower bridge priority to become Root Bridge |
| `spanning-tree vlan 10 priority 4096` | Manually set bridge priority (must be a multiple of `4096`; lower wins) |
| `spanning-tree portfast` | Immediately transition edge access port to Forwarding |
| `spanning-tree guard root` | Prevent downstream switch from hijacking Root Bridge role |
| `show spanning-tree` | Inspect Root ID, local Bridge ID, port roles, and states |

### Static Routing, OSPF, EIGRP, RIP & HSRP

| Command | Purpose |
| :--- | :--- |
| `ip route 172.16.0.0 255.255.0.0 10.10.10.1 [AD]` | Configure static or floating static route |
| `ip route 0.0.0.0 0.0.0.0 10.10.10.1` | Configure default route (gateway of last resort) |
| `router ospf 1` -> `network 192.168.10.0 0.0.0.255 area 0` | Enable OSPFv2 process and match interface subnets |
| `ip ospf 1 area 0` | Interface-level OSPF activation |
| `ip ospf cost 10` / `ip ospf hello-interval 10` | Override interface OSPF cost or Hello timer |
| `show ip ospf neighbor` / `show ip ospf database` | Verify OSPF `FULL` adjacencies and LSDB |
| `router eigrp 100` -> `no auto-summary` -> `network 10.10.40.0 0.0.0.255` | Configure classic EIGRP process |
| `redistribute ospf 1 metric 1000000 100 255 1 1500` | Redistribute into EIGRP (BW, Delay, Rel, Load, MTU) |
| `show ip eigrp neighbors` / `show ip eigrp topology` | Verify EIGRP peers and DUAL Successors/Feasible Successors |
| `router rip` -> `version 2` -> `no auto-summary` -> `network 192.168.10.0` | Configure RIPv2 (legacy distance-vector lab reference) |
| `standby 10 ip 172.16.10.1` | Enable HSRP Group 10 with Virtual IP |
| `standby 10 priority 120` / `standby 10 preempt` | Control Active HSRP election and preemption |
| `standby 10 timers 3 10` | Tune HSRP Hello (3s) and Hold (10s) timers |
| `show standby brief` | Verify HSRP Active/Standby state and VIP |

### Access Control Lists (ACL) & NAT

| Command | Purpose |
| :--- | :--- |
| `access-list 10 permit 192.168.10.0 0.0.0.255` | Standard ACL (`1–99`, matches source IP only) |
| `ip access-list extended WEB-ONLY` | Named Extended ACL (`100–199`, matches src/dst/proto/port) |
| `permit tcp 10.0.0.0 0.0.0.255 host 192.168.0.1 eq 80` | Permit HTTP to a specific destination server |
| `deny udp 172.16.10.0 0.0.0.255 any eq 53` | Block DNS queries from subnet |
| `ip access-group WEB-ONLY in \| out` | Apply ACL to an interface direction |
| `ip nat inside` / `ip nat outside` | Designate LAN (inside) and WAN (outside) NAT interfaces |
| `ip nat inside source static 10.0.0.10 100.1.1.1` | 1:1 Static NAT mapping |
| `ip nat pool POOL1 5.5.5.1 5.5.5.10 netmask 255.255.255.0` | Define Dynamic NAT public IP pool |
| `ip nat inside source list 1 pool POOL1 [overload]` | Dynamic NAT (add `overload` for PAT / many-to-one) |
| `ip nat inside source list 1 interface Gi0/0 overload` | Interface-based PAT (most common WAN edge config) |
| `show ip nat translations` | Display active NAT/PAT translation table |

### Cisco IOS Troubleshooting

| Command | Purpose |
| :--- | :--- |
| `ping <ip>` / `traceroute <ip>` | Verify L3 reachability and hop-by-hop path |
| `show running-config` / `show startup-config` | Inspect active RAM vs saved NVRAM configuration |
| `show ip route` / `show ip route connected` | Inspect routing table and directly connected routes |
| `show ip protocols` | View active dynamic protocols, Router IDs, and passive interfaces |
| `show arp` / `show mac address-table` | Inspect Layer 3-to-Layer 2 ARP and switch CAM tables |
| `show cdp neighbors [detail]` | Discover directly connected Cisco devices and IP addresses |
| `show processes cpu` / `show version` / `show inventory` | Monitor CPU load, IOS version, uptime, and hardware serials |

---

## 3. MikroTik RouterOS Command Reference (v6 vs v7)

### System, Addressing, VLANs & NAT

| Task | RouterOS v6 | RouterOS v7 |
| :--- | :--- | :--- |
| Check interfaces & IP addresses | `/interface print` <br> `/ip address print` | `/interface print` <br> `/ip address print` |
| Configure NAT Masquerade | `/ip firewall nat add chain=srcnat out-interface=ether1 action=masquerade` | *(Identical)* |
| Bridge VLAN Filtering ports/VLANs | `/interface bridge port print` <br> `/interface bridge vlan print` | *(Identical — expanded HW offload in v7)* |
| Disable FastTrack (for PCC/Mangle/TTL) | `/ip firewall filter disable [find action=fasttrack-connection]` | *(Identical)* |
| Check Mangle counters | `/ip firewall mangle print stats` | *(Identical)* |
| Export plain-text config / backup | `/export file=backup` <br> `/system backup save name=full` | `/export show-sensitive file=backup` <br> `/system backup save name=full` |
| Diagnostics (Ping / Trace / Torch) | `/ping 8.8.8.8` <br> `/tool traceroute 8.8.8.8` <br> `/tool torch interface=ether1` | *(Identical)* |

### Routing, Policy Routing, OSPF, BGP & MPLS (v6 vs v7)

| Task | RouterOS v6 | RouterOS v7 |
| :--- | :--- | :--- |
| Inspect routing table | `/ip route print` | `/ip route print` |
| Create custom routing table | *(Implicit via `routing-mark`)* | `/routing table add name=to-isp2 fib` |
| Static policy route | `/ip route add dst-address=0.0.0.0/0 gateway=10.2.2.1 routing-mark=to-isp2` | `/ip route add dst-address=0.0.0.0/0 gateway=10.2.2.1 routing-table=to-isp2` |
| Inspect policy routing rules | `/ip route rule print` | `/routing rule print` |
| Recursive failover `target-scope` | `scope=10` (host) / `target-scope=10` (default) | `scope=10 target-scope=10` (host) / **`target-scope=11`** (default) |
| ECMP Load Balancing | Single route with comma-separated gateways | **Separate routes with identical `distance=1`** (`AS+`) |
| OSPF setup | `/routing ospf instance` + `/routing ospf network` + `/routing ospf interface` | `/routing ospf instance` + `/routing ospf area` + **`/routing ospf interface-template`** |
| OSPF neighbors & LSAs | `/routing ospf neighbor print` <br> `/routing ospf lsa print` | `/routing ospf neighbor print` <br> `/routing ospf lsa print` |
| BGP peer / session status | `/routing bgp peer print status` | `/routing bgp session print` |
| BGP prefix origination | `/routing bgp network add network=...` | Firewall Address-List + `output.network=<list>` on `/routing bgp connection` |
| BGP route filtering | `/routing filter add chain=... action=...` | `/routing filter rule add chain=... rule="if (...) { accept; }"` |
| MPLS LDP neighbors & LFIB | `/mpls ldp neighbor print` <br> `/mpls forwarding-table print` | `/mpls ldp neighbor print` <br> `/mpls forwarding-table print` |

---

## 4. Common TCP/UDP Port Numbers & IP Protocols

| Protocol / Service | Transport / IP Proto | Port / Number | Category |
| :--- | :---: | :---: | :--- |
| **FTP (Data / Control)** | TCP | `20`, `21` | File Transfer |
| **SSH** | TCP | `22` | Secure Remote CLI |
| **Telnet** | TCP | `23` | Unencrypted Remote CLI (avoid) |
| **SMTP** | TCP | `25` | Email Relay |
| **DNS** | UDP / TCP | `53` | Name Resolution / Zone Transfer |
| **DHCP (Server / Client)** | UDP | `67`, `68` | IP Address Allocation |
| **TFTP** | UDP | `69` | Trivial File Transfer |
| **HTTP** | TCP | `80` | Web Traffic |
| **POP3** | TCP | `110` | Email Retrieval |
| **NTP** | UDP | `123` | Time Synchronization |
| **IMAP** | TCP | `143` | Email Access |
| **SNMP (Query / Trap)** | UDP | `161`, `162` | Network Monitoring |
| **BGP** | TCP | `179` | Inter-AS Dynamic Routing |
| **HTTPS** | TCP | `443` | Encrypted Web / SSTP VPN |
| **MPLS LDP (Discovery / Session)** | UDP / TCP | `646` | MPLS Label Distribution |
| **L2TP** | UDP | `1701` | Layer 2 Tunneling |
| **RDP** | TCP | `3389` | Remote Desktop |
| **MNDP (MikroTik Neighbor Discovery)** | UDP | `5678` | MikroTik L2 Discovery |
| **WinBox** | TCP | `8291` | MikroTik Management GUI |
| **MAC WinBox** | UDP | `20561` | MikroTik L2 Management |
| **ICMP** | IP Protocol | `1` | Ping / Traceroute / Errors |
| **GRE** | IP Protocol | `47` | Generic Routing Encapsulation |
| **EIGRP** | IP Protocol | `88` | Cisco Advanced Distance-Vector IGP |
| **OSPF** | IP Protocol | `89` | Link-State IGP |
| **VRRP** | IP Protocol | `112` | Open-Standard First-Hop Redundancy |
