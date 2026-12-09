---
title: "Filesystem Hierarchy Standard (FHS) & Debian Layout"
linkTitle: "02. Filesystem Hierarchy"
description: "Master the Linux filesystem hierarchy: FHS 3.0 structure, Debian-specific paths, /etc, /var, /usr, /opt, /srv, mount points, and practical navigation."
weight: 2
category: "Fundamental Linux and Administration Guides"
---

## 1. Overview

The **Filesystem Hierarchy Standard (FHS)** defines the directory structure and directory contents in Linux distributions. FHS 3.0 (2015) is the current version. Debian and Ubuntu follow FHS closely with some distribution-specific additions.

Understanding FHS lets you:
- Locate configuration, logs, binaries, and data predictably
- Write portable scripts and packages
- Troubleshoot "file not found" and permission issues
- Plan partitioning and backup strategies

---

## 2. FHS 3.0 Top-Level Directories

```
/                                 Root filesystem (must contain /bin, /sbin, /etc, /lib, /dev)
├── bin/                          Essential user binaries (ls, cp, mv, bash, etc.) → symlink to /usr/bin
├── sbin/                         Essential system binaries (fsck, ip, mount, etc.) → symlink to /usr/sbin
├── boot/                         Static boot files (kernel, initramfs, GRUB) — often separate partition
├── dev/                          Device nodes (populated by udev/devtmpfs) — virtual filesystem
├── etc/                          Host-specific system configuration — **critical for admins**
├── home/                         User home directories — often separate partition
├── lib/                          Essential shared libraries → symlink to /usr/lib
├── lib64/                        64-bit libraries → symlink to /usr/lib (x86_64)
├── media/                        Mount point for removable media (USB, CD-ROM) — auto-mounted
├── mnt/                          Temporary mount point for admin use
├── opt/                          Add-on application software packages (vendor-specific)
├── proc/                         Process and kernel information (procfs) — virtual filesystem
├── root/                         Root user home directory — distinct from /
├── run/                          Runtime variable data (since boot) — tmpfs, replaces /var/run
├── srv/                          Data served by this system (web, FTP, CVS, etc.)
├── sys/                          Kernel object hierarchy (sysfs) — virtual filesystem
├── tmp/                          Temporary files (cleared on boot) — often tmpfs
├── usr/                          Secondary hierarchy (read-only, shareable) — largest directory
│   ├── bin/                      Most user commands
│   ├── sbin/                     Most system commands
│   ├── lib/                      Libraries
│   ├── include/                  C header files
│   ├── share/                    Architecture-independent data (man pages, docs, locale)
│   ├── src/                      Source code (optional)
│   └── local/                    Locally installed software (not from package manager)
└── var/                          Variable data files (logs, spool, cache, lib, mail) — often separate partition
```

### Symlink Consolidation (Debian 13 / Ubuntu 24.04)

```
/bin  → /usr/bin
/sbin → /usr/sbin
/lib  → /usr/lib
/lib64 → /usr/lib
```

This **usrmerge** (completed in Debian 10 / Ubuntu 19.10) simplifies the hierarchy and enables read-only `/usr`.

---

## 3. Critical Directories for Administrators

### 3.1 /etc — System Configuration

```
/etc/
├── adduser.conf              # adduser defaults
├── aliases                   # Mail aliases (postfix)
├── alternatives/             # update-alternatives symlinks
├── apt/
│   ├── sources.list          # Main repo list (legacy)
│   ├── sources.list.d/       # Repo drop-ins (preferred)
│   ├── trusted.gpg.d/        # Repository keys
│   └── preferences.d/        # Pinning
├── audit/
│   └── auditd.conf           # auditd config
├── bash.bashrc               # System-wide bash interactive config
├── bind/                     # BIND9 DNS config (if installed)
├── chrony/                   # Chrony NTP config
├── cron.d/                   # System cron drop-ins
├── cron.daily/weekly/monthly/ # Periodic cron scripts
├── default/                  # Service defaults (e.g., /etc/default/grub)
├── docker/                   # Docker daemon config (daemon.json)
├── environment               # System-wide environment variables
├── fstab                     # Filesystem table (mounts at boot)
├── group / gshadow           # Group database
├── hostname                  # System hostname
├── hosts                     # Static hostname resolution
├── initramfs-tools/
│   └── modules               # Modules for initramfs
├── issue / issue.net         # Pre-login messages
├── kernel/                   # Kernel command line (cmdline)
├── ld.so.conf.d/             # Dynamic linker paths
├── logrotate.d/              # Log rotation configs
├── login.defs                # useradd/shadow defaults
├── modprobe.d/               # Kernel module parameters
├── modules-load.d/           # Boot-time module loading
├── netplan/                  # Netplan config (Ubuntu) or networkd
├── network/                  # legacy ifupdown (Debian)
├── nftables.conf             # nftables ruleset (persistent)
├── pam.d/                    # PAM service configs (su, sudo, sshd, login)
├── passwd / shadow           # User database (shadow = encrypted)
├── profile                   # Login shell initialization (sources /etc/profile.d/*.sh)
├── profile.d/                # Login shell drop-ins (aliases, env)
├── resolv.conf               # DNS resolver (symlink to ../run/systemd/resolve/stub-resolv.conf)
├── rsyslog.d/                # rsyslog drop-ins
├── security/
│   ├── limits.conf           # ulimits (pam_limits)
│   ├── access.conf           # Login access control
│   └── namespace.conf        # Polyinstantiation
├── services                  # Port/service name mapping
├── shell                     # Valid login shells
├── skel/                     # Skeleton for new user home dirs
├── ssh/
│   ├── sshd_config           # SSH daemon config
│   ├── ssh_config            # SSH client config
│   └── moduli                # Diffie-Hellman primes
├── sudoers                   # sudo main config (edit via visudo)
├── sudoers.d/                # sudo drop-ins
├── sysctl.d/                 # Kernel parameter drop-ins
├── systemd/
│   ├── system/               # System unit drop-ins
│   ├── user/                 # User unit drop-ins
│   └── journald.conf         # journald config
├── tmpfiles.d/               # systemd-tmpfiles rules
├── udev/rules.d/             # udev rules
└── vim/vimrc.local           # System-wide vim config (Debian)
```

**Key principle:** `/etc` is for **host-specific** config. Never put variable data (logs, caches) here.

### 3.2 /var — Variable Data

```
/var/
├── backups/                  # dpkg/apt backups
├── cache/
│   ├── apt/                  # Downloaded .deb packages
│   ├── man/                  # Formatted man pages
│   └── ldconfig/             # Library cache
├── crash/                    # kernel crash dumps (kdump)
├── lib/
│   ├── apt/                  # APT state (lists, locks)
│   ├── dpkg/                 # dpkg status database
│   ├── systemd/              # systemd runtime (machine-id, etc.)
│   └── ufw/                  # UFW state
├── log/
│   ├── syslog                # General system log (rsyslog)
│   ├── auth.log              # Authentication logs
│   ├── kern.log              # Kernel logs
│   ├── dpkg.log              # Package install/remove history
│   ├── apt/history.log       # APT command history
│   ├── nginx/, apache2/      # Web server logs
│   ├── postgresql/, mysql/   # Database logs
│   └── journal/              # systemd-journald binary logs (if persistent)
├── mail/                     # User mail spools
├── opt/                      # Variable data for /opt packages
├── run/ → /run               # Symlink (legacy)
├── snap/                     # Snap package data (Ubuntu)
├── spool/
│   ├── cron/                 # crontab files
│   ├── mail/                 # Mail queue
│   └── rsyslog/              # rsyslog work files
├── tmp/                      # Temporary files preserved between reboots
└── www/                      # Web content (legacy; prefer /srv/www)
```

### 3.3 /usr — Shareable, Read-Only Software

```
/usr/
├── bin/                      # User commands (python3, vim, git, docker, kubectl...)
├── sbin/                     # System commands (systemctl, ip, fdisk, mkfs...)
├── lib/                      # Shared libraries (libc.so, libssl.so, libsystemd.so...)
├── include/                  # C headers for development
├── share/
│   ├── doc/                  # Package documentation
│   ├── man/                  # Man pages (man1..man8)
│   ├── locale/               # Translations
│   ├── zoneinfo/             # Timezone data
│   ├── bash-completion/      # Bash completions
│   └── vim/                  # Vim runtime (syntax, plugins)
├── src/                      # Kernel/source packages (optional)
└── local/                    # Locally compiled/installed software (not from apt)
    ├── bin/, sbin/, lib/, share/, etc.
```

**Debian policy:** Files in `/usr` (except `/usr/local`) are managed by `dpkg`. Do not write here manually.

### 3.4 /opt — Add-on Applications

```
/opt/
├── google/chrome/            # Example: Google Chrome
├── vscode/                   # Example: VS Code
├── teamviewer/               # Example: TeamViewer
└── <vendor>/<app>/           # Each vendor/app gets its own prefix
```

**FHS rule:** `/opt/<vendor>/<app>` structure. Self-contained, no dependency on system libs.

### 3.5 /srv — Service Data

```
/srv/
├── www/                      # Web root (nginx: root /srv/www/example.com)
├── ftp/                      # FTP root
├── tftp/                     # TFTP root (PXE boot)
├── git/                      # Git repositories
└── data/                     # Application-specific data
```

**Best practice:** Use `/srv` for data served by the machine. Keeps `/var/www` free for variable web data (uploads, cache).

### 3.6 /run — Runtime Data (tmpfs)

```
/run/
├── systemd/                  # systemd runtime (notify, journal sockets)
├── user/<UID>/               # Per-user runtime (systemd --user, pulse, pipewire)
├── lock/                     # Lock files (replaces /var/lock)
├── sshd/                     # sshd PID file, etc.
├── network/                  # NetworkManager, systemd-networkd state
├── udev/                     # udev runtime
└── <service>.pid             # PID files for daemons
```

**Cleared on every boot.** Do not store persistent data here.

### 3.7 /tmp and /var/tmp

| Directory | Backing | Cleared On Boot | Retention |
|-----------|---------|-----------------|-----------|
| `/tmp` | tmpfs (RAM) or disk | **Yes** | Short-term (hours/days) |
| `/var/tmp` | Disk | **No** | Longer-term (days/weeks) |

**systemd-tmpfiles** manages cleanup via `/usr/lib/tmpfiles.d/` and `/etc/tmpfiles.d/`.

---

## 4. Mount Points and Partitions

### 4.1 Typical Partitioning Schemes

| Scheme | Partitions | Use Case |
|--------|------------|----------|
| **Minimal** | `/` (root), `swap` | VMs, containers, simple servers |
| **Standard** | `/`, `/boot` (or `/boot/efi`), `/home`, `/var`, `swap` | Production servers |
| **Advanced** | + `/tmp`, `/srv`, `/opt`, `/var/log`, `/var/lib/docker` | High-security, compliance, databases |

### 4.2 /etc/fstab Format

```fstab
# <device>    <mount>  <type>  <options>           <dump> <pass>
UUID=xxxx     /        ext4    defaults,noatime    0      1
UUID=yyyy     /boot/efi vfat   umask=0077          0      2
UUID=zzzz     /home    ext4    defaults,nodev      0      2
UUID=aaaa     /var     xfs     defaults,noatime    0      2
UUID=bbbb     none     swap    sw                  0      0
tmpfs         /tmp     tmpfs   defaults,nosuid,nodev,noexec,size=2G 0 0
```

**Key mount options:**
- `noatime` — Don't update access time (performance)
- `nodev` — Don't interpret device nodes (security)
- `nosuid` — Ignore setuid bits (security)
- `noexec` — Prevent execution (security, for `/tmp`, `/var/tmp`, `/dev/shm`)
- `discard` — TRIM for SSD (or use `fstrim.timer`)

### 4.3 systemd Mount Units

```ini
# /etc/systemd/system/var-lib-docker.mount
[Unit]
Description=Docker Data Directory
Before=docker.service

[Mount]
What=/dev/disk/by-uuid/cccc
Where=/var/lib/docker
Type=xfs
Options=defaults,noatime

[Install]
WantedBy=multi-user.target
```

Enable: `systemctl enable var-lib-docker.mount`

---

## 5. Debian/Ubuntu Specifics

### 5.1 Debian-Specific Paths

| Path | Purpose |
|------|---------|
| `/etc/debian_version` | Release identifier (e.g., "13.0") |
| `/etc/apt/sources.list.d/` | Repository drop-ins |
| `/etc/dpkg/dpkg.cfg.d/` | dpkg configuration drop-ins |
| `/var/lib/dpkg/` | Package database (status, available) |
| `/var/cache/apt/archives/` | Downloaded `.deb` files |
| `/usr/share/doc/<package>/` | Package documentation/changelogs |
| `/usr/share/bug/` | Bug reporting templates |

### 5.2 Ubuntu-Specific Paths

| Path | Purpose |
|------|---------|
| `/etc/netplan/` | Network configuration (YAML) |
| `/etc/cloud/cloud.cfg` | cloud-init configuration |
| `/var/snap/` | Snap package data |
| `/snap/` | Snap mount points (loop devices) |
| `/etc/ubuntu-advantage/` | Ubuntu Pro / Advantage config |

---

## 6. Practical Navigation Commands

```bash
# Find where a command lives
type -a ls
which -a docker
command -v kubectl

# List files in a package
dpkg -L vim
dpkg -L nginx | grep -E '(bin|sbin|etc|systemd)'

# Find which package owns a file
dpkg -S /etc/nginx/nginx.conf
apt-file search /usr/bin/htop    # apt-file update first

# Disk usage by directory
du -sh /var/log/*
du -sh /home/*
ncdu /                            # Interactive (install ncdu)

# Find large files
find /var/log -type f -size +100M -ls
find / -xdev -type f -size +500M 2>/dev/null | head -20

# Mount info
findmnt -t ext4,xfs,btrfs
lsblk -f
df -hT
```

---

## 7. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| FHS compliance | `ls / | grep -E '^(bin|sbin|lib|lib64)$'` | All symlinks to /usr |
| /etc/fstab valid | `findmnt --verify` | No errors |
| /var/log writable | `touch /var/log/test && rm /var/log/test` | Success |
| /tmp noexec | `cp /bin/ls /tmp/ && /tmp/ls` | Permission denied |
| /srv exists | `ls -ld /srv` | Directory, root:root |
| /opt structure | `ls /opt/` | Vendor directories |

---

## 8. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| `/` full but `df` shows space | Deleted open files (space not freed) | `lsof +L1` to find, restart holding process |
| `/boot` full | Old kernels not removed | `apt autoremove --purge` or `dpkg -l 'linux-image-*'` |
| `/var/log` huge | Log rotation not configured | Check `/etc/logrotate.d/`, run `logrotate -f /etc/logrotate.conf` |
| Mount fails at boot | UUID changed, fsck needed | Boot rescue, `blkid`, update `/etc/fstab`, `fsck -y` |
| `/tmp` permission denied | `noexec` mount option | Expected for security; use `/var/tmp` for executables |
| Symlink loop | Circular symlink | `ls -l` to trace, `readlink -f` to resolve |

---

## 9. Reference & Related Topics

### Key Files
- `/etc/fstab` — Static mount table
- `/etc/fstab.d/` — systemd mount unit generator (drop-ins)
- `/usr/lib/tmpfiles.d/` — systemd-tmpfiles defaults
- `/etc/tmpfiles.d/` — Local tmpfiles overrides
- `/etc/updatedb.conf` — `mlocate`/`plocate` configuration

### Commands
```bash
# Filesystem
df -hT                    # Disk usage with types
du -sh *                  # Directory sizes
findmnt                   # Mount tree
lsblk -f                  # Block devices with FS info
blkid                     # UUIDs, labels, types
file -s /dev/sda1         # Filesystem detection

# Package file ownership
dpkg -S /path/to/file
dpkg -L package-name
apt-file search file      # Requires apt-file update

# Kernel mount info
cat /proc/mounts
cat /proc/self/mountinfo  # More detailed
```

### Standards
- **FHS 3.0:** https://refspecs.linuxfoundation.org/FHS_3.0/fhs-3.0.html
- **Debian Policy Manual:** https://www.debian.org/doc/debian-policy/
- **systemd file-hierarchy(7):** `man file-hierarchy`

### Related Guides
- [Linux Architecture & Boot](./01-linux-architecture.md) — initramfs, systemd, kernel
- [Storage Basics](./07-storage-basics.md) — LVM, RAID, filesystems, encryption
- [Service Management with systemd](./08-systemd-basics.md) — Mount units, automount
- [Troubleshooting: Storage Issues](/linux/debian-13/05-troubleshooting-references/#performance--resource-exhaustion)

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*