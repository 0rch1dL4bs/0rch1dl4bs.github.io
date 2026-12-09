---
title: "Firewalls & ACLs: MikroTik & Cisco"
linkTitle: "02. Firewalls & ACLs (MikroTik/Cisco)"
description: "Stateful firewalls, MikroTik filter chains, website blocking, TTL anti-tethering, Cisco ACLs, port security, and SSH."
weight: 2
category: "Network Security"
tags:
  - "firewall"
  - "acl"
  - "mikrotik"
  - "cisco"
  - "security"
  - "beginner"
  - "intermediate"
---

## 1. Overview

Packet filtering and stateful firewalls form the operational core of perimeter and inter-VLAN network security. While both **MikroTik RouterOS** and **Cisco IOS** control traffic based on IP headers, protocols, and TCP/UDP ports, their underlying models differ:

- **MikroTik RouterOS** provides a Linux Netfilter-based **stateful firewall** (`conntrack`) with explicit filter chains (`input`, `forward`, `output`), dynamic `address-list` matching, NAT/Mangle hooks, and traffic classification.
- **Cisco IOS** routers enforce **Access Control Lists (ACLs)**—stateless ordered rule lists applied inbound or outbound on routed interfaces and VTY lines—paired with **Catalyst Layer 2 switch security** (Port Security, BPDU Guard, DHCP Snooping) and hardened **SSH** management.

> **Linux Host Firewalls:** For server-side stateful packet filtering using `nftables`, see [Linux — 03. Networking & Security](/linux/debian-13/03-networking-security/).

---

## 2. Perimeter & Packet Flow Architecture

```text
                                 [ Internet / WAN ]
                                         |
                                 ether1 / Gig0/0 (Untrusted)
                                         |
                     +-------------------+-------------------+
                     |      Edge Router / Firewall           |
                     |  - INPUT chain  : To router itself    |
                     |  - OUTPUT chain : From router itself  |
                     |  - FORWARD chain: Passing through     |
                     +-------------------+-------------------+
                                         |
                                 ether2 / Gig0/1 (Trusted LAN)
                                         |
                     +-------------------+-------------------+
                     |         Access Switch (L2)            |
                     |  Port Security | BPDU Guard | Snooping|
                     +----------+-----------------+----------+
                                |                 |
                         [ Admin PC ]       [ User LAN ]
                        192.168.10.2      192.168.10.0/24
```

### Stateless vs. Stateful Filtering

| Capability | Stateless ACL (Cisco IOS Standard/Extended) | Stateful Firewall (MikroTik Filter + Conntrack) |
| :--- | :--- | :--- |
| **Inspection Scope** | Evaluates each packet header independently | Tracks full session state (`new`, `established`, `related`, `invalid`) |
| **Return Traffic** | Requires explicit return rules (or `established` TCP flag) | Return packets automatically matched by `established,related` |
| **Default Behavior** | Implicit **`deny any`** at the bottom of every ACL | Implicit **`accept`** if no rule matches (explicit final `drop` required!) |
| **Performance** | Wire-speed hardware TCAM on Catalyst/IOS platforms | Accelerated via `established,related` fast-path and optional FastTrack |

### Firewall Policy Design Methodologies

1. **Whitelist ("Accept Few, Drop Any") — Recommended:** Explicitly permit only required services and drop everything else at the bottom of each chain.
2. **Blacklist ("Drop Few, Accept Any"):** Drop specific known bad destinations/ports while permitting all other traffic (easier initially, weaker security posture).

---

## 3. MikroTik RouterOS Configuration

> **RouterOS v6 vs. RouterOS v7 Notes:**
> - Core `/ip firewall filter`, `/ip firewall nat`, `/ip firewall address-list`, and `/ip firewall mangle` syntax is **identical** in ROS v6 and ROS v7.
> - **WinBox 3 vs. WinBox 4:** Always enable **Safe Mode** (`Ctrl+X` in CLI or the Safe Mode button in WinBox) before editing firewall rules. If a misconfiguration locks you out, RouterOS automatically rolls back uncommitted changes.
> - **Blackhole Route Syntax Differs:** ROS v6 uses `type=blackhole`; ROS v7 uses the boolean flag `blackhole`.

### 3.1 Filter Chains & Connection-State Hardening

MikroTik evaluates filter rules **top-to-bottom** on three built-in chains:
- **`input`**: Traffic destined **to** the router itself (WinBox `8291/tcp`, SSH `22/tcp`, DNS, ICMP to router IP).
- **`forward`**: Traffic passing **through** the router (LAN ↔ WAN, VLAN ↔ VLAN).
- **`output`**: Traffic originating **from** the router itself (router ping, NTP, DNS queries).

Place `connection-state` rules at the **top** of `input` and `forward` so subsequent packets in valid sessions skip deeper rule inspection, saving significant router CPU:

```routeros
# Define Interface Lists (clean management across multiple ports)
/interface list
add name=WAN
add name=LAN
/interface list member
add interface=ether1 list=WAN
add interface=ether2 list=LAN

# Restrict Admin Access to Approved Management Subnet
/ip firewall address-list
add list=ADMIN_HOSTS address=192.168.10.2 comment="Admin Workstation"

# ======================== INPUT CHAIN (Protect the Router) ========================
/ip firewall filter
add chain=input connection-state=established,related,untracked action=accept \
    comment="Accept established/related to router"
add chain=input connection-state=invalid action=drop \
    comment="Drop invalid packets to router"
add chain=input protocol=icmp action=accept \
    comment="Accept ICMP diagnostics"
add chain=input in-interface-list=LAN src-address-list=ADMIN_HOSTS \
    protocol=tcp dst-port=22,8291 action=accept \
    comment="Allow SSH & WinBox from Admin only"
add chain=input in-interface-list=LAN protocol=udp dst-port=53 action=accept \
    comment="Allow LAN DNS requests"
add chain=input in-interface-list=LAN protocol=tcp dst-port=53 action=accept \
    comment="Allow LAN DNS TCP requests"
add chain=input action=drop log=yes log-prefix="FW-INPUT-DROP: " \
    comment="Drop all other traffic to router"

# ======================= FORWARD CHAIN (Protect Transit LAN) ======================
/ip firewall filter
add chain=forward connection-state=established,related,untracked action=accept \
    comment="Accept established/related transit traffic"
add chain=forward connection-state=invalid action=drop \
    comment="Drop invalid transit packets"
add chain=forward in-interface-list=WAN connection-nat-state=!dstnat \
    connection-state=new action=drop log=yes log-prefix="FW-WAN-DROP: " \
    comment="Drop unsolicited inbound WAN traffic not matching DST-NAT"
```

### 3.2 Dynamic Address-Lists & Firewall Logging

Address-lists group multiple IPs, subnets, or FQDNs into a single firewall match and can be populated **dynamically** with timeouts (e.g., to auto-blacklist port scanners or SSH brute-force sources):

```routeros
# Log and dynamically block repeated SSH attempts from WAN (3-stage tarpit/blacklist)
/ip firewall filter
add chain=input protocol=tcp dst-port=22 src-address-list=SSH_BLACKLIST \
    action=drop comment="Drop blacklisted SSH scanners"
add chain=input protocol=tcp dst-port=22 connection-state=new \
    src-address-list=SSH_STAGE2 action=add-src-to-address-list \
    address-list=SSH_BLACKLIST address-list-timeout=1d log=yes log-prefix="SSH-BAN: "
add chain=input protocol=tcp dst-port=22 connection-state=new \
    src-address-list=SSH_STAGE1 action=add-src-to-address-list \
    address-list=SSH_STAGE2 address-list-timeout=1m
add chain=input protocol=tcp dst-port=22 connection-state=new \
    action=add-src-to-address-list address-list=SSH_STAGE1 address-list-timeout=1m
```

View active connection tracking and logs:
```routeros
/ip firewall connection print
/log print where message~"FW-"
```

### 3.3 Website Blocking Policy Techniques

MikroTik supports six primary website-blocking methods—each with distinct trade-offs regarding HTTPS support and CPU overhead:

| Method | Works on HTTPS? | CPU Load | Best Use Case |
| :--- | :---: | :---: | :--- |
| **1. Dynamic DNS Address-List** | Yes | Low | Modern baseline for blocking domains by resolved IPs |
| **2. TLS-Host (SNI Inspection)** | Yes (TLS 1.2/1.3 SNI) | Low–Medium | Blocking HTTPS domains without decrypting TLS |
| **3. Static DNS + Transparent DNS** | Yes (domain-level) | Very Low | Sinkholing domains (bypassed if clients use DoH/DoT unless blocked) |
| **4. Route Policy (Blackhole)** | Yes (IP-only) | Very Low | High-speed IP drop without firewall tracking |
| **5. Content / Layer 7 Regex** | Limited (unencrypted) | **High** | Legacy HTTP / plaintext patterns; inspects first 10 packets / 2 KB |
| **6. Web Proxy** | **No (HTTP only)** | Medium–High | Legacy HTTP redirect/splash pages; heavy flash wear if caching enabled |

#### Method A: Dynamic Address-List + TLS-Host (Recommended for Modern HTTPS)

```routeros
# RouterOS automatically resolves FQDNs in address-lists and refreshes by DNS TTL
/ip firewall address-list
add list=BLOCKED_WEB address=facebook.com
add list=BLOCKED_WEB address=youtube.com

/ip firewall filter
add chain=forward in-interface-list=LAN dst-address-list=BLOCKED_WEB \
    action=drop comment="Drop traffic to blocked domain IPs"

# Optional: Match TLS Server Name Indication (SNI) on TCP 443
add chain=forward in-interface-list=LAN protocol=tcp dst-port=443 \
    tls-host="*.tiktok.com" action=drop comment="Drop TikTok via TLS SNI"
```

#### Method B: Static DNS Sinkhole + Transparent DNS Redirect

Forces all LAN DNS queries (TCP/UDP 53) to the router's local DNS resolver and rewrites blocked domains to `127.0.0.1`:

```routeros
/ip dns set allow-remote-requests=yes servers=1.1.1.1,8.8.8.8
/ip dns static
add name=example.com address=127.0.0.1
add regexp=".*\\.example\\.com\$" address=127.0.0.1

/ip firewall nat
add chain=dstnat in-interface-list=LAN protocol=udp dst-port=53 action=redirect to-ports=53
add chain=dstnat in-interface-list=LAN protocol=tcp dst-port=53 action=redirect to-ports=53
```

#### Method C: Blackhole / Prohibit Route Policy (v6 vs. v7)

- **`blackhole`**: Silently drops packets.
- **`unreachable`**: Drops packets and replies with ICMP Host Unreachable (Type 3, Code 1).
- **`prohibit`**: Drops packets and replies with ICMP Administratively Prohibited (Type 3, Code 13).

```routeros
# RouterOS v6 syntax
/ip route add dst-address=203.0.113.50/32 type=blackhole comment="Block IP (ROS v6)"

# RouterOS v7 syntax
/ip route add dst-address=203.0.113.50/32 blackhole comment="Block IP (ROS v7)"
```

#### Method D: Legacy Content Filter, Layer 7 Regex & Web Proxy

```routeros
# Plaintext Content Filter (does not inspect encrypted payloads)
/ip firewall filter
add chain=forward in-interface=ether2 out-interface=ether1 protocol=tcp \
    dst-port=80,443 content=example action=drop

# Layer 7 Protocol Regex (case-sensitive, high CPU — avoid on large subnets)
/ip firewall layer7-protocol
add name=BLOCK_EXAMPLE regexp=".*(example)+.*"
/ip firewall filter
add chain=forward in-interface=ether2 layer7-protocol=BLOCK_EXAMPLE action=drop

# Web Proxy (HTTP port 80 only)
/ip proxy set enabled=yes cache-administrator=admin@orchidlabs.local
/ip proxy access add dst-host=*example.com action=deny
/ip firewall nat
add chain=dstnat in-interface=ether2 protocol=tcp dst-port=80 action=redirect to-ports=8080
```

#### Closing the Loophole: Blocking Unauthorized Tunnels & Whitelist Mode

Users can bypass domain filters using personal VPN tunnels. Drop unauthorized outbound tunnel protocols or switch to strict whitelist mode ("Accept Few, Drop Any"):

```routeros
# Block unauthorized PPTP (TCP/1723) and L2TP (UDP/1701) egress
/ip firewall filter
add chain=forward in-interface=ether2 out-interface=ether1 protocol=tcp dst-port=1723 action=drop
add chain=forward in-interface=ether2 out-interface=ether1 protocol=udp dst-port=1701 action=drop

# Strict Whitelist Example: Allow ICMP to 8.8.8.8 only, drop all other egress from guest subnet
add chain=forward src-address=192.168.3.0/24 dst-address=8.8.8.8 protocol=icmp action=accept
add chain=forward src-address=192.168.3.0/24 dst-address=0.0.0.0/0 action=drop
```

### 3.4 TTL Diagnostics & Anti-Tethering Manipulation

Every Layer 3 hop decrements the IPv4 **Time To Live (TTL)** field by `1` and drops packets when `TTL = 0`:

| Operating System / Platform | Default Initial TTL | Diagnostic Reading (`ping`) |
| :--- | :---: | :--- |
| Linux, Android, iOS, macOS, MikroTik | **64** | `ttl=61` → traversed `64 - 61 = 3` hops |
| Windows (10/11/Server) | **128** | `ttl=127` → traversed `1` hop |
| Cisco IOS / Enterprise Routers | **255** | `ttl=245` → traversed `10` hops |

**Anti-Tethering / Anti-Rogue-Router Enforcement (`new-ttl=set:1`):**
By rewriting outbound packets toward client interfaces (`postrouting`) to `TTL=1`:
- Directly connected client laptops/phones accept the packet normally (`TTL=1`).
- If a user plugs in an unauthorized Wi-Fi router or enables phone hotspot sharing, that downstream device decrements `1 - 1 = 0` and **drops the packet**.

> **Critical Prerequisite (ROS v6 & v7):** You **must disable `fasttrack-connection`** in `/ip firewall filter` (or exclude the target subnet from FastTrack), because FastTracked packets bypass the Mangle table completely.

```routeros
# 1. Disable FastTrack so packets traverse Mangle
/ip firewall filter disable [find action=fasttrack-connection]

# 2. Enforce TTL=1 toward client LAN (works identically on ROS v6 & v7)
/ip firewall mangle
add chain=postrouting out-interface=ether2 action=change-ttl new-ttl=set:1 \
    passthrough=yes comment="Limit to 1 hop (Anti-Tethering)"
```

Verify from a LAN client with `ping 8.8.8.8`: replies succeed, displaying `ttl=1`.

### 3.5 Additional MikroTik Router Hardening

```routeros
# Disable insecure / unused management services
/ip service disable telnet,ftp,www,api,api-ssl
/ip service set ssh,winbox address=192.168.10.0/24

# Disable MikroTik Neighbor Discovery (MNDP) on WAN interface
/ip neighbor discovery-settings set discover-interface-list=LAN

# Bind static DHCP leases with ARP reply-only to prevent unauthorized static IPs
/interface ethernet set ether2 arp=reply-only
/ip dhcp-server set dhcp1 add-arp=yes
```

---

## 4. Cisco IOS Configuration

### 4.1 ACL Types, Ranges & Placement Rules

Cisco IOS filters IPv4 traffic using **Access Control Lists (ACLs)** evaluated **top-down** until the first match. Every ACL ends with an invisible **`deny any`** statement—if an ACL contains only `deny` entries without a `permit`, **all traffic is dropped**.

| ACL Type | Numbered Range | Match Criteria | Best-Practice Placement |
| :--- | :--- | :--- | :--- |
| **Standard ACL** | `1–99`, `1300–1999` | Source IP address **only** | Closest to the **destination** (avoids over-blocking legitimate destinations) |
| **Extended ACL** | `100–199`, `2000–2699` | Source IP, Destination IP, Protocol (IP/TCP/UDP/ICMP), Source/Dest Ports | Closest to the **source** (drops unwanted traffic before consuming WAN/core bandwidth) |
| **Named ACL** | Alphanumeric (`standard` / `extended`) | Same as numbered, plus **sequence-number editing** & descriptive names | Preferred in production over numbered ACLs |

### 4.2 Wildcard Masks Quick Reference

Cisco ACLs use **wildcard masks** (inverse of a subnet mask: `0` = bit must match exactly, `1` = bit ignored). Calculate by subtracting the subnet mask from `255.255.255.255`:

| CIDR | Subnet Mask | Wildcard Mask | Shorthand / Example |
| :---: | :--- | :--- | :--- |
| `/32` | `255.255.255.255` | `0.0.0.0` | `host 10.1.1.2` |
| `/30` | `255.255.255.252` | `0.0.0.3` | `10.0.0.0 0.0.0.3` |
| `/24` | `255.255.255.0` | `0.0.0.255` | `192.168.10.0 0.0.0.255` |
| `/16` | `255.255.0.0` | `0.0.255.255` | `172.16.0.0 0.0.255.255` |
| `/0` | `0.0.0.0` | `255.255.255.255` | `any` |

### 4.3 Standard & Extended ACL Configuration

#### Standard Numbered ACL

```cisco
Router(config)# access-list 10 remark Allow Admin Host, Deny Guest Subnet
Router(config)# access-list 10 permit host 192.168.10.2
Router(config)# access-list 10 deny 192.168.20.0 0.0.0.255
Router(config)# access-list 10 permit any
!
Router(config)# interface GigabitEthernet0/1
Router(config-if)# ip access-group 10 out
```

#### Extended Named ACL with Sequence Number Editing

Named ACLs let you insert or remove individual lines using sequence numbers (`10`, `20`, `30` by default) without deleting the entire list:

```cisco
Router(config)# ip access-list extended LAN_TO_DMZ
Router(config-ext-nacl)# 10 deny tcp host 10.1.1.2 host 203.0.113.1 eq 23 log
Router(config-ext-nacl)# 20 permit tcp 10.1.1.0 0.0.0.255 host 203.0.113.1 eq 443
Router(config-ext-nacl)# 30 deny udp 10.1.1.0 0.0.0.255 any eq 53
Router(config-ext-nacl)# 40 permit ip any any
!
! Insert a new rule between sequence 10 and 20
Router(config-ext-nacl)# 15 deny tcp host 10.1.1.2 host 203.0.113.1 eq 80
Router(config-ext-nacl)# exit
!
! Apply inbound closest to the source subnet
Router(config)# interface GigabitEthernet0/0
Router(config-if)# ip access-group LAN_TO_DMZ in
!
! Optionally resequence entries cleanly in increments of 10
Router(config)# ip access-list resequence LAN_TO_DMZ 10 10
```

**Verification Commands:**
```cisco
Router# show access-lists
Router# show ip access-lists LAN_TO_DMZ
Router# show ip interface GigabitEthernet0/0
Router# clear access-list counters
```

### 4.4 Catalyst Switch Layer 2 Security

Protect access ports against MAC flooding, rogue switches (STP manipulation), rogue DHCP servers, and Layer 2 reconnaissance:

```cisco
! Disable Cisco Discovery Protocol globally (or per untrusted port with 'no cdp enable')
Switch(config)# no cdp run

! Enable DHCP Snooping globally and on user VLANs
Switch(config)# ip dhcp snooping
Switch(config)# ip dhcp snooping vlan 10,20

! Mark uplink to legitimate DHCP server/router as trusted
Switch(config)# interface GigabitEthernet0/1
Switch(config-if)# ip dhcp snooping trust

! Harden end-user Access Ports
Switch(config)# interface range FastEthernet0/1 - 24
Switch(config-if-range)# switchport mode access
Switch(config-if-range)# switchport access vlan 10
Switch(config-if-range)# switchport nonegotiate
Switch(config-if-range)# switchport port-security
Switch(config-if-range)# switchport port-security maximum 2
Switch(config-if-range)# switchport port-security mac-address sticky
Switch(config-if-range)# switchport port-security violation restrict
Switch(config-if-range)# spanning-tree portfast
Switch(config-if-range)# spanning-tree bpduguard enable
Switch(config-if-range)# ip dhcp snooping limit rate 15
```

**Port Security Violation Modes:**

| Mode | Drops Unauthorized Frames? | Sends Syslog / SNMP Alert? | Increments Counter? | Shuts Port (`err-disable`)? |
| :--- | :---: | :---: | :---: | :---: |
| **`protect`** | Yes | No | No | No |
| **`restrict`** | Yes | Yes | Yes | No |
| **`shutdown`** *(default)* | Yes | Yes | Yes | **Yes** (requires `shutdown` + `no shutdown` or `errdisable recovery`) |

### 4.5 Cisco IOS SSH Hardening & VTY Access Control

Replace cleartext Telnet with **SSHv2** encrypted remote administration and restrict VTY access using a standard ACL:

```cisco
! 1. Set non-default hostname and domain name (required for RSA key generation)
Router(config)# hostname EDGE-R1
EDGE-R1(config)# ip domain-name orchidlabs.local

! 2. Encrypt plaintext passwords and create strong local admin account
EDGE-R1(config)# service password-encryption
EDGE-R1(config)# enable secret S3cur3En@bleP@ss!
EDGE-R1(config)# username netadmin privilege 15 algorithm-type scrypt secret Str0ngAdm1nP@ss!

! 3. Generate RSA key pair (2048-bit minimum for modern production; legacy labs used 1024)
EDGE-R1(config)# crypto key generate rsa modulus 2048

! 4. Enforce SSH Version 2, login timeouts, and legal banner
EDGE-R1(config)# ip ssh version 2
EDGE-R1(config)# ip ssh time-out 60
EDGE-R1(config)# ip ssh authentication-retries 3
EDGE-R1(config)# banner motd # Authorized Access Only - All Sessions Logged #

! 5. Restrict VTY lines to SSH only + Admin Management ACL
EDGE-R1(config)# ip access-list standard MGMT_SSH_ONLY
EDGE-R1(config-std-nacl)# permit 192.168.10.0 0.0.0.255
EDGE-R1(config-std-nacl)# deny any log
EDGE-R1(config-std-nacl)# exit

EDGE-R1(config)# line vty 0 15
EDGE-R1(config-line)# login local
EDGE-R1(config-line)# transport input ssh
EDGE-R1(config-line)# access-class MGMT_SSH_ONLY in
EDGE-R1(config-line)# exec-timeout 5 0
EDGE-R1(config-line)# end
EDGE-R1# copy running-config startup-config
```

Verify SSH configuration:
```cisco
EDGE-R1# show ip ssh
EDGE-R1# show ssh
```

---

## 5. Practice Labs

Put Cisco ACL concepts into practice immediately with two guided labs:
- [Lab 01: Standard Numbered ACL Lab](/networking/04-network-security/labs/01-standard-numbered-acl-lab/)
- [Lab 02: Extended Named ACL Lab](/networking/04-network-security/labs/02-extended-named-acl-lab/)
