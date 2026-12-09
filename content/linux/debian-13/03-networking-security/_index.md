---
title: "03. Networking & Security Exercises"
linkTitle: "03. Networking & Security"
description: "Network configuration, firewall management, SSH hardening, TLS/PKI, VPN, intrusion detection, and security hardening for Debian 13 and Ubuntu 24.04."
weight: 3
category: "Networking & Security"
tags:
---

## Overview

Combines **network configuration** with **defensive security** — they're inseparable in practice. Every network service exposed needs firewall rules, TLS, and monitoring.

---

## Learning Path

### Network Configuration

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 1 | [NetworkManager & systemd-networkd](./01-network-config.md) | NM CLI, `nmcli`, netplan, `systemd-networkd`, `.link`/`.netdev` | 30 min |
| 2 | [IP Addressing & Subnetting](./02-ip-subnetting.md) | CIDR, VLSM, IPv6 basics, SLAAC, DHCPv6, `ip` command | 25 min |
| 3 | [Routing & Policy Routing](./03-routing-policy.md) | `ip route`, tables, rules, `fwmark`, multiple uplinks | 35 min |
| 4 | [Bridge, VLAN, Bond, VXLAN](./04-advanced-interfaces.md) | `bridge`, `vlan`, `bonding` (802.3ad), `vxlan`, `macvlan` | 40 min |
| 5 | [DNS Resolution & DNSSEC](./05-dns-resolution.md) | `systemd-resolved`, `unbound`, DNSSEC validation, DoT/DoH | 30 min |

### Firewall & Packet Filtering

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 6 | [nftables Fundamentals](./06-nftables-basics.md) | Tables, chains, sets, maps, verdicts, `nft` CLI | 35 min |
| 7 | [Stateful Firewall Rulesets](./07-stateful-rulesets.md) | Input/output/forward, connection tracking, ICMP, logging | 40 min |
| 8 | [nftables for Services](./08-nftables-services.md) | Web, DB, DNS, SSH, Docker/Podman integration, `ct helper` | 35 min |
| 9 | [Port Knocking & SPA](./09-port-knocking.md) | `knockd`, Single Packet Auth (fwknop), covert access | 25 min |

### SSH & Remote Access Hardening

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 10 | [SSH Server Hardening](./10-ssh-hardening.md) | `sshd_config`, key types, `AuthorizedKeysCommand`, 2FA, CA keys | 40 min |
| 11 | [SSH Client & Agent](./11-ssh-client-agent.md) | `ssh_config`, `ProxyJump`, `ControlMaster`, `ssh-agent`, FIDO2 | 30 min |
| 12 | [SSH Certificate Authority](./12-ssh-ca.md) | User/host certs, short-lived, revocation, `ssh-keygen -s` | 45 min |

### TLS / PKI

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 13 | [Private CA with step-ca / smallstep](./13-private-ca.md) | Root/intermediate, ACME, certificate lifecycle, OCSP/CRL | 50 min |
| 14 | [TLS for Services](./14-tls-services.md) | Nginx/Apache/Postfix/Dovecot certs, HSTS, OCSP Stapling, mTLS | 40 min |
| 15 | [Certificate Monitoring](./15-cert-monitoring.md) | `certspotter`, `certbot` renew hooks, expiry alerting | 20 min |

### VPN & Secure Tunnels

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 16 | [WireGuard Site-to-Site / Road Warrior](./16-wireguard.md) | Keys, peers, `wg-quick`, `systemd-networkd`, roaming, DNS | 40 min |
| 17 | [OpenVPN 2.6 + Easy-RSA](./17-openvpn.md) | PKI, TLS-crypt-v2, client-specific config, LDAP auth | 50 min |

### Host & Intrusion Detection

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 18 | [auditd Rules & Reporting](./18-auditd.md) | Rules syntax, `ausearch`, `aureport`, immutable mode, STIG | 35 min |
| 19 | [fail2ban / crowdsec](./19-fail2ban-crowdsec.md) | Jail configs, regex, recidive, CrowdSec community blocklists | 35 min |
| 20 | [AppArmor Profiles](./20-apparmor.md) | Profile syntax, `aa-genprof`, `aa-logprof`, confinement, `systemd` | 40 min |
| 21 | [AIDE / Tripwire Integrity](./21-aide-integrity.md) | Database init, scheduled checks, `systemd` timers, reporting | 30 min |

---

## Quick Reference: Common Ports & Services

| Service | Port(s) | Protocol | nftables Table |
|---------|---------|----------|----------------|
| SSH | 22 | TCP | `inet filter` |
| HTTP/HTTPS | 80/443 | TCP | `inet filter` |
| DNS | 53 | UDP/TCP | `inet filter` |
| DHCP | 67/68 | UDP | `inet filter` |
| NTP | 123 | UDP | `inet filter` |
| WireGuard | 51820 | UDP | `inet filter` |
| OpenVPN | 1194 | UDP/TCP | `inet filter` |
| PostgreSQL | 5432 | TCP | `inet filter` |
| MySQL/MariaDB | 3306 | TCP | `inet filter` |

---

## Lab Environment

- 2–3 VMs (Debian 13 / Ubuntu 24.04) on bridged network
- One as "server", one as "client", optional third as "attacker"
- Snapshots before each exercise
- Wireshark/tcpdump access for packet analysis

---

## Related Sections

| Section | Focus |
|---------|-------|
| [01-fundamentals](../01-fundamentals/) | Prereqs: users, permissions, systemd, processes |
| [02-server-labs](../02-server-labs/) | Apply networking/security to real services |
| [04-scripting-automation](../04-scripting-automation/) | Automate firewall, cert renewal, SSH config |
| [05-troubleshooting-references](../05-troubleshooting-references/) | Debug connectivity, TLS errors, audit events |

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*