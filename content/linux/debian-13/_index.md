---
title: "Debian 13"
weight: 10
chapter: true
description: "Comprehensive Linux administration knowledge base for Debian 13 (Trixie). Organized by learning materials: fundamentals, server labs, networking/security, scripting/automation, and troubleshooting references."
---

---

## Learning Materials Structure

This knowledge base is organized into **5 learning material categories**, each building on the previous. Start at 01 and progress sequentially, or jump to the section matching your current need.

| # | Category | Description | Status |
|---|----------|-------------|--------|
| **01** | [Fundamental Linux and Administration Guides](/linux/debian-13/01-fundamentals/) | Linux architecture, filesystem hierarchy, shell environment, users, groups, permissions, package management, processes, storage basics, systemd, logging, scheduled tasks | ✅ Index ready |
| **02** | [Hands-on Debian and Ubuntu Server Laboratories](/linux/debian-13/02-server-labs/) | End-to-end server deployments: web (Nginx/Apache), databases (PostgreSQL/MariaDB/Redis), identity (OpenLDAP/FreeIPA), DNS/DHCP/NTP, containers (Docker/Podman/K8s), monitoring (Prometheus/Grafana/Loki) | ✅ Index ready |
| **03** | [Networking and Security Exercises](/linux/debian-13/03-networking-security/) | Network config (NM, systemd-networkd, VLAN/bond/VXLAN), nftables firewall, SSH hardening, TLS/PKI (step-ca), VPN (WireGuard/OpenVPN), auditd, fail2ban/CrowdSec, AppArmor, AIDE | ✅ Index ready |
| **04** | [Bash Scripting and Automation Examples](/linux/debian-13/04-scripting-automation/) | Bash best practices, robust patterns, data processing, parallel execution, systemd units/timers, Ansible roles/collections/vault, Molecule testing, Git/GitHub Actions/GitLab CI, Terraform basics, Prometheus/Grafana as code | ✅ Index ready |
| **05** | [Troubleshooting Scenarios and Technical References](/linux/debian-13/05-troubleshooting-references/) | Methodology (USE/RED/4 Golden Signals), boot recovery, performance (CPU/memory/disk/net), service failures, network/DNS/firewall/VPN debug, security incidents, quick-reference cheat sheets (systemd, network, storage, performance, packages, users, logs, kernel, containers, crypto) | ✅ Index ready |

---

## Legacy Content (Being Migrated)

The following existing tutorials will be integrated into the new structure:

| Existing Tutorial | New Location |
|-------------------|--------------|
| Initial Settings (8 tutorials) | 01-fundamentals/ |
| User & Group Management (6 tutorials) | 01-fundamentals/04-users-groups-permissions.md + 05-troubleshooting-references/ |

---

## Quick Start

```bash
# Verify Debian 13 version
cat /etc/os-release
# PRETTY_NAME="Debian GNU/Linux 13 (trixie)"

# Verify Ubuntu 24.04 version
cat /etc/os-release
# PRETTY_NAME="Ubuntu 24.04.1 LTS (Noble Numbat)"

# Update system
sudo apt update && sudo apt full-upgrade -y

# Install essential administration tools
sudo apt install -y vim net-tools iproute2 curl wget htop tree jq \
  systemd-timesyncd chrony openssh-server nftables \
  git ansible shellcheck
```

---

## Conventions

| Symbol | Meaning |
|--------|---------|
| `sudo` | Command requires root privileges |
| `#` | Root shell prompt |
| `$` | User shell prompt |
| `/etc/service/conf.d/` | Configuration file paths |
| `systemctl` | systemd service management |
| `{{VARIABLE}}` | Replace with your values |

---

## Contributing

This documentation is maintained by **OrchidLabs**. Content aligns with the five Learning Materials pillars. Tutorials are derived from official Debian/Ubuntu documentation, man pages, upstream project docs, and practical lab testing — not copied from any single source.

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 LTS | OrchidLabs Technical Knowledge Base*