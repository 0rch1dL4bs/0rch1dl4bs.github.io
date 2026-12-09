---
title: "NAT & PAT Translation"
linkTitle: "04. NAT & PAT Translation"
description: "IPv4 NAT terminology, Static NAT, Dynamic NAT, PAT/Masquerade, Dst-NAT/VIP port forwarding on MikroTik, Cisco IOS, and FortiGate."
weight: 4
category: "Network Services"
tags: ["nat", "pat", "masquerade", "port-forwarding", "mikrotik", "cisco", "fortigate", "intermediate", "network-services"]
---

## 1. Overview

**Network Address Translation (NAT)** (RFC 3022) rewrites source and/or destination IPv4 addresses—and optionally TCP/UDP port numbers—as packets cross a routing or firewall boundary. NAT was designed primarily to mitigate IPv4 public address exhaustion by allowing entire organizations to operate internally on **RFC 1918 private address space** while sharing one or a small block of ISP-assigned public IPv4 addresses:

| RFC 1918 Class | Private IPv4 Range | CIDR Prefix | Total Addresses |
| :--- | :--- | :--- | :--- |
| **Class A** | `10.0.0.0 – 10.255.255.255` | `10.0.0.0/8` | 16,777,216 |
| **Class B** | `172.16.0.0 – 172.31.255.255` | `172.16.0.0/12` | 1,048,576 |
| **Class C** | `192.168.0.0 – 192.168.255.255` | `192.168.0.0/16` | 65,536 |

Because routers on the public Internet drop RFC 1918 prefixes, edge routers and firewalls translate private source addresses outbound (**Source NAT / PAT / Masquerade**) and translate public destination addresses inbound to internal servers (**Destination NAT / Port Forwarding / Virtual IP**).

---

## 2. The Four NAT Address Types

Cisco and RFC documentation classify every translated connection using four address perspectives:

```text
          INSIDE NETWORK (Private)                     OUTSIDE NETWORK (Public)
  +------------------+          +----------------+          +------------------+
  |    PC1 (Host)    |          |   Edge Router  |          |    Web Server    |
  |   10.1.1.100     +--------->+  (NAT Engine)  +--------->+     3.3.3.3      |
  +------------------+          +----------------+          +------------------+
    Inside Local: 10.1.1.100      Translates Src:             Outside Global: 3.3.3.3
    Outside Local: 3.3.3.3        10.1.1.100 -> 4.4.4.2       Inside Global:  4.4.4.2
```

| Term | Definition | Example |
| :--- | :--- | :--- |
| **Inside Local** | Private IP assigned to a host *inside* the LAN (not routable on the Internet). | `10.1.1.100` |
| **Inside Global** | Public IP representing that internal host to the *outside* Internet. | `4.4.4.2` |
| **Outside Global** | Real public IP assigned to a remote host on the Internet. | `3.3.3.3` |
| **Outside Local** | IP address of the external host as seen by the inside network (usually identical to Outside Global unless destination NAT is used). | `3.3.3.3` |

---

## 3. NAT Translation Types & Topologies

```text
  1. STATIC NAT (1:1)              2. DYNAMIC NAT (Pool N:M)         3. PAT / OVERLOAD (Many:1)
  10.1.1.100 <==> 4.4.4.2          10.1.1.101 <==> 4.4.4.2           10.1.1.101:41348 \
                                   10.1.1.102 <==> 4.4.4.3           10.1.1.102:60718 -+-> 4.4.4.4:<port>
                                   (3rd host waits until IP frees)   (Thousands of flows per 1 public IP)

  4. DESTINATION NAT / PORT FORWARDING (Inbound Public -> Private Server)
  Internet Client ---> Public WAN 203.99.88.100:80 ---> [Router/FW] ---> Internal Web Server 172.16.0.10:80
```

| Type | Mapping Ratio | Direction | Typical Use Case |
| :--- | :---: | :--- | :--- |
| **Static NAT** | `1 : 1` | Bidirectional | Dedicated public IP for an internal mail server, PBX, or DMZ host. |
| **Dynamic NAT** | `N : M` (Pool) | Outbound-initiated | Legacy ISP/enterprise blocks where internal hosts temporarily borrow from a pool of public IPs (no port multiplexing). |
| **PAT / NAT Overload / Masquerade** | `Many : 1` | Outbound-initiated | Standard Internet access for LANs; tracks sessions by rewriting Layer 4 TCP/UDP source ports (or ICMP IDs). |
| **Destination NAT (Dst-NAT / VIP)** | `1 : 1` or `Port : Port` | Inbound-initiated | Exposing an internal private web/SSH/app server behind a single public WAN IP. |

### NAT Helpers (ALG — Application Layer Gateways)

Certain protocols embed IP addresses or dynamic port numbers *inside* their Layer 7 payloads (for example, **FTP** active data channels, **SIP/VoIP** SDP headers, **PPTP/GRE**, **TFTP**, and **H.323**). Basic Layer 3/4 NAT only rewrites packet headers; **NAT Helpers (ALG)** inspect and rewrite the embedded payload addresses so these sessions survive NAT. *(On MikroTik, manage them under `IP -> Firewall -> Service Ports`; disable unused helpers like `sip` if your PBX handles NAT traversal natively via STUN/ICE.)*

---

## 4. Vendor Configurations

### MikroTik RouterOS Configuration

> **RouterOS v6 vs v7 Note:** `/ip firewall nat` chains (`srcnat`, `dstnat`), actions (`masquerade`, `src-nat`, `dst-nat`, `redirect`, `netmap`), and Service Ports syntax are **100% identical** between RouterOS v6 and v7.

#### 1. Outbound Source NAT: `masquerade` vs `src-nat`

- Use **`action=masquerade`** when the WAN interface receives a **dynamic IP** (DHCP Client, PPPoE, LTE). When the WAN IP changes or flaps, RouterOS automatically purges stale connection tracking entries and adopts the new IP.
- Use **`action=src-nat`** with `to-addresses=<STATIC_WAN_IP>` when you have a **static public IP** (or multiple public IPs). It avoids extra route/interface IP lookup overhead on every new connection and preserves predictable source mapping.

```routeros
# Dynamic WAN IP (DHCP / PPPoE)
/ip firewall nat add chain=srcnat out-interface=ether1 action=masquerade comment="LAN to Internet (Dynamic WAN)"

# Static WAN IP (Recommended for dedicated static uplinks)
/ip firewall nat add chain=srcnat src-address=192.168.10.0/24 out-interface=ether1 \
    action=src-nat to-addresses=203.0.113.10 comment="LAN to Internet (Static WAN)"
```

#### 2. Inbound Destination NAT (Port Forwarding a Web Server)

Expose internal web server `192.168.1.10:80` via the router's public WAN IP `159.148.147.196:80`:

```routeros
/ip firewall nat add chain=dstnat dst-address=159.148.147.196 protocol=tcp dst-port=80 \
    action=dst-nat to-addresses=192.168.1.10 to-ports=80 comment="Port Forward HTTP to Web Server"

# Alternative when WAN IP is dynamic (match by in-interface instead of dst-address):
# /ip firewall nat add chain=dstnat in-interface=ether1 protocol=tcp dst-port=80 \
#     action=dst-nat to-addresses=192.168.1.10 to-ports=80
```

> **Firewall Filter Reminder:** Ensure your `forward` chain permits `connection-nat-state=dstnat` (already included in RouterOS default firewall configurations), otherwise the translated packet will be dropped after `dstnat`.

#### 3. Hairpin NAT (LAN Clients Accessing Internal Server via Public IP)

When a LAN client (`192.168.1.50`) opens `http://159.148.147.196` and the web server (`192.168.1.10`) sits in the **same subnet**, the server would reply directly to `192.168.1.50` over Layer 2—causing the client to drop the reply because it expected a response from `159.148.147.196`. **Hairpin NAT** forces return traffic back through the router:

```routeros
/ip firewall nat add chain=srcnat src-address=192.168.1.0/24 dst-address=192.168.1.10 \
    protocol=tcp dst-port=80 out-interface=ether2 action=masquerade comment="Hairpin NAT for Internal Web Server"
```

#### 4. Transparent Redirect (`action=redirect`)

`redirect` is a special form of `dstnat` that diverts packets to the **router itself** (for local DNS caching or transparent HTTP proxy):

```routeros
/ip firewall nat add chain=dstnat in-interface=ether2 protocol=udp dst-port=53 action=redirect to-ports=53
```

#### 5. Verification Commands (MikroTik)

```routeros
/ip firewall nat print stats
/ip firewall connection print where dst-address~"80"
/ip firewall service-port print
```

---

### Cisco IOS Configuration

Every Cisco IOS NAT deployment begins by marking Layer 3 interfaces as either **`ip nat inside`** (LAN/internal) or **`ip nat outside`** (WAN/Internet):

```cisco
interface GigabitEthernet0/0
 description Inside LAN
 ip address 10.1.1.1 255.255.255.0
 ip nat inside
 no shutdown

interface GigabitEthernet0/1
 description Outside WAN
 ip address 4.4.4.4 255.255.255.0
 ip nat outside
 no shutdown
```

#### 1. Static NAT (1:1) & Static Port Forwarding

```cisco
! 1:1 Static NAT (Inside Local 10.1.1.100 <-> Inside Global 4.4.4.2)
ip nat inside source static 10.1.1.100 4.4.4.2

! Static Port Forwarding (expose internal web server 10.1.1.10:80 on 4.4.4.4:80)
ip nat inside source static tcp 10.1.1.10 80 4.4.4.4 80 extendable
```

#### 2. Dynamic NAT (Pool-Based, No Overload)

```cisco
! 1. Identify eligible inside local hosts via Standard ACL
access-list 1 permit 10.1.1.0 0.0.0.255

! 2. Define the public IP pool
ip nat pool PUB_POOL 4.4.4.2 4.4.4.3 netmask 255.255.255.0

! 3. Bind ACL to NAT pool
ip nat inside source list 1 pool PUB_POOL
```

#### 3. PAT / NAT Overload (Many:1)

```cisco
! Option A: Interface-based PAT (most common — shares Gi0/1 IP)
access-list 1 permit 10.1.1.0 0.0.0.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload

! Option B: Pool-based PAT (uses a pool of one or more public IPs with port multiplexing)
ip nat pool PAT_POOL 4.4.4.2 4.4.4.3 netmask 255.255.255.0
ip nat inside source list 1 pool PAT_POOL overload
```

#### 4. Verification & Troubleshooting (Cisco IOS)

```cisco
show ip nat translations
show ip nat statistics
clear ip nat translation *
debug ip nat
```

---

### FortiGate NAT & Virtual IP (VIP) Summary

On **FortiGate (FortiOS)** firewalls, NAT is integrated directly into **Firewall Policies** (for outbound SNAT) and **Virtual IP (VIP) objects** (for inbound DNAT/Port Forwarding). Consider a mini-datacenter edge where FortiGate WAN is `203.99.88.100/24`, Service VLAN 10 is `172.16.0.1/24`, and an internal Web Server sits at `172.16.0.10/24`:

```text
  [ Public Internet ] ---> port2 (WAN: 203.99.88.100) [ FortiGate 200F ] LACP VLAN 10 (172.16.0.1) ---> [ Web Server 172.16.0.10 ]
```

#### 1. Outbound LAN-to-WAN NAT Policy

Enable NAT directly inside the outbound firewall policy (`Policy & Objects -> Firewall Policy -> NAT: Enabled -> Use Outgoing Interface Address`):

```text
config firewall policy
    edit 1
        set name "LAN-to-WAN-NAT"
        set srcintf "vlan10-service"
        set dstintf "port2-wan"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set logtraffic all
    next
end
```

#### 2. Inbound DNAT via Virtual IP (VIP) & Firewall Policy

In FortiOS, publishing a private server requires two steps: (1) create a **Virtual IP** (`Policy & Objects -> Virtual IPs`) mapping external public IP/port to internal private IP/port, and (2) reference that VIP as the **Destination** in a `WAN-to-LAN` Firewall Policy:

```text
config firewall vip
    edit "VIP-Web-Server"
        set extip 203.99.88.100
        set extintf "port2-wan"
        set portforward enable
        set protocol tcp
        set extport 80
        set mappedip "172.16.0.10"
        set mappedport 80
    next
end

config firewall policy
    edit 2
        set name "WAN-to-LAN-WebServer"
        set srcintf "port2-wan"
        set dstintf "vlan10-service"
        set srcaddr "all"
        set dstaddr "VIP-Web-Server"
        set action accept
        set schedule "always"
        set service "HTTP"
        set logtraffic all
    next
end
```

---

## 5. Related Hands-on Labs

Practice all three Cisco IOS NAT models step by step in our hands-on laboratories:

- [Lab 03: Static NAT Lab](/networking/03-network-services/labs/03-static-nat-lab/)
- [Lab 04: Dynamic NAT Lab](/networking/03-network-services/labs/04-dynamic-nat-lab/)
- [Lab 05: Port Address Translation (PAT) Lab](/networking/03-network-services/labs/05-pat-overload-lab/)
