---
title: "Essential Commands"
linkTitle: "05. Essential Commands"
weight: 50
description: "Practice the core day-to-day Linux commands for navigating directories, managing files safely, inspecting text, searching with grep and find, and editing files with nano."
level: "Beginner"
tags:
  - linux
  - beginner
  - commands
  - files
  - nano
  - grep
---

## Introduction

### What You Will Learn

- How to navigate directories with `pwd`, `ls -la`, and `cd`.
- How to create, copy, move, rename, and safely remove files and folders with `mkdir`, `touch`, `cp`, `mv`, and `rm`.
- How to read and inspect text files with `cat`, `less`, `head`, and `tail`.
- How to search text with `grep`, locate files with `find`, and edit files cleanly in `nano`.

### Why It Matters

Just 15 everyday commands handle roughly 90% of routine Linux work. Mastering them in a safe practice folder builds real muscle memory so you can read configuration files, organize projects, and troubleshoot logs confidently.

### Prerequisites

- Completed [04. Basic Terminal Usage](/linux/04-basic-terminal-usage/).
- Access to a Debian or Ubuntu terminal as a regular user.

## Fundamentals

Linux follows a simple design philosophy: small, focused commands that each do one job well. You do not need to memorize hundreds of options—knowing the core purpose of each command and checking `--help` when needed is enough for everyday tasks.

One critical safety habit to learn right now: **the terminal has no Recycle Bin or Trash**. When you remove a file with `rm`, it is deleted immediately. Always double-check your current folder (`pwd`) and path before removing anything, and avoid combining recursive and force flags (`-r` and `-f`) carelessly.

## Core Concepts

### Everyday Command Quick Reference

| Category | Command | Common Usage | What It Does |
| :--- | :--- | :--- | :--- |
| **Navigate** | `pwd` | `pwd` | Prints your current working directory |
| **Navigate** | `ls` | `ls -la` | Lists all files (including hidden `.` files) in long detail |
| **Navigate** | `cd` | `cd ~/practice` | Changes to the specified directory |
| **Manage** | `mkdir` | `mkdir -p a/b` | Creates a directory (and parent folders with `-p`) |
| **Manage** | `touch` | `touch note.txt` | Creates an empty file (or updates its timestamp) |
| **Manage** | `cp` | `cp a.txt b.txt` | Copies files (use `cp -r` for directories) |
| **Manage** | `mv` | `mv old.txt new.txt` | Moves or renames a file or directory |
| **Manage** | `rm` | `rm -i old.txt` | Deletes files (`-i` asks for confirmation; `-r` for folders) |
| **Inspect** | `cat` | `cat note.txt` | Prints an entire short file to the screen |
| **Inspect** | `less` | `less /etc/services` | Views long files one page at a time (`q` to quit) |
| **Inspect** | `head` / `tail` | `head -n 5 file` / `tail -n 5 file` | Shows the first or last N lines of a file |
| **Search** | `grep` | `grep -i "word" file` | Searches for matching text inside files (`-i` ignores case) |
| **Search** | `find` | `find . -name "*.txt"` | Searches for files by name under a directory |
| **Edit** | `nano` | `nano note.txt` | Opens a beginner-friendly terminal text editor |

### Safe Deletion Reminder

> **Safety Warning:** Treat `rm` with respect—especially recursive deletion (`rm -r`) and forced deletion (`rm -f`). Never run `rm` with wildcards (`*`) or with `sudo` unless you have inspected the exact path first. For beginners, using `rm -i` (interactive mode) adds a helpful confirmation prompt before every deletion.

## Practical Examples

Create an isolated scratch directory inside your home folder so every example is 100% safe.

### 1. Navigate and Create a Practice Workspace

```bash
mkdir -p ~/linux-practice/notes
cd ~/linux-practice
pwd
```

Expected output:

```text
/home/student/linux-practice
```

### 2. Create, Copy, Move, and List Files

```bash
touch notes/todo.txt
printf "Learn pwd and ls\nPractice grep and find\nEdit files with nano\nReview permissions\n" > notes/todo.txt
cp notes/todo.txt notes/todo-backup.txt
mv notes/todo-backup.txt notes/archive.txt
ls -la notes
```

Expected output:

```text
total 16
drwxr-xr-x 2 student student 4096 Dec 10 12:40 .
drwxr-xr-x 3 student student 4096 Dec 10 12:40 ..
-rw-r--r-- 1 student student   81 Dec 10 12:40 archive.txt
-rw-r--r-- 1 student student   81 Dec 10 12:40 todo.txt
```

### 3. Read Files with `cat`, `head`, `tail`, and `less`

```bash
cat notes/todo.txt
head -n 2 notes/todo.txt
tail -n 1 notes/todo.txt
```

Expected output:

```text
Learn pwd and ls
Practice grep and find
Edit files with nano
Review permissions
Learn pwd and ls
Practice grep and find
Review permissions
```

For longer system files, use `less` instead of `cat` so text does not flood your terminal:

```bash
less /etc/os-release
```

*(Press `q` to return to the shell prompt.)*

### 4. Search Text with `grep` and Locate Files with `find`

Search inside `notes/todo.txt` for lines containing `grep` (case-insensitive, showing line numbers with `-n`):

```bash
grep -in "grep" notes/todo.txt
```

Expected output:

```text
2:Practice grep and find
```

Find all `.txt` files inside your `~/linux-practice` directory:

```bash
find ~/linux-practice -type f -name "*.txt"
```

Expected output:

```text
/home/student/linux-practice/notes/todo.txt
/home/student/linux-practice/notes/archive.txt
```

### 5. Edit a File with `nano`

Open a file in `nano`:

```bash
nano notes/todo.txt
```

Inside `nano`, look at the bottom shortcut bar (`^` means the `Ctrl` key):

- **`Ctrl+O`**, then **`Enter`** — Save (Write Out) the file.
- **`Ctrl+X`** — Exit `nano`.

### 6. Safely Remove a Practice File

Use `-i` so Linux asks before deleting:

```bash
rm -i notes/archive.txt
```

Expected output:

```text
rm: remove regular file 'notes/archive.txt'? y
```

## Knowledge Check

1. What does `ls -la` show that a plain `ls` does not?
   <details>
   <summary>Show Answer</summary>
   `-l` displays detailed columns (permissions, owner, size, modification date), and `-a` includes hidden files whose names begin with a dot (`.`).
   </details>

2. What is the difference between `grep` and `find`?
   <details>
   <summary>Show Answer</summary>
   `grep` searches for matching text inside files, while `find` searches directories to locate files and folders by attributes such as name or type.
   </details>

3. Why should beginners use `less` instead of `cat` for large files?
   <details>
   <summary>Show Answer</summary>
   `cat` dumps the entire file to the screen at once, while `less` displays one page at a time with scrolling and search support.
   </details>

4. In `nano`, which two shortcuts save a file and exit the editor?
   <details>
   <summary>Show Answer</summary>
   `Ctrl+O` (then `Enter`) saves the file, and `Ctrl+X` exits `nano`.
   </details>

## Further Reading

- [GNU Coreutils Manual](https://www.gnu.org/software/coreutils/manual/coreutils.html)
- [Linux man-pages — `grep(1)`](https://man7.org/linux/man-pages/man1/grep.1.html)
- [Linux man-pages — `find(1)`](https://man7.org/linux/man-pages/man1/find.1.html)
- [GNU nano Documentation](https://www.nano-editor.org/docs.php)
- [Next: Users and Permissions](/linux/06-users-and-permissions/)
