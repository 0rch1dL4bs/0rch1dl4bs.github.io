---
title: "Package Management"
linkTitle: "07. Package Management"
weight: 70
description: "Learn how Debian and Ubuntu software repositories work and master everyday APT and dpkg commands to update, search, inspect, install, and cleanly remove packages."
level: "Beginner"
tags:
  - linux
  - beginner
  - apt
  - dpkg
  - packages
  - debian
  - ubuntu
---

## Introduction

### What You Will Learn

- How Linux **package managers** and signed **repositories** keep software easy and safe to install.
- The essential Debian/Ubuntu **APT** workflow: `sudo apt update`, `sudo apt upgrade`, `apt search`, `apt show`, `sudo apt install`, `sudo apt remove`, and `sudo apt autoremove`.
- How to check currently installed packages using `dpkg -l`.

### Why It Matters

Instead of hunting down installers from random websites, Linux lets you install, update, and remove thousands of verified applications from one trusted catalog using short, consistent commands. Keeping packages updated is also your single easiest defense against known software vulnerabilities.

### Prerequisites

- Completed [06. Users and Permissions](/linux/06-users-and-permissions/).
- A Debian 13 or Ubuntu 24.04 VM with internet access and `sudo` privileges.

## Fundamentals

Software on Debian and Ubuntu is distributed as `.deb` **packages** stored in official online catalogs called **repositories**. Every package lists its **dependencies** (other libraries or tools it needs in order to run) and is cryptographically verified by your system automatically.

Two closely related tools work together:

- **`apt` (Advanced Package Tool):** The high-level, beginner-friendly tool you use every day. It downloads package lists from repositories, automatically resolves dependencies, installs updates, and removes unused libraries.
- **`dpkg` (Debian Package Manager):** The lower-level engine underneath `apt` that handles local `.deb` files and keeps track of what is installed on the machine.

## Core Concepts

### The Everyday APT Workflow

```mermaid
flowchart LR
    U["sudo apt update\n(Refresh catalog)"] --> UP["sudo apt upgrade\n(Install security & bug fixes)"]
    U --> S["apt search / apt show\n(Find & inspect packages)"]
    S --> I["sudo apt install\n(Install with dependencies)"]
    I --> R["sudo apt remove +\nsudo apt autoremove\n(Clean uninstall)"]
```

### APT and `dpkg` Command Reference

| Command | Needs `sudo`? | Purpose |
| :--- | :---: | :--- |
| `sudo apt update` | Yes | Downloads the latest package index from configured repositories (does **not** upgrade anything yet) |
| `sudo apt upgrade` | Yes | Upgrades all currently installed packages to their latest repository versions |
| `apt search <term>` | No | Searches package names and descriptions |
| `apt show <pkg>` | No | Displays version, size, dependencies, and description of a package |
| `sudo apt install <pkg>` | Yes | Downloads and installs the package plus required dependencies |
| `sudo apt remove <pkg>` | Yes | Removes the package while keeping its configuration files (use `purge` to delete configs too) |
| `sudo apt autoremove` | Yes | Removes leftover dependency packages that are no longer needed by anything |
| `dpkg -l` | No | Lists installed packages and their exact versions |

> **Beginner Tip:** Stick to the official Debian or Ubuntu repositories whenever possible. Avoid pasting random third-party repository scripts from the internet into your terminal—official packages are already tested together and receive automatic security updates.

## Practical Examples

Run through a complete, safe package lifecycle using the lightweight `htop` system monitor.

### 1. Refresh Package Lists and Check for Updates

Always run `apt update` first so your system knows about the newest package versions:

```bash
sudo apt update
sudo apt upgrade
```

Expected output (summary):

```text
Hit:1 http://deb.debian.org/debian trixie InRelease
Hit:2 http://security.debian.org/debian-security trixie-security InRelease
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
All packages are up to date.
```

### 2. Search and Inspect a Package Before Installing

Notice that read-only queries (`search` and `show`) do not need `sudo`:

```bash
apt search "^htop$"
apt show htop
```

Expected output (`apt show htop`, abbreviated):

```text
Package: htop
Version: 3.4.1-1
Priority: optional
Section: utils
Installed-Size: 412 kB
Maintainer: Debian Maintainers
Description: interactive processes viewer
 Htop is an ncurses-based process viewer similar to top, but it
 allows one to scroll the list vertically and horizontally.
```

### 3. Install the Package

```bash
sudo apt install -y htop
```

Expected output (summary):

```text
Installing:
  htop

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
Setting up htop (3.4.1-1) ...
```

### 4. Verify Installed Packages with `dpkg -l`

Check whether `htop` is installed and see its exact version:

```bash
dpkg -l htop
```

Expected output:

```text
Desired=Unknown/Install/Remove/Purge/Hold
| Status=Not/Inst/Conf-files/Unpacked/halF-conf/Half-inst/trig-aWait/Trig-pend
|/ Err?=(none)/Reinst-required (Status,Err: uppercase=bad)
||/ Name           Version      Architecture Description
+++-==============-============-============-=================================
ii  htop           3.4.1-1      amd64        interactive processes viewer
```

The `ii` at the left means the package is **marked for install** and **currently installed** cleanly. You can also search all installed packages by piping `dpkg -l` to `grep`, such as `dpkg -l | grep curl`.

### 5. Remove a Package and Clean Up Unused Dependencies

If you decide you no longer need a package (let's test with a tiny harmless tool like `tree` or keep `htop` for Lesson 09):

```bash
sudo apt remove -y tree
sudo apt autoremove -y
```

Expected output (summary):

```text
Removing tree (2.2.1-1) ...
0 upgraded, 0 newly installed, 0 to remove and 0 not upgraded.
```

## Knowledge Check

1. What is the difference between `sudo apt update` and `sudo apt upgrade`?
   <details>
   <summary>Show Answer</summary>
   `sudo apt update` refreshes the local list of available packages and versions from the repositories without changing installed software. `sudo apt upgrade` actually downloads and installs the newer versions of your installed packages.
   </details>

2. Which commands let you search for and inspect a package without needing `sudo`?
   <details>
   <summary>Show Answer</summary>
   `apt search <keyword>` and `apt show <package-name>`.
   </details>

3. What does `sudo apt autoremove` do?
   <details>
   <summary>Show Answer</summary>
   It removes automatically installed dependency packages that are no longer needed by any remaining installed software.
   </details>

4. In `dpkg -l` output, what does `ii` next to a package name indicate?
   <details>
   <summary>Show Answer</summary>
   The package is desired to be installed and is currently installed properly.
   </details>

## Further Reading

- [Debian Reference — Package Management](https://www.debian.org/doc/manuals/debian-reference/ch02.en.html)
- [Ubuntu Server Documentation — Package Management](https://ubuntu.com/server/docs/package-management)
- [Linux man-pages — `apt(8)`](https://manpages.debian.org/stable/apt/apt.8.en.html)
- [Next: Basic Networking](/linux/08-basic-networking/)
