---
title: "01. Linux Fundamentals & Administration"
linkTitle: "01. Fundamentals"
description: "Core Linux fundamentals for Debian 13 (Trixie) and Ubuntu 24.04: architecture, filesystem hierarchy, shell environment, user management, packages, processes, storage, systemd, scheduled tasks, and troubleshooting basics."
weight: 1
category: "Fundamental Linux and Administration Guides"
---

## Overview

This section covers the essential knowledge every Linux administrator needs. Start here if you are new to Debian/Ubuntu administration or need a reference for core concepts.

---

## Tutorials in This Category

| # | Tutorial | Description | Difficulty |
|---|----------|-------------|------------|
| 01 | [Linux Architecture & Kernel](./01-linux-architecture.md) | Kernel, modules, boot process, hardware enumeration, sysctl, kernel parameters | Beginner |
| 02 | [Filesystem Hierarchy (FHS 3.0) & Debian Layout](./02-filesystem-hierarchy.md) | FHS 3.0, Debian-specific paths, mount points, `/run`, `/sys`, `/proc`, `/var` | Beginner |
| 03 | [Shell Environment & Editor Configuration](./03-shell-environment.md) | Bash aliases, functions, prompt (PS1), history, readline/inputrc, vim, nano, $EDITOR | Beginner |
| 04 | [User Accounts, Groups, Permissions & Sudo](./04-users-groups-permissions.md) | adduser/useradd, group management, su restriction, sudoers, ACLs, capabilities, umask | Beginner–Intermediate |
| 05 | [Package Management (APT, dpkg, Snap, Flatpak)](./05-package-management.md) | apt, aptitude, dpkg, pinning, hold, snap, flatpak, offline install, repo management | Beginner |
| 06 | [Process Management & systemd Basics](./06-process-management.md) | ps, top, htop, systemd units, journalctl, cgroups, resource limits, service debugging | Beginner–Intermediate |
| 07 | [Storage Basics: Partitions, LVM, Filesystems](./07-storage-basics.md) | Partitioning (GPT/MBR), LVM (PV/VG/LV), ext4/XFS/btrfs, mount options, fstab, resize | Intermediate |
| 08 | [systemd Service Management Deep Dive](./08-systemd-basics.md) | Drop-ins, templates, socket activation, timers, sandboxing, resource control, debugging | Intermediate–Advanced |
| 09 | [Scheduled Tasks: systemd Timers, Cron, Anacron](./09-scheduled-tasks.md) | systemd timers vs cron, persistent timers, user timers, anacron, logging, debugging | Intermediate |
| 10 | [Troubleshooting Fundamentals](./10-troubleshooting-fundamentals.md) | Boot issues, service failures, disk full, network, logs, strace, lsof, coredumpctl | Intermediate |

---

## Quick Reference

### Key Concepts

| Area | Key Files / Commands |
|------|---------------------|
| **Kernel** | `/proc`, `/sys`, `lsmod`, `modprobe`, `sysctl`, `dmesg`, `journalctl -k` |
| **Filesystem** | `/etc/fstab`, `lsblk`, `findmnt`, `mount`, `df`, `du`, `stat` |
| **Shell** | `~/.bashrc`, `~/.bash_aliases`, `/etc/profile.d/`, `~/.inputrc`, `~/.vimrc` |
| **Users** | `/etc/passwd`, `/etc/shadow`, `/etc/group`, `adduser`, `usermod`, `id`, `getent` |
| **Packages** | `/etc/apt/sources.list.d/`, `apt`, `apt-cache`, `dpkg`, `apt-mark hold` |
| **Processes** | `systemctl`, `journalctl`, `ps`, `top`, `htop`, `pidstat`, `cgroup` |
| **Storage** | `fdisk`/`parted`, `pvcreate`/`vgcreate`/`lvcreate`, `mkfs`, `mount`, `fstab` |
| **systemd** | `/etc/systemd/system/`, `systemctl`, `systemd-analyze`, `systemd-run` |
| **Scheduling** | `systemctl list-timers`, `crontab`, `/etc/cron.*/`, `anacron` |
| **Troubleshooting** | `journalctl`, `dmesg`, `strace`, `lsof`, `ss`, `coredumpctl`, `systemd-analyze` |

### Essential Commands Cheat Sheet

```bash
# System info
uname -a                    # Kernel version
lsb_release -a              # Distribution info
hostnamectl                 # Hostname, chassis, OS

# Service management
systemctl status <unit>     # Service status + recent logs
systemctl cat <unit>        # Show unit file (with drop-ins)
systemctl edit <unit>       # Create drop-in override
systemd-analyze verify <unit>  # Validate syntax
systemd-analyze security <unit>  # Security score

# Logs
journalctl -u <unit> -f     # Follow service logs
journalctl -b -p err        # Errors since boot
journalctl --since "1 hour ago"

# Resources
systemd-cgtop               # cgroup resource usage
systemd-run --scope -p MemoryMax=100M cmd  # Run with limits

# Scheduling
systemctl list-timers --all # All timers
crontab -l                  # User crontab
crontab -e                  # Edit crontab

# Troubleshooting
strace -p <PID>             # Trace syscalls
lsof -p <PID>               # Open files
ss -tulnp                   # Listening ports
coredumpctl list            # Coredumps
```

---

## Learning Path Recommendations

| Goal | Start With | Then |
|------|------------|------|
| **New to Linux admin** | 01, 02, 03 | 04, 05, 06 |
| **Daily operations** | 04, 05, 06 | 07, 09 |
| **Service deployment** | 06, 08 | 09, 03-network-security/01-ssh-hardening.md |
| **Storage management** | 02, 07 | 03-network-security/05-security-hardening.md |
| **Debugging skills** | 06, 10 | 04-scripting-automation/01-bash-scripting.md |

---

## Related Sections

- [Server Labs](./../02-server-labs/_index.md) — Deploy real services (web, database, monitoring, container)
- [Networking & Security](./../03-network-security/_index.md) — SSH, firewall, hardening, VPN, IDS
- [Scripting & Automation](./../04-scripting-automation/_index.md) — Bash, Python, Ansible, systemd generators
- [Troubleshooting & References](./../05-troubleshooting-references/_index.md) — Advanced debugging, runbooks, cheat sheets

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*