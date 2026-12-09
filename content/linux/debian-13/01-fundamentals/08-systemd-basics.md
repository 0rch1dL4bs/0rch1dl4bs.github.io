---
title: "Systemd Service Management Deep Dive"
linkTitle: "08. Systemd Deep Dive"
description: "Advanced systemd: unit types, drop-ins, templates, socket activation, timers, resource control, sandboxing, and debugging for Debian 13 and Ubuntu 24.04."
weight: 8
category: "Fundamental Linux and Administration Guides"
tags:
---

## 1. Overview

This guide covers advanced systemd patterns for production systems. Prerequisites: [Process Management](./06-process-management.md) for basics.

---

## 2. Drop-in Snippets (Override Without Copying)

Instead of copying entire unit files to `/etc/systemd/system/`, use drop-ins:

```bash
# Create drop-in directory
mkdir -p /etc/systemd/system/nginx.service.d/

# Override specific settings
cat > /etc/systemd/system/nginx.service.d/override.conf << 'EOF'
[Service]
MemoryMax=1G
CPUQuota=200%
Restart=always
RestartSec=3
EOF

# Reload
systemctl daemon-reload
```

**Priority:** `/etc/systemd/system/unit.d/*.conf` > `/usr/lib/systemd/system/unit.service`

**List all drop-ins:**
```bash
systemctl cat nginx  # Shows merged result
systemd-delta        # Shows all overrides
```

---

## 3. Template Units (Multiple Instances)

```ini
# /etc/systemd/system/myapp@.service
[Unit]
Description=MyApp Instance %i
After=network-online.target

[Service]
Type=simple
ExecStart=/usr/bin/myapp --config /etc/myapp/%i.conf
User=myapp
Group=myapp
Instance=%i

# Per-instance resource limits via drop-in
# /etc/systemd/system/myapp@.service.d/instance1.conf:
# [Service]
# MemoryMax=500M

[Install]
WantedBy=multi-user.target
```

**Usage:**
```bash
systemctl start myapp@instance1
systemctl start myapp@instance2
systemctl enable myapp@instance1

# List instances
systemctl list-units 'myapp@*'
```

---

## 4. Socket Activation

Services start **on-demand** when a connection arrives.

### 4.1 Socket Unit

```ini
# /etc/systemd/system/myapp.socket
[Unit]
Description=MyApp Socket

[Socket]
ListenStream=8080
# ListenDatagram=8080
# ListenSequentialPacket=/run/myapp.sock
# SocketUser=myapp
# SocketGroup=myapp
# SocketMode=0660

# Socket options
Accept=yes              # One service per connection (default: no)
MaxConnections=100
KeepAlive=yes
NoDelay=yes

[Install]
WantedBy=sockets.target
```

### 4.2 Service Unit (Socket-Activated)

```ini
# /etc/systemd/system/myapp.service
[Unit]
Description=MyApp Service
Requires=myapp.socket
After=myapp.socket

[Service]
Type=simple
ExecStart=/usr/bin/myapp
# No port binding in app! systemd passes fd via $LISTEN_FDS
# App must use sd_listen_fds() or check LISTEN_FDS env var
NonBlocking=yes
StandardInput=socket

[Install]
WantedBy=multi-user.target
```

### 4.3 Enable

```bash
systemctl enable --now myapp.socket
# Service starts automatically on first connection
```

---

## 5. systemd Timers (Cron Replacement)

### 5.1 Timer Unit

```ini
# /etc/systemd/system/backup.timer
[Unit]
Description=Daily Backup Timer
Requires=backup.service

[Timer]
OnCalendar=daily                 # See systemd.time(7)
# OnCalendar=*-*-* 02:30:00      # Specific time
# OnCalendar=Mon..Fri 03:00      # Weekdays only
# OnCalendar=weekly              # Weekly
# OnCalendar=monthly             # Monthly
# OnBootSec=15min                # After boot
# OnUnitActiveSec=1h             # Recurring from last activation
Persistent=true                  # Run immediately if missed
RandomizedDelaySec=30m           # Spread load

[Install]
WantedBy=timers.target
```

### 5.2 Service Unit (Oneshot)

```ini
# /etc/systemd/system/backup.service
[Unit]
Description=Backup Job

[Service]
Type=oneshot
ExecStart=/usr/local/bin/backup.sh
User=backup
Group=backup
# Resource limits
MemoryMax=500M
CPUQuota=50%
Nice=10
IOSchedulingClass=best-effort
IOSchedulingPriority=7
```

### 5.3 Enable

```bash
systemctl enable --now backup.timer

# List timers
systemctl list-timers --all
systemctl list-timers 'backup*'

# Next activation
systemctl status backup.timer
```

### 5.4 User Timers

```bash
# User units in ~/.config/systemd/user/
systemctl --user enable --now backup.timer
loginctl enable-linger alice  # Allow user timers when not logged in
```

---

## 6. Advanced Sandboxing

### 6.1 Security Options Reference

| Option | Effect | Recommended |
|--------|--------|-------------|
| `NoNewPrivileges=yes` | Prevent privilege escalation (setuid, caps) | **Always** |
| `PrivateTmp=yes` | Private `/tmp`, `/var/tmp` per service | **Always** |
| `PrivateDevices=yes` | No access to `/dev` (except null, zero, etc.) | **Always** |
| `ProtectSystem=strict` | `/usr`, `/boot`, `/etc` read-only | **Always** |
| `ProtectHome=yes` | `/home`, `/root`, `/srv` inaccessible | **Most services** |
| `ProtectKernelTunables=yes` | Block `/proc/sys`, `/sys` writes | **Always** |
| `ProtectKernelModules=yes` | Block module loading | **Always** |
| `ProtectControlGroups=yes` | Block cgroup fs writes | **Always** |
| `RestrictAddressFamilies=` | Limit socket families (AF_INET, AF_UNIX) | **Restrict** |
| `RestrictNamespaces=yes` | Block unshare/clone namespaces | **Always** |
| `LockPersonality=yes` | Prevent personality() syscall | **Always** |
| `MemoryDenyWriteExecute=yes` | Block RWX memory mappings | **Always** |
| `SystemCallFilter=` | Allowlist syscalls (@system-service) | **Profile app** |
| `SystemCallErrorNumber=EPERM` | Return EPERM for filtered syscalls | **With filter** |
| `CapabilityBoundingSet=` | Limit capabilities | **Minimal** |
| `AmbientCapabilities=` | Grant specific capabilities | **Only needed** |
| `DynamicUser=yes` | Allocate transient UID/GID | **Stateless services** |
| `StateDirectory=` | Create `/var/lib/<name>` with perms | **Stateful services** |
| `LogsDirectory=` | Create `/var/log/<name>` | **Logging services** |
| `CacheDirectory=` | Create `/var/cache/<name>` | **Cache-heavy services** |
| `ConfigurationDirectory=` | Create `/etc/<name>` | **Config-writing services** |

### 6.2 Hardened Example

```ini
[Service]
# Core sandboxing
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

# Syscall filtering (start with @system-service, remove as needed)
SystemCallFilter=@system-service
SystemCallErrorNumber=EPERM

# Capabilities: drop all, add only needed
CapabilityBoundingSet=CAP_NET_BIND_SERVICE CAP_DAC_OVERRIDE
AmbientCapabilities=CAP_NET_BIND_SERVICE

# Filesystem access
ReadWritePaths=/var/lib/myapp /var/log/myapp /var/cache/myapp
ReadOnlyPaths=/etc/myapp

# User isolation
DynamicUser=yes
StateDirectory=myapp
LogsDirectory=myapp
CacheDirectory=myapp
ConfigurationDirectory=myapp
```

### 6.3 Testing Sandbox

```bash
# Dry-run: show what would be blocked
systemd-analyze security myapp.service

# Run in debug shell with same sandbox
systemd-run --unit=debug-myapp --pty --same-dir --wait --collect \
  -p NoNewPrivileges=yes -p PrivateTmp=yes -p ProtectSystem=strict \
  /bin/bash
```

---

## 7. Resource Control Details

### 7.1 CPU

```ini
[Service]
# Weight (relative, 1-10000, default 100)
CPUWeight=200

# Quota: percentage of CPU time (per core)
CPUQuota=150%          # 1.5 cores worth
CPUQuotaPeriodSec=100ms # Accounting period

# Affinity: pin to CPUs
CPUAffinity=0 1 2 3    # Specific CPUs
# Or use taskset externally
```

### 7.2 Memory

```ini
[Service]
MemoryMax=2G           # Hard limit (OOM kill)
MemoryHigh=1.5G        # Throttle (reclaim)
MemoryLow=500M         # Protect from reclaim
MemorySwapMax=4G       # Swap limit
MemoryMin=100M         # Minimum (rarely used)
OOMScoreAdjust=100     # Adjust OOM killer score (-1000 to 1000)
```

### 7.3 I/O

```ini
[Service]
IOWeight=200           # Relative weight (1-10000)
IOReadBandwidthMax=/dev/sda 100M
IOWriteBandwidthMax=/dev/sda 50M
IOReadIOPSMax=/dev/sda 1000
IOWriteIOPSMax=/dev/sda 500
IOSchedulingClass=best-effort
IOSchedulingPriority=4
```

### 7.4 PIDs

```ini
[Service]
TasksMax=5000          # Max threads/processes (kernel default ~32k)
```

---

## 8. Debugging & Diagnostics

### 8.1 systemd-analyze security

```bash
# Security score (0-10, higher = more exposed)
systemd-analyze security nginx.service
# NAME              EXPOSED  PREDATOR
# nginx.service        1.2     no

# Verbose
systemd-analyze security --no-pager nginx.service
```

### 8.2 systemd-analyze verify

```bash
# Validate unit syntax
systemd-analyze verify /etc/systemd/system/myapp.service
```

### 8.3 systemd-delta

```bash
# Show all overrides
systemd-delta
# [OVERRIDDEN] /etc/systemd/system/nginx.service.d/override.conf → /usr/lib/systemd/system/nginx.service
```

### 8.4 systemd-run for Testing

```bash
# Test service with custom limits
systemd-run --pty --same-dir --wait --collect \
  -p MemoryMax=100M -p CPUQuota=10% \
  /usr/bin/stress-ng --vm 2 --vm-bytes 50M

# Interactive shell with service's sandbox
systemd-run --unit=debug-nginx --pty --same-dir --wait \
  -p NoNewPrivileges=yes -p PrivateTmp=yes -p ProtectSystem=strict \
  --user=www-data --group=www-data \
  /bin/bash
```

### 8.5 journalctl for Service Logs

```bash
# Follow with context
journalctl -u nginx -f -n 100

# Since last boot
journalctl -u nginx -b

# With timestamps
journalctl -u nginx -o short-iso

# Export for analysis
journalctl -u nginx -o json > nginx-logs.json
```

---

## 9. Common Patterns

### 9.1 Pre-Start Checks

```ini
[Service]
ExecStartPre=/usr/bin/myapp --validate-config
ExecStartPre=/bin/bash -c 'test -r /etc/myapp/secret.key'
ExecStartPre=/bin/sleep 2
```

### 9.2 Post-Stop Cleanup

```ini
[Service]
ExecStopPost=/bin/bash -c 'rm -f /run/myapp/*.pid'
ExecStopPost=/bin/bash -c 'pkill -f "myapp-helper"'
```

### 9.3 Environment Files

```ini
[Service]
EnvironmentFile=-/etc/myapp/environment  # - = ignore if missing
Environment=VAR1=value1 VAR2=value2
```

### 9.4 Watchdog

```ini
[Service]
Type=notify
WatchdogSec=30
# App must call sd_notify(0, "WATCHDOG=1") every <30s
# Or use systemd's internal watchdog for Type=simple:
# Restart=on-watchdog
```

### 9.5 Reload Signal

```ini
[Service]
ExecReload=/bin/kill -HUP $MAINPID
# Or custom:
ExecReload=/usr/bin/myapp --reload-config
```

---

## 10. Verification Checklist

| Check | Command | Pass Criteria |
|-------|---------|---------------|
| Syntax valid | `systemd-analyze verify unit.service` | No errors |
| Security score | `systemd-analyze security unit.service` | < 3.0 (lower better) |
| Starts cleanly | `systemctl start unit` | Active (running) |
| Restarts on crash | `kill -9 $(systemctl show -p MainPID unit)` | Auto-restarts |
| Reload works | `systemctl reload unit` | No downtime |
| Logs visible | `journalctl -u unit -f` | Structured output |
| Limits applied | `systemctl show unit --property=MemoryMax,CPUQuota` | Matches config |
| Sandbox active | `systemd-analyze security unit` | NoCritical=yes |

---

## 11. Related Guides

- [Process Management](./06-process-management.md) — Basics
- [Scheduled Tasks](./09-scheduled-tasks.md) — Timers
- [Scripting: systemd Units](../04-scripting-automation/02-systemd-units-timers.md) — Generator scripts
- [Troubleshooting: Service Failures](../05-troubleshooting-references/#service--application-failures)

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*