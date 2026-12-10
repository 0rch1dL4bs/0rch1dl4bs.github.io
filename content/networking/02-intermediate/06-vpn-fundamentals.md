---
title: "VPN Fundamentals"
linkTitle: "06. VPN Fundamentals"
weight: 60
description: "Understand site-to-site vs. remote-access VPNs, tunneling and encryption fundamentals, and compare WireGuard, IPsec (IKEv2), and OpenVPN safely."
level: "Intermediate"
tags: ["networking", "intermediate", "vpn", "wireguard", "ipsec", "openvpn", "encryption"]
---

## Introduction

### What You Will Learn
- How **Virtual Private Networks (VPNs)** create encrypted tunnels over untrusted networks like the public internet.
- The architectural difference between **Site-to-Site VPNs** and **Remote-Access VPNs** (plus split-tunnel vs. full-tunnel routing).
- Strengths, trade-offs, and protocols of **WireGuard**, **IPsec (IKEv2)**, and **OpenVPN**.
- Why legacy protocols like **PPTP** are cryptographically broken and must never be deployed.

### Why It Matters
Remote employees, multi-branch offices, and hybrid cloud infrastructure all rely on VPN tunnels to reach private RFC 1918 resources without exposing internal services directly to the public internet.

### Prerequisites
- [03. Network Address Translation (NAT)](/networking/02-intermediate/03-nat/)
- [05. Firewall Fundamentals](/networking/02-intermediate/05-firewall-fundamentals/)

---

## Fundamentals

A **VPN (Virtual Private Network)** combines two core mechanisms:
1. **Tunneling (Encapsulation):** Wraps an original private IP packet (e.g., `10.10.0.25 → 10.20.0.10`) inside a new outer IP/UDP/TCP packet addressed between two public VPN endpoints (`203.0.113.10 → 198.51.100.20`).
2. **Cryptography:** Protects the encapsulated packet with:
   - **Confidentiality (Encryption):** Scrambles payloads using modern authenticated ciphers (e.g., `ChaCha20-Poly1305` or `AES-256-GCM`).
   - **Integrity:** Detects any tampering in transit.
   - **Authentication:** Verifies peer identity via public/private key pairs or X.509 digital certificates (managed under `/certificate` on MikroTik RouterOS v7).

### Site-to-Site vs. Remote-Access VPN

```mermaid
flowchart LR
    subgraph SITEA["HQ Office (10.10.0.0/24)"]
        PCA["HQ Server"] --- GWA["HQ VPN Gateway<br/>203.0.113.10"]
    end

    subgraph SITEB["Branch Office (10.20.0.0/24)"]
        GWB["Branch Gateway<br/>198.51.100.20"] --- PCB["Branch PC"]
    end

    REM["Remote Laptop<br/>(VPN Client)"]

    GWA <==>|"Site-to-Site Encrypted Tunnel<br/>(Always-On Gateway ↔ Gateway)"| GWB
    REM <==>|"Remote-Access Tunnel<br/>(User Client ↔ HQ Gateway)"| GWA
```

- **Site-to-Site VPN:** Connects two routers/firewalls permanently so entire subnets (`10.10.0.0/24` ↔ `10.20.0.0/24`) communicate transparently without installing VPN software on every office PC.
- **Remote-Access VPN:** Runs a client application on an individual laptop or mobile device to connect securely back to the corporate gateway.
  - **Split Tunnel:** Only traffic destined for corporate private subnets enters the VPN; normal web browsing goes directly out the user's local internet connection.
  - **Full Tunnel (`0.0.0.0/0`):** All traffic routes through the VPN gateway—providing full inspection on untrusted public Wi-Fi at the cost of extra gateway bandwidth.

---

## Core Concepts

### Comparing Modern VPN Protocols

| Feature | WireGuard | IPsec (IKEv2 / ESP) | OpenVPN |
| :--- | :--- | :--- | :--- |
| **Transport & Port** | UDP (`51820` default) | UDP `500` (IKE) & `4500` (NAT-T), IP Proto `50` (ESP) | UDP `1194` (recommended) or TCP `443` |
| **Cryptography** | Fixed modern suite (`Noise`, `Curve25519`, `ChaCha20-Poly1305`, `BLAKE2s`) | Negotiable (use `IKEv2` + `AES-256-GCM` + `SHA-256` / `DH Group 14+`) | TLS 1.3 control channel + `AES-256-GCM` / `ChaCha20-Poly1305` data channel |
| **Performance** | Very high (kernel-space, minimal ~4,000-line codebase) | High (hardware AES-NI acceleration on enterprise routers) | Moderate (improved with OpenVPN DCO kernel offload) |
| **Firewall Traversal** | Fast over UDP; silent to unauthorized scanners | Requires NAT-T (`UDP/4500`) across NAT devices | Excellent fallback over `TCP/443` on restrictive hotel/corporate Wi-Fi |
| **Best Use Cases** | Modern site-to-site, Linux/MikroTik/cloud mesh, mobile roaming | Multi-vendor enterprise site-to-site (Cisco ↔ MikroTik ↔ Cloud VPCs) | Mature remote-access deployments needing X.509 PKI + TCP/443 fallback |

> **Security Warning — Never Deploy PPTP (or Unencrypted L2TP):**
> **PPTP (Point-to-Point Tunneling Protocol)** relies on obsolete MS-CHAPv2 / MPPE cryptography that can be cracked offline in minutes. Similarly, **IKEv1 with Aggressive Mode** and **DES/3DES/MD5/SHA-1** ciphers are deprecated. Always deploy **WireGuard**, **IPsec IKEv2**, or **OpenVPN (TLS)** instead.

---

## Practical Examples

### 1. MikroTik RouterOS v7: Native WireGuard Site-to-Site / Remote Gateway

RouterOS v7 includes native kernel-level WireGuard support, making setup concise and fast:

```routeros
# 1. Create the WireGuard interface (generates a Curve25519 key pair automatically)
/interface wireguard add name=wg0 listen-port=51820

# 2. Assign a tunnel subnet IP to the local gateway
/ip address add address=10.255.0.1/24 interface=wg0

# 3. Add a remote peer using its public key and allowed subnets
/interface wireguard peers add interface=wg0 \
    public-key="<REMOTE_PEER_PUBLIC_KEY>" \
    allowed-address=10.255.0.2/32,10.20.0.0/24 \
    persistent-keepalive=25s

# 4. Route the remote branch subnet across the WireGuard tunnel
/ip route add dst-address=10.20.0.0/24 gateway=wg0

# 5. Permit WireGuard UDP/51820 on the router's WAN input chain
/ip firewall filter add chain=input in-interface-list=WAN protocol=udp \
    dst-port=51820 action=accept place-before=0 \
    comment="Allow WireGuard VPN"
```

Verify active WireGuard handshake timestamps and byte counters:
```routeros
/interface wireguard print
/interface wireguard peers print detail
```

### 2. Inspecting WireGuard Status on a Linux Client
```bash
sudo wg show
```
Look for `latest handshake:` (should be under ~2 minutes on active peers) and incrementing `transfer: ... received, ... sent` counters.

### 3. Managing X.509 Certificates on RouterOS v7 (For IKEv2 / OpenVPN PKI)
When deploying certificate-based IKEv2 or OpenVPN tunnels on RouterOS v7, manage your CA and server/client certificates under the `/certificate` menu (verifying validity dates and CRLs):
```routeros
/certificate print detail
```

---

## Knowledge Check

1. **Why does WireGuard stay completely silent when probed by an unauthorized port scanner on UDP/51820?**
<details>
<summary>Show Answer</summary>
WireGuard drops any packet that does not cryptographically authenticate against a pre-configured peer's public key—sending <strong>zero response</strong> to unknown senders, which prevents scanners from fingerprinting the service or triggering handshake DoS floods.
</details>

2. **Why is PPTP unacceptable even for a quick temporary remote-access lab?**
<details>
<summary>Show Answer</summary>
PPTP's authentication (MS-CHAPv2) and encryption (MPPE/RC4) are cryptographically broken and can be cracked rapidly using publicly available tools, giving a false sense of security. Use WireGuard, IPsec IKEv2, or OpenVPN instead.
</details>

3. **When should you choose a Full-Tunnel remote-access VPN over a Split-Tunnel VPN?**
<details>
<summary>Show Answer</summary>
Choose a <strong>Full-Tunnel</strong> VPN when remote users operate on untrusted networks (such as public airport/cafe Wi-Fi) or when security policy requires all outbound internet traffic to pass through corporate DNS filtering and perimeter firewalls.
</details>

---

## Further Reading

- [WireGuard — Protocol & Cryptography Whitepaper](https://www.wireguard.com/protocol/)
- [RFC 7296 — Internet Key Exchange Protocol Version 2 (IKEv2)](https://datatracker.ietf.org/doc/html/rfc7296)
- [MikroTik Documentation — WireGuard (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/69664792/WireGuard)
- **Next Module:** [07. Network Troubleshooting](/networking/02-intermediate/07-network-troubleshooting/)
