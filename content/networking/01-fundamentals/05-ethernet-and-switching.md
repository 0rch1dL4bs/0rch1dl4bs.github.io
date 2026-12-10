---
title: "Ethernet and Switching"
linkTitle: "05. Ethernet & Switching"
weight: 50
description: "Learn how Layer 2 Ethernet frames, MAC addresses, ARP resolution, switch MAC address tables, and broadcast vs. collision domains work."
level: "Beginner"
tags: ["networking", "beginner", "ethernet", "switching", "mac", "arp"]
---

## Introduction

### What You Will Learn
- The structure of an **IEEE 802.3 Ethernet frame** and a **48-bit MAC address**.
- How **ARP (Address Resolution Protocol)** maps an IPv4 address to a local MAC address.
- How Ethernet switches dynamically learn, forward, flood, and age out **MAC address table** entries.
- The difference between **collision domains** and **broadcast domains**.

### Why It Matters
Before a packet ever leaves your office or reaches a router, it must cross a Layer 2 switched LAN. Understanding MAC tables, ARP caches, and broadcast boundaries enables you to trace cabling errors, isolate Layer 2 loops, and spot ARP spoofing attacks.

### Prerequisites
- [04. Subnetting & CIDR](/networking/01-fundamentals/04-subnetting/)

---

## Fundamentals

Inside a single Local Area Network (LAN), devices communicate at **Layer 2 (Data Link)** using **Ethernet (IEEE 802.3)** frames.

### MAC Addresses
Every Ethernet and Wi-Fi network interface card (NIC) has a **48-bit (6-byte) MAC (Media Access Control) address**, usually written as 12 hexadecimal digits such as `00:1a:2b:3c:4d:5e` or `001a.2b3c.4d5e`:
- **First 24 bits (3 bytes):** **OUI (Organizationally Unique Identifier)** assigned by IEEE to the hardware vendor (e.g., Cisco, Intel, MikroTik).
- **Last 24 bits (3 bytes):** Device-specific identifier assigned by the manufacturer.
- **Broadcast MAC (`ff:ff:ff:ff:ff:ff`):** Delivered to **every** device in the same Layer 2 broadcast domain.

### Ethernet II Frame Layout

| Field | Size | Purpose |
| :--- | :---: | :--- |
| **Preamble + SFD** | 8 bytes | Synchronizes receiver clock and marks start of frame (Layer 1 framing) |
| **Destination MAC** | 6 bytes | Target NIC MAC address (unicast, multicast, or `ff:ff:ff:ff:ff:ff`) |
| **Source MAC** | 6 bytes | Sending NIC's MAC address (used by switches to learn port locations) |
| **EtherType** | 2 bytes | Identifies encapsulated Layer 3 protocol (`0x0800` = IPv4, `0x0806` = ARP, `0x86DD` = IPv6) |
| **Payload (Data)** | 46–1500 bytes | Encapsulated IP packet (standard MTU = 1500 bytes) |
| **FCS (CRC-32)** | 4 bytes | Frame Check Sequence used to detect and drop corrupted frames |

---

## Core Concepts

### How ARP Bridges Layer 3 and Layer 2

Suppose `PC-A` (`192.168.10.10`) wants to send an IP packet to `PC-B` (`192.168.10.20`) on the same `/24` subnet. `PC-A` knows `PC-B`'s IP address, but Ethernet switches only understand **MAC addresses**. `PC-A` checks its local **ARP cache**; if no entry exists, it runs **ARP (RFC 826)**:

```mermaid
sequenceDiagram
    participant PCA as PC-A (192.168.10.10<br/>MAC: AA:AA)
    participant SW as L2 Switch
    participant PCB as PC-B (192.168.10.20<br/>MAC: BB:BB)
    participant PCC as PC-C (192.168.10.30<br/>MAC: CC:CC)

    PCA->>SW: ARP Request (Broadcast Dest: FF:FF:FF:FF:FF:FF)<br/>"Who has 192.168.10.20? Tell 192.168.10.10"
    Note over SW: Learns AA:AA on Port 1<br/>Floods broadcast to all other ports
    SW->>PCB: ARP Request (Flooded)
    SW->>PCC: ARP Request (Flooded - PC-C ignores)
    PCB->>SW: ARP Reply (Unicast Dest: AA:AA)<br/>"192.168.10.20 is at BB:BB"
    Note over SW: Learns BB:BB on Port 2<br/>Forwards unicast only to Port 1
    SW->>PCA: ARP Reply (Unicast)
```

> **What if the destination IP is on a different subnet?** `PC-A` sees that the target IP is outside its subnet mask, so it ARPs for its **Default Gateway's MAC address**—not the remote server's MAC address.

### How a Switch Learns and Forwards Frames

An Ethernet switch builds its **MAC Address Table (CAM table)** automatically without manual configuration using four simple actions:
1. **Learn:** Whenever a frame arrives on a port, the switch inspects the **Source MAC** and records `(Source MAC → Incoming Port)` with a timeout (typically 300 seconds).
2. **Forward (Known Unicast):** If the **Destination MAC** is already in the table, the switch sends the frame **only** out that single port.
3. **Flood (Unknown Unicast / Broadcast):** If the Destination MAC is not in the table—or is `ff:ff:ff:ff:ff:ff`—the switch copies the frame out **all active ports in the same VLAN except the incoming port**.
4. **Filter:** If the Destination MAC is on the **same** port the frame arrived on, the switch drops it.

### Collision Domains vs. Broadcast Domains

| Concept | Definition | Broken Up By |
| :--- | :--- | :--- |
| **Collision Domain** | A shared medium segment where two simultaneous transmissions can collide (common on legacy Ethernet hubs) | **Every port on a modern full-duplex switch** is its own separate collision domain (effectively eliminating collisions) |
| **Broadcast Domain** | The set of all devices that receive a Layer 2 broadcast frame (`ff:ff:ff:ff:ff:ff`) | **Routers (Layer 3 interfaces)** and **VLANs** break up broadcast domains—a flat switch keeps all ports in one broadcast domain |

---

## Practical Examples

### 1. Inspect the Local ARP / Neighbor Table on Linux
```bash
ip neighbor show
```
Sample output:
```text
192.168.10.1 dev eth0 lladdr 52:54:00:aa:bb:cc REACHABLE
192.168.10.20 dev eth0 lladdr 52:54:00:11:22:33 STALE
```
- `REACHABLE`: Recently confirmed active bidirectional reachability.
- `STALE`: Cached entry that will be re-verified when next used.
- `INCOMPLETE`: ARP request sent, waiting for a reply (often indicates a down host, wrong subnet mask, or Layer 2 disconnect).

### 2. Inspect a Switch's MAC Address Table (Cisco IOS)
```cisco
SW1# show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
   1    0050.7966.6800    DYNAMIC     Gi0/1
   1    0050.7966.6801    DYNAMIC     Gi0/2
```
This confirms exactly which physical switch port each host's NIC is attached to—invaluable when physically tracing a workstation or locating a rogue device.

### 3. Inspect Learned Hosts on MikroTik RouterOS v7
```routeros
/interface bridge host print
```
Displays every learned MAC address, its bridge port, VLAN ID (VID), and whether the entry is dynamic (`D`) or local (`L`).

---

## Knowledge Check

1. **Which field of an incoming Ethernet frame does a switch read to populate its MAC address table, and which field does it read to decide where to forward the frame?**
<details>
<summary>Show Answer</summary>
A switch reads the <strong>Source MAC address</strong> to learn which port the sender lives on, and reads the <strong>Destination MAC address</strong> to decide which outgoing port(s) to forward or flood the frame toward.
</details>

2. **A flat 24-port unmanaged Gigabit Ethernet switch has 20 PCs plugged in and no VLANs configured. How many collision domains and how many broadcast domains exist?**
<details>
<summary>Show Answer</summary>
There are <strong>20 active collision domains</strong> (one per active switch port; 24 total ports) and <strong>1 broadcast domain</strong> (because switches flood Layer 2 broadcasts across all ports in the same VLAN).
</details>

3. **`PC-A` (`192.168.10.10/24`, default gateway `192.168.10.1`) sends an HTTPS packet to `93.184.216.34`. Whose MAC address does `PC-A` put in the Destination MAC field of the Ethernet frame?**
<details>
<summary>Show Answer</summary>
<code>PC-A</code> puts the MAC address of its <strong>default gateway (<code>192.168.10.1</code>)</strong> in the Destination MAC field, because <code>93.184.216.34</code> is outside its local <code>192.168.10.0/24</code> subnet.
</details>

---

## Further Reading

- [RFC 826 — An Ethernet Address Resolution Protocol (ARP)](https://datatracker.ietf.org/doc/html/rfc826)
- [IEEE 802.3 Ethernet Working Group](https://www.ieee802.org/3/)
- [Cisco — Understanding How Switches Forward Frames](https://www.cisco.com/c/en/us/support/docs/lan-switching/switched-virtual-interfaces-svi/116358-technote-svi-00.html)
- **Next Module:** [06. VLANs & 802.1Q Trunking](/networking/01-fundamentals/06-vlans/)
