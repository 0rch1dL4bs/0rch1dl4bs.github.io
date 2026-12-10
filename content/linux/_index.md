---
title: "Linux Fundamentals"
linkTitle: "Linux"
weight: 10
description: "A structured, beginner-friendly path through Linux distributions, safe VM setup, the filesystem, terminal basics, essential commands, permissions, APT packages, basic networking, and everyday system administration."
level: "Beginner"
tags:
  - linux
  - beginner
  - debian
  - ubuntu
  - cli
---

Welcome to the **Linux Fundamentals** track on OrchidLabs. Linux powers most of the world's web servers, cloud platforms, containers, and networking appliances—and it is also one of the best environments for learning how operating systems actually work.

This track is designed strictly for **beginners**. Every lesson uses safe, hands-on commands tested on **Debian 13 (Trixie)** and **Ubuntu 24.04 LTS**, moving step by step from understanding what Linux is to confidently navigating the terminal and managing everyday system tasks.

## Who This Track Is For

- Students and newcomers with little or no prior Linux experience.
- IT, networking, and cybersecurity learners who need a solid command-line foundation.
- Windows or macOS users setting up their first Linux virtual machine for practice.

## Learning Roadmap

Work through the nine lessons in order—each module builds naturally on the previous one.

| # | Lesson | Key Topics | Level |
| :-: | :--- | :--- | :---: |
| 01 | [Linux Introduction and Distributions](/linux/01-linux-introduction-and-distributions/) | What Linux is, open-source model, Ubuntu, Debian, Fedora, Linux Mint | Beginner |
| 02 | [Installation and Basic System Setup](/linux/02-installation-and-basic-setup/) | VirtualBox VM setup, non-root user, first updates, `hostnamectl`, `timedatectl` | Beginner |
| 03 | [Filesystem and Directory Structure](/linux/03-filesystem-and-directory-structure/) | FHS layout (`/`, `/home`, `/etc`, `/var`, `/usr`, `/tmp`), absolute vs. relative paths | Beginner |
| 04 | [Basic Terminal Usage](/linux/04-basic-terminal-usage/) | Shell prompt, command syntax, tab completion, history, `man`, pipes, redirects | Beginner |
| 05 | [Essential Commands](/linux/05-essential-commands/) | Navigation, file operations, viewing text, searching with `grep` and `find`, `nano` | Beginner |
| 06 | [Users and Permissions](/linux/06-users-and-permissions/) | Standard users vs. `root`, `sudo`, `rwx` permissions, `chmod`, `chown`, user creation | Beginner |
| 07 | [Package Management](/linux/07-package-management/) | Debian/Ubuntu APT workflow (`update`, `upgrade`, `search`, `install`, `remove`, `dpkg`) | Beginner |
| 08 | [Basic Networking](/linux/08-basic-networking/) | Modern `ip`, `ping`, `ss`, `dig`, `getent`, `curl`, `/etc/hosts`, `/etc/resolv.conf` | Beginner |
| 09 | [Basic System Administration](/linux/09-basic-system-administration/) | Processes, memory and disk checks, `systemctl` services, `journalctl`, `/var/log/` | Beginner |

## Recommended Practice Environment

You do not need to replace your main operating system to learn Linux. The safest way to follow along is inside a free **VirtualBox** virtual machine running **Debian 13** or **Ubuntu 24.04 LTS**. You can take snapshots before trying anything new and reset anytime.

Ready to begin? Start with [01. Linux Introduction and Distributions](/linux/01-linux-introduction-and-distributions/). Once you complete all nine modules, continue building your skills in [Networking Fundamentals](/networking/).
