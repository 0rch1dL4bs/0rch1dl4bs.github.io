---
title: "Zeek for Passive OT/ICS Protocol Inspection"
linkTitle: "03. Zeek for OT/ICS"
weight: 30
description: "Using Zeek and CISA ICSNPP packages for passive OT network security monitoring: structured conn.log and industrial protocol logs (modbus.log, dnp3.log, s7comm, enip, bacnet) and automated asset discovery."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "zeek"
  - "icsnpp"
  - "passive-monitoring"
  - "detection"
---

## Learning Objectives

- Explain how **Zeek** transforms raw mirrored OT network streams into compact, structured JSON/TSV telemetry (`conn.log`, `modbus.log`, `dnp3.log`) for long-term SIEM retention and hunting.
- Extend Zeek with **CISA ICSNPP (ICS Network Protocol Parsers)** for S7comm, EtherNet/IP, IEC 104, BACnet, OPC UA, and PROFINET.
- Analyze offline synthetic PCAPs with Zeek to establish deterministic OT communication baselines.

---

## 1. Why Zeek Excels in OT Monitoring

While Suricata fires signature alerts on known bad patterns, **Zeek** acts as a rich passive **network flight recorder**: it logs *every* connection and *every* parsed industrial command (`function_code`, `exception`, `unit_id`, `source_ip`, `dest_ip`, `duration`, `bytes`) continuously without sending a single packet onto the OT network. When an incident occurs weeks later, Zeek logs let responders reconstruct every controller interaction chronologically.

### Core Built-In & CISA ICSNPP OT Protocol Parsers
- **Built-in Zeek:** `conn.log`, `dns.log`, `dhcp.log`, `x509.log`, `modbus.log` (`policy/protocols/modbus`), `dnp3.log` (`policy/protocols/dnp3`).
- **CISA ICSNPP (`zkg install`):** `icsnpp-s7comm`, `icsnpp-enip`, `icsnpp-iec104`, `icsnpp-bacnet`, `icsnpp-opcua-binary`, `icsnpp-profinet-io-cm` (also pre-integrated in CISA's open-source **Malcolm** platform).

---

## 2. Offline Synthetic PCAP Analysis with Zeek

```bash
# Run Zeek offline against a synthetic lab PCAP with JSON logging enabled
zeek -C -r synthetic_modbus.pcap LogAscii::use_json=T

# Inspect generated logs (conn.log, modbus.log)
ls -la *.log

# Extract unique (client_ip, server_ip, function) communication pairs from modbus.log
jq -r '[."id.orig_h", ."id.resp_h", .func] | @tsv' modbus.log | sort | uniq -c
```

### Example Zeek Policy Concept: Alerting on Unauthorized Modbus Writes
A short custom Zeek script loaded on the passive sensor can emit a `Notice` (`Notice::LOG`) whenever any IP outside an explicit `authorized_modbus_writers: set[addr]` issues `WRITE_SINGLE_REGISTER` or `WRITE_MULTIPLE_REGISTERS`—giving defenders high-signal, zero-false-positive behavioral detection!

---

## 3. Operational Safety & References

- **Operational Safety:** Run Zeek strictly on a passive TAP/SPAN sensor with zero IP address on the capture interface; never install Zeek directly onto SCADA/HMI Windows hosts.
- **References:**
  - Zeek Official Documentation — [https://docs.zeek.org/](https://docs.zeek.org/)
  - CISA ICSNPP (ICS Network Protocol Parsers) — [https://github.com/cisagov/icsnpp](https://github.com/cisagov/icsnpp)
  - CISA Malcolm Open-Source OT Visibility Suite — [https://malcolm.fyi/](https://malcolm.fyi/)
