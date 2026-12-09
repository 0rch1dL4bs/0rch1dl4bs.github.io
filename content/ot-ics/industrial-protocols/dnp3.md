---
title: "DNP3 (IEEE 1815) Protocol Security & Analysis"
linkTitle: "02. DNP3"
weight: 20
description: "10-part technical guide to Distributed Network Protocol 3 (DNP3 / IEEE 1815, port 20000/TCP): Master/Outstation architecture, SBO controls, Secure Authentication (SAv5), Wireshark inspection, and passive monitoring."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "dnp3"
  - "ieee-1815"
  - "industrial-protocols"
  - "scada"
---

## 1. Protocol Overview

**DNP3 (Distributed Network Protocol 3)**, standardized as **IEEE 1815**, is a robust telecontrol protocol engineered for reliable telemetry and supervisory control over noisy, low-bandwidth wide-area networks. Unlike Modbus, DNP3 supports time-stamped events, data classes (Class 0–3), unsolicited exception reporting, and two-step control confirmation.

## 2. Typical Industrial Use Cases

- Wide-area **Electric Utility SCADA** (substations, circuit breakers, reclosers, RTUs, IEDs) and **Water/Wastewater SCADA** across North America, Australia, and global utilities.

## 3. Architecture and Communication Model

DNP3 operates on a **Master Station (SCADA)** ↔ **Outstation (RTU/IED)** model using a three-layer Enhanced Performance Architecture (Data Link, Pseudo-Transport, Application Layer):
- Supports scheduled integrity/event polls (`Class 0/1/2/3`), **Unsolicited Responses** (outstation alerts master immediately on state change), and **Select-Before-Operate (SBO)** two-step verification for high-consequence actions like tripping a substation breaker.

## 4. Network Ports and Transport Characteristics

- **Standard Port:** **`20000/TCP`** (or `20000/UDP`) for cleartext DNP3 over IP; **`19999/TCP`** for DNP3 over TLS.
- Also widely deployed over RS-232/RS-485 serial links and encapsulated serial-to-IP gateways.

## 5. Packet Structure and Protocol Fields

- **Data Link Layer:** Starts with fixed 2-byte sync marker **`0x05 0x64`**, Length (1B), Control byte (DIR/PRM/FC), Destination Address (2B), Source Address (2B), and CRC-16.
- **Transport Header:** 1 byte (`FIN`, `FIR`, 6-bit sequence number) reassembling multi-frame fragments.
- **Application Layer:** Application Control byte, **Function Code** (1B), Internal Indications (`IIN` 2B on responses), and Object Headers (Group/Variation/Qualifier).
  - *High-Sensitivity Function Codes:* `0x02` (Write), `0x03` (Select), `0x04` (Operate), `0x05` (Direct Operate), `0x0D` (Cold Restart), `0x0E` (Warm Restart), `0x12` (Stop Application), `0x19–0x1E` (File Transfer / Delete).

## 6. Security Mechanisms and Limitations

- **Classic DNP3:** Cleartext with no cryptographic authentication.
- **DNP3 Secure Authentication (SAv5 — IEEE 1815-2012):** Adds challenge-response HMAC authentication for critical function codes (Operate, Cold Restart, File Transfer) and key update mechanisms, optionally layered over **TLS** (`19999/TCP`) for confidentiality.
- **Limitation:** Many legacy substation RTUs run older firmware without SAv5/TLS enabled due to CPU limits and key-management complexity—requiring IPsec VPNs and strict firewall conduits around WAN links.

## 7. Common Misconfigurations

- Deploying DNP3 over cellular/WAN links without IPsec or TLS encryption.
- Leaving `Direct Operate` (`0x05`) or `Cold Restart` (`0x0D`) permitted from unauthenticated addresses instead of enforcing SBO (`Select` + `Operate`) and strict master-IP allowlists.
- Failing to monitor `Unsolicited Response` disable/enable transitions (`0x14`/`0x15`) that could blind SCADA operators.

## 8. Network Traffic Analysis

Baseline expected `(master_ip, outstation_ip, dnp3_src_addr, dnp3_dst_addr)` pairs and routine read polls (`0x01`). Flag any unexpected `Cold/Warm Restart` (`0x0D`/`0x0E`), `Stop Application` (`0x12`), `Direct Operate` (`0x05`), or `Disable Unsolicited` (`0x15`) commands outside scheduled switching tickets.

## 9. Wireshark Packet Inspection Examples

```text
# All DNP3 frames
dnp3

# Isolate high-impact control & restart Function Codes (Select, Operate, Direct Operate, Cold/Warm Restart, Stop App)
dnp3.al.func in {3, 4, 5, 13, 14, 18}

# Monitor Disable Unsolicited Messages (potential operator-blinding indicator)
dnp3.al.func == 21
```

## 10. Defensive Monitoring Recommendations

- Enable Zeek's native **`dnp3.log`** and Suricata's **`dnp3`** parser on passive TAP mirrors between Master SCADA servers and WAN/substation routers.
- Correlate every observed `Operate` (`0x04`/`0x05`) or `Cold Restart` (`0x0D`) with authorized operator switching logs; alert immediately on unauthorized source IPs.

## References

- IEEE 1815 Standard for Electric Power Systems Communications — DNP3 — [https://standards.ieee.org/ieee/1815/5260/](https://standards.ieee.org/ieee/1815/5260/)
- DNP Users Group Specifications — [https://www.dnp.org/](https://www.dnp.org/)
- Wireshark DNP3 Display Filter Reference — [https://www.wireshark.org/docs/dfref/d/dnp3.html](https://www.wireshark.org/docs/dfref/d/dnp3.html)
