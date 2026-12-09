---
title: "Scheduled Tasks — systemd Timers, Cron & Anacron"
linkTitle: "09. Scheduled Tasks"
description: "Comprehensive guide to scheduling on Debian 13/Ubuntu 24.04: systemd timers (recommended), cron, anacron, user timers, persistent timers, logging, and debugging."
weight: 9
category: "Fundamental Linux and Administration Guides"
tags:
---

## 1. Overview

| Scheduler | Use Case | Pros | Cons |
|-----------|----------|------|------|
| **systemd timers** | System services, logging, dependencies, resource control | Integrated with systemd, logging, dependencies, resource limits, persistent | Slightly more verbose |
| **cron** | User scripts, simple schedules, legacy compatibility | Simple syntax, universal, per-user | No dependency management, no logging integration, no resource control |
| **anacron** | Laptops/desktops not always on | Runs missed jobs on next boot | Daily granularity only, no systemd integration |

**Recommendation:** Use **systemd timers** for all new system-level tasks. Use cron only for user-level scripts or legacy compatibility.

---

## 2. systemd Timers

### 2.1 Timer + Service Pair

systemd timers require two units:
- **`.timer`** — When to run
- **`.service`** — What to run (Type=oneshot)

```ini
# /etc/systemd/system/backup.timer
[Unit]
Description=Daily Backup Timer
Requires=backup.service

[Timer]
OnCalendar=daily
Persistent=true
RandomizedDelaySec=30m

[Install]
WantedBy=timers.target
```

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
# Logging
StandardOutput=journal
StandardError=journal
SyslogIdentifier=backup
```

### 2.2 OnCalendar Syntax (systemd.time)

| Expression | Meaning |
|------------|---------|
| `daily` | Every day at 00:00 |
| `weekly` | Every Monday 00:00 |
| `monthly` | 1st of month 00:00 |
| `yearly` | Jan 1 00:00 |
| `*-*-* 02:30:00` | Daily at 02:30 |
| `Mon..Fri 03:00` | Weekdays at 03:00 |
| `Sat,Sun 04:00` | Weekends at 04:00 |
| `*-*-* 00/15:00` | Every 15 minutes |
| `*-*-* 00:00/30` | Every 30 seconds |
| `Mon *-*-* 00:00` | Every Monday midnight |
| `*-01-01 00:00` | Yearly Jan 1 |

**Test calendar expressions:**
```bash
systemd-analyze calendar 'Mon..Fri 03:00'
# Normalized form: Mon-Fri 2025-01-01 03:00:00
# Next elapse: Mon 2025-01-06 03:00:00 UTC
```

### 2.3 Monotonic Timers (Relative)

```ini
[Timer]
# Relative to boot
OnBootSec=15min

# Relative to unit activation (recurring)
OnUnitActiveSec=1h

# Relative to unit inactivation
OnUnitInactiveSec=30min

# Relative to startup
OnStartupSec=10min

# Accuracy (default 1min)
AccuracySec=1s
```

### 2.4 Persistent Timers

```ini
[Timer]
Persistent=true
# If system was off at scheduled time, runs immediately on next boot
# Uses /var/lib/systemd/timers/stamp-* to track last run
```

### 2.5 Randomized Delay

```ini
[Timer]
RandomizedDelaySec=30m
# Adds random delay 0-30min to OnCalendar time
# Prevents thundering herd on fleets
```

### 2.6 Enable & Manage

```bash
# Enable and start
systemctl enable --now backup.timer

# List all timers
systemctl list-timers --all

# List specific
systemctl list-timers 'backup*'

# Show next run
systemctl status backup.timer

# Manually trigger
systemctl start backup.service

# Disable
systemctl disable --now backup.timer
```

---

## 3. User Timers

Run timers as non-root user, even when not logged in.

### 3.1 Setup

```bash
# As user (or root for user)
mkdir -p ~/.config/systemd/user

# User timer
cat > ~/.config/systemd/user/sync.timer << 'EOF'
[Unit]
Description=Sync dotfiles

[Timer]
OnCalendar=hourly
Persistent=true

[Install]
WantedBy=timers.target
EOF

# User service
cat > ~/.config/systemd/user/sync.service << 'EOF'
[Unit]
Description=Sync dotfiles

[Service]
Type=oneshot
ExecStart=/home/alice/bin/sync-dotfiles.sh
Environment=HOME=/home/alice
EOF
```

### 3.2 Enable (Lingering Required)

```bash
# As user
systemctl --user enable --now sync.timer

# As root (for other users) - REQUIRED for timers to run when user not logged in
loginctl enable-linger alice
# Creates /var/lib/systemd/linger/alice
```

### 3.3 Manage User Timers

```bash
# As user
systemctl --user list-timers
systemctl --user status sync.timer
systemctl --user start sync.service
journalctl --user -u sync.service -f
```

---

## 4. Cron (Legacy / User Scripts)

### 4.1 System Crontabs

```bash
# System crontab (/etc/crontab) - includes user field
# m h dom mon dow user  command
17 *    * * *   root    cd / && run-parts --report /etc/cron.hourly
25 6    * * *   root    test -x /usr/sbin/anacron || run-parts --report /etc/cron.daily
47 6    * * 7   root    test -x /usr/sbin/anacron || run-parts --report /etc/cron.weekly
52 6    1 * *   root    test -x /usr/sbin/anacron || run-parts --report /etc/cron.monthly
```

### 4.2 Drop-in System Cron (`/etc/cron.d/`)

```bash
# /etc/cron.d/backup
# m h dom mon dow user  command
30 2 * * * backup /usr/local/bin/backup.sh >> /var/log/backup.log 2>&1
```

### 4.3 User Crontab

```bash
# Edit current user's crontab
crontab -e

# List
crontab -l

# Remove
crontab -r

# Format (no user field)
# m h dom mon dow command
0 3 * * * /home/alice/bin/backup.sh
```

### 4.4 Cron Environment

```bash
# Cron runs with minimal environment:
# SHELL=/bin/sh
# PATH=/usr/bin:/bin
# HOME=/home/user
# LOGNAME=user

# Always specify full paths in commands
# Or set in crontab:
PATH=/usr/local/bin:/usr/bin:/bin
SHELL=/bin/bash
```

### 4.5 Cron Logging

```bash
# View cron logs
journalctl -u cron -f
grep CRON /var/log/syslog

# Cron output mailed to user (if mail configured)
# Or redirect in crontab:
* * * * * /script.sh >> /var/log/script.log 2>&1
```

---

## 5. Anacron (For Intermittent Systems)

### 5.1 Configuration (`/etc/anacrontab`)

```bash
# period delay job-identifier command
1       5       cron.daily      run-parts --report /etc/cron.daily
7       10      cron.weekly     run-parts --report /etc/cron.weekly
@monthly 15     cron.monthly    run-parts --report /etc/cron.monthly
```

| Field | Description |
|-------|-------------|
| `period` | Frequency in days (1=daily, 7=weekly, @monthly=monthly) |
| `delay` | Minutes to wait after boot before running |
| `job-identifier` | Name for timestamp file in `/var/spool/anacron/` |
| `command` | Command to run |

### 5.2 How It Works

1. On boot, anacron checks `/var/spool/anacron/cron.daily` timestamp
2. If last run > period days ago, waits `delay` minutes, then runs
3. Updates timestamp after successful run

### 5.3 Enable

```bash
# Usually enabled by default via cron
systemctl status anacron
# Or via cron: /etc/cron.d/anacron runs hourly
```

---

## 6. Advanced Patterns

### 6.1 Timer with Multiple Services

```ini
# /etc/systemd/system/maintenance.timer
[Timer]
OnCalendar=Sun 03:00
Persistent=true

[Install]
WantedBy=timers.target
```

```ini
# /etc/systemd/system/maintenance.service
[Unit]
Description=Weekly Maintenance
Requires=cleanup.service update.service backup.service
After=cleanup.service update.service backup.service

[Service]
Type=oneshot
ExecStart=/bin/true  # No-op, just triggers dependencies
```

### 6.2 Transient Timers (Ad-hoc)

```bash
# Run once at specific time
systemd-run --on-calendar='2025-12-25 03:00' --unit=holiday-backup /usr/local/bin/backup.sh

# Run once in 30 minutes
systemd-run --on-active=30min /usr/local/bin/script.sh

# Run recurring every hour (transient)
systemd-run --on-calendar='hourly' --unit=hourly-check /usr/local/bin/check.sh

# List transient units
systemctl list-units --type=service --state=running | grep -E '(holiday|hourly)'
```

### 6.3 Timer Accuracy

```ini
[Timer]
# Default accuracy is 1 minute
# For second-level precision:
AccuracySec=1s

# But note: systemd timers are not real-time
# For hard real-time, use dedicated scheduler
```

### 6.4 Conditional Execution

```ini
# /etc/systemd/system/conditional-backup.service
[Unit]
Description=Conditional Backup
ConditionPathExists=/mnt/backup
ConditionACPower=true
ConditionVirtualization=!container

[Service]
Type=oneshot
ExecStart=/usr/local/bin/backup.sh
```

**Common conditions:**
| Condition | Description |
|-----------|-------------|
| `ConditionPathExists=` | Path exists |
| `ConditionPathIsDirectory=` | Path is directory |
| `ConditionFileNotEmpty=` | File exists and not empty |
| `ConditionACPower=` | On AC power (laptops) |
| `ConditionVirtualization=` | Running in VM/container |
| `ConditionHost=` | Match hostname |
| `ConditionKernelVersion=` | Kernel version match |
| `ConditionSecurity=` | SELinux/AppArmor enabled |
| `ConditionCapability=` | Process has capability |
| `Assert*` | Same but failure = unit fails (not skipped) |

---

## 7. Debugging & Troubleshooting

### 7.1 Timer Not Running

```bash
# Check timer status
systemctl status backup.timer

# Check if enabled
systemctl is-enabled backup.timer

# Check last/next run
systemctl show backup.timer -p LastTriggerUSec,NextElapseUSecRealtime

# Check associated service
systemctl status backup.service
journalctl -u backup.service -b
```

### 7.2 Timer Running But Service Fails

```bash
# View service logs
journalctl -u backup.service -f

# Run service manually to debug
systemctl start backup.service
# Check exit code
systemctl show backup.service -p ExecMainStatus
```

### 7.3 Persistent Timer Not Running on Boot

```bash
# Check stamp file
ls -la /var/lib/systemd/timers/stamp-backup.timer

# Verify Persistent=true
systemctl cat backup.timer | grep Persistent

# Force update stamp
systemctl clean --what=timers backup.timer
```

### 7.4 Calendar Expression Debugging

```bash
# Test expression
systemd-analyze calendar 'Mon..Fri 03:00'
systemd-analyze calendar '*-*-* 02:30:00'

# Show next 5 elapses
systemd-analyze calendar --iterations=5 'weekly'
```

### 7.5 Cron Debugging

```bash
# Test command in cron environment
env -i SHELL=/bin/sh PATH=/usr/bin:/bin HOME=/home/user LOGNAME=user /bin/sh -c '/script.sh'

# Check mail (if configured)
mail -u user

# Verify crontab syntax
crontab -l
crontab -T  # Test (some implementations)
```

---

## 8. Comparison: When to Use What

| Scenario | Recommended |
|----------|-------------|
| System service (db backup, log rotate, cert renewal) | systemd timer |
| Service with dependencies (start after network, db) | systemd timer |
| Need resource limits (memory, CPU, I/O) | systemd timer |
| Need structured logging (journalctl) | systemd timer |
| User script, simple schedule | user systemd timer or cron |
| Laptop/desktop not always on | anacron (system) or persistent user timer |
| Legacy script requiring cron | `/etc/cron.d/` drop-in |
| One-off scheduled task | `systemd-run --on-calendar=` |
| Fleet of servers (thundering herd) | systemd timer + `RandomizedDelaySec` |

---

## 9. Verification Checklist

| Check | Command | Pass Criteria |
|-------|---------|---------------|
| Timer enabled | `systemctl is-enabled backup.timer` | `enabled` |
| Timer active | `systemctl is-active backup.timer` | `active` |
| Next run correct | `systemctl status backup.timer` | Shows expected time |
| Service runs manually | `systemctl start backup.service` | Exit 0, logs in journal |
| Persistent works | `systemctl show backup.timer -p Persistent` | `yes` |
| Randomized delay | `systemctl show backup.timer -p RandomizedDelaySecUSec` | > 0 |
| User timer lingering | `ls /var/lib/systemd/linger/` | User listed |
| No failed timers | `systemctl --failed --type=timer` | Empty |

---

## 10. Reference & Related Topics

### Key Files
- `/etc/systemd/system/*.timer` — System timers
- `/etc/systemd/system/*.service` — Timer services
- `~/.config/systemd/user/*.timer` — User timers
- `/etc/crontab`, `/etc/cron.d/` — System cron
- `/var/spool/cron/crontabs/` — User crontabs
- `/etc/anacrontab` — Anacron config
- `/var/spool/anacron/` — Anacron timestamps
- `/var/lib/systemd/timers/` — systemd timer stamps
- `/var/lib/systemd/linger/` — User lingering

### Commands
```bash
# systemd timers
systemctl list-timers --all
systemctl enable --now foo.timer
systemctl start foo.service
systemctl status foo.timer
systemd-analyze calendar 'expr'
systemd-run --on-calendar='expr' cmd

# cron
crontab -e / -l / -r
run-parts --test /etc/cron.daily

# anacron
anacron -T  # Test
anacron -f  # Force run
cat /var/spool/anacron/cron.daily
```

### Related Guides
- [systemd Service Management](./08-systemd-basics.md) — Advanced unit options
- [Scripting: systemd Units](../04-scripting-automation/02-systemd-units-timers.md) — Generator scripts
- [Log Management](../05-troubleshooting-references/01-log-management.md) — journalctl, logrotate
- [Troubleshooting: Service Failures](../05-troubleshooting-references/#service--application-failures)

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*