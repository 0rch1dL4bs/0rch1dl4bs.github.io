---
title: "Filesystem and Directory Structure"
linkTitle: "03. Filesystem Structure"
weight: 30
description: "Explore the Linux Filesystem Hierarchy Standard (FHS), understand key directories like /home, /etc, /var, /usr, and /tmp, and master absolute versus relative file paths."
level: "Beginner"
tags:
  - linux
  - beginner
  - filesystem
  - fhs
  - directories
---

## Introduction

### What You Will Learn

- How Linux organizes every file and folder into a single unified tree starting at `/`.
- The purpose of the most important standard directories: `/`, `/home`, `/etc`, `/var`, `/usr`, `/tmp`, `/bin`, and `/var/log`.
- The difference between **absolute paths** and **relative paths**, plus shortcuts like `.`, `..`, and `~`.

### Why It Matters

If you come from Windows, you are used to drive letters like `C:\` and `D:\`. Linux does things differently: everything lives under one root tree. Knowing where configuration files, personal documents, programs, and log files live makes navigating the command line intuitive instead of mysterious.

### Prerequisites

- Completed [02. Installation and Basic System Setup](/linux/02-installation-and-basic-setup/).
- Access to a Debian or Ubuntu terminal.

## Fundamentals

Linux follows the **Filesystem Hierarchy Standard (FHS)**, a shared convention that keeps directory layouts consistent across distributions. Instead of separate drive letters, Linux uses a **single inverted tree** whose top is called the **root directory**, written simply as a single forward slash: `/`.

Even extra storage devices (such as USB drives or second disks) are attached—or **mounted**—to a directory somewhere inside this single tree. Also note two critical Linux rules:

1. **Forward slashes (`/`)** separate directory names, never backslashes (`\`).
2. **Filenames are case-sensitive:** `Notes.txt` and `notes.txt` are two completely different files.

## Core Concepts

### The Linux Directory Tree

```mermaid
flowchart TD
    ROOT["/ (Root Directory)"] --> BIN["/bin (User Commands -> /usr/bin)"]
    ROOT --> ETC["/etc (System Configuration)"]
    ROOT --> HOME["/home (User Personal Directories)"]
    ROOT --> TMP["/tmp (Temporary Files)"]
    ROOT --> USR["/usr (User Programs & Shared Data)"]
    ROOT --> VAR["/var (Variable Data)"]
    HOME --> USER["/home/student"]
    VAR --> LOG["/var/log (System & App Logs)"]
```

*(On modern Debian and Ubuntu systems, `/bin` is a symbolic link pointing to `/usr/bin` as part of the merged-`/usr` layout, so both paths work seamlessly.)*

### Key Directories Every Beginner Should Know

| Directory | Purpose | Typical Examples |
| :--- | :--- | :--- |
| **`/`** | Top of the entire filesystem tree (root directory) | Parent of every other directory on the system |
| **`/home`** | Personal home directories for regular users | `/home/student/Documents`, `/home/student/notes.txt` |
| **`/etc`** | System-wide configuration files (mostly plain text) | `/etc/hostname`, `/etc/hosts`, `/etc/os-release` |
| **`/var`** | Variable data that changes while the system runs | Caches, spool files, databases, and logs |
| **`/var/log`** | System, service, and security log files | `/var/log/apt/history.log`, `/var/log/dpkg.log` |
| **`/usr`** | Installed applications, libraries, and documentation | `/usr/bin/nano`, `/usr/share/doc/` |
| **`/bin`** | Essential user command binaries (linked to `/usr/bin`) | `ls`, `cp`, `mv`, `cat`, `bash` |
| **`/tmp`** | Temporary scratch space cleared on reboot | Short-lived files created by apps or scripts |

### Absolute vs. Relative Paths

A **path** tells Linux where to find a file or folder. There are two ways to write one:

- **Absolute path:** Always starts with `/` and traces the exact route from the root directory. It works no matter which folder you are currently in.
  - Example: `/home/student/projects/notes.txt`
- **Relative path:** Does **not** start with `/`. It is evaluated starting from your current working directory.
  - Example: If you are currently in `/home/student`, the relative path `projects/notes.txt` points to the exact same file.

### Essential Path Shortcuts

| Shortcut | Meaning | Example |
| :--- | :--- | :--- |
| **`~`** | Your own home directory (`/home/<username>`) | `cd ~` returns home from anywhere |
| **`.`** | The current directory | `./script.sh` refers to a file right here |
| **`..`** | The parent directory (one level up) | `cd ..` moves up one folder |

## Practical Examples

Try these safe, read-only commands in your terminal to explore the filesystem layout on Debian 13 or Ubuntu 24.04.

### 1. List the Top-Level Root Directory

```bash
ls /
```

Expected output:

```text
bin  boot  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
```

### 2. Inspect Your Current Directory and Home Path

```bash
pwd
echo "$HOME"
```

Expected output:

```text
/home/student
/home/student
```

### 3. Compare Absolute and Relative Paths

Check a configuration file using an absolute path, then check `/var/log`:

```bash
ls -ld /etc /var/log /tmp
```

Expected output:

```text
drwxr-xr-x 95 root root 4096 Dec 10 12:20 /etc
drwxr-xr-x  8 root root 4096 Dec 10 12:15 /var/log
drwxrwxrwt 12 root root 4096 Dec 10 12:35 /tmp
```

Notice the `t` at the end of `/tmp`'s permissions—that is the sticky bit, which lets all users create temporary files there while preventing them from deleting each other's files.

### 4. View a Small Directory Tree Safely

If you installed `tree` in the previous lesson, list two levels under `/home`:

```bash
tree -L 2 /home
```

Expected output:

```text
/home
└── student
    ├── Desktop
    ├── Documents
    └── Downloads

4 directories, 0 files
```

## Knowledge Check

1. What is the difference between `/` and `/home/student`?
   <details>
   <summary>Show Answer</summary>
   `/` is the root directory at the very top of the entire Linux filesystem, whereas `/home/student` is the personal home directory belonging to the user `student`.
   </details>

2. Where are system-wide configuration files stored in Linux?
   <details>
   <summary>Show Answer</summary>
   In `/etc`.
   </details>

3. Is `Documents/report.txt` an absolute path or a relative path?
   <details>
   <summary>Show Answer</summary>
   It is a relative path because it does not start with `/`.
   </details>

4. What does `..` represent in a Linux path?
   <details>
   <summary>Show Answer</summary>
   The parent directory (one level above the current working directory).
   </details>

## Further Reading

- [Linux man-pages — `hier(7)` Description of the Filesystem Hierarchy](https://man7.org/linux/man-pages/man7/hier.7.html)
- [Filesystem Hierarchy Standard (FHS) Overview](https://refspecs.linuxfoundation.org/fhs.shtml)
- [The Debian Administrator's Handbook — File System Layout](https://debian-handbook.info/)
- [Next: Basic Terminal Usage](/linux/04-basic-terminal-usage/)
