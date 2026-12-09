---
title: "Linux Architecture, Kernel & Boot Process"
linkTitle: "01. Linux Architecture"
description: "Understand Linux architecture: kernel components, boot sequence (BIOS/UEFI → GRUB → initramfs → systemd), kernel modules, sysfs/procfs, and Debian 13 specifics."
weight: 1
category: "Fundamental Linux and Administration Guides"

---

## 1. Overview

Linux architecture separates **kernel space** (privileged, hardware access) from **user space** (unprivileged, applications). Understanding this boundary—and how the system transitions from power-on to a login prompt—is essential for troubleshooting, performance tuning, and security hardening.

---

## 2. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER SPACE                               │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌───────────┐  │
│  │   Shell     │ │  Systemd    │ │  Services   │ │  Apps     │  │
│  │  (bash/zsh) │ │  (PID 1)    │ │ (nginx, DB) │ │ (user)    │  │
│  └──────┬──────┘ └───────┬─────┘ └────────┬────┘ └──────┬────┘  │
└─────────┼────────────────┼────────────────┼─────────────┼───────┘
          │  System Calls (man 2 syscalls)                │
          │  ioctl, read, write, open, close, mmap, ...   │
          ▼                                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                        KERNEL SPACE                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌───────────┐  │
│  │ Process     │ │ Memory      │ │ Filesystem  │ │ Device    │  │
│  │ Scheduler   │ │ Management  │ │ (VFS)       │ │ Drivers   │  │
│  └─────────────┘ └─────────────┘ └─────────────┘ └───────────┘  │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌───────────┐  │
│  │ Network     │ │ IPC         │ │ Security    │ │ Module    │  │
│  │ Stack       │ │ (signals,   │ │ (LSM,       │ │ Subsystem │  │
│  │             │ │  sockets)   │ │  AppArmor)  │ │           │  │
│  └─────────────┘ └─────────────┘ └─────────────┘ └───────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        HARDWARE                                 │
│  CPU  │  Memory  │  Storage  │  Network  │  Peripherals         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Kernel Components

| Subsystem | Responsibility | Key Files/Interfaces |
|-----------|----------------|----------------------|
| **Process Scheduler** | CPU time allocation, cgroups | `/proc/sched_debug`, `chrt`, `nice` |
| **Memory Management** | Virtual memory, paging, slab, OOM | `/proc/meminfo`, `/proc/vmstat`, `free` |
| **VFS (Virtual FS)** | Abstract filesystem layer | `/proc/filesystems`, `mount`, `stat` |
| **Block Layer** | I/O scheduling, request queues | `/sys/block/*/queue/`, `blktrace` |
| **Network Stack** | TCP/IP, sockets, netfilter | `/proc/net/`, `ss`, `nft`, `tc` |
| **Device Drivers** | Hardware abstraction | `/sys/bus/`, `/dev/`, `lsmod`, `modprobe` |
| **IPC** | Signals, pipes, sockets, shared mem | `ipcs`, `kill`, `semget`, `shmget` |
| **Security (LSM)** | AppArmor, SELinux, capabilities | `/sys/kernel/security/`, `aa-status` |

### Kernel Version (Debian / Ubuntu)

```bash
uname -r
# Debian 13: 6.11.x (or 6.12.x backport)
# Ubuntu 24.04: 6.8.x (or 6.11.x HWE)

# Full version info
cat /proc/version
# Linux version 6.11.0-1-amd64 (debian-kernel@lists.debian.org) (gcc-14 (Debian 14.2.0-7) 14.2.0, GNU ld (GNU Binutils for Debian) 2.43) #1 SMP PREEMPT_DYNAMIC Debian 6.11.10-1 (2025-06-15)
```

---

## 4. Boot Process (BIOS/UEFI → Login)

### 4.1 Firmware Stage

| Firmware | Boot Media | Bootloader Location |
|----------|------------|---------------------|
| **BIOS (Legacy)** | MBR (Master Boot Record) | First 446 bytes of disk |
| **UEFI** | GPT + ESP (EFI System Partition) | `/EFI/debian/grubx64.efi` on ESP (FAT32) |

**Debian 13 default:** UEFI with Secure Boot support (shim signed by Microsoft).

### 4.2 GRUB (Grand Unified Bootloader)

```
UEFI → shimx64.efi → grubx64.efi → /boot/grub/grub.cfg → kernel + initramfs
```

**Key files:**
- `/boot/grub/grub.cfg` — Generated config (do not edit directly)
- `/etc/default/grub` — User configuration
- `/etc/grub.d/` — Scripts that generate menu entries
- `/boot/efi/EFI/debian/grubx64.efi` — UEFI bootloader

**Common kernel parameters** (in `/etc/default/grub` → `GRUB_CMDLINE_LINUX_DEFAULT`):
```bash
quiet splash                    # Hide boot messages
systemd.unified_cgroup_hierarchy=1  # cgroup v2 (default)
mitigations=auto                # CPU vulnerability mitigations
module_blacklist=               # Blacklist modules
initcall_debug                  # Debug initcalls
```

**Update GRUB after changes:**
```bash
update-grub
# Or on UEFI:
grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=debian
update-grub
```

### 4.3 initramfs (Initial RAM Filesystem)

**Purpose:** Minimal userspace with drivers to mount the real root filesystem.

```
GRUB loads kernel + initramfs → kernel unpacks initramfs → /init runs →
  → loads storage drivers (nvme, ahci, virtio, raid, lvm, crypt) →
  → mounts /sysroot (real root) → switch_root → systemd (PID 1)
```

**Key tools:**
```bash
lsinitramfs /boot/initrd.img-$(uname -r)    # List contents
mkinitramfs -o /boot/initrd.img-new $(uname -r)  # Rebuild
update-initramfs -u -k all                  # Update all kernels
```

**Custom modules:** Add to `/etc/initramfs-tools/modules` (one per line), then `update-initramfs -u`.

### 4.4 systemd (PID 1)

```
initramfs → switch_root → /sbin/init (symlink to systemd) →
  → systemd reads unit files → starts targets → graphical.target / multi-user.target
```

**Boot targets:**
| Target | Description | Runlevel Equivalent |
|--------|-------------|---------------------|
| `poweroff.target` | Shutdown | 0 |
| `rescue.target` | Single-user, minimal | 1 |
| `multi-user.target` | Non-graphical multi-user | 3 |
| `graphical.target` | GUI login | 5 |
| `reboot.target` | Reboot | 6 |

**Debug boot:**
```bash
systemd-analyze                    # Total boot time
systemd-analyze blame              # Per-unit time
systemd-analyze critical-chain     # Dependency chain
systemd-analyze plot > boot.svg    # SVG timeline
journalctl -b                      # Current boot logs
journalctl -b -1                   # Previous boot
```

---

## 5. Kernel Modules

### 5.1 Module Management

```bash
lsmod                      # List loaded modules
modinfo <module>           # Module details (params, deps, license)
modprobe <module>          # Load with dependencies
modprobe -r <module>       # Unload (if unused)
insmod <file.ko>           # Load raw .ko (no deps)
rmmod <module>             # Unload raw (no deps)
```

### 5.2 Persistent Module Loading

| Method | Use Case |
|--------|----------|
| `/etc/modules` | Modules loaded at boot (one per line) |
| `/etc/modules-load.d/*.conf` | Drop-in snippets (systemd) |
| `/etc/modprobe.d/*.conf` | Module parameters, blacklisting |

**Example: Blacklist nouveau (use proprietary NVIDIA)**
```bash
cat > /etc/modprobe.d/blacklist-nouveau.conf << 'EOF'
blacklist nouveau
options nouveau modeset=0
EOF
update-initramfs -u
```

**Example: Module parameters**
```bash
cat > /etc/modprobe.d/nvme-tune.conf << 'EOF'
options nvme_core default_ps_max_latency_us=5500
options nvme_core nvme_admin_timeout=30
EOF
```

### 5.3 Module Signing (Secure Boot)

Debian 13 kernels require signed modules for Secure Boot. Third-party modules (NVIDIA, VirtualBox, WireGuard DKMS) must be signed or Secure Boot disabled.

```bash
# Check Secure Boot status
mokutil --sb-state

# Sign a module (requires MOK enrollment)
/usr/src/linux-headers-$(uname -r)/scripts/sign-file sha256 \
  /path/to/MOK.priv /path/to/MOK.der /path/to/module.ko
```

---

## 6. Kernel Parameters (sysctl)

Runtime-tunable kernel parameters via `/proc/sys/` or `sysctl`.

### 6.1 Key Parameter Categories

| Category | Prefix | Examples |
|----------|--------|----------|
| Network | `net.*` | `net.ipv4.ip_forward`, `net.core.somaxconn` |
| Memory/VM | `vm.*` | `vm.swappiness`, `vm.overcommit_memory` |
| Filesystem | `fs.*` | `fs.file-max`, `fs.inotify.max_user_watches` |
| Kernel | `kernel.*` | `kernel.pid_max`, `kernel.sysrq` |
| Security | `kernel.*` | `kernel.kptr_restrict`, `kernel.unprivileged_bpf_disabled` |

### 6.2 Persistent Configuration

```bash
# View current
sysctl -a

# View specific
sysctl net.ipv4.ip_forward

# Set temporarily
sysctl -w net.ipv4.ip_forward=1

# Set persistently (drop-in files in /etc/sysctl.d/)
cat > /etc/sysctl.d/99-custom.conf << 'EOF'
# Network
net.ipv4.ip_forward = 1
net.ipv6.conf.all.forwarding = 1
net.core.somaxconn = 65535
net.core.netdev_max_backlog = 65535

# Memory
vm.swappiness = 10
vm.overcommit_memory = 1
vm.max_map_count = 262144

# Filesystem
fs.inotify.max_user_watches = 524288
fs.file-max = 2097152

# Security
kernel.kptr_restrict = 2
kernel.unprivileged_bpf_disabled = 1
kernel.dmesg_restrict = 1
EOF

# Apply
systemctl restart procps  # Or: sysctl --system
```

---

## 7. Virtual Filesystems: /proc, /sys, /dev

| FS | Mount Point | Purpose | Key Entries |
|----|-------------|---------|-------------|
| **procfs** | `/proc` | Process & kernel info | `/proc/cpuinfo`, `/proc/meminfo`, `/proc/<PID>/` |
| **sysfs** | `/sys` | Kernel object hierarchy | `/sys/bus/`, `/sys/class/`, `/sys/block/`, `/sys/module/` |
| **devtmpfs** | `/dev` | Device nodes | `/dev/sda`, `/dev/ttyUSB0`, `/dev/null` |
| **tmpfs** | `/run`, `/dev/shm` | In-memory files | `/run/systemd/`, `/dev/shm/` |
| **cgroup2** | `/sys/fs/cgroup` | Resource control | `/sys/fs/cgroup/system.slice/` |

**Useful probes:**
```bash
# CPU info
lscpu                    # Human-readable
cat /proc/cpuinfo        # Raw

# Memory details
free -h                  # Summary
cat /proc/meminfo        # Full details
cat /proc/vmstat         # VM statistics

# Block devices
lsblk -f                 # Filesystems, UUIDs
cat /sys/block/sda/queue/scheduler  # I/O scheduler

# Kernel modules
cat /sys/module/nvme/parameters/*   # Module parameters
```

---

## 8. Debian 13 / Ubuntu 24.04 Specifics

| Aspect | Debian 13 (Trixie) | Ubuntu 24.04 (Noble) |
|--------|-------------------|---------------------|
| **Kernel** | 6.11.x (stable), 6.12.x (backports) | 6.8.x (GA), 6.11.x (HWE) |
| **Init** | systemd 256+ | systemd 255+ |
| **Bootloader** | GRUB 2.12 (UEFI + Secure Boot) | GRUB 2.12 (UEFI + Secure Boot) |
| **Compiler** | GCC 14 | GCC 13 (14 in toolchain) |
| **libc** | glibc 2.40 | glibc 2.39 |
| **cgroup** | v2 unified (default) | v2 unified (default) |
| **Kernel hardening** | `CONFIG_HARDENED_USERCOPY=y`, `CONFIG_FORTIFY_SOURCE=y` | Similar + Ubuntu-specific patches |

---

## 9. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| Kernel version | `uname -r` | 6.11.x (Debian) / 6.8.x (Ubuntu) |
| Boot mode | `[ -d /sys/firmware/efi ] && echo UEFI \|\| echo BIOS` | UEFI |
| Secure Boot | `mokutil --sb-state` | Enabled/Disabled |
| Init system | `ps -p 1 -o comm=` | systemd |
| Cgroup version | `stat -fc %T /sys/fs/cgroup/` | cgroup2fs |
| Modules loaded | `lsmod \| wc -l` | > 50 |
| Sysctl applied | `sysctl net.ipv4.ip_forward` | 1 (if set) |

---

## 10. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| Boot drops to initramfs shell | Missing storage driver in initramfs | Add module to `/etc/initramfs-tools/modules`, `update-initramfs -u` |
| GRUB menu not showing | `GRUB_TIMEOUT_STYLE=hidden` | Set `GRUB_TIMEOUT_STYLE=menu` in `/etc/default/grub` |
| Module fails to load | Secure Boot + unsigned module | Sign module or disable Secure Boot in BIOS |
| Sysctl not persisting | Wrong file location/precedence | Use `/etc/sysctl.d/99-*.conf`, run `sysctl --system` |
| High boot time | Slow units, fsck, network wait | `systemd-analyze blame`, mask unwanted units |
| OOM kills | Memory pressure, no swap | Tune `vm.overcommit_memory`, add swap, check leaks |

---

## 11. Reference & Related Topics

### Key Files
- `/etc/default/grub` — GRUB configuration
- `/boot/grub/grub.cfg` — Generated GRUB config
- `/etc/initramfs-tools/modules` — Modules for initramfs
- `/etc/modules-load.d/` — Boot-time module loading
- `/etc/modprobe.d/` — Module parameters/blacklists
- `/etc/sysctl.d/` — Kernel runtime parameters
- `/etc/systemd/system.conf` — systemd global settings

### Commands
```bash
# Boot analysis
systemd-analyze [blame|critical-chain|plot|verify]

# Kernel
uname -a
dmesg -T                    # Human-readable timestamps
journalctl -k               # Kernel logs via journal

# Modules
lsmod | grep <name>
modinfo <module>
modprobe --show-depends <module>

# Sysctl
sysctl -a | grep <pattern>
sysctl --system             # Reload all
```

### Related Guides
- [Storage Basics](./07-storage-basics.md) — Block devices, LVM, filesystems
- [Service Management with systemd](./08-systemd-basics.md) — Units, targets, debugging
- [Troubleshooting: Boot & Startup Issues](/linux/debian-13/05-troubleshooting-references/#boot--startup-issues)

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*