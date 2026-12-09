---
title: "BACnet Protocol Security & Analysis"
linkTitle: "07. BACnet"
weight: 70
description: "10-part technical guide to BACnet/IP (UDP 47808 / 0xBAC0) and BACnet/SC: object/service architecture, BBMD/BVLC/NPDU/APDU fields, security limitations, Wireshark dissection, and building-automation monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "bacnet"
  - "bms"
  - "industrial-protocols"
  - "wireshark"
---

## 1. Protocol Overview

**BACnet (Building Automation and Control Networks)**, standardized as **ASHRAE 135 / ISO 16484-5**, is the global open protocol for Building Management Systems (**BMS**). Because BMS networks control critical data-center cooling, hospital cleanroom HVAC, backup generators, and physical access subsystems, BACnet is an essential part of OT/ICS security.

## 2. Typical Industrial Use Cases

- Heating, Ventilation, and Air Conditioning (**HVAC**), chillers, data-center thermal management, lighting automation, power/UPS metering, elevator interfaces, and fire/life-safety status monitoring in hospitals, airports, factories, and campuses.

## 3. Architecture and Communication Model

BACnet models every controller as an object collection (`Device`, `Analog Input/Output/Value`, `Binary Input/Output`, `Schedule`, `Trend Log`) manipulated via peer-to-peer **Confirmed** and **Unconfirmed Services**:
- Broadcast discovery (`Who-Is` / `I-Am`, `Who-Has` / `I-Have`),
- Data access (`ReadProperty`, `ReadPropertyMultiple`, `WriteProperty`, `WritePropertyMultiple`),
- Critical device management (`DeviceCommunicationControl`, `ReinitializeDevice`).
- Across routed IP subnets, **BBMDs** (BACnet/IP Broadcast Management Devices) forward UDP broadcasts between subnets via Broadcast Distribution Tables (**BDTs**).

## 4. Network Ports and Transport Characteristics

- **Standard BACnet/IP Port:** **`47808/UDP`** (hex `0xBAC0`, with additional ports `0xBAC1–0xBACF` sometimes assigned per virtual network).
- **BACnet/SC (Secure Connect — Addendum bj):** Uses **TLS 1.3 over WebSockets (`443/TCP`)** connecting nodes to an authenticated Hub without UDP broadcast reliance.

## 5. Packet Structure and Protocol Fields

A BACnet/IP UDP datagram stacks three protocol headers:
1. **BVLC (BACnet Virtual Link Control):** Type (`0x81` = BACnet/IP), Function (`0x0A` Original-Unicast-NPDU, `0x0B` Original-Broadcast-NPDU, `0x04` Forwarded-NPDU, `0x05` Register-Foreign-Device), Length (2B).
2. **NPDU (Network Layer Protocol Data Unit):** Version (`0x01`), Control byte (network message vs. APDU, DNET/SNET routing info, hop count).
3. **APDU (Application Layer Protocol Data Unit):** PDU Type (`0` Confirmed-REQ, `1` Unconfirmed-REQ, `2` Simple-ACK, `3` Complex-ACK), Service Choice (`12` ReadProperty, `15` WriteProperty, `17` DeviceCommunicationControl, `20` ReinitializeDevice), Object Identifier, Property Identifier, and Priority Array (`1–16`, where Priority `1` = Manual Life Safety!).

## 6. Security Mechanisms and Limitations

- **Classic BACnet/IP (`47808/UDP`):** **Zero encryption and zero authentication** (optional cleartext password only on `DeviceCommunicationControl` / `ReinitializeDevice`, easily sniffed on the wire). Furthermore, UDP `47808` is frequently abused in **UDP reflection/amplification DDoS** when mistakenly exposed to the public internet!
- **BACnet/SC (Secure Connect):** Modern ASHRAE 135 security extension replacing cleartext UDP broadcasts with mutual-TLS 1.3 X.509 authenticated WebSockets over TCP—eliminating BBMD spoofing and plaintext writes on modern BMS controllers.

## 7. Common Misconfigurations

- Exposing `47808/UDP` directly to the public internet (frequently observed on Shodan for schools, hospitals, and office towers!).
- Connecting the Building Management System onto the **corporate IT or guest Wi-Fi VLAN** instead of a dedicated segmented BMS OT zone.
- Leaving **Foreign Device Registration (`BVLC 0x05`)** open on BBMDs so any unauthorized host can join BACnet broadcast domains.

## 8. Network Traffic Analysis

Baseline approved BMS workstation IPs, BBMDs, and normal `ReadProperty` / `COV` (Change of Value) subscription traffic. High-priority anomalies include:
- **`ReinitializeDevice` (`service == 20`)** or **`DeviceCommunicationControl` (`service == 17`)** (silencing or rebooting controllers!),
- **`WriteProperty` (`service == 15`)** targeting high-priority array slots (`priority <= 8`) from non-BMS-supervisor IPs,
- Unauthorized **`Who-Is`** (`unconfirmed_service == 8`) enumeration sweeps or rogue **`Register-Foreign-Device` (`bvlc.function == 0x05`)**.

## 9. Wireshark Packet Inspection Examples

```text
# All BACnet/IP traffic
bacnet || bvlc || bacapp

# Detect dangerous device-control & write services (WriteProperty=15, WritePropMult=16, DCC=17, Reinit=20)
bacapp.confirmed_service in {15, 16, 17, 20}

# Detect unauthorized Who-Is discovery sweeps or Foreign Device Registrations
bacapp.unconfirmed_service == 8 || bvlc.function == 0x05
```

## 10. Defensive Monitoring Recommendations

- Isolate all BMS/BACnet controllers inside a dedicated **IEC 62443 BMS Zone** with zero direct internet exposure (`47808/UDP` blocked at all perimeter firewalls) and migrate critical facilities toward **BACnet/SC**.
- Monitor passively with **Zeek (`icsnpp-bacnet`)** and **Suricata** to alert on any unauthorized `WriteProperty`, `DeviceCommunicationControl`, `ReinitializeDevice`, or rogue `Register-Foreign-Device`.

## References

- ASHRAE Standard 135 (BACnet & BACnet/SC Overview) — [https://bacnet.org/](https://bacnet.org/)
- CISA ICSNPP BACnet Zeek Parser (`icsnpp-bacnet`) — [https://github.com/cisagov/icsnpp-bacnet](https://github.com/cisagov/icsnpp-bacnet)
- Wireshark BACnet Display Filter Reference — [https://www.wireshark.org/docs/dfref/b/bacapp.html](https://www.wireshark.org/docs/dfref/b/bacapp.html)
