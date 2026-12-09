---
title: "VPN & Tunneling Technologies"
linkTitle: "07. VPN & Tunneling"
description: "Site-to-site & remote VPNs: MikroTik L2TP/IPsec, SSTP, EoIP/GRE/IPIP, WireGuard, legacy PPTP warning, and Cisco GRE/IPsec."
weight: 7
category: "Network Security"
tags:
  - "vpn"
  - "tunneling"
  - "mikrotik"
  - "cisco"
  - "ipsec"
  - "wireguard"
  - "security"
  - "intermediate"
  - "advanced"
---

## 1. Overview

A **Tunnel** encapsulates an original network packet inside an outer transport header so private subnets or Layer 2 frames can traverse a routed public network (such as the Internet) and be decapsulated cleanly at the remote endpoint. A **Virtual Private Network (VPN)** pairs tunneling with strong **authentication** and **cryptographic encryption** to guarantee confidentiality and integrity across untrusted WAN links.

> **Linux-Native VPN Guides:** For deploying **WireGuard** (`wg-quick` / `systemd-networkd`) and **OpenVPN 2.6 + Easy-RSA** directly on Debian/Ubuntu Linux servers, see [Linux — 03. Networking & Security](/linux/debian-13/03-networking-security/).

---

## 2. VPN Architectures & Encapsulation Concepts

### Site-to-Site vs. Remote-Access VPN Topology

```text
SITE-TO-SITE VPN (Branch <-> HQ)
================================
[ LAN A: 192.168.10.0/24 ]                Encrypted Tunnel                 [ LAN B: 192.168.20.0/24 ]
           |                           (10.255.0.1 <-> 10.255.0.2)                    |
   +-------+--------+     Public WAN     +---------------------+     Public WAN     +-------+--------+
   | HQ Router (R1) |====================|   Untrusted WAN /   |====================| Branch (R2)    |
   | 203.0.113.10   |  (IPsec/WireGuard) |      Internet       |  (IPsec/WireGuard) | 198.51.100.20  |
   +----------------+                    +----------+----------+                    +----------------+
                                                    ^
                                                    | Remote-Access Tunnel
                                                    | (10.20.20.7 -> 10.20.20.1)
                                            +-------+--------+
                                            | Road Warrior   |
                                            | Laptop / Mobile|
                                            +----------------+
```

### Packet Encapsulation Flow

```text
Original LAN Packet:    [ Inner IP Header | TCP/UDP Payload ]
                                      |
                           Tunnel Encapsulation
                                      v
Transmitted WAN Packet: [ Outer Public IP | Tunnel/Crypto Header | Encrypted Inner Packet ]
                                      |
                           Remote Decapsulation
                                      v
Delivered LAN Packet:   [ Inner IP Header | TCP/UDP Payload ]
```

### Point-to-Point Tunnel Addressing (`/32` vs. `/30`)

- **PPP Point-to-Point (`/32`) Addressing:** PPP-based tunnels (L2TP, SSTP, PPTP, PPPoE) assign a single `/32` address to each tunnel endpoint without requiring a shared broadcast subnet; the remote endpoint IP automatically serves as the next-hop gateway.
- **Standard `/30` Addressing:** Layer 3 tunnels (GRE, IPIP, WireGuard, or multi-vendor links that do not support `/32` point-to-point addressing) conventionally assign a `/30` transit subnet (e.g., `10.255.0.1/30` and `10.255.0.2/30`).

---

## 3. MikroTik RouterOS Configuration

### Protocol Selection Matrix (RouterOS v6 vs. v7)

| Protocol | Ports / IP Proto | Encrypted by Default? | Layer | ROS v6 | ROS v7 | Production Recommendation |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **WireGuard** | UDP `51820` | **Yes** (ChaCha20-Poly1305) | L3 | No | **Yes** | **Preferred** modern Site-to-Site & Remote VPN |
| **L2TP + IPsec** | UDP `1701`, `500`, `4500` + ESP `50` | Only **with IPsec** | L3 (PPP) | Yes | Yes | Strong compatibility for Windows/macOS/mobile & ROS v6 |
| **SSTP** | TCP `443` | **Yes** (SSL/TLS) | L3 (PPP) | Yes | Yes | Useful when firewalls block UDP/ESP (Windows needs valid CA cert) |
| **EoIP / GRE / IPIP** | GRE `47` / IP `4` | **No** (add `ipsec-secret`!) | EoIP: L2; GRE/IPIP: L3 | Yes | Yes | Site-to-site routing or L2 bridging—always enable IPsec secret |
| **PPPoE** | Ethernet (`0x8863`/`0x8864`) | No | L2 (PPP) | Yes | Yes | ISP last-mile subscriber authentication (PADI discovery) |
| **PPTP** | TCP `1723` + GRE `47` | Weak (MPPE-128) | L3 (PPP) | Yes | Yes | **DEPRECATED — Insecure; lab/legacy reference only** |

### 3.1 Modern WireGuard VPN (RouterOS v7 — Recommended)

WireGuard operates in the Linux kernel in RouterOS v7 with minimal configuration overhead and high throughput:

```routeros
# ==================== HQ ROUTER (R1 — 203.0.113.10) ====================
/interface wireguard
add name=wg-hq listen-port=51820 comment="HQ WireGuard Tunnel"

# Retrieve generated public key to share with Branch R2:
# /interface wireguard print

/ip address
add address=10.255.10.1/30 interface=wg-hq

/interface wireguard peers
add interface=wg-hq public-key="<BRANCH_R2_PUBLIC_KEY>" \
    allowed-address=10.255.10.2/32,192.168.20.0/24 comment="Branch R2"

/ip route
add dst-address=192.168.20.0/24 gateway=10.255.10.2 comment="Route to Branch LAN"

# Allow UDP 51820 on Input Chain
/ip firewall filter
add chain=input protocol=udp dst-port=51820 action=accept comment="Allow WireGuard"

# ==================== BRANCH ROUTER (R2) ====================
/interface wireguard
add name=wg-branch listen-port=51820

/ip address
add address=10.255.10.2/30 interface=wg-branch

/interface wireguard peers
add interface=wg-branch public-key="<HQ_R1_PUBLIC_KEY>" \
    endpoint-address=203.0.113.10 endpoint-port=51820 \
    allowed-address=10.255.10.1/32,192.168.10.0/24 persistent-keepalive=25s

/ip route
add dst-address=192.168.10.0/24 gateway=10.255.10.1 comment="Route to HQ LAN"
```

### 3.2 L2TP over IPsec (RouterOS v6 & v7)

L2TP alone provides **no encryption**—always enforce `use-ipsec=required` with a strong Pre-Shared Key (PSK):

```routeros
# ==================== HQ L2TP/IPsec SERVER (R1) ====================
/interface l2tp-server server
set enabled=yes use-ipsec=required ipsec-secret="Str0ngIPsecPSK!2026" \
    default-profile=default-encryption

/ppp secret
add name=branch-r2 password="Str0ngUserP@ss!" service=l2tp \
    profile=default-encryption local-address=10.20.20.1 remote-address=10.20.20.2

/ip route
add dst-address=192.168.20.0/24 gateway=10.20.20.2 comment="Branch LAN via L2TP"

# Permit IPsec (UDP 500, 4500, ESP 50) & L2TP only inside IPsec policy
/ip firewall filter
add chain=input protocol=udp dst-port=500,4500 action=accept comment="Allow IKE/NAT-T"
add chain=input protocol=ipsec-esp action=accept comment="Allow IPsec ESP"
add chain=input protocol=udp dst-port=1701 ipsec-policy=in,ipsec action=accept \
    comment="Allow L2TP strictly inside IPsec"

# ==================== BRANCH L2TP/IPsec CLIENT (R2) ====================
/interface l2tp-client
add name=l2tp-to-hq connect-to=203.0.113.10 user=branch-r2 password="Str0ngUserP@ss!" \
    use-ipsec=yes ipsec-secret="Str0ngIPsecPSK!2026" profile=default-encryption disabled=no

/ip route
add dst-address=192.168.10.0/24 gateway=10.20.20.1 comment="HQ LAN via L2TP"
```

### 3.3 SSTP, EoIP, GRE & IPIP Tunnels

- **SSTP (TCP 443):** Ideal for traversing restrictive NAT/firewalls. RouterOS-to-RouterOS SSTP works without manual CA import, whereas Windows clients require a valid trusted SSL certificate (`/system certificate`).
- **GRE (IP Protocol 47) & IPIP (IP Protocol 4):** Lightweight point-to-point Layer 3 tunnels (GRE supports multicast/OSPF over the tunnel). Always set `ipsec-secret` so RouterOS auto-generates an IPsec transport SA protecting the tunnel.
- **EoIP (Ethernet over IP):** MikroTik-proprietary Layer 2 tunnel over GRE that can be bridged into a local Ethernet bridge to stretch a VLAN across WAN sites.

```routeros
# Encrypted GRE Tunnel Example (R1 <-> R2)
# On R1 (Public IP 203.0.113.10):
/interface gre
add name=gre-to-r2 local-address=203.0.113.10 remote-address=198.51.100.20 \
    ipsec-secret="Str0ngTunnelSecret!" allow-fast-path=no
/ip address add address=10.255.0.1/30 interface=gre-to-r2

# On R2 (Public IP 198.51.100.20):
/interface gre
add name=gre-to-r1 local-address=198.51.100.20 remote-address=203.0.113.10 \
    ipsec-secret="Str0ngTunnelSecret!" allow-fast-path=no
/ip address add address=10.255.0.2/30 interface=gre-to-r1

# Encrypted EoIP Tunnel Example (Layer 2 Stretch — tunnel-id MUST match on both ends)
/interface eoip
add name=eoip-to-r2 remote-address=198.51.100.20 tunnel-id=101 \
    ipsec-secret="Str0ngTunnelSecret!" allow-fast-path=no
```

### 3.4 Legacy PPTP Reference (Deprecated — Security Warning)

> **CRITICAL SECURITY WARNING — DO NOT USE PPTP IN PRODUCTION:**
> **PPTP** relies on **MS-CHAPv2** authentication and **MPPE-128** (RC4) encryption, which are cryptographically broken and can be cracked offline in hours using commodity hardware. Modern operating systems (macOS, iOS, recent Android) have removed PPTP client support entirely. The reference below is provided **strictly for understanding legacy MTCNA/MTCRE exams and migrating existing deployments** to WireGuard, IKEv2/IPsec, or L2TP/IPsec.

PPTP uses **TCP port `1723`** for control and **IP Protocol `47` (GRE)** for encapsulated traffic (and requires the PPTP NAT helper when traversing NAT):

```routeros
# Legacy PPTP Server (Office A — Requires static public IP for stability)
/interface pptp-server server set enabled=yes default-profile=default-encryption
/ppp secret
add name=office-b password="<password>" service=pptp profile=default-encryption \
    local-address=10.20.20.1 remote-address=10.20.20.2
add name=client2 password="<password>" service=pptp profile=default-encryption \
    local-address=10.20.20.1 remote-address=10.20.20.7

# Legacy PPTP Client (Office B)
/interface pptp-client
add name=pptp-to-office-a connect-to=203.0.113.10 user=office-b password="<password>" \
    profile=default-encryption disabled=no

# Bidirectional Static Routes over the PPTP Tunnel
# Office A: /ip route add dst-address=192.168.20.0/24 gateway=10.20.20.2
# Office B: /ip route add dst-address=192.168.10.0/24 gateway=10.20.20.1
```

---

## 4. Cisco IOS Configuration

Cisco IOS commonly pairs **GRE** (which carries unicast, multicast, and dynamic routing protocols like OSPF/EIGRP) with **IPsec Tunnel Protection** (`GRE over IPsec`) using modern **IKEv2** key exchange and **AES-256 / SHA-256** cryptography.

### 4.1 GRE over IPsec (IKEv2) Site-to-Site Tunnel

```cisco
! ==================== ON HQ ROUTER (R1 — WAN: 203.0.113.10) ====================
! 1. IKEv2 Proposal & Policy (Phase 1 — Modern AES-256 + SHA-256 + DH Group 14)
crypto ikev2 proposal IKEV2_PROP
 encryption aes-cbc-256
 integrity sha256
 group 14
!
crypto ikev2 policy IKEV2_POL
 proposal IKEV2_PROP
!
! 2. IKEv2 Keyring & Profile
crypto ikev2 keyring VPN_KEYS
 peer BRANCH_R2
  address 198.51.100.20
  pre-shared-key Str0ngCiscoIKEv2PSK!
!
crypto ikev2 profile IKEV2_PROF
 match identity remote address 198.51.100.20 255.255.255.255
 authentication remote pre-share
 authentication local pre-share
 keyring local VPN_KEYS
!
! 3. IPsec Transform Set & Profile (Phase 2 — ESP AES-256 + SHA-256 HMAC)
crypto ipsec transform-set ESP_AES256_SHA256 esp-aes 256 esp-sha256-hmac
 mode transport
!
crypto ipsec profile GRE_IPSEC_PROF
 set transform-set ESP_AES256_SHA256
 set ikev2-profile IKEV2_PROF
 set pfs group14
!
! 4. GRE Tunnel Interface Protected by IPsec
interface Tunnel0
 description Encrypted GRE-over-IPsec to Branch R2
 ip address 10.255.0.1 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/0
 tunnel destination 198.51.100.20
 tunnel mode gre ip
 tunnel protection ipsec profile GRE_IPSEC_PROF
 no shutdown
!
! 5. Route Remote Branch LAN via Tunnel0 (or run OSPF over Tunnel0)
ip route 192.168.20.0 255.255.255.0 10.255.0.2
```

*(Mirror the peer address, tunnel destination `203.0.113.10`, tunnel IP `10.255.0.2/30`, and static route on Branch Router R2.)*

### 4.2 Cisco VPN Verification & Troubleshooting Commands

```cisco
Router# show interface Tunnel0
Router# show crypto ikev2 sa detailed
Router# show crypto ipsec sa
Router# show crypto session
Router# clear crypto session
```

> **MTU / MSS Best Practice:** Encapsulating IP + GRE + IPsec headers adds ~60–90 bytes of overhead. Setting `ip mtu 1400` and `ip tcp adjust-mss 1360` on tunnel interfaces prevents silent PMTUD blackholing and broken HTTPS loads over VPN links.

---

## 5. Next Steps

Proceed to the [Hands-on Security Labs](/networking/04-network-security/labs/) to build, test, and verify ACLs and stateful firewall defenses directly in lab topologies.
