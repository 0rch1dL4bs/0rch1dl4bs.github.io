---
title: "Troubleshooting Fundamentals"
linkTitle: "10. Troubleshooting"
description: "Core troubleshooting methodology for Debian 13/Ubuntu 24.04: boot issues, service failures, disk pressure, network problems, log analysis, strace, lsof, coredumpctl, and systematic debugging."
weight: 10
category: "Fundamental Linux and Administration Guides"
tags:
---

## 1. Troubleshooting Methodology

### 1.1 Systematic Approach

```
1. DEFINE the problem
   - What changed? When? Symptoms? Scope?
   - Reproducible? Intermittent?

2. GATHER data
   - Logs (journalctl, /var/log/*, dmesg)
   - Current state (systemctl, ss, df, top, ps)
   - Recent changes (apt history, config changes, deployments)

3. HYPOTHESIZE root cause
   - Most likely? Easiest to test?
   - Eliminate variables (binary search)

4. TEST hypothesis
   - Safe, reversible tests first
   - One change at a time
   - Document results

5. VERIFY fix
   - Problem resolved?
   - No regressions?
   - Monitoring in place?

6. DOCUMENT
   - Root cause, fix, prevention
   - Update runbooks, alerts
```

### 1.2 Key Principles

| Principle | Application |
|-----------|-------------|
| **Start simple** | Check logs, disk, memory before complex tools |
| **Reproduce first** | Can't fix what you can't reproduce |
| **Change one thing** | Isolate variables |
| **Check the obvious** | Typos, wrong service name, firewall, disk full |
| **Use the right tool** | `ss` not `netstat`, `journalctl` not `/var/log/syslog` |
| **Know your baseline** | What does "normal" look like? |

---

## 2. Boot Issues

### 2.1 Boot Process Overview

```
BIOS/UEFI → GRUB → Kernel (initramfs) → systemd (PID 1) → Targets → Services
```

### 2.2 Common Boot Problems

| Symptom | Likely Cause | Investigation |
|---------|--------------|---------------|
| GRUB prompt | Config corruption, disk order | `ls`, `set root=`, `configfile` |
| Kernel panic | Initramfs missing modules, root fs | `dmesg`, check `initrd` |
| Emergency shell | Failed mount, fsck needed | `journalctl -xb`, `systemctl status` |
| Stuck at "Starting..." | Service dependency loop, timeout | `systemctl list-jobs`, `systemd-analyze critical-chain` |

### 2.3 Debugging Boot

```bash
# Boot logs (current boot)
journalctl -b
journalctl -b -p err..crit

# Previous boot
journalctl -b -1

# Kernel messages
dmesg -T
dmesg -T | grep -i error

# systemd boot analysis
systemd-analyze
systemd-analyze blame
systemd-analyze critical-chain
systemd-analyze plot > boot.svg

# Failed units
systemctl --failed
systemctl --failed --type=service
```

### 2.4 Emergency Shell Recovery

```bash
# From emergency shell (read-only root)
mount -o remount,rw /

# Fix fstab
vi /etc/fstab
# Comment bad entries

# Run fsck
fsck -y /dev/sda2

# Reinstall GRUB
grub-install /dev/sda
update-grub

# Reset root password
passwd root

# Exit to continue boot
exit
```

### 2.5 GRUB Recovery

```bash
# At GRUB prompt:
grub> ls                    # List partitions
grub> ls (hd0,gpt2)/        # Check for /boot/grub
grub> set root=(hd0,gpt2)
grub> linux /vmlinuz root=/dev/sda2 ro
grub> initrd /initrd.img
grub> boot

# Or edit GRUB menu entry (press 'e'):
# Add: systemd.unit=emergency.target
# Or: init=/bin/bash (for single-user)
```

---

## 3. Service & Application Failures

### 3.1 Service Debugging Flow

```bash
# 1. Check status
systemctl status nginx

# 2. View logs
journalctl -u nginx -f
journalctl -u nginx -b
journalctl -u nginx -n 100 --no-pager

# 3. Check unit file
systemctl cat nginx
systemctl cat nginx | grep -A 20 '^\[Service\]'

# 4. Check dependencies
systemctl list-dependencies nginx
systemctl list-dependencies --reverse nginx

# 5. Check ports
ss -tulnp | grep :80
ss -tulnp | grep nginx

# 6. Test config
nginx -t

# 7. Run manually (foreground)
nginx -g 'daemon off;' -c /etc/nginx/nginx.conf

# 8. Check resources
systemctl show nginx -p MemoryMax,CPUQuota,LimitNOFILE
```

### 3.2 Common Service Failure Patterns

| Error | Cause | Fix |
|-------|-------|-----|
| `Exit code 203/EXEC` | ExecStart path wrong, not executable | Fix path, `chmod +x` |
| `Exit code 200/CHDIR` | WorkingDirectory missing | Create dir or fix path |
| `Exit code 217/USER` | User/group doesn't exist | Create user, fix User= |
| `Start request repeated too quickly` | Service crashes immediately | Check logs, fix root cause |
| `Failed to set up mount namespacing` | Kernel too old, container | Check `PrivateTmp`, `ProtectSystem` |
| `Permission denied` | Hardening (ProtectSystem, ReadWritePaths) | Add `ReadWritePaths=` |
| `Address already in use` | Port conflict, old process | `ss -tulnp`, kill old process |

### 3.3 Service Resource Limits

```bash
# Check applied limits
systemctl show nginx -p MemoryMax,MemoryHigh,CPUQuota,TasksMax,LimitNOFILE,LimitNPROC

# Check cgroup limits
cat /sys/fs/cgroup/system.slice/nginx.service/memory.max
cat /sys/fs/cgroup/system.slice/nginx.service/cpu.max

# Test with systemd-run
systemd-run --pty --same-dir --wait -p MemoryMax=100M /bin/bash
```

---

## 4. Disk Space & I/O Issues

### 4.1 Disk Full

```bash
# Overview
df -h
df -i              # Inodes

# Find large files
find / -xdev -type f -size +100M -exec ls -lh {} \; 2>/dev/null | head -20
du -h /var/log | sort -hr | head -20
du -h /home | sort -hr | head -20

# Find deleted but open files (space not freed)
lsof +L1 | grep -v COMMAND

# Clean package cache
apt clean
apt autoclean
journalctl --vacuum-size=500M
journalctl --vacuum-time=2weeks

# Truncate large logs (careful!)
> /var/log/large.log
# Or use logrotate
logrotate -f /etc/logrotate.conf
```

### 4.2 High I/O

```bash
# Identify process
iotop -o
pidstat -d 1
iostat -xz 1

# Per-process I/O
pidstat -d -p ALL 1 | grep -v '0.00'

# Check disk health
smartctl -a /dev/sda
nvme smart-log /dev/nvme0

# Filesystem errors
dmesg -T | grep -i -e error -e fail -e ext4 -e xfs -e btrfs
```

---

## 5. Memory & OOM Issues

### 5.1 Memory Pressure

```bash
# Overview
free -h
vmstat 1
cat /proc/meminfo

# Top memory consumers
ps aux --sort=-%mem | head -20
smem -k  # If installed (shows PSS)

# OOM killer activity
dmesg -T | grep -i "out of memory"
journalctl -k | grep -i "oom"
coredumpctl list | grep -i oom
```

### 5.2 OOM Analysis

```bash
# Check OOM score
cat /proc/<PID>/oom_score
cat /proc/<PID>/oom_score_adj

# Adjust (lower = less likely to be killed)
echo -1000 > /proc/<PID>/oom_score_adj  # Disable OOM for critical process

# systemd OOMScoreAdjust
# In service: OOMScoreAdjust=-1000
```

### 5.3 Memory Leaks

```bash
# Track process memory over time
while true; do ps -o pid,rss,vsz,cmd -p <PID>; sleep 60; done

# Valgrind (dev only)
valgrind --leak-check=full --show-leak-kinds=all ./app

# Heap profiling (if app supports)
# e.g., Go: pprof, Java: jmap, Python: tracemalloc
```

---

## 6. CPU & Load Issues

### 6.1 High Load

```bash
# Load average
uptime
cat /proc/loadavg

# CPU breakdown
mpstat -P ALL 1
top -1  # Press '1' for per-CPU

# Top CPU consumers
ps aux --sort=-%cpu | head -20
pidstat -u 1

# Check for runaway process
strace -p <PID> -c  # Syscall summary
perf top -p <PID>   # If perf available
```

### 6.2 Load vs CPU

| Load Avg | CPU Usage | Interpretation |
|----------|-----------|----------------|
| High | High | CPU-bound work |
| High | Low | I/O wait, uninterruptible sleep (D state) |
| Low | High | Short bursts, check `mpstat` |

```bash
# Check D state processes
ps aux | awk '$8 ~ /D/ {print}'
# Or
watch -n 1 'ps aux | awk '"'"'$8 ~ /D/ {print}'"'"''
```

---

## 7. Network Issues

### 7.1 Connectivity

```bash
# Interface status
ip -br a
ip link show

# Routing
ip route
ip route get 8.8.8.8

# DNS
resolvectl status
dig @8.8.8.8 example.com
dig +short example.com

# Connectivity
ping -c 3 8.8.8.8
ping -c 3 example.com
traceroute example.com
mtr example.com
```

### 7.2 Port & Service

```bash
# Listening ports
ss -tulnp
ss -tulnp | grep :443

# Test port
nc -zv host 443
nmap -p 443 host
timeout 3 bash -c "cat < /dev/null > /dev/tcp/host/443"

# Connection tracking
ss -tan state established
ss -tan state time-wait | wc -l

# Firewall
nft list ruleset
ufw status verbose
iptables -nvL --line-numbers
```

### 7.3 Network Performance

```bash
# Bandwidth
iperf3 -c server
speedtest-cli

# Latency
ping -c 10 host
mtr -r -c 10 host

# Packet capture
tcpdump -i eth0 -n -s 0 -w capture.pcap port 80
wireshark capture.pcap

# Socket statistics
ss -s
netstat -s  # If installed
```

---

## 8. Log Analysis

### 8.1 journalctl Essentials

```bash
# Follow all logs
journalctl -f

# Since boot
journalctl -b

# Previous boot
journalctl -b -1

# By priority
journalctl -p err..crit
journalctl -p 3  # Errors only

# By unit
journalctl -u nginx
journalctl -u nginx -u php-fpm

# Time range
journalctl --since "1 hour ago"
journalctl --since "2025-01-15 10:00" --until "2025-01-15 11:00"
journalctl --since yesterday

# Output formats
journalctl -o short-iso
journalctl -o json
journalctl -o json-pretty
journalctl -o cat  # Just message

# Filter by field
journalctl _SYSTEMD_UNIT=nginx.service
journalctl _PID=1234
journalctl _UID=1000
journalctl _COMM=sshd
```

### 8.2 Traditional Logs (`/var/log/`)

```bash
# Syslog (if rsyslog installed)
tail -f /var/log/syslog
grep -i error /var/log/syslog

# Auth
tail -f /var/log/auth.log
grep "Failed password" /var/log/auth.log

# Kernel
dmesg -T | tail -50

# Application logs
tail -f /var/log/nginx/access.log
tail -f /var/log/nginx/error.log
```

### 8.3 Log Search Patterns

```bash
# Errors in last hour
journalctl --since "1 hour ago" -p err..crit

# Failed SSH logins
journalctl -u ssh --since "1 day ago" | grep -i "failed password"

# Service restarts
journalctl -u nginx --since "1 day ago" | grep -i "start\|stop\|restart"

# OOM kills
journalctl -k | grep -i "out of memory"

# Disk errors
journalctl -k | grep -i -e "i/o error" -e "buffer i/o" -e "ext4" -e "xfs"
```

---

## 9. Advanced Debugging Tools

### 9.1 strace (Syscall Tracing)

```bash
# Trace running process
strace -p <PID> -f -s 200

# Trace command execution
strace -f -o trace.log ./myapp

# Syscall summary
strace -c -p <PID>
strace -c ./myapp

# Filter syscalls
strace -e trace=open,read,write,connect,accept -p <PID>
strace -e trace=network -p <PID>
strace -e trace=file -p <PID>

# Timing
strace -T -p <PID>  # Time spent in each syscall
strace -tt -p <PID> # Microsecond timestamps
```

### 9.2 lsof (Open Files)

```bash
# All open files by process
lsof -p <PID>

# Process using port
lsof -i :80
lsof -i :443

# Process using file
lsof /var/log/syslog

# User's open files
lsof -u alice

# Deleted but open files (space not freed)
lsof +L1

# Network connections
lsof -i -a -p <PID>
lsof -i tcp@host:port
```

### 9.3 coredumpctl (Crash Analysis)

```bash
# List coredumps
coredumpctl list

# Info on latest
coredumpctl info

# Debug with gdb
coredumpctl debug

# Extract core
coredumpctl dump -o core.<PID>

# GDB commands (after coredumpctl debug)
# (gdb) bt              # Backtrace
# (gdb) info threads    # Thread list
# (gdb) thread apply all bt  # All threads
# (gdb) info locals     # Local variables
# (gdb) p variable      # Print variable
```

### 9.4 SystemTap / bpftrace (Advanced)

```bash
# bpftrace examples (if installed)
bpftrace -e 'tracepoint:syscalls:sys_enter_openat { printf("%s %s\n", comm, str(args->filename)); }'
bpftrace -e 'profile:hz:99 { @[ustack(10)] = count(); }'  # CPU profiling

# SystemTap (if installed)
stap -e 'probe syscall.open { printf("%s(%d) open(%s)\n", execname(), pid(), filename) }'
```

---

## 10. Filesystem & Storage Troubleshooting

### 10.1 Filesystem Errors

```bash
# Check filesystem (unmounted!)
fsck -f /dev/sda2
fsck -f /dev/mapper/vg-root

# Read-only remount (if errors detected)
mount -o remount,ro /

# XFS repair (must be unmounted)
xfs_repair /dev/sda2

# Btrfs check
btrfs check /dev/sda2
btrfs device stats /mnt
```

### 10.2 Mount Issues

```bash
# All mounts
findmnt
mount | column -t

# Stuck mounts
systemctl list-units --type=mount --state=failed
journalctl -u mnt-data.mount

# Force unmount
umount -f /mnt/stuck
umount -l /mnt/stuck  # Lazy

# NFS issues
showmount -e server
rpcinfo -p server
mount.nfs server:/share /mnt -v
```

### 10.3 LVM Issues

```bash
# PV/VG/LV status
pvs
vgs
lvs

# Full details
pvdisplay
vgdisplay
lvdisplay

# Extend LV
lvextend -L +10G /dev/vg/root
resize2fs /dev/vg/root  # ext4
xfs_growfs /mnt         # xfs

# Snapshot
lvcreate -L 5G -s -n root_snap /dev/vg/root
```

---

## 11. Security & Access Issues

### 11.1 Permission Denied

```bash
# Check permissions
ls -ld /path
getfacl /path
stat /path

# Check capabilities
getcap /usr/bin/ping

# Check SELinux/AppArmor
sestatus
aa-status
journalctl -k | grep -i -e selinux -e apparmor

# Check audit log
ausearch -m avc -ts recent
auditctl -l
```

### 11.2 SSH Issues

```bash
# Debug SSH
ssh -vvv user@host

# Server debug (temporary)
/usr/sbin/sshd -ddd -p 2222

# Check config
sshd -T | grep -i permit
sshd -t  # Test config

# Auth log
journalctl -u ssh -f
grep sshd /var/log/auth.log | tail -20
```

---

## 12. Verification Checklist

| Area | Quick Check | Deep Check |
|------|-------------|------------|
| **Boot** | `systemctl --failed` | `journalctl -b -p err`, `systemd-analyze critical-chain` |
| **Services** | `systemctl is-active foo` | `journalctl -u foo -b`, `systemctl cat foo` |
| **Disk** | `df -h`, `df -i` | `du -h /path`, `lsof +L1`, `smartctl -a` |
| **Memory** | `free -h` | `ps aux --sort=-%mem`, `dmesg | grep -i oom` |
| **CPU** | `uptime`, `top` | `mpstat -P ALL`, `pidstat -u`, `strace -c` |
| **Network** | `ip -br a`, `ss -tulnp` | `mtr`, `tcpdump`, `iperf3` |
| **Logs** | `journalctl -p err -b` | `journalctl -u foo --since "1h ago" -o json` |

---

## 13. Reference & Related Topics

### Key Commands Summary

```bash
# System state
systemctl --failed
systemctl list-units --state=failed
systemd-analyze critical-chain
journalctl -b -p err..crit
df -h && df -i
free -h
uptime
ip -br a
ss -tulnp

# Process debugging
ps auxf
pstree -p
strace -p <PID> -f
lsof -p <PID>
coredumpctl list

# Logs
journalctl -f
journalctl -u <unit> -f
journalctl --since "1 hour ago" -p err
dmesg -T

# Storage
lsblk -f
findmnt
pvs && vgs && lvs
smartctl -a /dev/sda
```

### Related Guides
- [Process Management](./06-process-management.md) — ps, top, htop, systemd basics
- [systemd Service Management](./08-systemd-basics.md) — Advanced debugging, sandboxing
- [Log Management](../05-troubleshooting-references/01-log-management.md) — journalctl, logrotate, centralized logging
- [Network Troubleshooting](../05-troubleshooting-references/02-network-troubleshooting.md) — Advanced network debugging
- [Performance Analysis](../05-troubleshooting-references/03-performance-analysis.md) — perf, bpftrace, profiling

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*