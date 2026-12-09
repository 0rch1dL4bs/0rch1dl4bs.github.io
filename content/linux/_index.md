---
title: "Linux"
description: "Fundamental Linux and administration guides, hands-on server laboratories, networking and security exercises, bash scripting and automation examples, and troubleshooting scenarios with technical references."
weight: 10
chapter: false
icon: "terminal"
---

---

## Learning Materials

This section contains five interconnected learning pillars. Each builds on the previous — start at **01** if you're new, or jump to the pillar matching your immediate need.

### 01. Fundamental Linux and Administration Guides
Core concepts every Linux practitioner must master.
- Linux architecture, kernel, boot process
- Filesystem Hierarchy Standard (FHS)
- Shell environment (Bash/Zsh), variables, redirection, job control
- Users, groups, permissions (UID/GID, ACLs, sudo)
- Package management (APT/dpkg, repositories, pinning)
- Process management, systemd basics, storage fundamentals
- Logging (journald), scheduled tasks (cron/timers)

→ [Start Fundamentals](/linux/debian-13/01-fundamentals/)

---

### 02. Hands-on Debian and Ubuntu Server Laboratories
Production-style deployment labs for real services.
- Web stacks: Nginx + PHP-FPM, Apache + mod_php, reverse proxy/load balancing
- Databases: PostgreSQL replication, MariaDB Galera, Redis HA
- Identity: OpenLDAP + SSSD, FreeIPA (Kerberos/LDAP/DNS/CA)
- Infrastructure: BIND9 DNSSEC, Kea DHCP, Chrony NTP/PTP
- Containers: Docker Compose, Podman Quadlet, kubeadm single-node
- Observability: Prometheus + Grafana, Loki + Promtail

→ [Start Server Labs](/linux/debian-13/02-server-labs/)

---

### 03. Networking and Security Exercises
Network configuration and defensive security — inseparable in practice.
- Network config: NetworkManager, systemd-networkd, netplan, VLAN/bond/VXLAN
- Firewall: nftables (tables, chains, sets, stateful rulesets, service rules)
- SSH hardening: sshd_config, keys, 2FA, CA certificates, ProxyJump
- TLS/PKI: Private CA (step-ca), service certs, HSTS, mTLS, monitoring
- VPN: WireGuard (site-to-site/road-warrior), OpenVPN 2.6 + Easy-RSA
- Host security: auditd, fail2ban/CrowdSec, AppArmor, AIDE integrity

→ [Start Networking & Security](/linux/debian-13/03-networking-security/)

---

### 04. Bash Scripting and Automation Examples
From robust shell scripts to infrastructure-as-code pipelines.
- Bash: safety (`set -euo pipefail`), patterns (traps, retries, locks), data (jq/awk), parallel (xargs/GNU parallel), TUI (gum/fzf)
- systemd: service units, timers, path/socket activation, transient units
- Ansible: core concepts, roles/collections, Debian/Ubuntu modules, Vault, Molecule testing
- GitOps: Git for ops, GitHub Actions (self-hosted/OIDC), GitLab CI, Terraform basics
- Observability as code: PrometheusRule CRDs, Grafana dashboards (jsonnet/grafonnet)

→ [Start Scripting & Automation](/linux/debian-13/04-scripting-automation/)

---

### 05. Troubleshooting Scenarios and Technical References
Systematic debugging methodology plus scenario playbooks and cheat sheets.
- Methodology: USE/RED/4 Golden Signals, generic debug loop
- Boot/startup: GRUB recovery, systemd emergency, kernel panic, fs corruption
- Performance: CPU/load, memory/OOM, disk I/O, network, containers
- Service failures: systemd, databases, web servers, SSH
- Network: connectivity, DNS, firewall, VPN
- Security incidents: suspicious processes, auth analysis, TLS/cert issues
- Quick-reference cards: systemd, network, storage, performance, packages, users, logs, kernel, containers, crypto

→ [Start Troubleshooting & References](/linux/debian-13/05-troubleshooting-references/)

---

## Quick Start

```bash
# Fresh Debian 13 / Ubuntu 24.04 VM setup
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y vim git curl wget htop tree jq \
  net-tools iproute2 dnsutils \
  systemd-timesyncd chrony openssh-server \
  nftables auditd fail2ban apparmor-utils \
  shellcheck ansible python3-passlib
```

---

## Recommended Learning Paths

| Role | Start Here | Then Continue |
|------|------------|---------------|
| **Junior Sysadmin** | 01 Fundamentals | 02 Server Labs → 05 Troubleshooting |
| **DevOps Engineer** | 01 Fundamentals | 04 Scripting/Automation → 02 Server Labs |
| **Security Practitioner** | 01 Fundamentals | 03 Networking/Security → 05 Troubleshooting |
| **SRE / Platform Engineer** | 01 Fundamentals | 02 Server Labs → 04 Automation → 05 Troubleshooting |
| **Student / Certification Prep** | 01 Fundamentals (complete) | 02 Server Labs (selective) → 05 References |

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

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 LTS | OrchidLabs*