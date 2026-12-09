---
title: "OSI & TCP/IP Reference Models"
linkTitle: "01. OSI & TCP/IP Models"
description: "OSI 7-layer vs TCP/IP 4-layer models, packet encapsulation, Ethernet/IP/TCP/UDP headers, TCP 3-way handshake, and common ports."
weight: 1
category: "Networking Fundamentals"
tags: ["fundamentals", "osi", "tcp-ip", "protocols", "beginner"]
---

## 1. Overview

Modern networks interconnect billions of heterogeneous devices—servers, routers, switches, firewalls, and endpoints—by breaking communication into standardized, modular layers. Two architectural models govern how network engineers design, analyze, and troubleshoot packet flows:

- **OSI (Open Systems Interconnection) Model**: A 7-layer conceptual reference model developed by ISO. Engineers use OSI layer numbers daily as a precise troubleshooting vocabulary (e.g., *"Layer 2 loop"*, *"Layer 3 routing"*, *"Layer 4 port filtering"*).
- **TCP/IP (DoD) Model**: A 4-layer practical protocol suite that powers the Internet and enterprise LANs/WANs.

---

## 2. OSI 7-Layer vs TCP/IP 4-Layer Mapping

Each layer provides a well-defined service to the layer directly above it and relies on the layer directly below it.

| OSI Layer | OSI Name | PDU Name | TCP/IP Layer | Key Functions & Devices | Representative Protocols / Standards |
|:---------:|----------|----------|--------------|-------------------------|--------------------------------------|
| **7** | Application | Data | **Application** | End-user network services and APIs | HTTP/HTTPS, DNS, DHCP, SSH, SMTP, SNMP, FTP/TFTP, NTP |
| **6** | Presentation | Data | **Application** | Data formatting, encoding, compression, encryption/decryption | TLS/SSL, MIME, JSON, UTF-8, JPEG |
| **5** | Session | Data | **Application** | Session establishment, checkpointing, and teardown | RPC, NetBIOS, TLS session state, SIP |
| **4** | Transport | **Segment** (TCP) / **Datagram** (UDP) | **Transport** (Host-to-Host) | Process-to-process port addressing, reliability, flow & congestion control | **TCP**, **UDP**, QUIC |
| **3** | Network | **Packet** | **Internet** | Logical addressing (IP), path selection, fragmentation, **Routers** | **IPv4**, **IPv6**, **ICMP**, OSPF, BGP, EIGRP, IPsec |
| **2** | Data Link | **Frame** | **Network Access** (Link) | Physical addressing (MAC), framing, error detection (FCS), **Switches / Bridges** | Ethernet (IEEE 802.3), IEEE 802.1Q (VLAN), Wi-Fi (802.11), ARP, PPP, LACP |
| **1** | Physical | **Bits** | **Network Access** (Link) | Electrical voltages, optical light pulses, RF signals, connectors, cables | 1000BASE-T (Cat5e/Cat6 RJ-45), 10GBASE-SR/LR (Fiber LC), Wi-Fi PHY |

> **Layer Boundaries in Troubleshooting:**
> - **Layer 1 (Physical):** Link light off, bad SFP optic, damaged cable, duplex/speed mismatch.
> - **Layer 2 (Data Link):** Missing MAC entry, wrong VLAN tag, STP blocked port, ARP failure.
> - **Layer 3 (Network):** Wrong IP/subnet mask, missing route, TTL expired, ICMP unreachable.
> - **Layer 4 (Transport):** Firewall blocking TCP/UDP port, service not listening, TCP RST/timeout.
> - **Layer 7 (Application):** DNS NXDOMAIN, TLS certificate error, HTTP 502/403, wrong credentials.

---

## 3. Encapsulation & Decapsulation

When an application sends data, each layer adds its own protocol header (and at Layer 2, a trailer) as the payload moves **down** the stack (**encapsulation**). As the receiving host moves the data **up** the stack from Layer 1 to Layer 7, each layer inspects and **strips** its corresponding header (**decapsulation**).

```text
  SENDER (Encapsulation: L7 -> L1)                        RECEIVER (Decapsulation: L1 -> L7)
  ================================                        ==================================

  +-----------------------------+                         +-----------------------------+
  | L7-L5: Application Data     |                         | L7-L5: Application Data     |
  +-----------------------------+                         +-----------------------------+
                 |  Add L4 Header                                        ^  Strip L4 Header
                 v                                                       |
  +--------+--------------------+                         +--------+--------------------+
  | TCP/UDP| Application Data   |  <-- Segment/Datagram   | TCP/UDP| Application Data   |
  +--------+--------------------+                         +--------+--------------------+
                 |  Add L3 Header                                        ^  Strip L3 Header
                 v                                                       |
  +----+--------+---------------+                         +----+--------+---------------+
  | IP | TCP/UDP| Data          |  <-- Packet             | IP | TCP/UDP| Data          |
  +----+--------+---------------+                         +----+--------+---------------+
                 |  Add L2 Header + FCS                                  ^  Verify FCS & Strip L2
                 v                                                       |
  +-----+----+--------+----+----+                         +-----+----+--------+----+----+
  | Eth | IP | TCP/UDP|Data|FCS |  <-- Frame              | Eth | IP | TCP/UDP|Data|FCS |
  +-----+----+--------+----+----+                         +-----+----+--------+----+----+
                 |  Serialize to Bits                                    ^  Receive Bits
                 v                                                       |
  ========[ 010110100110... Physical Medium (Copper / Fiber / RF) ]======+
```

> **What Happens at Intermediate Devices?**
> - A **Layer 2 Switch** decapsulates only up to **Layer 2** to read the Destination MAC and VLAN tag, then forwards the frame without modifying the IP or TCP headers.
> - A **Layer 3 Router** strips the Layer 2 frame header, inspects the **Layer 3 IP header** (decrements TTL, recalculates the IP header checksum, performs a routing table lookup), and re-encapsulates the packet in a **new Layer 2 header** for the outgoing link.

---

## 4. Core Protocol Headers

### 4.1 Ethernet II Frame Header (Layer 2)

```text
+----------+-----+----------------+----------------+-----------+------------------+-------+
| Preamble | SFD | Dest MAC       | Src MAC        | EtherType | Payload (Data)   |  FCS  |
| 7 Bytes  | 1 B | 6 Bytes        | 6 Bytes        | 2 Bytes   | 46 - 1500 Bytes  | 4 B   |
+----------+-----+----------------+----------------+-----------+------------------+-------+
```

- **Preamble (7 B) & SFD (1 B):** Alternating `10101010` bits followed by `10101011` to synchronize receiver clocks and mark frame start.
- **Destination / Source MAC (6 B each):** 48-bit hexadecimal hardware addresses (e.g., `00:11:22:DD:EE:FF`). The first 24 bits are the vendor OUI; the broadcast MAC is `FF:FF:FF:FF:FF:FF`.
- **EtherType (2 B):** Identifies the encapsulated Layer 3 payload (`0x0800` = IPv4, `0x0806` = ARP, `0x86DD` = IPv6, `0x8100` = IEEE 802.1Q VLAN tag).
- **Payload (46–1500 B):** Standard Ethernet MTU is **1500 bytes** (padded to 46 bytes if smaller so the minimum frame size is 64 bytes).
- **FCS (4 B):** Frame Check Sequence (CRC-32) used to detect corrupted frames; damaged frames are silently dropped.

### 4.2 IPv4 Packet Header (Layer 3)

Standard IPv4 headers are **20 bytes** (without optional fields).

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |  DSCP / ECN   |          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|     Fragment Offset     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |   Protocol    |        Header Checksum        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source IP Address                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination IP Address                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if IHL > 5)                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Engineering Role |
|-------|------|------------------|
| **Version** | 4 bits | Always `4` for IPv4. |
| **IHL** | 4 bits | Internet Header Length in 32-bit words (default `5` = 20 bytes). |
| **DSCP / ECN** | 8 bits | Quality of Service (QoS) traffic class marking and Explicit Congestion Notification (historically ToS). |
| **Total Length** | 16 bits | Total IP packet size (header + payload), max 65,535 bytes. |
| **Identification / Flags / Fragment Offset** | 32 bits | Controls IP fragmentation and reassembly if a packet exceeds a link's MTU. |
| **Time to Live (TTL)** | 8 bits | Hop limit decremented by 1 at every router. Dropped when TTL reaches `0` (sending ICMP *Time Exceeded*) to prevent routing loops. |
| **Protocol** | 8 bits | Identifies the Layer 4 payload (`1` = ICMP, `6` = TCP, `17` = UDP, `47` = GRE, `50` = ESP, `89` = OSPF). |
| **Header Checksum** | 16 bits | Integrity check of the IPv4 header only (recalculated at every hop because TTL changes). |
| **Source / Destination IP** | 32 bits each | Logical IPv4 addresses of sender and receiver. |

> **Operating System Default TTL Values (Useful for Diagnostics):**
> - **Linux / macOS / Android / iOS / MikroTik RouterOS:** `64`
> - **Windows (Desktop & Server):** `128`
> - **Cisco IOS:** `255`
>
> Seeing `ttl=61` in a `ping` reply from a Linux server immediately tells you the packet traversed `64 - 61 = 3` router hops.

### 4.3 TCP vs UDP Headers (Layer 4)

**TCP Header (20 bytes minimum)** carries sequence numbers, acknowledgment numbers, control flags (`SYN`, `ACK`, `FIN`, `RST`, `PSH`, `URG`), and a receive window size for reliable delivery:

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Sequence Number                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Acknowledgment Number                      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Offset| Res |C|E|U|A|P|R|S|F|            Window Size          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|           Checksum            |         Urgent Pointer        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

**UDP Header (8 bytes fixed)** omits state tracking, sequencing, and flow control for minimal overhead and low latency:

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|            Length             |           Checksum            |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

---

## 5. Transport Layer: TCP vs UDP & ICMP

### 5.1 TCP Three-Way Handshake & Connection Lifecycle

TCP is **connection-oriented** and guarantees reliable, ordered byte-stream delivery through:
- **Sequence & Acknowledgment Numbers**: Detects lost or out-of-order segments and triggers retransmission.
- **Flow Control (Sliding Window)**: Prevents a fast sender from overwhelming a slower receiver's buffer.
- **Segment Size Control (MSS)**: Negotiates Maximum Segment Size (typically `1460` bytes over standard 1500-byte Ethernet) to avoid IP fragmentation.
- **Congestion Control**: Dynamically scales sending rate when packet loss or ECN indicates network congestion.

```mermaid
sequenceDiagram
    participant C as Client (Ephemeral Port 54321)
    participant S as Server (Port 443)
    Note over C,S: 3-Way Handshake (Connection Setup)
    C->>S: SYN (Seq=100, MSS=1460)
    S->>C: SYN-ACK (Seq=300, Ack=101, MSS=1460)
    C->>S: ACK (Seq=101, Ack=301)
    Note over C,S: Bidirectional Data Transfer (ESTABLISHED)
    C->>S: PSH-ACK (Application Request)
    S->>C: PSH-ACK (Application Response)
    Note over C,S: Graceful 4-Way Teardown
    C->>S: FIN-ACK
    S->>C: ACK
    S->>C: FIN-ACK
    C->>S: ACK
```

### 5.2 TCP vs UDP Comparison

| Characteristic | TCP (Protocol 6) | UDP (Protocol 17) |
|----------------|------------------|-------------------|
| **Connection Model** | Connection-oriented (3-way handshake) | Connectionless (fire-and-forget) |
| **Reliability** | Guaranteed delivery with retransmissions | Best-effort (no built-in recovery) |
| **Ordering** | Strict byte ordering via sequence numbers | Unsequenced (application handles order if needed) |
| **Header Overhead** | 20–60 bytes | 8 bytes |
| **Flow & Congestion Control** | Yes (Windowing, Cubic/BBR) | None at Layer 4 |
| **Typical Workloads** | HTTP/HTTPS, SSH, SMTP, FTP, SQL databases, BGP | DNS queries, DHCP, NTP, SNMP, VoIP/RTP, WireGuard VPN, online gaming |

### 5.3 ICMP (Internet Control Message Protocol)

**ICMP** (IP Protocol `1` for IPv4; `ICMPv6` Protocol `58` for IPv6) operates at Layer 3 to report delivery errors and execute diagnostics. It does not use port numbers.

| ICMP Type | Message Name | Practical Role |
|:---------:|--------------|----------------|
| **8** | Echo Request | Sent by `ping` to test Layer 3 reachability |
| **0** | Echo Reply | Response to a `ping` Echo Request |
| **3** | Destination Unreachable | Indicates unreachable network, host, port, or fragmentation needed (`DF` bit set) |
| **5** | Redirect | Informs a host of a better first-hop gateway on the local subnet |
| **11** | Time Exceeded | Sent by a router when a packet's TTL reaches `0` — the core mechanism behind `traceroute` |

---

## 6. Port Number Ranges & Well-Known Ports

TCP and UDP use 16-bit port numbers (`0–65535`) to multiplex multiple network applications over a single IP address:

- **Well-Known Ports (`0–1023`):** Assigned by IANA to core system protocols and services.
- **Registered Ports (`1024–49151`):** Assigned to vendor applications and enterprise services (e.g., MikroTik WinBox `8291`, RDP `3389`).
- **Dynamic / Ephemeral Ports (`49152–65535`):** Temporarily allocated by client OS kernels as source ports for outbound sessions.

### Essential Engineering Port Reference

| Port | Transport | Protocol / Service | Purpose |
|:----:|:---------:|--------------------|---------|
| **20 / 21** | TCP | FTP (Data / Control) | Legacy file transfer (unencrypted) |
| **22** | TCP | SSH / SFTP / SCP | Encrypted CLI administration and secure file transfer |
| **23** | TCP | Telnet | Unencrypted remote terminal (disable in production) |
| **25** | TCP | SMTP | Server-to-server email routing |
| **53** | UDP / TCP | DNS | Domain name resolution (UDP for standard queries; TCP for zone transfers & large responses) |
| **67 / 68** | UDP | DHCP (Server / Client) | Dynamic IPv4 lease assignment |
| **69** | UDP | TFTP | Lightweight unauthenticated file transfer (IOS/firmware recovery, PXE) |
| **80** | TCP | HTTP | Unencrypted web traffic / MikroTik WebFig (HTTP) |
| **110 / 143** | TCP | POP3 / IMAP | Legacy email retrieval (prefer IMAPS `993`) |
| **123** | UDP | NTP | Network clock synchronization |
| **161 / 162** | UDP | SNMP (Poll / Trap) | Network device monitoring and alert traps |
| **443** | TCP (UDP) | HTTPS (HTTP/3 QUIC) | Encrypted web traffic, REST APIs, SSTP VPN |
| **514** | UDP | Syslog | Centralized log shipping |
| **179** | TCP | BGP | Border Gateway Protocol peering |
| **3389** | TCP / UDP | RDP | Windows Remote Desktop |
| **5678** | UDP | MNDP | MikroTik Neighbor Discovery Protocol |
| **8291** | TCP | WinBox | MikroTik WinBox GUI management |
| **8728 / 8729** | TCP | RouterOS API / API-SSL | MikroTik programmatic management |
| **20561** | UDP | MAC-WinBox | MikroTik Layer 2 WinBox management (no IP required) |

---

## 7. Next Steps

Continue to [02. IP Addressing, Subnetting & CIDR](/networking/01-fundamentals/02-ip-addressing-subnetting-cidr/) to master IPv4/IPv6 addressing, binary subnetting, VLSM design, ARP, and DNS resolution.
