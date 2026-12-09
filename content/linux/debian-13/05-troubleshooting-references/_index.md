---
title: "05. Troubleshooting & Technical References"
linkTitle: "05. Troubleshooting"
description: "Systematic debugging methodology, performance analysis, boot/recovery, log analysis, network diagnostics, and quick-reference cheat sheets for Debian 13 and Ubuntu 24.04."
weight: 5
category: "Troubleshooting & References"
tags:
---

## Overview

Troubleshooting is a **discipline**, not guesswork. This section teaches a repeatable methodology plus scenario-specific playbooks and quick-reference cards you can keep open during incidents.

---

## Troubleshooting Methodology (USE / RED / 4 Golden Signals)

| Framework | Focus | Key Metrics |
|-----------|-------|-------------|
| **USE** (Utilization, Saturation, Errors) | Resources | CPU%, disk IOPS, memory pressure, error counters |
| **RED** (Rate, Errors, Duration) | Services | req/s, 5xx%, p99 latency |
| **4 Golden Signals** | SRE | Latency, Traffic, Errors, Saturation |

**Generic Debug Loop:**
1. **Define** — What's the symptom? What's "normal"?
2. **Measure** — Collect data (logs, metrics, traces, pcaps)
3. **Hypothesize** — Form a falsifiable theory
4. **Test** — Change one thing, observe
5. **Resolve / Escalate** — Fix or hand off with context

---

## Scenario Playbooks

### Boot & Startup Issues

| Scenario | Guide | Key Tools |
|----------|-------|-----------|
| System won't boot (GRUB) | [01-grub-recovery.md](./01-grub-recovery.md) | `grub-install`, `update-grub`, chroot, `efibootmgr` |
| systemd fails / emergency shell | [02-systemd-emergency.md](./02-systemd-emergency.md) | `systemctl`, `journalctl -b`, `systemd-analyze` |
| Kernel panic / module issues | [03-kernel-panic.md](./03-kernel-panic.md) | `kdump`, `crash`, `dmesg`, `lsmod`, `modprobe` |
| Filesystem corruption | [04-fs-corruption.md](./04-fs-corruption.md) | `fsck`, `xfs_repair`, `btrfs check`, LVM snapshots |

### Performance & Resource Exhaustion

| Scenario | Guide | Key Tools |
|----------|-------|-----------|
| High CPU / load average | [05-high-cpu.md](./05-high-cpu.md) | `top`/`htop`, `pidstat`, `perf top`, `strace`, flamegraphs |
| Memory pressure / OOM | [06-memory-oom.md](./06-memory-oom.md) | `free`, `vmstat`, `slabtop`, `oom_score`, `cgroups` |
| Disk I/O saturation | [07-disk-io.md](./07-disk-io.md) | `iostat`, `iotop`, `blktrace`, `fio`, `lsof` |
| Network throughput / latency | [08-network-perf.md](./08-network-perf.md) | `iperf3`, `ss`, `tc`, `ethtool`, `bpftrace`, `tcpretrans` |
| Container resource limits | [09-container-limits.md](./09-container-limits.md) | `cgroup v2`, `docker stats`, `systemd-run --scope` |

### Service & Application Failures

| Scenario | Guide | Key Tools |
|----------|-------|-----------|
| Service won't start | [10-service-failures.md](./10-service-failures.md) | `systemctl status`, `journalctl -u`, `systemd-analyze verify` |
| Database connection issues | [11-db-connections.md](./11-db-connections.md) | `ss -ltnp`, `pg_stat_activity`, `show processlist`, TLS certs |
| Web server 5xx errors | [12-web-5xx.md](./12-web-5xx.md) | Access/error logs, `curl -v`, upstream timeouts, PHP-FPM pool |
| SSH connection refused/timeout | [13-ssh-issues.md](./13-ssh-issues.md) | `sshd -T`, `ssh -vvv`, `nft list ruleset`, `fail2ban-client` |

### Network & Connectivity

| Scenario | Guide | Key Tools |
|----------|-------|-----------|
| No network / IP conflict | [14-network-connectivity.md](./14-network-connectivity.md) | `ip a`, `ip r`, `nmcli`, `ping`, `arping`, `tcpdump` |
| DNS resolution failures | [15-dns-issues.md](./15-dns-issues.md) | `dig +trace`, `resolvectl`, `systemd-resolve`, `unbound-control` |
| Firewall blocking traffic | [16-firewall-debug.md](./16-firewall-debug.md) | `nft list ruleset`, `nft monitor`, `conntrack`, `iptables-legacy` |
| VPN tunnel down | [17-vpn-debug.md](./17-vpn-debug.md) | `wg show`, `openvpn --verb 4`, `ipsec statusall`, MTU issues |

### Security Incidents

| Scenario | Guide | Key Tools |
|----------|-------|-----------|
| Suspicious process / rootkit | [18-suspicious-process.md](./18-suspicious-process.md) | `ps auxf`, `lsof -p`, `checksec`, `rkhunter`, `lynis`, `auditd` |
| Unauthorized access / auth logs | [19-auth-analysis.md](./19-auth-analysis.md) | `journalctl -u sshd`, `last`, `lastb`, `pam_tally2`, `fail2ban` |
| Certificate expiry / TLS errors | [20-tls-cert-issues.md](./20-tls-cert-issues.md) | `openssl s_client`, `certbot certificates`, `certspotter`, OCSP |

---

## Quick-Reference Cheat Sheets

| Sheet | Description | Link |
|-------|-------------|------|
| **systemd Commands** | `systemctl`, `journalctl`, `systemd-analyze`, `loginctl` | [ref-systemd.md](./ref-systemd.md) |
| **Network Commands** | `ip`, `ss`, `nmcli`, `nft`, `tc`, `ethtool`, `iperf3` | [ref-network.md](./ref-network.md) |
| **Storage Commands** | `lsblk`, `lvs`/`vgs`/`pvs`, `mount`, `fstab`, `cryptsetup` | [ref-storage.md](./ref-storage.md) |
| **Process & Performance** | `ps`, `top`/`htop`, `pidstat`, `perf`, `bpftrace`, `strace` | [ref-performance.md](./ref-performance.md) |
| **Package Management** | `apt`, `dpkg`, `aptitude`, `dpkg-query`, `apt-cache`, `snap`/`flatpak` | [ref-packages.md](./ref-packages.md) |
| **User & Permission** | `useradd`/`usermod`, `groupadd`, `chown`/`chmod`, `setfacl`, `sudo` | [ref-users-perms.md](./ref-users-perms.md) |
| **Log Analysis** | `journalctl`, `grep`/`awk`, `lnav`, `goaccess`, `jq` for JSON logs | [ref-logs.md](./ref-logs.md) |
| **Kernel Parameters** | `sysctl`, `/proc/sys`, `/etc/sysctl.d`, boot params, `kptr_restrict` | [ref-kernel.md](./ref-kernel.md) |
| **Container Commands** | `docker`/`podman`, `crictl`, `nerdctl`, `kubectl`, `cgroup v2` | [ref-containers.md](./ref-containers.md) |
| **Crypto & Certs** | `openssl`, `step`, `certbot`, `gpg`, `ssh-keygen`, `age` | [ref-crypto.md](./ref-crypto.md) |

---

## Essential Log Locations

| Subsystem | Primary Log | Secondary |
|-----------|-------------|-----------|
| systemd / services | `journalctl -u <unit>` | `/var/log/syslog` (rsyslog) |
| Kernel | `dmesg`, `journalctl -k` | `/var/log/kern.log` |
| Authentication | `journalctl -u sshd` | `/var/log/auth.log` |
| APT / dpkg | `/var/log/apt/history.log` | `/var/log/dpkg.log` |
| Nginx/Apache | `/var/log/nginx/*.log` | `/var/log/apache2/*.log` |
| PostgreSQL | `/var/log/postgresql/*.log` | `journalctl -u postgresql` |
| MariaDB/MySQL | `/var/log/mysql/*.log` | `journalctl -u mariadb` |
| Docker/Podman | `journalctl -u docker` | `/var/log/containers/` |
| Auditd | `/var/log/audit/audit.log` | `ausearch`, `aureport` |

---

## Debugging Tools Installation (Debian 13 / Ubuntu 24.04)

```bash
# Core diagnostics
sudo apt update && sudo apt install -y \
  htop iotop iftop nethogs \
  strace ltrace lsof \
  perf-tools-unstable bpftrace \
  sysstat dstat iperf3 \
  tcpdump wireshark-common \
  lnav goaccess jq yq \
  rkhunter lynis aide \
  checksec

# Kernel debugging (optional)
sudo apt install -y linux-tools-$(uname -r) linux-cloud-tools-$(uname -r)
```

---

## Related Sections

| Section | Focus |
|---------|-------|
| [01-fundamentals](../01-fundamentals/) | Baseline knowledge for debugging |
| [02-server-labs](../02-server-labs/) | Services you'll troubleshoot |
| [03-networking-security](../03-networking-security/) | Network/security-specific issues |
| [04-scripting-automation](../04-scripting-automation/) | Automate diagnostics, runbooks as code |

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*