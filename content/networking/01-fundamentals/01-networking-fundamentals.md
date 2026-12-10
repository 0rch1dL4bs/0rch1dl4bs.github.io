---
title: "Networking Fundamentals"
linkTitle: "01. Networking Fundamentals"
weight: 10
description: "Core networking concepts for beginners: what a network is, LAN vs. WAN, clients and servers, frames vs. packets, TCP vs. UDP, and well-known ports."
level: "Beginner"
tags: ["networking", "beginner", "lan", "wan", "tcp", "udp", "ports"]
---

## Introduction

### What You Will Learn
- What a computer network is and the roles of clients, servers, switches, and routers.
- The difference between Local Area Networks (LANs) and Wide Area Networks (WANs).
- How data is structured into frames, packets, and segments as it moves across links.
- How TCP and UDP differ and which well-known ports common IT services rely on.

### Why It Matters
Every modern technology—web applications, cloud servers, databases, DNS, and remote administration—depends on predictable network communication. Knowing how hosts request services over TCP or UDP ports gives you immediate clarity when configuring firewalls, troubleshooting connectivity, or reading system logs.

### Prerequisites
- Basic familiarity with using a computer and a terminal/command prompt. No prior networking background is required.

---

## Fundamentals

A **computer network** is two or more devices connected by physical cables (copper Ethernet, fiber optics) or wireless radio (Wi-Fi, cellular) so they can exchange data and share resources.

At its simplest, network communication relies on three ingredients:
1. **Endpoints (Hosts):** Devices that originate or consume data—laptops, smartphones, Linux servers, printers, and IoT sensors.
2. **Intermediary Devices:** Infrastructure that forwards data between endpoints—**switches** connect devices inside a local network, **wireless access points** bridge Wi-Fi clients onto wired networks, and **routers** forward traffic between separate networks.
3. **Protocols:** Agreed-upon rules (such as Ethernet, IP, TCP, and HTTP) that define message formats, addressing, timing, and error handling so devices built by different vendors can interoperate.

### Client-Server vs. Peer-to-Peer Models
- **Client-Server:** A **client** (such as a web browser or SSH client) initiates a request to a **server** (such as an HTTPS web server or DNS resolver) that listens continuously on a known address and port. Most enterprise and internet services follow this model.
- **Peer-to-Peer (P2P):** Devices act as both clients and servers simultaneously, sharing files or state directly without a single centralized server.

### LAN vs. WAN
- **Local Area Network (LAN):** A high-speed network covering a single geographic site—such as a home, office floor, or campus building—typically managed by one organization using Ethernet switches and Wi-Fi.
- **Wide Area Network (WAN):** A network that interconnects multiple LANs across cities, countries, or continents using service provider links (fiber leased lines, broadband, 5G, or the public internet).

---

## Core Concepts

### How Data Moves: Frames, Packets, and Segments

Network protocols break application data into small, manageable chunks and wrap each chunk with addressing headers:

```mermaid
flowchart LR
    C["Client Laptop<br/>192.168.10.25<br/>Ephemeral Port 52410"]
    SW["LAN Switch<br/>Forwards Layer 2 Frames<br/>(MAC Addresses)"]
    R["Edge Router<br/>Forwards Layer 3 Packets<br/>(IP Addresses)"]
    S["Web Server<br/>93.184.216.34<br/>TCP Port 443 (HTTPS)"]

    C -->|"Ethernet Frame"| SW -->|"Ethernet Frame"| R -->|"WAN Link / IP Packet"| S
```

| Unit Name | Primary Layer | Addressing Used | Scope |
| :--- | :--- | :--- | :--- |
| **Segment / Datagram** | Transport (TCP/UDP) | Source & Destination **Port Numbers** | Application-to-application on endpoints |
| **Packet** | Network (IP) | Source & Destination **IP Addresses** | End-to-end across multiple routers |
| **Frame** | Data Link (Ethernet) | Source & Destination **MAC Addresses** | Hop-by-hop within a single local network |

### TCP vs. UDP

At the Transport layer, almost all IP traffic uses either **TCP** (Transmission Control Protocol) or **UDP** (User Datagram Protocol):

| Characteristic | TCP (RFC 9293) | UDP (RFC 768) |
| :--- | :--- | :--- |
| **Connection Model** | Connection-oriented (3-way handshake: `SYN` → `SYN-ACK` → `ACK`) | Connectionless (sends datagrams immediately without a handshake) |
| **Reliability** | Guaranteed delivery with acknowledgments and retransmissions | Best-effort delivery; lost packets are not retransmitted by UDP |
| **Ordering** | Sequence numbers reassemble bytes in exact order | No built-in ordering; application handles order if needed |
| **Header Overhead** | 20 bytes minimum | 8 bytes fixed |
| **Best Suited For** | Web browsing (HTTPS), SSH, email (SMTP/IMAP), file transfers, databases | DNS queries, DHCP, NTP time sync, VoIP, video conferencing, WireGuard VPN |

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Note over Client,Server: TCP Three-Way Handshake
    Client->>Server: SYN (Seq = x)
    Server->>Client: SYN-ACK (Seq = y, Ack = x + 1)
    Client->>Server: ACK (Ack = y + 1)
    Note over Client,Server: Reliable Data Exchange Begins
```

### Ports and Well-Known Services

An IP address identifies a **device**, while a **16-bit port number (`0`–`65535`)** identifies a specific **application or service** running on that device:
- **Well-Known Ports (`0`–`1023`):** Assigned by IANA to core internet and system services.
- **Registered Ports (`1024`–`49151`):** Used by vendor and user applications (databases, web apps, VPNs).
- **Dynamic / Ephemeral Ports (`49152`–`65535`):** Temporarily chosen by client operating systems for outbound connections.

| Port | Protocol | Service | Purpose |
| :--- | :--- | :--- | :--- |
| **22** | TCP | SSH | Encrypted remote command-line administration and file transfer (SFTP) |
| **53** | UDP / TCP | DNS | Translating domain names (e.g., `example.com`) into IP addresses |
| **67 / 68** | UDP | DHCP | Automatically assigning IP addresses, subnet masks, gateways, and DNS |
| **80** | TCP | HTTP | Unencrypted web traffic (typically redirected to HTTPS) |
| **123** | UDP | NTP | Synchronizing system clocks across servers and network gear |
| **443** | TCP / UDP | HTTPS | Encrypted web traffic over TLS (UDP/443 is used by HTTP/3 QUIC) |
| **51820** | UDP | WireGuard | Modern, lightweight encrypted VPN tunneling |

---

## Practical Examples

You can inspect active network interfaces, listening ports, and live reachability directly from any modern Linux workstation using standard read-only commands.

### 1. Inspect Local IP Interfaces
```bash
ip -brief address show
```
Example output:
```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0             UP             192.168.10.25/24 fe80::a00:27ff:fe4e:66a1/64
```

### 2. List Listening TCP and UDP Services
Use `ss` (Socket Statistics) to see which local ports are listening for client connections:
```bash
ss -tulnp
```
- `-t`: TCP sockets
- `-u`: UDP sockets
- `-l`: Listening sockets only
- `-n`: Show numeric port numbers instead of service names
- `-p`: Show the owning process (requires root/sudo for other users' processes)

### 3. Verify Basic Network Reachability
Send four ICMP Echo Requests to test end-to-end IP connectivity and measure round-trip latency:
```bash
ping -c 4 1.1.1.1
```

---

## Knowledge Check

1. **A host sends a web request from its browser to a remote HTTPS server. Which port number is used on the server, and what kind of port number does the client choose for itself?**
<details>
<summary>Show Answer</summary>
The server listens on well-known TCP port <strong>443</strong> (HTTPS), while the client operating system selects a temporary <strong>ephemeral port</strong> (typically in the 49152–65535 range, or the OS's configured ephemeral range) as its source port.
</details>

2. **Why do real-time applications like VoIP voice calls and DNS lookups typically use UDP instead of TCP?**
<details>
<summary>Show Answer</summary>
UDP avoids the latency of TCP's 3-way handshake and retransmission delays. In VoIP, waiting to retransmit a lost 20 ms audio packet causes choppy audio; for DNS, a single small request/response is much faster over UDP (with TCP fallback when needed for large responses or zone transfers).
</details>

3. **What is the core difference between a switch and a router in a small office network?**
<details>
<summary>Show Answer</summary>
A <strong>switch</strong> connects devices inside the same local network (LAN) and forwards Layer 2 frames using MAC addresses. A <strong>router</strong> connects different networks together (such as your office LAN and an ISP WAN) and forwards Layer 3 packets using IP addresses.
</details>

---

## Further Reading

- [RFC 9293 — Transmission Control Protocol (TCP)](https://datatracker.ietf.org/doc/html/rfc9293)
- [RFC 768 — User Datagram Protocol (UDP)](https://datatracker.ietf.org/doc/html/rfc768)
- [IANA Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- **Next Module:** [02. OSI and TCP/IP Models](/networking/01-fundamentals/02-osi-and-tcpip-models/)
