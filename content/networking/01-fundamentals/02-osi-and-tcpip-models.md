---
title: "OSI and TCP/IP Models"
linkTitle: "02. OSI & TCP/IP Models"
weight: 20
description: "Understand the 7-layer OSI reference model, the 4-layer TCP/IP model, Protocol Data Units (PDUs), and step-by-step packet encapsulation."
level: "Beginner"
tags: ["networking", "beginner", "osi", "tcp-ip", "encapsulation"]
---

## Introduction

### What You Will Learn
- Why network communication is divided into independent conceptual layers.
- The role of all seven layers in the **OSI Reference Model** and how they map to the **TCP/IP Model**.
- How **encapsulation** and **decapsulation** wrap and unwrap headers as data traverses a network.
- How network engineers use layer numbers ("Layer 2 issue" vs. "Layer 3 issue") to isolate faults rapidly.

### Why It Matters
When an application fails to connect, guessing randomly wastes hours. The OSI and TCP/IP models give you a universal diagnostic map: you can systematically separate cable problems (Layer 1), switching/VLAN issues (Layer 2), routing problems (Layer 3), firewall port blocks (Layer 4), and DNS/TLS/application errors (Layer 7).

### Prerequisites
- [01. Networking Fundamentals](/networking/01-fundamentals/01-networking-fundamentals/)

---

## Fundamentals

Early computer networks were proprietary—hardware from one vendor could not easily communicate with hardware from another. To solve this, standards bodies designed **layered networking models**.

Layering brings two major advantages:
- **Modularity:** Each layer has a narrow, well-defined job. You can upgrade a physical medium from copper Ethernet to fiber optics or Wi-Fi (Layers 1–2) without rewriting web browsers or HTTPS (Layer 7).
- **Shared Vocabulary:** Engineers worldwide immediately understand what "a Layer 2 loop," "a Layer 3 route," or "a Layer 4 firewall rule" means.

Two models are used side by side:
1. **The OSI (Open Systems Interconnection) Model (ISO/IEC 7498-1):** A 7-layer conceptual reference model heavily used for teaching, design, and troubleshooting.
2. **The TCP/IP (Internet Protocol Suite) Model (RFC 1122):** The 4-layer practical model that actually powers the modern internet.

---

## Core Concepts

### Mapping OSI Layers to the TCP/IP Model

| OSI Layer | OSI Name | TCP/IP Layer | PDU Name | Key Protocols / Examples | Primary Devices |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **7** | Application | Application | Data | HTTP/HTTPS, DNS, SSH, SMTP, DHCP | Host OS, Reverse Proxies |
| **6** | Presentation | Application | Data | TLS/SSL encryption, UTF-8, JSON, JPEG | Host OS |
| **5** | Session | Application | Data | Session establishment/maintenance (RPC, TLS sessions) | Host OS |
| **4** | Transport | Transport | Segment (TCP) / Datagram (UDP) | TCP, UDP, QUIC | Host OS, Stateful Firewalls |
| **3** | Network | Internet | Packet | IPv4, IPv6, ICMP, OSPF | Routers, Layer 3 Switches |
| **2** | Data Link | Network Access | Frame | Ethernet (802.3), Wi-Fi (802.11), 802.1Q, ARP | Switches, NICs, Access Points |
| **1** | Physical | Network Access | Bits | Cat6 copper, single/multi-mode fiber, RF waves, SFP transceivers | Cables, Hubs, Repeaters |

> **Memory Tip (Layer 7 down to Layer 1):** **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing — *Application, Presentation, Session, Transport, Network, Data Link, Physical*.

### Encapsulation and Decapsulation

When a sender transmits data, each layer adds its own control header (and Layer 2 also adds a Frame Check Sequence trailer). This top-down wrapping process is called **encapsulation**. When the packet reaches the destination, the receiving host strips each header in reverse order—**decapsulation**—until the original payload reaches the target application.

```mermaid
flowchart TB
    subgraph SENDER["Sender (Encapsulation: Top → Down)"]
        direction TB
        S7["Layer 7–5: Application<br/>[ HTTP GET /index.html ]"]
        S4["Layer 4: Transport<br/>[ TCP Header | Data ] (Segment)"]
        S3["Layer 3: Network<br/>[ IP Header | TCP Header | Data ] (Packet)"]
        S2["Layer 2: Data Link<br/>[ Eth Header | IP | TCP | Data | FCS ] (Frame)"]
        S1["Layer 1: Physical<br/>01010110 11001010 ... (Electrical / Light / RF Signals)"]
        S7 --> S4 --> S3 --> S2 --> S1
    end

    subgraph NET["Network Transit"]
        SW["Layer 2 Switch<br/>Reads Eth Header<br/>Forwards Frame"]
        RT["Layer 3 Router<br/>Strips L2 → Reads IP Header<br/>Re-encapsulates New L2 Frame"]
        SW --> RT
    end

    subgraph RECEIVER["Receiver (Decapsulation: Bottom → Up)"]
        direction TB
        R1["Layer 1: Physical<br/>Receives Bits"]
        R2["Layer 2: Data Link<br/>Verifies FCS & Dest MAC"]
        R3["Layer 3: Network<br/>Verifies Dest IP"]
        R4["Layer 4: Transport<br/>Delivers to Dest Port 443"]
        R7["Layer 7–5: Application<br/>Web Server Processes Request"]
        R1 --> R2 --> R3 --> R4 --> R7
    end

    S1 --> SW
    RT --> R1
```

Notice a vital detail in the middle of the diagram:
- **Layer 3 IP addresses stay constant** from original sender to final destination (unless modified by NAT).
- **Layer 2 MAC addresses change at every router hop**, because Ethernet headers only deliver a frame across the current physical link.

---

## Practical Examples

### Inspecting Encapsulated Headers with `tcpdump`

You can directly observe Layers 2, 3, and 4 on a Linux system using `tcpdump` (read-only packet capture). The `-e` flag displays Layer 2 Ethernet MAC headers alongside Layer 3 IP and Layer 4 TCP/UDP headers:

```bash
sudo tcpdump -i eth0 -n -e -c 3 tcp port 443
```

Sample output broken down by OSI layer:
```text
14:21:05.112041 52:54:00:1a:2b:3c > 52:54:00:aa:bb:cc, ethertype IPv4 (0x0800), length 74:
    192.168.10.25.54120 > 93.184.216.34.443: Flags [S], seq 1024881, win 64240, length 0
```

| Output Field | OSI Layer | Meaning |
| :--- | :---: | :--- |
| `52:54:00:1a:2b:3c > 52:54:00:aa:bb:cc` | **Layer 2** | Source host MAC sending frame to the default gateway's MAC |
| `ethertype IPv4 (0x0800)` | **Layer 2 → 3** | Tells the receiving NIC the payload inside is an IPv4 packet |
| `192.168.10.25 > 93.184.216.34` | **Layer 3** | Source IPv4 address and final destination IPv4 address |
| `.54120 > .443: Flags [S]` | **Layer 4** | TCP ephemeral source port `54120` initiating a `SYN` to HTTPS port `443` |

### Checking Link Status at Layer 1 and Layer 2
```bash
ip -s link show eth0
```
Look for `state UP` (Layer 1 physical carrier detected) and `RX/TX errors` or `dropped` counters to catch cabling or duplex mismatches early.

---

## Knowledge Check

1. **As an IP packet travels across three routers from a client in Jakarta to a web server in Frankfurt, which header addresses change at every hop, and which remain end-to-end?**
<details>
<summary>Show Answer</summary>
The <strong>Layer 2 Ethernet source and destination MAC addresses</strong> are rewritten at every router hop for each local link. The <strong>Layer 3 source and destination IP addresses</strong> remain end-to-end (barring NAT translation at an edge gateway).
</details>

2. **Which OSI layers correspond to the TCP/IP model's single "Application" layer?**
<details>
<summary>Show Answer</summary>
OSI <strong>Layer 7 (Application)</strong>, <strong>Layer 6 (Presentation)</strong>, and <strong>Layer 5 (Session)</strong> all map into the TCP/IP model's Application layer.
</details>

3. **A user can `ping 8.8.8.8` successfully, and `curl https://1.1.1.1` works, but typing `https://example.com` fails with "Could not resolve host." Which OSI layer is most likely experiencing the fault?**
<details>
<summary>Show Answer</summary>
<strong>Layer 7 (Application)</strong> — specifically DNS name resolution. Layers 1 through 4 are proven functional because ICMP (`ping`) and HTTPS by raw IP address succeed.
</details>

---

## Further Reading

- [RFC 1122 — Requirements for Internet Hosts — Communication Layers](https://datatracker.ietf.org/doc/html/rfc1122)
- [Cisco — Internetworking Basics (OSI Reference Model)](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13769-5.html)
- **Next Module:** [03. IPv4 and IPv6 Fundamentals](/networking/01-fundamentals/03-ipv4-and-ipv6-fundamentals/)
