---
title: "Basic System Administration"
linkTitle: "09. Basic System Administration"
weight: 90
description: "Monitor running processes, memory, and disk usage safely, manage everyday systemd services with systemctl, and inspect system logs with journalctl and /var/log/."
level: "Beginner"
tags:
  - linux
  - beginner
  - sysadmin
  - systemctl
  - journalctl
  - monitoring
  - logs
---

## Introduction

### What You Will Learn

- How to view running processes using `ps aux`, `top`, and `htop`.
- How to check available memory (`free -h`), disk space (`df -h`), and attached block devices (`lsblk` read-only).
- How to inspect and control background services with `systemctl` (`status`, `start`, `stop`, `restart`, `enable`).
- How to read recent service logs with `journalctl -u <service> -n 20` and inspect standard log files inside `/var/log/`.

### Why It Matters

Even as a beginner, you will routinely need to answer four basic operational questions: *What is running right now? Am I running low on RAM or disk space? Is a service active? Why did something fail?* The commands in this final module give you clear, read-only visibility and safe control over a healthy Linux system.

### Prerequisites

- Completed [08. Basic Networking](/linux/08-basic-networking/).
- A Debian 13 or Ubuntu 24.04 VM with `sudo` access.

## Fundamentals

Three pillars make up everyday Linux system administration:

1. **Processes & Resources:** Every running program is a **process** with a unique **PID** (Process ID) consuming CPU and RAM, while files live on mounted filesystems backed by block storage.
2. **Services (`systemd`):** Background programs that start automatically and stay running—such as SSH (`ssh`), cron (`cron`), or time sync (`systemd-timesyncd`)—are called **services** (or daemons) and are managed consistently by `systemd` through `systemctl`.
3. **Logs (`journald` and `/var/log/`):** When a service starts, reloads, or hits an error, Linux records timestamped messages in the **systemd journal** (read with `journalctl`) and in plain-text log files inside `/var/log/`.

## Core Concepts

### Everyday System Health Checklist

```mermaid
flowchart TD
    CHECK["System Health Check"] --> PROC["Processes & CPU\nps aux / top / htop"]
    CHECK --> RES["Memory & Disk\nfree -h / df -h / lsblk"]
    CHECK --> SVC["Background Services\nsystemctl status"]
    CHECK --> LOG["Logs & Diagnostics\njournalctl / /var/log/"]
```

### Core Administration Commands

| Area | Command | What It Shows or Does |
| :--- | :--- | :--- |
| **Processes** | `ps aux` | Prints a snapshot of all currently running processes with PID, CPU%, and MEM% |
| **Processes** | `top` / `htop` | Interactive live monitor of CPU, memory, and top processes (`q` to quit) |
| **Memory** | `free -h` | Displays total, used, and available RAM/swap in human-readable units (`Gi`/`Mi`) |
| **Disk Space** | `df -h` | Shows free and used space on mounted filesystems |
| **Block Devices** | `lsblk` | Read-only tree view of disks, partitions, sizes, and mount points |
| **Services** | `systemctl status <svc>` | Shows whether a service is active, enabled at boot, and its latest log lines |
| **Services** | `sudo systemctl start/stop/restart <svc>` | Starts, stops, or restarts a service right now |
| **Services** | `sudo systemctl enable <svc>` | Configures a service to start automatically on boot (`disable` turns that off) |
| **Logs** | `journalctl -u <svc> -n 20` | Shows the 20 most recent journal entries for a specific service |

> **Important Distinction:** `systemctl start` launches a service **now** (until reboot), while `systemctl enable` ensures it starts **automatically at future boots**. They are independent controls.

## Practical Examples

All inspection commands below are completely safe and read-only on Debian 13 and Ubuntu 24.04.

### 1. Inspect Running Processes

View the first few running processes in a snapshot:

```bash
ps aux | head -n 6
```

Expected output:

```text
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1  0.0  0.3  21540 12480 ?        Ss   12:10   0:01 /sbin/init
student     1104  0.0  0.1   8540  5120 pts/0    Ss   12:20   0:00 -bash
student     1488  0.0  0.1   9200  3840 pts/0    R+   13:05   0:00 ps aux
```

For a live view, launch `top` (preinstalled) or `htop`, and press **`q`** to exit.

### 2. Check Memory, Disk Space, and Block Devices

```bash
free -h
df -h -x tmpfs -x devtmpfs
lsblk
```

Expected output (`free -h`):

```text
               total        used        free      shared  buff/cache   available
Mem:           3.8Gi       482Mi       2.9Gi        12Mi       510Mi       3.1Gi
Swap:          975Mi          0B       975Mi
```

Notice the **`available`** column—that is the realistic amount of RAM free for new applications (Linux intentionally uses spare RAM as disk cache to speed up reads).

Expected output (`df -h` and `lsblk`):

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        19G  3.2G   15G  18% /
```

```text
NAME   MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
sda      8:0    0   20G  0 disk
├─sda1   8:1    0   19G  0 part /
└─sda2   8:2    0    1G  0 part [SWAP]
```

### 3. Check and Manage a Service with `systemctl`

Inspect the built-in `cron` scheduling service (read-only):

```bash
systemctl status cron --no-pager
```

Expected output:

```text
● cron.service - Regular background program processing daemon
     Loaded: loaded (/usr/lib/systemd/system/cron.service; enabled; preset: enabled)
     Active: active (running) since Thu 2026-12-10 12:10:12 UTC; 58min ago
   Main PID: 540 (cron)
      Tasks: 1 (limit: 4615)
     Memory: 1.4M
```

Practice safely restarting `cron` and confirming it is active and enabled on boot:

```bash
sudo systemctl restart cron
systemctl is-active cron
systemctl is-enabled cron
```

Expected output:

```text
active
enabled
```

You can manage any service the same way using `start`, `stop`, `restart`, or `enable`.

### 4. Read Service Logs and `/var/log/`

Check the 20 most recent journal entries for `cron`:

```bash
journalctl -u cron -n 20 --no-pager
```

Expected output (abbreviated):

```text
Dec 10 12:10:12 linux-lab-01 systemd[1]: Started cron.service - Regular background program processing daemon.
Dec 10 13:08:04 linux-lab-01 systemd[1]: Stopped cron.service - Regular background program processing daemon.
Dec 10 13:08:04 linux-lab-01 systemd[1]: Started cron.service - Regular background program processing daemon.
```

You can also inspect plain-text logs inside `/var/log/`, such as recent APT package history:

```bash
tail -n 10 /var/log/apt/history.log
```

Expected output (abbreviated):

```text
Start-Date: 2026-12-10  12:58:10
Commandline: apt install -y htop
Install: htop:amd64 (3.4.1-1)
End-Date: 2026-12-10  12:58:14
```

## Knowledge Check

1. Which column in `free -h` best represents how much RAM is actually ready for new programs?
   <details>
   <summary>Show Answer</summary>
   The `available` column, because Linux uses free memory for reclaimable disk caches (`buff/cache`) that are immediately freed when applications need RAM.
   </details>

2. What is the difference between `sudo systemctl start ssh` and `sudo systemctl enable ssh`?
   <details>
   <summary>Show Answer</summary>
   `start` launches the service immediately for the current session, whereas `enable` configures the service to start automatically each time the system boots.
   </details>

3. Which command displays the last 20 log lines for a service named `cron`?
   <details>
   <summary>Show Answer</summary>
   `journalctl -u cron -n 20`
   </details>

4. What does `df -h` show compared to `lsblk`?
   <details>
   <summary>Show Answer</summary>
   `df -h` shows disk space usage (size, used, available, percentage) on mounted filesystems, while `lsblk` shows the tree of physical/virtual block devices, partitions, and mount points.
   </details>

## Further Reading

- [Linux man-pages — `systemctl(1)`](https://man7.org/linux/man-pages/man1/systemctl.1.html)
- [Linux man-pages — `journalctl(1)`](https://man7.org/linux/man-pages/man1/journalctl.1.html)
- [The Debian Administrator's Handbook](https://debian-handbook.info/)
- [Back to Linux Fundamentals Overview](/linux/)
- [Next Track: Networking Fundamentals](/networking/)
