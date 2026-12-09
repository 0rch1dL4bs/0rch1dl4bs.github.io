---
title: "EtherNet/IP & CIP Protocol Security & Analysis"
linkTitle: "05. EtherNet/IP"
weight: 50
description: "10-part technical guide to EtherNet/IP and the Common Industrial Protocol (TCP 44818 / UDP 2222): explicit vs. implicit messaging, ODVA CIP Security (TLS/DTLS), Wireshark filters, and passive monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "ethernet-ip"
  - "cip"
  - "allen-bradley"
  - "industrial-protocols"
---

## 1. Protocol Overview

**EtherNet/IP** ("Ethernet Industrial Protocol," managed by **ODVA**) adapts the object-oriented **Common Industrial Protocol (CIP)** over standard TCP/IP and UDP/IP Ethernet—enabling unified control, configuration, safety (CIP Safety), and diagnostics across industrial controllers and I/O devices.

## 2. Typical Industrial Use Cases

- Discrete, batch, and process manufacturing—especially **Rockwell Automation / Allen-Bradley ControlLogix & CompactLogix** ecosystems, variable frequency drives, robotics, and North American food, beverage, automotive, and water plants.

## 3. Architecture and Communication Model

EtherNet/IP uses a **Producer–Consumer** and **Client–Server** object model divided into two traffic classes:
- **Explicit Messaging (TCP):** Request/response sessions for HMI tag reads/writes, PLC programming, configuration, device discovery (`ListIdentity`), and diagnostics.
- **Implicit (I/O) Messaging (UDP):** Real-time cyclic process I/O data exchanged at deterministic intervals (RPI — Requested Packet Interval, often 5–50 ms) using unicast or multicast UDP.

## 4. Network Ports and Transport Characteristics

- **Explicit Messaging & Encapsulation:** **`44818/TCP`** (and `44818/UDP` for broadcast `ListIdentity` discovery).
- **Implicit Real-Time I/O:** **`2222/UDP`**.
- **CIP Security (TLS / DTLS):** **`2221/TCP`** (TLS 1.2/1.3 for explicit messaging) and **`2221/UDP`** (DTLS for implicit I/O).

## 5. Packet Structure and Protocol Fields

EtherNet/IP wraps CIP payloads inside a **24-byte Encapsulation Header**:

```text
+------------+--------+----------------+--------+----------------+---------+----------------------+
| Command    | Length | Session Handle | Status | Sender Context | Options | Encapsulated Data    |
| (2 bytes)  | (2B)   | (4 bytes)      | (4B)   | (8 bytes)      | (4B)    | (CPF Items + CIP)    |
+------------+--------+----------------+--------+----------------+---------+----------------------+
```

Key Encapsulation Commands & CIP Services:
- **Encapsulation Commands:** `0x0063` (`ListIdentity` — passive/active asset inventory goldmine!), `0x0065` (`RegisterSession`), `0x006F` (`SendRRData` unconnected), `0x0070` (`SendUnitData` connected).
- **Sensitive CIP Service Codes:** `0x05` (`Reset`), `0x06` (`Start`), `0x07` (`Stop`), `0x10` (`Set_Attribute_Single`), `0x4D` (`Write_Tag` Rockwell vendor service), `0x52` (`Unconnected_Send` — allows **CIP Routing** through a backplane Ethernet card into another subnet/chassis!).

## 6. Security Mechanisms and Limitations

- **Classic EtherNet/IP (`44818/TCP` / `2222/UDP`):** Unencrypted and unauthenticated. Worse, **CIP Routing** through dual-NIC ControlLogix chassis backplanes can bridge across network zones unless explicitly blocked!
- **ODVA CIP Security (`2221/TCP` & `2221/UDP`):** Adds mutual X.509 certificate authentication, TLS/DTLS encryption, integrity checks, and role-based policy enforcement (managed via tools like Rockwell FactoryTalk Policy Manager).
- **Limitation:** Legacy Logix modules (e.g., older 1756-ENBT cards) do not support CIP Security and require zone firewalls + physical controller keyswitches in `RUN` mode.

## 7. Common Misconfigurations

- **Dual-Homed ControlLogix Backplane Bridging:** Placing one Ethernet module (`1756-EN2T`) in Level 3 and another in Level 1 of the **same chassis** allows CIP routing to bypass perimeter firewalls completely!
- Leaving `44818/TCP` unrestricted across plant subnets so any workstation can send `Write_Tag` (`0x4D`) or controller `Stop`/`Reset` commands.

## 8. Network Traffic Analysis

Normal EtherNet/IP networks exhibit steady UDP `2222` I/O cycles and predictable TCP `44818` sessions from approved HMIs. Flag immediately:
- Unexpected `ListIdentity` (`0x0063`) sweeps from unauthorized IPs,
- CIP `Stop` (`0x07`), `Reset` (`0x05`), or `Write_Tag` (`0x4D`) from non-EWS/non-HMI hosts,
- CIP backplane routing (`Unconnected_Send` / multi-hop path) crossing between IT/L3 and L1 cells.

## 9. Wireshark Packet Inspection Examples

```text
# All EtherNet/IP and CIP traffic
enip || cip

# Detect ListIdentity discovery queries (asset enumeration indicator)
enip.command == 0x0063

# Monitor high-impact CIP control services (Reset=0x05, Start=0x06, Stop=0x07, Set_Attr=0x10)
cip.service in {0x05, 0x06, 0x07, 0x10}

# Monitor Rockwell Write_Tag (0x4d) & Read-Modify-Write (0x4e) commands
cip.service in {0x4d, 0x4e}
```

## 10. Defensive Monitoring Recommendations

- Deploy **Zeek (`icsnpp-enip`)** and **Suricata (`enip` parser)** on passive TAPs; baseline authorized explicit-messaging clients on `44818/TCP` and alert immediately on unauthorized `Write_Tag`, `Stop`/`Reset`, or unexpected `ListIdentity` probes.
- Audit every multi-NIC ControlLogix rack physically and logically to disable unintended CIP backplane bridging across zones.

## References

- ODVA EtherNet/IP & CIP Security Specifications — [https://www.odva.org/technology-standards/key-technologies/cip-security/](https://www.odva.org/technology-standards/key-technologies/cip-security/)
- CISA ICSNPP EtherNet/IP Zeek Parser (`icsnpp-enip`) — [https://github.com/cisagov/icsnpp-enip](https://github.com/cisagov/icsnpp-enip)
- Wireshark ENIP / CIP Display Filter Reference — [https://www.wireshark.org/docs/dfref/e/enip.html](https://www.wireshark.org/docs/dfref/e/enip.html)
