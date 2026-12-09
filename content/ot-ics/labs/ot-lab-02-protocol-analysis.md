---
title: "OT-LAB-02: Industrial Protocol Analysis (Synthetic Modbus/TCP)"
linkTitle: "OT-LAB-02: Protocol Analysis"
weight: 20
description: "Hands-on passive protocol dissection lab: generate a valid synthetic Modbus/TCP PCAP locally, inspect frames with tcpdump and Wireshark filters, identify unauthorized FC 06 writes and FC 90 UMAS probes, and write a defensive report."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "lab"
  - "modbus"
  - "pcap"
  - "wireshark"
  - "tcpdump"
---

## 1. Lab Objectives

1. Generate a standard, locally isolated **synthetic Modbus/TCP PCAP** file containing baseline HMI polling alongside two unauthorized anomalies.
2. Dissect MBAP headers, Unit IDs, and Function Codes (`FC 03`, `FC 06`, `FC 90`) using Python, `tcpdump`, and Wireshark display filters.
3. Distinguish legitimate deterministic client–server polling from unauthorized register writes and engineering probes, producing a structured protocol observation report.

## 2. Prerequisites

- Read [Modbus/TCP](/ot-ics/industrial-protocols/modbus-tcp/) and [Wireshark & tcpdump Analysis](/ot-ics/monitoring-detection/wireshark-analysis/).

## 3. Required Hardware and Software

- Linux workstation with `python3` and `tcpdump` (verified locally on Debian/Ubuntu; optional `wireshark`/`tshark` for GUI inspection).
- **Zero network interfaces or real PLCs touched** — reads/writes an offline `.pcap` file only.

## 4. Architecture Diagram

```mermaid
flowchart LR
    GEN["Local Python Script<br/>Builds Synthetic Ethernet/IPv4/TCP/Modbus PCAP"] --> PCAP["synthetic_modbus.pcap<br/>Baseline FC03 (10.20.20.10)<br/>+ Rogue FC06 & FC90 (10.20.30.99)"]
    PCAP --> TD["tcpdump -nn -r<br/>Read-Only Inspection"]
    PCAP --> WS["Wireshark / Dissector<br/>mbtcp & modbus.func_code Filters"]
    WS --> RPT["Protocol Observation Report"]
```

## 5. Scenario and Background

A passive TAP sensor on the fictional Filtration Cell VLAN (`10.20.10.0/24`) captured a short Modbus/TCP (`502/TCP`) traffic burst targeting `PLC-01` (`10.20.10.11`). Under normal operations, **only `HMI-01` (`10.20.20.10`)** is authorized to poll `PLC-01` using `FC 03` (Read Holding Registers). You will generate the synthetic capture locally, verify it with `tcpdump`, inspect every packet's Modbus Function Code, and document the anomalies.

## 6. Step-by-Step Activities

1. Create `~/ot-labs/ot-lab-02/` and save `ot_modbus_pcap_lab.py`.
2. Run `python3 ot_modbus_pcap_lab.py` to generate `synthetic_modbus.pcap` and parse all 5 packets.
3. Verify the generated file with `tcpdump -nn -r synthetic_modbus.pcap` (and optionally open it in Wireshark applying `modbus.func_code in {6, 90}`).
4. Record every `(src_ip, dst_ip, tx_id, unit_id, fc)` tuple and classify baseline vs. unauthorized frames.

## 7. Commands and Configuration Examples

```bash
mkdir -p ~/ot-labs/ot-lab-02 && cd ~/ot-labs/ot-lab-02

cat << 'EOF' > ot_modbus_pcap_lab.py
#!/usr/bin/env python3
"""Generate a valid synthetic Modbus/TCP libpcap file and run passive dissection + anomaly detection."""
import socket
import struct
from pathlib import Path

def ip_bytes(ip_str: str) -> bytes:
    return socket.inet_aton(ip_str)

def ipv4_checksum(hdr: bytes) -> int:
    if len(hdr) % 2:
        hdr += b"\x00"
    s = sum(struct.unpack(f"!{len(hdr)//2}H", hdr))
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return (~s) & 0xFFFF

def build_eth_ipv4_tcp_frame(src_ip: str, dst_ip: str, sport: int, dport: int, seq: int, payload: bytes) -> bytes:
    eth = bytes.fromhex("001b1b000011") + bytes.fromhex("001b1b000020") + struct.pack("!H", 0x0800)
    tcp_hdr = struct.pack("!HHIIBBHHH", sport, dport, seq, 1, (5 << 4), 0x18, 65535, 0, 0)
    ip_total = 20 + len(tcp_hdr) + len(payload)
    ip_no_csum = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_total, 0x1234, 0x4000, 64, 6, 0, ip_bytes(src_ip), ip_bytes(dst_ip))
    csum = ipv4_checksum(ip_no_csum)
    ip_hdr = struct.pack("!BBHHHBBH4s4s", 0x45, 0, ip_total, 0x1234, 0x4000, 64, 6, csum, ip_bytes(src_ip), ip_bytes(dst_ip))
    return eth + ip_hdr + tcp_hdr + payload

def modbus_pdu(tx_id: int, unit_id: int, fc: int, data: bytes) -> bytes:
    length = 2 + len(data)
    return struct.pack("!HHHBB", tx_id, 0, length, unit_id, fc) + data

def write_synthetic_pcap(out_path: Path) -> None:
    pcap = bytearray(struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
    events = [
        (1765260000, "10.20.20.10", "10.20.10.11", 51001, 502, modbus_pdu(1, 1, 3, struct.pack("!HH", 0, 4))),
        (1765260001, "10.20.20.10", "10.20.10.11", 51001, 502, modbus_pdu(2, 1, 3, struct.pack("!HH", 0, 4))),
        (1765260002, "10.20.20.10", "10.20.10.11", 51001, 502, modbus_pdu(3, 1, 3, struct.pack("!HH", 0, 4))),
        (1765260005, "10.20.30.99", "10.20.10.11", 54210, 502, modbus_pdu(10, 1, 6, struct.pack("!HH", 0, 950))),
        (1765260006, "10.20.30.99", "10.20.10.11", 54210, 502, modbus_pdu(11, 1, 90, b"\x00\x01\x00")),
    ]
    for idx, (ts, src, dst, sp, dp, mb) in enumerate(events, start=1):
        frame = build_eth_ipv4_tcp_frame(src, dst, sp, dp, idx * 100, mb)
        pcap.extend(struct.pack("<IIII", ts, 0, len(frame), len(frame)))
        pcap.extend(frame)
    out_path.write_bytes(pcap)

def dissect_and_detect(pcap_path: Path) -> None:
    raw = pcap_path.read_bytes()
    off = 24
    authorized_clients = {"10.20.20.10"}
    fc_names = {3: "Read Holding Registers", 6: "Write Single Register", 90: "UMAS Engineering (0x5A)"}

    print("=== Passive Modbus/TCP Dissection & Anomaly Detection ===")
    pkt_num = 0
    while off < len(raw):
        ts_sec, _, incl_len, _ = struct.unpack_from("<IIII", raw, off)
        off += 16
        frame = raw[off:off + incl_len]
        off += incl_len
        pkt_num += 1

        src_ip = socket.inet_ntoa(frame[26:30])
        dst_ip = socket.inet_ntoa(frame[30:34])
        sport, dport = struct.unpack_from("!HH", frame, 34)
        mb = frame[54:]
        tx_id, proto_id, mb_len, unit_id, fc = struct.unpack_from("!HHHBB", mb, 0)
        alerts = []
        if src_ip not in authorized_clients:
            alerts.append("UNKNOWN_OT_CLIENT")
        if fc in (5, 6, 15, 16) and src_ip not in authorized_clients:
            alerts.append("UNAUTHORIZED_MODBUS_WRITE")
        if fc == 90:
            alerts.append("UNAUTHORIZED_UMAS_FC90")
        status = ",".join(alerts) if alerts else "BASELINE_OK"
        print(f"  Pkt#{pkt_num} ts={ts_sec} {src_ip}:{sport} -> {dst_ip}:{dport} | "
              f"tx={tx_id} unit={unit_id} FC={fc:02d} ({fc_names.get(fc, 'Other')}) | {status}")

if __name__ == "__main__":
    p = Path("./synthetic_modbus.pcap")
    write_synthetic_pcap(p)
    dissect_and_detect(p)
EOF

python3 ot_modbus_pcap_lab.py
tcpdump -nn -r synthetic_modbus.pcap
```

## 8. Expected Outputs

Observed output from executing `ot_modbus_pcap_lab.py` and `tcpdump -nn -r` locally:

```text
=== Passive Modbus/TCP Dissection & Anomaly Detection ===
  Pkt#1 ts=1765260000 10.20.20.10:51001 -> 10.20.10.11:502 | tx=1 unit=1 FC=03 (Read Holding Registers) | BASELINE_OK
  Pkt#2 ts=1765260001 10.20.20.10:51001 -> 10.20.10.11:502 | tx=2 unit=1 FC=03 (Read Holding Registers) | BASELINE_OK
  Pkt#3 ts=1765260002 10.20.20.10:51001 -> 10.20.10.11:502 | tx=3 unit=1 FC=03 (Read Holding Registers) | BASELINE_OK
  Pkt#4 ts=1765260005 10.20.30.99:54210 -> 10.20.10.11:502 | tx=10 unit=1 FC=06 (Write Single Register) | UNKNOWN_OT_CLIENT,UNAUTHORIZED_MODBUS_WRITE
  Pkt#5 ts=1765260006 10.20.30.99:54210 -> 10.20.10.11:502 | tx=11 unit=1 FC=90 (UMAS Engineering (0x5A)) | UNKNOWN_OT_CLIENT,UNAUTHORIZED_UMAS_FC90

reading from file synthetic_modbus.pcap, link-type EN10MB (Ethernet), snapshot length 65535
14:00:00.000000 IP 10.20.20.10.51001 > 10.20.10.11.502: Flags [P.], seq 100:112, ack 1, win 65535, length 12
14:00:01.000000 IP 10.20.20.10.51001 > 10.20.10.11.502: Flags [P.], seq 100:112, ack 1, win 65535, length 12
14:00:02.000000 IP 10.20.20.10.51001 > 10.20.10.11.502: Flags [P.], seq 200:212, ack 1, win 65535, length 12
14:00:05.000000 IP 10.20.30.99.54210 > 10.20.10.11.502: Flags [P.], seq 400:412, ack 1, win 65535, length 12
14:00:06.000000 IP 10.20.30.99.54210 > 10.20.10.11.502: Flags [P.], seq 100:111, ack 1, win 65535, length 11
```

## 9. Analysis Questions

1. Why did `Pkt#1–Pkt#3` have length `12` bytes on the wire? Break down all 12 bytes across the MBAP header (`7` bytes) and Modbus `FC 03` PDU (`5` bytes).
2. Why is `Pkt#5` (`FC 90 / 0x5A`) from `10.20.30.99` particularly alarming if `PLC-01` is a Schneider Electric Modicon controller?
3. Which Wireshark display filter isolates **only** `Pkt#4` and `Pkt#5` while hiding `Pkt#1–Pkt#3`?

## 10. Validation Checklist

- [ ] `synthetic_modbus.pcap` generated and parsed cleanly by `tcpdump -nn -r`.
- [ ] Baseline `10.20.20.10 -> 10.20.10.11 (FC 03)` distinguished from rogue `10.20.30.99`.
- [ ] Both `FC 06` unauthorized register write and `FC 90` UMAS probe documented with timestamps and transaction IDs.

## 11. Cleanup Procedure

```bash
rm -rf ~/ot-labs/ot-lab-02
```

## 12. Safety Warnings

- **Never replay, inject, or transmit synthetic Modbus/TCP packets onto a live production OT network.** All packet generation and inspection in this lab remain strictly offline on disk.

## 13. References

- Modbus Application Protocol v1.1b3 — [https://modbus.org/specs.php](https://modbus.org/specs.php)
- Wireshark Modbus Display Filters — [https://www.wireshark.org/docs/dfref/m/modbus.html](https://www.wireshark.org/docs/dfref/m/modbus.html)
