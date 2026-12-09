---
title: "05. Monitoring & Observability"
linkTitle: "05. Monitoring & Observability"
description: "Network diagnostics, router troubleshooting workflows, packet inspection, performance testing, and observability roadmaps."
weight: 5
category: "Monitoring & Observability"
tags: ["monitoring", "observability", "troubleshooting", "mikrotik", "cisco", "fortigate"]
---

## Overview

Effective network engineering depends on fast visibility into traffic flows, interface counters, routing tables, and hardware health. This Study Area covers practical **diagnostics, logging, and troubleshooting workflows** across **MikroTik RouterOS**, **Cisco IOS**, and **FortiGate NGFW**, alongside the observability stack roadmap.

---

## Guides in This Section

| # | Guide | Focus | Level |
|---|---|---|---|
| 01 | [Network Diagnostics & Troubleshooting Workflows](/networking/05-monitoring-observability/01-network-diagnostics-and-troubleshooting/) | MikroTik (Ping, Traceroute, Torch, Netwatch, Profile), Cisco IOS (`show`/`debug`), FortiGate CLI diagnostics & `iperf` | Beginner–Intermediate |

---

## Observability Roadmap

Additional infrastructure observability topics planned for upcoming releases in this Study Area:

- **SNMP & Telemetry**: SNMPv3 polling, MIBs/OIDs, and streaming telemetry for routers and switches
- **Flow Analysis**: NetFlow v9 / IPFIX and sFlow collection for bandwidth and anomaly visibility
- **Metrics & Dashboards**: Prometheus (`snmp_exporter`, `node_exporter`) + Grafana network dashboards
- **Centralized Logging**: Remote Syslog aggregation to Grafana Loki and Elastic Stack (ELK)

---

*OrchidLabs — Technical Knowledge Base.*
