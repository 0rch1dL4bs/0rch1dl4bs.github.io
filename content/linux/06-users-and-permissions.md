---
title: "Users and Permissions"
linkTitle: "06. Users & Permissions"
weight: 60
description: "Understand standard users versus root, elevate safely with sudo, read ls -l permission strings, change permissions with chmod and ownership with chown, and manage basic user accounts."
level: "Beginner"
tags:
  - linux
  - beginner
  - users
  - permissions
  - sudo
  - chmod
---

## Introduction

### What You Will Learn

- The difference between a standard user account and the `root` superuser.
- How to inspect your identity with `whoami` and `id`, and run administrative commands safely with `sudo`.
- How to read Linux `rwx` file permissions in `ls -l` output.
- How to modify permissions using both **symbolic** and **octal** `chmod`, change ownership with `chown`, and perform basic user management with `adduser` and `usermod`.

### Why It Matters

Linux was built from the ground up as a multi-user operating system. Its permission model protects critical system files from accidental edits and keeps users' personal files private—making it one of the most important foundations for both administration and cybersecurity.

### Prerequisites

- Completed [05. Essential Commands](/linux/05-essential-commands/).
- A Debian 13 or Ubuntu 24.04 VM with a standard `sudo`-enabled user account.

## Fundamentals

Every process and file in Linux belongs to a **user** and a **group**:

- **Standard user (e.g., `student`):** Can freely create and modify files inside `/home/student` and `/tmp`, and read many public system files, but cannot alter system configuration in `/etc` or install packages.
- **`root` (UID `0`):** The superuser with unrestricted access to the entire system.

Instead of logging in directly as `root`, modern Debian and Ubuntu systems rely on **`sudo`** ("superuser do"). Prefixing a single command with `sudo` asks for your password, runs only that command with elevated rights, and logs the action for accountability. Always keep password authentication enabled for `sudo`—never disable `sudo` password prompts on a learning or production machine.

## Core Concepts

### Decoding `ls -l` Permissions

When you run `ls -l`, the first 10 characters describe the file type and three permission sets: **Owner (u)**, **Group (g)**, and **Others (o)**.

```text
-  rw-  r--  r--   1  student  student  128  Dec 10 12:45  notes.txt
│  │    │    │        │        │
│  │    │    │        │        └─ Group owner
│  │    │    │        └────────── File owner
│  │    │    └─────────────────── Others (o): read only
│  │    └──────────────────────── Group  (g): read only
│  └───────────────────────────── Owner  (u): read + write
└──────────────────────────────── File type (- = regular file, d = directory)
```

### Permission Letters and Octal Values

| Letter | Octal Value | Meaning on a Regular File | Meaning on a Directory |
| :---: | :---: | :--- | :--- |
| **`r`** | **4** | Read file contents | List files inside the directory (`ls`) |
| **`w`** | **2** | Modify file contents | Create, rename, or delete files inside it |
| **`x`** | **1** | Execute the file as a program/script | Enter (`cd` into) the directory |
| **`-`** | **0** | Permission denied | Permission denied |

Add the numbers for each group (Owner, Group, Others) to build a 3-digit **octal mode**:

| Octal Mode | Symbolic Equivalent | Common Use Case |
| :---: | :---: | :--- |
| **`644`** | `rw-r--r--` | Standard text and config files (owner edits, everyone reads) |
| **`600`** | `rw-------` | Private files such as personal notes or keys (owner only) |
| **`755`** | `rwxr-xr-x` | Standard directories and executable scripts |
| **`700`** | `rwx------` | Private directories accessible only by the owner |

Avoid setting `777` (`rwxrwxrwx`) to "fix" permission errors—it grants every user on the system full write and execute access, which is an unnecessary security risk.

## Practical Examples

Try these safe commands in your Debian or Ubuntu VM.

### 1. Check Your User Identity and Group Memberships

```bash
whoami
id
```

Expected output:

```text
student
uid=1000(student) gid=1000(student) groups=1000(student),27(sudo)
```

Seeing `27(sudo)` confirms that `student` is allowed to run administrative commands with `sudo`.

### 2. Change Permissions with Symbolic and Octal `chmod`

Create a small practice script in `~/linux-practice`:

```bash
mkdir -p ~/linux-practice
printf '#!/bin/bash\necho "Hello from Linux!"\n' > ~/linux-practice/hello.sh
ls -l ~/linux-practice/hello.sh
```

Expected output:

```text
-rw-r--r-- 1 student student 38 Dec 10 12:50 /home/student/linux-practice/hello.sh
```

Add execute permission for the owner using **symbolic** mode (`u+x`), then run it:

```bash
chmod u+x ~/linux-practice/hello.sh
ls -l ~/linux-practice/hello.sh
~/linux-practice/hello.sh
```

Expected output:

```text
-rwxr--r-- 1 student student 38 Dec 10 12:50 /home/student/linux-practice/hello.sh
Hello from Linux!
```

Now make the file private to the owner only using **octal** mode (`700` for an executable owner-only file, or `600` for a non-executable text file):

```bash
chmod 700 ~/linux-practice/hello.sh
ls -l ~/linux-practice/hello.sh
```

Expected output:

```text
-rwx------ 1 student student 38 Dec 10 12:50 /home/student/linux-practice/hello.sh
```

### 3. Basic User Management and `chown`

On Debian and Ubuntu, `adduser` is the friendly interactive command for creating a new local user (complete with home directory and password prompt):

```bash
sudo adduser labguest
```

Expected output (summary):

```text
info: Adding user `labguest' ...
info: Adding new group `labguest' (1001) ...
info: Adding new user `labguest' (1001) with group `labguest' (1001) ...
info: Creating home directory `/home/labguest' ...
New password:
```

To add an existing user to a supplementary group safely, always include both `-a` (append) and `-G` (groups) with `usermod`—omitting `-a` would replace their existing secondary groups:

```bash
sudo usermod -aG users labguest
id labguest
```

Expected output:

```text
uid=1001(labguest) gid=1001(labguest) groups=1001(labguest),100(users)
```

To change a file's owner and group, use `chown user:group <path>`:

```bash
sudo touch /tmp/shared-note.txt
sudo chown labguest:labguest /tmp/shared-note.txt
ls -l /tmp/shared-note.txt
```

Expected output:

```text
-rw-r--r-- 1 labguest labguest 0 Dec 10 12:55 /tmp/shared-note.txt
```

Clean up your test file (and optional test user if desired):

```bash
sudo rm /tmp/shared-note.txt
sudo deluser --remove-home labguest
```

## Knowledge Check

1. What permissions does the octal mode `644` grant?
   <details>
   <summary>Show Answer</summary>
   Owner gets read and write (`6 = 4+2`), group gets read only (`4`), and others get read only (`4`), written symbolically as `rw-r--r--`.
   </details>

2. Why should you always use `-aG` (not just `-G`) when adding a user to an extra group with `usermod`?
   <details>
   <summary>Show Answer</summary>
   `-a` appends the new group to the user's existing secondary groups. Without `-a`, `usermod -G` removes the user from all other secondary groups (such as `sudo`).
   </details>

3. What does the `x` permission mean on a directory?
   <details>
   <summary>Show Answer</summary>
   It allows a user to traverse (enter with `cd` and access known paths inside) that directory.
   </details>

4. Which command shows your UID, GID, and all groups you belong to?
   <details>
   <summary>Show Answer</summary>
   `id`
   </details>

## Further Reading

- [Linux man-pages — `chmod(1)`](https://man7.org/linux/man-pages/man1/chmod.1.html)
- [Linux man-pages — `chown(1)`](https://man7.org/linux/man-pages/man1/chown.1.html)
- [Debian Wiki — sudo](https://wiki.debian.org/sudo)
- [Ubuntu Server Documentation — User Management](https://ubuntu.com/server/docs/how-to-manage-users)
- [Next: Package Management](/linux/07-package-management/)
