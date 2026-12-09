---
title: "Process Management & Systemd Basics"
linkTitle: "06. Process Management"
description: "Process fundamentals, process inspection, job control, systemd service management, unit types, targets, and debugging on Debian 13 and Ubuntu 24.04."
weight: 6
category: "Fundamental Linux and Administration Guides"
tags:
---

## 1. Overview

Everything running on Linux is a **process** (or thread). The kernel schedules processes, enforces isolation, and manages resources. **systemd** (PID 1) is the service manager that starts, stops, supervises, and logs system services.

This guide covers:
- Process concepts, inspection, and control
- Job control (foreground/background)
- systemd units, targets, and service management
- cgroups v2 resource control
- Debugging with journalctl and systemd-analyze

---

## 2. Process Fundamentals

### 2.1 Process Attributes

| Attribute | Description | View With |
|-----------|-------------|-----------|
| **PID** | Process ID (unique per process) | `ps`, `top`, `/proc/<PID>/` |
| **PPID** | Parent Process ID | `ps -o ppid=` |
| **UID/EUID** | Real/Effective User ID | `ps -o uid,euid=` |
| **GID/EGID** | Real/Effective Group ID | `ps -o gid,egid=` |
| **State** | R (running), S (sleeping), D (disk sleep), Z (zombie), T (stopped) | `ps -o stat=` |
| **Priority** | Nice value (-20 to 19), real-time priority | `ps -o nice,rtprio=` |
| **Cgroups** | Control group membership | `cat /proc/<PID>/cgroup` |
| **Capabilities** | Fine-grained privileges | `getpcaps <PID>` |

### 2.2 Process Creation

```
fork()  →  child gets copy of parent memory (COW)
  │
  ├── exec()  →  replaces memory with new program
  │
  └── exit()  →  returns status to parent (SIGCHLD)
```

**Orphan processes** → reparented to PID 1 (systemd)  
**Zombie processes** → exited but parent hasn't `wait()`ed; harmless but indicate bug

---

## 3. Process Inspection

### 3.1 ps — Process Snapshot

```bash
# All processes, full format
ps aux              # BSD style (most common)
ps -ef              # POSIX style

# Specific user
ps -u alice

# By PID
ps -p 1234 -o pid,ppid,user,cmd,stat,pcpu,pmem,cgroup

# Threads
ps -eLf             # Show LWP (lightweight process = thread)

# Custom format
ps -eo pid,ppid,user,group,stat,pcpu,pmem,etime,cmd --sort=-pcpu | head -20
```

**Key columns:**
| Column | Meaning |
|--------|---------|
| `STAT` | Process state (R/S/D/Z/T + modifiers: `+` foreground, `l` multi-threaded, `N` low priority, `<` high priority) |
| `TIME` | Cumulative CPU time |
| `%CPU` | CPU usage since start (not current!) |
| `%MEM` | Resident memory percentage |

### 3.2 top / htop — Dynamic View

```bash
top                 # Basic (press: h=help, k=kill, r=renice, u=user, P=sort CPU, M=sort MEM)
htop                # Enhanced (colors, mouse, tree view F5, setup F2)
```

**htop recommended:** `apt install htop`

### 3.3 pidstat — Per-Process Statistics

```bash
# CPU (interval 1s, 5 samples)
pidstat 1 5

# Memory
pidstat -r 1 5

# I/O
pidstat -d 1 5

# All + threads
pidstat -t 1 5
```

### 3.4 /proc/<PID>/ — Kernel Process Interface

```bash
ls -l /proc/1234/
# cmdline       # Command line (null-separated)
# environ       # Environment variables
# fd/           # Open file descriptors (symlinks)
# cwd           # Current working directory (symlink)
# exe           # Executable path (symlink)
# root          # Root directory (symlink)
# status        # Human-readable status
# stat          # Raw stats (for parsing)
# io            # I/O counters
# limits        # Resource limits
# maps          # Memory mappings
# stack         # Kernel stack (root only)
# cgroup        # cgroup membership
```

---

## 4. Job Control (Shell)

### 4.1 Foreground / Background

```bash
# Start in background
sleep 100 &

# Suspend foreground job
Ctrl+Z

# Resume in background
bg %1

# Resume in foreground
fg %1

# List jobs
jobs -l

# Kill job
kill %1
```

### 4.2 nohup / disown

```bash
# Immune to SIGHUP on shell exit
nohup long-running-command > output.log 2>&1 &

# Disown from shell job table (after Ctrl+Z, bg)
disown %1
# Or: disown -h %1  (mark to not send SIGHUP)
```

### 4.3 systemd-run (Transient Units)

```bash
# Run as transient service (better than nohup)
systemd-run --user --scope --collect --same-dir --pty=false \
  --description="My backup" --unit=my-backup \
  /usr/local/bin/backup.sh

# With resource limits
systemd-run --user --scope -p MemoryMax=500M -p CPUQuota=50% \
  /usr/local/bin/heavy-task

# List user transient units
systemd-run --user --list
```

---

## 5. systemd Service Management

### 5.1 Unit Types

| Type | Suffix | Purpose |
|------|--------|---------|
| **Service** | `.service` | Daemons, oneshot scripts |
| **Socket** | `.socket` | Socket activation (listen → start service) |
| **Timer** | `.timer` | Scheduled activation (cron replacement) |
| **Target** | `.target` | Group units (milestones, runlevels) |
| **Mount** | `.mount` | Filesystem mounts |
| **Automount** | `.automount` | On-demand mounts |
| **Path** | `.path` | File/directory monitoring |
| **Scope** | `.scope` | Transient processes (systemd-run) |
| **Slice** | `.slice` | cgroup hierarchy for resource control |

### 5.2 Unit File Locations (Priority Order)

```
1. /etc/systemd/system/           # Admin overrides (highest)
2. /run/systemd/system/           # Runtime units
3. /usr/lib/systemd/system/       # Package units (lowest)
```

**User units:** `~/.config/systemd/user/` > `/etc/systemd/user/` > `/usr/lib/systemd/user/`

### 5.3 Service Unit Structure

```ini
# /etc/systemd/system/myapp.service
[Unit]
Description=My Application
Documentation=man:myapp(1) https://example.com/docs
After=network-online.target postgresql.service
Wants=network-online.target
Requires=postgresql.service

[Service]
Type=simple                    # simple, forking, oneshot, dbus, notify, idle
ExecStartPre=/usr/bin/myapp --check-config
ExecStart=/usr/bin/myapp --config /etc/myapp/config.yaml
ExecReload=/bin/kill -HUP $MAINPID
ExecStop=/bin/kill -TERM $MAINPID
TimeoutStartSec=30
TimeoutStopSec=20
Restart=on-failure             # no, on-success, on-failure, on-abnormal, on-watchdog, always
RestartSec=5
StartLimitIntervalSec=60
StartLimitBurst=3

# Security hardening
User=myapp
Group=myapp
DynamicUser=yes                # Allocate dynamic UID/GID
StateDirectory=myapp           # Creates /var/lib/myapp with correct perms
LogsDirectory=myapp            # Creates /var/log/myapp
CacheDirectory=myapp           # Creates /var/cache/myapp
ConfigurationDirectory=myapp   # Creates /etc/myapp

# Resource limits (cgroup v2)
MemoryMax=500M
CPUQuota=50%
IOWeight=100
TasksMax=1000

# Sandboxing
NoNewPrivileges=yes
PrivateTmp=yes
PrivateDevices=yes
ProtectSystem=strict
ProtectHome=yes
ProtectKernelTunables=yes
ProtectKernelModules=yes
ProtectControlGroups=yes
RestrictAddressFamilies=AF_INET AF_INET6 AF_UNIX
RestrictNamespaces=yes
LockPersonality=yes
MemoryDenyWriteExecute=yes
SystemCallFilter=@system-service
SystemCallErrorNumber=EPERM

# Environment
Environment=MYAPP_CONFIG=/etc/myapp/config.yaml
EnvironmentFile=-/etc/myapp/extra.env

[Install]
WantedBy=multi-user.target
```

### 5.4 Common Service Commands

```bash
# Lifecycle
systemctl start myapp
systemctl stop myapp
systemctl restart myapp
systemctl reload myapp           # SIGHUP or ExecReload
systemctl enable myapp           # Create symlink in .wants/
systemctl disable myapp
systemctl status myapp           # Status + recent logs
systemctl is-active myapp        # Exit code only (0=active)
systemctl is-enabled myapp       # Exit code only (0=enabled)

# Multiple
systemctl start nginx postgresql redis

# Mask (prevent start entirely)
systemctl mask myapp
systemctl unmask myapp

# Daemon reload (after unit changes)
systemctl daemon-reload
```

### 5.5 Targets (Runlevels)

```bash
# Current target
systemctl get-default

# Set default boot target
systemctl set-default multi-user.target    # Non-graphical
systemctl set-default graphical.target     # GUI

# Isolate (switch now, like runlevel)
systemctl isolate rescue.target            # Single-user
systemctl isolate multi-user.target

# List targets
systemctl list-units --type=target
```

| Target | Description |
|--------|-------------|
| `poweroff.target` | Shutdown |
| `rescue.target` | Single-user, minimal (root shell) |
| `emergency.target` | Minimal, no mounts |
| `multi-user.target` | Full non-graphical |
| `graphical.target` | GUI login |
| `reboot.target` | Reboot |
| `network-online.target` | Network ready |
| `time-sync.target` | Time synchronized |

---

## 6. journalctl — Log Inspection

```bash
# All logs, follow
journalctl -f

# Current boot only
journalctl -b
journalctl -b -1          # Previous boot
journalctl -b -2          # Boot before that

# By unit
journalctl -u nginx
journalctl -u nginx -f    # Follow

# By time
journalctl --since "2025-08-11 10:00"
journalctl --since "1 hour ago"
journalctl --since yesterday --until "2025-08-11 12:00"

# By priority
journalctl -p err         # Errors and above
journalctl -p 3           # Numeric: 0=emerg .. 7=debug

# Filter
journalctl _COMM=systemd  # By command name
journalctl _PID=1234      # By PID
journalctl _UID=1000      # By user

# Output formats
journalctl -o short       # Default
journalctl -o short-iso   # ISO timestamps
journalctl -o json        # JSON (for parsing)
journalctl -o json-pretty
journalctl -o cat         # Just message field

# Disk usage
journalctl --disk-usage
journalctl --vacuum-size=500M
journalctl --vacuum-time=2weeks
```

---

## 7. Resource Control with cgroups v2

### 7.1 Hierarchy

```
/sys/fs/cgroup/
├── system.slice/         # System services
│   ├── nginx.service/
│   ├── postgresql.service/
│   └── myapp.service/
├── user.slice/           # User sessions
│   └── user-1000.slice/
│       ├── user@1000.service/
│       └── app.slice/
└── machine.slice/        # VMs/containers (libvirt, systemd-nspawn)
```

### 7.2 Key Controllers

| Controller | File | Purpose |
|------------|------|---------|
| **cpu** | `cpu.max`, `cpu.weight` | CPU time allocation |
| **memory** | `memory.max`, `memory.high`, `memory.low` | Memory limits |
| **io** | `io.max`, `io.weight` | Block I/O limits |
| **pids** | `pids.max` | Process/thread limit |

### 7.3 Setting Limits in Unit Files

```ini
[Service]
# CPU: 50% of one CPU core
CPUQuota=50%
CPUWeight=100        # Default 100 (relative weight)

# Memory: hard limit 500M, throttle at 400M
MemoryMax=500M
MemoryHigh=400M
MemoryLow=100M
MemorySwapMax=1G

# I/O: 10 MB/s read, 5 MB/s write on /dev/sda
IOReadBandwidthMax=/dev/sda 10M
IOWriteBandwidthMax=/dev/sda 5M
IOWeight=100

# PIDs
TasksMax=1000
```

### 7.4 Ad-hoc Limits (systemd-run)

```bash
# System service
systemd-run --scope -p MemoryMax=1G -p CPUQuota=200% /usr/bin/stress-test

# User service
systemd-run --user --scope -p MemoryMax=500M /usr/bin/compile
```

### 7.5 Inspecting cgroup Limits

```bash
# For a service
systemctl show nginx --property=MemoryMax,CPUQuota,TasksMax

# Raw cgroup files
cat /sys/fs/cgroup/system.slice/nginx.service/memory.max
cat /sys/fs/cgroup/system.slice/nginx.service/cpu.max
```

---

## 8. Debugging systemd

### 8.1 Boot Analysis

```bash
systemd-analyze                    # Total time
systemd-analyze blame              # Per-unit startup time
systemd-analyze critical-chain     # Dependency chain
systemd-analyze plot > boot.svg    # SVG graph
systemd-analyze dot | dot -Tpng -o boot.png  # Graphviz
```

### 8.2 Unit Debugging

```bash
# Validate unit file
systemd-analyze verify /etc/systemd/system/myapp.service

# Show resolved unit (with drop-ins)
systemctl cat myapp

# Show all properties
systemctl show myapp

# Show dependencies
systemctl list-dependencies myapp
systemctl list-dependencies myapp --reverse  # What depends on it

# Debug a failing service
systemctl status myapp -l
journalctl -u myapp -b --no-pager
systemd-run --unit=debug-myapp --pty /bin/bash  # Interactive debug shell
```

### 8.3 Common Failure Patterns

| Symptom | Likely Cause | Check |
|---------|--------------|-------|
| `Failed to start` (exit-code) | ExecStart fails | `journalctl -u unit -b`, check config |
| `Timeout` | Service doesn't notify ready | `Type=notify` but no `sd_notify()`, increase `TimeoutStartSec` |
| `Start request repeated too quickly` | Crash loop | `StartLimitIntervalSec`, `StartLimitBurst`, check logs |
| `Permission denied` | User/fs perms, sandboxing | `User=`, `DynamicUser=`, `StateDirectory=`, `ProtectSystem=` |
| `Port already in use` | Conflict, old process | `ss -ltnp \| grep :PORT`, `systemctl stop other` |

---

## 9. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| systemd running | `ps -p 1 -o comm=` | systemd |
| cgroup v2 | `stat -fc %T /sys/fs/cgroup/` | cgroup2fs |
| Unit syntax valid | `systemd-analyze verify /etc/systemd/system/*.service` | No errors |
| Service active | `systemctl is-active nginx` | active (exit 0) |
| Service enabled | `systemctl is-enabled nginx` | enabled (exit 0) |
| Journal persistent | `journalctl --disk-usage` | Shows size > 0 |
| User linger | `loginctl show-user alice --property=Linger` | Linger=yes (for user timers) |

---

## 10. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| Service won't start | Syntax error in unit | `systemd-analyze verify`, `systemctl cat` |
| Changes not picked up | Didn't reload daemon | `systemctl daemon-reload` |
| `systemctl enable` fails | No `[Install]` section | Add `[Install]` with `WantedBy=` |
| User timer not running | User not logged in, no linger | `loginctl enable-linger alice` |
| High CPU by systemd-journald | Too many logs, no rate limit | `RateLimitIntervalSec=30s`, `RateLimitBurst=10000` in journald.conf |
| Mount unit fails | Dependency on network | Add `After=network-online.target`, `Wants=network-online.target` |
| Transient unit not found | Wrong scope (user vs system) | `systemd-run --user` vs no flag |

---

## 11. Reference & Related Topics

### Key Files
- `/etc/systemd/system/` — System unit overrides
- `/etc/systemd/system.conf` — Global systemd settings
- `/etc/systemd/user.conf` — Global user systemd settings
- `/etc/systemd/journald.conf` — Journal configuration
- `/etc/systemd/logind.conf` — Login/seat management
- `/etc/systemd/sleep.conf` — Sleep/hibernate
- `/usr/lib/systemd/system/` — Package units (read-only)
- `~/.config/systemd/user/` — User units

### Commands Quick Reference
```bash
# Service management
systemctl [start|stop|restart|reload|enable|disable|status|mask|unmask] UNIT
systemctl [is-active|is-enabled|is-failed] UNIT
systemctl list-units [--type=service|--state=failed|--all]
systemctl list-unit-files

# Logs
journalctl [-f|-b|-u UNIT|--since|--until|-p|-o json]

# Analysis
systemd-analyze [blame|critical-chain|plot|verify|dot]

# Resource control
systemd-run [--user|--scope|-p KEY=VALUE] COMMAND

# User management
loginctl [list-users|show-user|enable-linger|disable-linger] USER
```

### Related Guides
- [Linux Architecture & Boot](./01-linux-architecture.md) — systemd as PID 1
- [Scheduled Tasks](./10-scheduled-tasks.md) — systemd timers vs cron
- [Troubleshooting: Service Failures](/linux/debian-13/05-troubleshooting-references/#service--application-failures)
- [Scripting: systemd Units](../04-scripting-automation/02-systemd-units-timers.md) — Advanced patterns

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*