---
title: "Passive OT Network Monitoring Architecture"
linkTitle: "01. Passive OT Monitoring"
weight: 10
description: "Designing zero-impact passive OT network visibility: hardware network TAPs versus switch SPAN ports, out-of-band sensor management, placement across Purdue levels, and strict prohibition on active production scanning."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "passive-monitoring"
  - "network-tap"
  - "span"
  - "visibility"
---

## Learning Objectives

- Explain why **passive network monitoring** is mandatory in production OT/ICS environments while active scanning is prohibited.
- Compare **hardware optical/copper Network TAPs** versus **managed switch SPAN/mirror ports** across reliability, packet loss, and fail-safe guarantees.
- Architect **out-of-band sensor placement** across Level 1 cell switches, Level 2/3 distribution switches, and the Level 3.5 IDMZ.

---

## 1. Passive Visibility Architecture

```mermaid
flowchart LR
    PLC["Level 1 PLCs / RTUs"] <--> SW["Industrial Cell / Core Switch"]
    SW <--> SCADA["Level 2/3 SCADA / HMI / EWS"]
    SW -. "Read-Only Hardware TAP / SPAN Mirror<br/>(TX Pins Disabled on Capture NIC!)" .-> SENS["Passive OT Sensor<br/>Zeek · Suricata · PCAP Ring Buffer"]
    SENS -->|"Dedicated Out-of-Band Mgmt NIC"| SIEM["OT SIEM / Monitoring Collector (Level 3 / 3.5)"]
```

### Hardware TAP vs. Switch SPAN Port Comparison

| Factor | Hardware Network TAP (Preferred for Critical Cells) | Switch SPAN / Port Mirror |
| :--- | :--- | :--- |
| **Impact on Production Link** | Passive fail-safe optical splitter / bypass copper TAP — **zero CPU load** on industrial switches | Consumes switch backplane/CPU; drops mirror packets under burst congestion |
| **Packet Injection Risk** | Physically **receive-only (RX)** on monitor ports — impossible for a compromised sensor to inject frames into OT! | Software-enforced read-only (`ingress` disabled); requires strict switch config verification |
| **Visibility into Layer 2 Errors** | Captures full line-rate traffic including VLAN tags, PROFINET `0x8892`, and malformed frames | May strip VLAN tags or drop errored frames unless configured explicitly |
| **Cost & Installation** | Requires brief planned cable cut-in during a scheduled plant turnaround | Zero physical recabling; deployable rapidly on existing managed switches |

---

## 2. Sensor Hardening & Operational Safety Rules

1. **Zero IP Address on Capture Interfaces:** Configure passive capture NICs (`eth1` / `ens192`) in promiscuous mode with **NO IPv4/IPv6 address assigned** and IP forwarding disabled (`net.ipv4.ip_forward = 0`) so the sensor cannot route or transmit traffic onto OT VLANs.
2. **Separate Out-of-Band Management Interface:** Forward Zeek/Suricata logs over a dedicated management NIC isolated in an OT Monitoring VLAN (never routing IT directly onto the sensor!).
3. **Never Run Inline IPS Blocking on Level 1/2 Control Loops:** Run Suricata strictly in **passive IDS/NSM mode** on OT cells—false-positive inline TCP resets (`drop`/`reject`) on a live PLC connection can trigger physical equipment shutdowns!

---

## 3. References

- NIST SP 800-82 Rev. 3 (Section 5.5: Continuous Monitoring & Passive Visibility) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA: *Monitoring ICS Networks with Malcolm / Zeek / Suricata* — [https://github.com/cisagov/Malcolm](https://github.com/cisagov/Malcolm)
