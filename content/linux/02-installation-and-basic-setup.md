---
title: "Installation and Basic System Setup"
linkTitle: "02. Installation & Setup"
weight: 20
description: "Learn how to install Debian or Ubuntu safely inside a VirtualBox virtual machine and complete a clean post-install checklist covering updates, hostname, time sync, and non-root user access."
level: "Beginner"
tags:
  - linux
  - beginner
  - installation
  - virtualbox
  - setup
---

## Introduction

### What You Will Learn

- How to safely install Debian 13 or Ubuntu 24.04 LTS inside a **VirtualBox** virtual machine without risking your main operating system.
- Recommended starter hardware settings for a practice Linux VM.
- Essential post-installation checks: creating and using a non-root user, updating software packages, setting a clean hostname with `hostnamectl`, and checking time synchronization with `timedatectl`.

### Why It Matters

Practicing inside a virtual machine gives you a safe sandbox where mistakes have zero impact on your personal files. Building clean setup habits from day one—using a regular user account instead of `root`, keeping packages current, and verifying system time—prevents headaches in every later module.

### Prerequisites

- Completed [01. Linux Introduction and Distributions](/linux/01-linux-introduction-and-distributions/).
- A host computer with at least 8 GB of RAM and 25 GB of free disk space for running a virtual machine.

## Fundamentals

A **virtual machine (VM)** runs a complete guest operating system inside a window on your existing Windows, macOS, or Linux computer. Free hypervisors such as **Oracle VirtualBox** let you allocate a slice of your CPU, memory, and disk to Linux, take **snapshots** before experimenting, and roll back in seconds if something breaks.

To install Linux in a VM, you download an official **ISO image** (a digital installation disc) directly from the distribution's website—such as `debian.org` or `ubuntu.com`—and attach it as the VM's virtual optical drive.

## Core Concepts

### Safe VirtualBox VM Setup Workflow

```mermaid
flowchart LR
    A["Download Official ISO"] --> B["Create VM in VirtualBox"]
    B --> C["Run Guided Installer"]
    C --> D["Take Clean Snapshot"]
    D --> E["Post-Install Checklist"]
```

### Recommended Starter VM Settings

| Setting | Minimum for CLI / Server | Comfortable for Desktop | Notes |
| :--- | :--- | :--- | :--- |
| **RAM** | 2 GB (2048 MB) | 4 GB (4096 MB) | Keep host OS with at least half of physical RAM |
| **CPU Cores** | 2 vCPUs | 2–4 vCPUs | Keeps updates and package installs responsive |
| **Virtual Disk** | 20 GB (dynamic) | 25–30 GB (dynamic) | Dynamically allocated only uses space as files grow |
| **Network Mode** | NAT (default) | NAT (default) | Provides safe outbound internet access immediately |

### Installer Choices That Keep Things Simple

- **Disk Partitioning:** Inside a dedicated VM, choose **Guided — use entire disk**. Because the virtual disk is isolated in a single file on your host, this will not touch your host computer's drives.
- **User Account:** Create a regular **non-root user** (for example, `student`) with a strong password. On Ubuntu, this user receives `sudo` privileges automatically. On Debian, leave the root password blank during installation if you want the installer to configure `sudo` for your normal user automatically.
- **Time Synchronization:** Modern Debian and Ubuntu systems already include a single built-in time synchronization service (such as `systemd-timesyncd`). Stick with the default service—never install two competing NTP daemons (for example, `systemd-timesyncd` and `chrony`) side by side, as they conflict with one another.

## Practical Examples

After your first login to your new Debian 13 or Ubuntu 24.04 VM, open the terminal and walk through this five-step post-install checklist.

### 1. Confirm You Are Logged In as a Non-Root User

```bash
whoami
```

Expected output:

```text
student
```

Working as a standard user protects the system from accidental changes; you will elevate privileges with `sudo` only when needed.

### 2. Refresh Package Lists and Install Updates

Always update a fresh installation so you start with the latest security fixes:

```bash
sudo apt update && sudo apt upgrade -y
```

Expected output (summary):

```text
Hit:1 http://deb.debian.org/debian trixie InRelease
Hit:2 http://security.debian.org/debian-security trixie-security InRelease
Reading package lists... Done
Building dependency tree... Done
All packages are up to date.
```

### 3. Check and Set the System Hostname

View your current system identity with `hostnamectl`:

```bash
hostnamectl
```

Expected output:

```text
 Static hostname: debian-lab
       Icon name: computer-vm
         Chassis: vm
Operating System: Debian GNU/Linux 13 (trixie)
          Kernel: Linux 6.12.22-amd64
    Architecture: x86-64
```

To assign a clear, lowercase hostname (letters, numbers, and hyphens only):

```bash
sudo hostnamectl set-hostname linux-lab-01
```

### 4. Verify Date, Time Zone, and Clock Sync

Accurate time is essential for system logs, package signature checks, and networking:

```bash
timedatectl
```

Expected output:

```text
               Local time: Thu 2026-12-10 12:30:15 UTC
           Universal time: Thu 2026-12-10 12:30:15 UTC
                 RTC time: Thu 2026-12-10 12:30:15
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

To change your time zone, list valid zones or set one directly:

```bash
sudo timedatectl set-timezone Asia/Jakarta
```

### 5. Install Helpful Starter Utilities (Optional)

You can install a few modern, everyday tools without bloating the system:

```bash
sudo apt install -y curl nano tree
```

Avoid outdated legacy bundles such as `net-tools`—modern Linux already ships with `ip` and `ss` out of the box (covered in [08. Basic Networking](/linux/08-basic-networking/)).

Once your checklist is complete, shut down cleanly (`sudo poweroff`) and take a **VirtualBox snapshot** named `clean-base` so you always have a fresh restore point.

## Knowledge Check

1. Why is a virtual machine recommended for learning Linux?
   <details>
   <summary>Show Answer</summary>
   A VM isolates Linux from your host computer so you can practice installation and commands safely, and snapshots let you restore a clean state in seconds if you make a mistake.
   </details>

2. Which command sets a new persistent system hostname on modern Debian and Ubuntu systems?
   <details>
   <summary>Show Answer</summary>
   `sudo hostnamectl set-hostname <new-hostname>`
   </details>

3. What does `timedatectl` help you verify?
   <details>
   <summary>Show Answer</summary>
   It shows the local time, UTC time, configured time zone, and whether the system clock is synchronized via the active NTP service.
   </details>

4. Why should you avoid installing both `systemd-timesyncd` and `chrony` at the same time?
   <details>
   <summary>Show Answer</summary>
   They are competing time synchronization services; running two NTP daemons simultaneously causes service conflicts.
   </details>

## Further Reading

- [Debian Installation Guide](https://www.debian.org/releases/stable/installmanual)
- [Ubuntu Desktop Installation Tutorial](https://ubuntu.com/tutorials/install-ubuntu-desktop)
- [VirtualBox User Manual](https://www.virtualbox.org/manual/)
- [Next: Filesystem and Directory Structure](/linux/03-filesystem-and-directory-structure/)
