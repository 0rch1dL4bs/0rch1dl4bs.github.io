---
title: "Training Labs"
weight: 35
chapter: false
icon: "flask"
description: "Hands-on security training labs using pre-built OVA appliances. Each lab follows the principle: One VM = One Lab = One Vulnerability."
---

Welcome to the OrchidLabs Training Labs knowledge base.

This section documents **5 pre-built OVA appliances** for hands-on security training. Each lab is designed for beginner-to-intermediate learners and follows strict safety principles: isolated networks, resource caps, egress filtering, and snapshot-based reset between batches.

## Lab Collection

| Lab | Focus | Difficulty | Duration |
|-----|-------|------------|----------|
| **CTF Bank** | SQLi, LFI, Command Injection, IDOR, PrivEsc | ★☆☆ Beginner | 1.5–2 hrs |
| **EuroCorp CTF** | SQLi, File Upload, SSRF, Docker Escape | ★★☆ Beginner–Intermediate | 2–2.5 hrs |
| **OrchidLabs CTF** | SSTI, Deserialization, API Abuse, Cloud Metadata | ★★☆ Beginner–Intermediate | 2–2.5 hrs |
| **SVR-OT** | OT/ICS: OSINT → Web Enum → Cred Reuse → Modbus TCP → Setpoint Manipulation | ★★★ Intermediate | 2.5–3 hrs |
| **SVR-PHP** | PHP 8.2.34 Custom Build: Session Upload Progress RCE (CVE-2026-109618/19), OOM Crash, Blue Team Detection | ★★★ Intermediate | 2–2.5 hrs |

## Safety Principles

All labs enforce:

- **Network isolation**: Host-Only or controlled Bridged VLAN only — never exposed to internet
- **Resource caps**: CPU/memory limits via VirtualBox and `systemd` (`MemoryMax`, `CPUQuota`)
- **Egress filtering**: `iptables` blocks outbound connections from web user (`www-data`)
- **Snapshot reset**: Clean `baseline-clean` snapshot restored between batches
- **One instance per batch**: Avoids race conditions and evidence contamination

## Navigation

Each lab provides a **Scenario** document (student worksheet with no answers/credentials).

**Trainer Guides** (complete instructor walkthroughs, credentials, scripts, rubrics) are available as separate HTML files for instructors — see the `training-labs-pdfs/` folder in the repository.

Use the sidebar to navigate to individual lab scenarios.