---
title: "User Accounts, Groups, Permissions & Sudo"
linkTitle: "04. Users & Permissions"
description: "Comprehensive user and group management on Debian 13/Ubuntu 24.04: adduser, useradd, deluser, group management, su restrictions, sudo configuration, file permissions, ACLs, and capabilities."
weight: 4
category: "Fundamental Linux and Administration Guides"
tags:
---

## 1. Overview

This guide consolidates user/group management, permission models, and privilege escalation (`su`/`sudo`) into a single reference. Proper account hygiene and least-privilege configuration are foundational to system security.

---

## 2. User Account Management

### 2.1 Account Types

| Type | UID Range | Purpose | Login Shell |
|------|-----------|---------|-------------|
| **root** | 0 | Superuser | `/bin/bash` |
| **System** | 1–999 | Services/daemons | `/usr/sbin/nologin` |
| **Regular** | 1000–65533 | Human users | `/bin/bash`, `/bin/zsh` |
| **nobody** | 65534 | Unprivileged fallback | `/usr/sbin/nologin` |

### 2.2 Add Users

#### Interactive (`adduser` — recommended)

```bash
adduser trixie
# Prompts: password, full name, room, phones, confirmation
# Creates: user, group, home (/home/trixie), copies /etc/skel
```

#### Scriptable (`useradd`)

```bash
# Regular user with supplementary groups
useradd -m -s /bin/bash -G sudo,docker -c "Admin User" alice
passwd alice

# System service account (no login, no home)
useradd -r -s /usr/sbin/nologin -c "Prometheus Exporter" prometheus

# User with specific UID/GID, custom home
useradd -u 2001 -g 2001 -d /opt/app -m -s /bin/bash appuser
```

**Key `useradd` options:**
| Option | Description |
|--------|-------------|
| `-u UID` | Explicit UID |
| `-g GID` | Primary group |
| `-G g1,g2` | Supplementary groups |
| `-s SHELL` | Login shell |
| `-m` / `-M` | Create / don't create home |
| `-d DIR` | Home directory |
| `-c "COMMENT"` | GECOS field |
| `-e YYYY-MM-DD` | Expiry date |
| `-r` | System account (UID < 1000) |

### 2.3 Modify Users

```bash
# Add to supplementary groups (append!)
usermod -aG docker,libvirt alice

# Change primary group
usermod -g developers alice

# Change shell
usermod -s /bin/zsh alice

# Change home (move contents)
usermod -d /newhome -m alice

# Lock/unlock account
usermod -L alice    # Lock (prepends ! to password hash)
usermod -U alice    # Unlock

# Set expiry
chage -E 2025-12-31 alice
chage -l alice      # Show ageing info
```

### 2.4 Remove Users

```bash
# Remove account only (keep home)
deluser alice

# Remove account + home + mail spool
deluser --remove-home alice

# Remove account + all files owned by user system-wide
deluser --remove-all-files alice

# Backup first!
tar -czf /root/alice-backup-$(date +%F).tar.gz /home/alice
```

---

## 3. Group Management

### 3.1 Group Operations

```bash
# Create group
groupadd developers
groupadd -g 2000 ci-cd        # Specific GID
groupadd -r systemd-journal   # System group (GID < 1000)

# Modify
groupmod -n devops developers  # Rename
groupmod -g 2001 devops        # Change GID

# Delete
groupdel devops

# Manage members
gpasswd -a alice developers    # Add user
gpasswd -d bob developers      # Remove user
gpasswd -A alice developers    # Set group administrator
```

### 3.2 Important System Groups

| Group | GID | Purpose |
|-------|-----|---------|
| `root` | 0 | Superuser group |
| `sudo` | 27 | `sudo` privileges (Debian default) |
| `wheel` | (varies) | Traditional `su` access (BSD) |
| `adm` | 4 | Read log files (`/var/log/*`) |
| `systemd-journal` | (varies) | Read full journalctl output |
| `docker` | (varies) | Docker daemon access (root-equivalent!) |
| `libvirt` | (varies) | Libvirt/KVM management |
| `kvm` | (varies) | `/dev/kvm` access |
| `video` | 44 | GPU/framebuffer access |
| `audio` | 29 | Audio device access |
| `plugdev` | 46 | Removable devices (udev) |
| `ssh` | (varies) | SSH key access (if configured) |

---

## 4. `su` Restriction (PAM)

Restrict `su - root` to specific users via a dedicated group.

### 4.1 Setup

```bash
# 1. Create access group
groupadd suaccess

# 2. Add trusted users
usermod -aG suaccess alice

# 3. Configure PAM (/etc/pam.d/su)
# Ensure this line is UNCOMMENTED:
auth       required   pam_wheel.so group=suaccess

# 4. Test
# As alice (in suaccess): su - root  → SUCCESS
# As bob (not in suaccess): su - root → Permission denied
```

**Notes:**
- `pam_wheel.so` defaults to `wheel` group; `group=suaccess` overrides
- Does **not** affect `sudo` — separate configuration
- Add `use_uid` to also allow root to su without password: `auth required pam_wheel.so group=suaccess use_uid`

---

## 5. Sudo Configuration

### 5.1 Sudoers Syntax

```sudoers
# /etc/sudoers (edit with visudo ONLY)
# User privilege specification
# Format: user  hosts = (runas) commands

# Basic: alice can run anything as root on any host
alice   ALL=(ALL:ALL) ALL

# Group-based (Debian default)
%sudo   ALL=(ALL:ALL) ALL

# Run as specific user
bob     ALL=(postgres) /usr/bin/psql

# Run specific commands without password
alice   ALL=(ALL) NOPASSWD: /bin/systemctl restart nginx
bob     ALL=(ALL) NOPASSWD: /usr/bin/apt update, /usr/bin/apt upgrade

# Run ALL commands without password (DANGEROUS - avoid)
# alice   ALL=(ALL) NOPASSWD: ALL

# Host alias
Host_Alias WEBSERVERS = web1, web2, web3
alice   WEBSERVERS=(ALL) ALL

# Command alias
Cmnd_Alias NETWORK = /bin/ip, /bin/ss, /usr/sbin/iptables
alice   ALL=(ALL) NETWORK

# Runas alias
Runas_Alias DB = postgres, mysql
alice   ALL=(DB) ALL
```

### 5.2 Drop-in Files (`/etc/sudoers.d/`)

**Preferred method** — survives package updates, easier to manage.

```bash
# /etc/sudoers.d/alice-admin
alice   ALL=(ALL:ALL) ALL

# /etc/sudoers.d/deploy-nopasswd
deploy  ALL=(ALL) NOPASSWD: /usr/bin/systemctl reload nginx, /usr/bin/systemctl restart app

# /etc/sudoers.d/monitoring
nagios  ALL=(ALL) NOPASSWD: /usr/bin/check_*, /usr/sbin/smartctl

# Set permissions (REQUIRED)
chmod 440 /etc/sudoers.d/*
visudo -c -f /etc/sudoers.d/alice-admin  # Validate syntax
```

### 5.3 Sudo Defaults

```sudoers
# /etc/sudoers.d/defaults
# Security
Defaults    secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
Defaults    umask=0022
Defaults    env_reset
Defaults    env_keep += "HOME DISPLAY XAUTHORIZATION XAUTHORITY"
Defaults    !env_keep -= "SSH_*"

# Logging
Defaults    logfile="/var/log/sudo.log"
Defaults    log_input, log_output
Defaults    iolog_dir="/var/log/sudo-io/%{user}"
Defaults    maxseq=1000

# Timeout
Defaults    timestamp_timeout=15   # Minutes before re-prompt
Defaults    passwd_timeout=5       # Minutes to enter password
Defaults    passwd_tries=3         # Attempts before fail

# Hardening
Defaults    lecture=always
Defaults    lecture_file="/etc/sudo_lecture"
Defaults    requiretty              # Require TTY (breaks some automation)
Defaults    !authenticate           # DANGEROUS: no password ever
```

### 5.4 Alias Expansion with Sudo

```bash
# In ~/.bashrc or /etc/profile.d/aliases.sh
alias sudo='sudo '
# Trailing space enables alias expansion after sudo
```

### 5.5 Sudo Logging & Audit

```bash
# View sudo log
journalctl -u sudo -f
# Or
tail -f /var/log/sudo.log

# Replay session I/O (requires log_input/log_output)
sudoreplay -l
sudoreplay <session_id>
```

---

## 6. File Permissions & ACLs

### 6.1 Traditional Permissions

```bash
# Numeric
chmod 750 /app          # rwxr-x---
chmod 640 /app/config   # rw-r-----
chmod 2770 /shared      # setgid: new files inherit group

# Symbolic
chmod u+rwx,g+rx,o-rwx /app
chmod g+s /shared       # setgid
chmod +t /tmp           # sticky bit

# Ownership
chown alice:developers /app
chown -R alice: /app
chgrp developers /app
```

### 6.2 Special Bits

| Bit | Octal | Symbol | Effect on File | Effect on Directory |
|-----|-------|--------|----------------|---------------------|
| **setuid** | 4000 | `u+s` | Run as file owner | Ignored |
| **setgid** | 2000 | `g+s` | Run as file group | New files inherit directory's group |
| **sticky** | 1000 | `o+t` | Ignored (historical) | Only owner can delete files |

```bash
# Find setuid/setgid files
find / -perm /6000 -type f -ls 2>/dev/null

# Secure shared directory
mkdir /shared/project
chgrp developers /shared/project
chmod 2770 /shared/project  # setgid + no other access
```

### 6.3 ACLs (Access Control Lists)

For permissions beyond user/group/other.

```bash
# Install
apt install acl

# Set ACL
setfacl -m u:bob:rwx /app/config      # User bob: rwx
setfacl -m g:contractors:rx /app      # Group contractors: rx
setfacl -m d:u:bob:rwx /app           # Default ACL (inherited by new files)
setfacl -m d:g:developers:rwx /app    # Default for group

# View ACL
getfacl /app/config
# # file: app/config
# # owner: alice
# # group: developers
# user::rwx
# user:bob:rwx
# group::r-x
# group:contractors:r-x
# mask::rwx
# other::---

# Remove specific ACL
setfacl -x u:bob /app/config

# Remove all ACLs
setfacl -b /app/config

# Recursive
setfacl -R -m u:bob:rx /app
```

**Default ACLs on directory** → new files inherit:
```bash
setfacl -d -m u:bob:rwx /app
# New files in /app get user:bob:rwx automatically
```

### 6.4 Umask

```bash
# System-wide: /etc/login.defs
UMASK 027   # Default: files 640, dirs 750

# Per-user: ~/.bashrc or /etc/profile.d/umask.sh
umask 027   # User private: files 640, dirs 750
umask 077   # Maximum privacy: files 600, dirs 700
umask 022   # Traditional: files 644, dirs 755
```

---

## 7. Capabilities (Fine-Grained Privileges)

Alternative to setuid root / full sudo.

```bash
# View capabilities
getpcaps $$
getcap /usr/bin/ping

# Set capability on binary (persistent across updates via dpkg hook)
setcap 'cap_net_raw=ep' /usr/bin/ping
# e = effective, p = permitted, i = inheritable

# Remove
setcap -r /usr/bin/ping

# Common capabilities
# cap_net_bind_service  → bind ports < 1024 (e.g., nginx on 80/443 without root)
# cap_net_raw           → raw sockets (ping, tcpdump)
# cap_dac_override      → bypass file read/write checks
# cap_sys_admin         → broad admin (mount, etc.) — AVOID
# cap_sys_resource      → resource limits
```

**Systemd service with capabilities:**
```ini
[Service]
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
# App starts as non-root, can bind port 80
```

---

## 8. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| User exists | `id alice` | UID ≥ 1000, groups include sudo |
| Group exists | `getent group developers` | Group listed |
| `su` restricted | `su - root` (as non-suaccess) | Permission denied |
| `su` allowed | `su - root` (as suaccess) | Root shell |
| Sudo works | `sudo -l -U alice` | Lists allowed commands |
| Sudoers valid | `visudo -c` | No errors |
| Sudo drop-in valid | `visudo -c -f /etc/sudoers.d/alice` | No errors |
| ACL on file | `getfacl /app/config` | Shows user:bob:rwx |
| Capabilities on binary | `getcap /usr/bin/ping` | cap_net_raw=ep |
| Umask applied | `umask` (in user shell) | 0027 |

---

## 9. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| `visudo` error on save | Syntax error in sudoers | Fix syntax, re-run `visudo` |
| `sudo: parse error` | Missing `Defaults` or bad alias | Check `visudo -c` |
| User can't `sudo` | Not in `sudo` group, no sudoers entry | `usermod -aG sudo user` or add drop-in |
| `su` allows everyone | PAM config wrong | Check `/etc/pam.d/su` for `pam_wheel.so group=suaccess` |
| `usermod -G` removes groups | Forgot `-a` (append) | Always use `usermod -aG` |
| ACL not working | Filesystem mounted without `acl` | Add `acl` to mount options in `/etc/fstab` |
| `setcap` lost after update | Package overwrites binary | Use dpkg hook or systemd `ExecStartPre` to re-apply |
| `sudo` asks for password with NOPASSWD | `Defaults targetpw` or `runaspw` set | Remove those defaults |
| `docker` group = root access | Docker socket allows container breakout | Treat `docker` group as root-equivalent; use rootless Docker instead |

---

## 10. Reference & Related Topics

### Key Files
- `/etc/passwd`, `/etc/shadow` — User database
- `/etc/group`, `/etc/gshadow` — Group database
- `/etc/login.defs` — `useradd`/`adduser` defaults
- `/etc/adduser.conf` — `adduser` defaults
- `/etc/skel/` — Skeleton for new homes
- `/etc/pam.d/su` — `su` authentication
- `/etc/sudoers`, `/etc/sudoers.d/` — `sudo` config
- `/etc/ssh/sshd_config` — SSH access control

### Commands Quick Reference
```bash
# Users
adduser / useradd / usermod / deluser / passwd / chage
id / getent passwd / finger

# Groups
groupadd / groupmod / groupdel / gpasswd
getent group

# Sudo
visudo / visudo -c -f /etc/sudoers.d/*
sudo -l -U user
sudoreplay

# Permissions
chmod / chown / chgrp / umask
getfacl / setfacl
getcap / setcap
find / -perm /6000

# PAM
pamtester su alice authenticate
```

### Related Guides
- [Shell Environment](./03-shell-environment.md) — Aliases, `sudo` expansion
- [Process Management](./06-process-management.md) — `systemd-run` as alternative to sudo
- [Scripting: Bash](../04-scripting-automation/01-bash-scripting.md) — Privilege checks in scripts
- [Security Hardening](../03-network-security/05-security-hardening.md) — SSH, PAM, audit

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*