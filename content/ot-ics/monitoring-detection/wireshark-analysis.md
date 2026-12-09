---
title: "Wireshark & tcpdump Industrial Traffic Analysis"
linkTitle: "02. Wireshark & tcpdump"
weight: 20
description: "Practical passive industrial packet analysis using tcpdump and Wireshark: read-only PCAP inspection, protocol display filters, endpoint/conversation triage, and documenting OT anomalies."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "wireshark"
  - "tcpdump"
  - "pcap"
  - "protocol-analysis"
---

## Learning Objectives

- Capture and inspect industrial network traffic safely using read-only `tcpdump` ring buffers and offline **Wireshark** analysis.
- Apply targeted Wireshark display filters across Modbus/TCP, DNP3, IEC 104, PROFINET, EtherNet/IP, OPC UA, and BACnet.
- Perform structured endpoint, conversation, and payload anomaly triage on synthetic PCAP captures.

---

## 1. Safe Capture & Offline Analysis Workflow

Always analyze industrial PCAPs **offline on a dedicated analysis workstation**—never run Wireshark GUI directly on a live Level 2 SCADA server or HMI!

```bash
# Safe read-only capture from a mirrored passive interface into bounded ring buffers (e.g., 10 files x 50 MB)
# Run ONLY on a dedicated passive TAP/SPAN sensor interface:
tcpdump -i eth1 -nn -s 0 -C 50 -W 10 -w /var/capture/ot_cell.pcap

# Offline read-only summary inspection of a synthetic lab PCAP
tcpdump -nn -r synthetic_modbus.pcap
```

---

## 2. Quick-Reference Industrial Wireshark Display Filters

| Protocol | Show All Traffic | High-Priority Security / Write / Control Filter |
| :--- | :--- | :--- |
| **Modbus/TCP** | `mbtcp` | `modbus.func_code in {5, 6, 15, 16, 90} \|\| modbus.exception_code` |
| **DNP3** | `dnp3` | `dnp3.al.func in {3, 4, 5, 13, 14, 18, 21}` |
| **IEC 104** | `iec60870_104` | `iec60870_asdu.typeid in {45, 46, 47, 105}` |
| **PROFINET** | `eth.type == 0x8892 \|\| pn_rt` | `pn_dcp.service_id == 4` |
| **EtherNet/IP** | `enip \|\| cip` | `enip.command == 0x0063 \|\| cip.service in {0x05, 0x06, 0x07, 0x4d}` |
| **OPC UA** | `opcua` | `opcua.security.policy contains "None"` |
| **BACnet** | `bacnet \|\| bacapp` | `bacapp.confirmed_service in {15, 16, 17, 20} \|\| bvlc.function == 0x05` |

---

## 3. Structured 4-Step Wireshark Triage Method

1. **Statistics → Protocol Hierarchy:** Immediately reveals any unexpected IT protocols (`SMB`, `RDP`, `SSH`, `HTTP`, `BitTorrent`) or unexpected industrial protocols inside a tightly scoped cell VLAN.
2. **Statistics → Endpoints & Conversations (TCP/UDP/Ethernet):** Builds a quick passive asset inventory and communication matrix showing every `(src_ip, dst_ip, port)` pair and packet/byte counts.
3. **Apply Write/Control Display Filters:** Isolate state-modifying writes (`FC 05/06/15/16`, `Operate`, `Write_Tag`, `Program Download`) and verify every single source IP against the approved HMI/EWS list.
4. **Inspect Timing & Error Deltas:** Check `Time Delta` between consecutive polls (detecting abnormal bursts or polling disruption) and check TCP `SYN`/`RST` flags (detecting unauthorized port scanning inside OT!).

---

## 4. References

- Wireshark User's Guide & Display Filters — [https://www.wireshark.org/docs/](https://www.wireshark.org/docs/)
- `tcpdump` Official Documentation — [https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)
- Practice dissecting a synthetic Modbus/TCP PCAP in [OT-LAB-02](/ot-ics/labs/ot-lab-02-protocol-analysis/).
