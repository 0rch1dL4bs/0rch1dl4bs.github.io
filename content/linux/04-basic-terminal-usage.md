---
title: "Basic Terminal Usage"
linkTitle: "04. Basic Terminal Usage"
weight: 40
description: "Get comfortable with the Linux terminal: read the shell prompt, understand command syntax, use tab completion and history, read built-in help and man pages, and combine commands with pipes and redirects."
level: "Beginner"
tags:
  - linux
  - beginner
  - terminal
  - bash
  - cli
---

## Introduction

### What You Will Learn

- How to read the default Bash **shell prompt** (`user@host:~$`).
- The standard anatomy of a Linux command: `command [options] [arguments]`.
- Time-saving terminal habits: **Tab completion**, **command history**, `Ctrl+C`, and `Ctrl+L`.
- How to get instant built-in help using `--help` and `man` pages.
- How to send output to files with redirects (`>`, `>>`) and chain commands together with pipes (`|`).

### Why It Matters

Graphical menus change across distributions and desktop environments, and many Linux servers have no desktop at all. The terminal—powered by a **shell** such as **Bash**—gives you one fast, reliable, repeatable way to control any Linux machine.

### Prerequisites

- Completed [03. Filesystem and Directory Structure](/linux/03-filesystem-and-directory-structure/).
- A Linux terminal window open in your Debian or Ubuntu VM.

## Fundamentals

When you open a terminal application, it starts a **shell**—a program that reads the commands you type, runs them, and prints their results back to the screen. On Debian and Ubuntu, the default interactive shell is **Bash** (Bourne Again Shell).

Look closely at a typical prompt:

```text
student@linux-lab-01:~$
```

Every piece tells you something useful:

- `student` — your logged-in username.
- `linux-lab-01` — the machine's hostname.
- `~` — your current working directory (`~` means `/home/student`).
- `$` — indicates a normal user shell (a `#` prompt indicates the `root` superuser).

## Core Concepts

### Anatomy of a Command

Almost every Linux command follows the same simple pattern:

```text
command  [options]  [arguments]
   │         │           │
   ls       -la       /home/student
```

- **Command:** The program you want to run (e.g., `ls`).
- **Options (flags):** Modify how the command behaves. Short options use one dash (`-l`, `-a`, or combined as `-la`); long options use two dashes (`--all`, `--human-readable`).
- **Arguments:** The targets the command acts on, such as filenames or directories.

### Keyboard Shortcuts and Productivity Helpers

| Shortcut / Feature | What It Does | When to Use It |
| :--- | :--- | :--- |
| **`Tab`** | Auto-completes command names and file paths | Every time you type a long path (press twice to see matches) |
| **`Up` / `Down` arrows** | Steps through previously typed commands | Re-running or slightly editing a recent command |
| **`history`** | Lists your recent command history | Finding a command you ran earlier |
| **`Ctrl+C`** | Immediately cancels/stops the currently running command | Stopping a command that is stuck or printing endlessly |
| **`Ctrl+L`** | Clears the terminal screen (same as typing `clear`) | Keeping your workspace tidy without losing history |

### Redirects (`>`, `>>`) and Pipes (`|`)

Every command has standard input, standard output (normal text), and standard error. You can steer standard output easily:

```mermaid
flowchart LR
    CMD1["Command Output"] -->|">"| OVER["Overwrite File"]
    CMD1 -->|">>"| APP["Append to File"]
    CMD1 -->|"|"| CMD2["Next Command Input"]
```

- **`>` (overwrite redirect):** Saves command output into a file, creating it if needed—or **replacing** its existing contents.
- **`>>` (append redirect):** Adds command output to the **end** of a file without erasing existing lines.
- **`|` (pipe):** Passes the output of the command on the left directly as input to the command on the right.

## Practical Examples

Run these safe examples inside your home directory to practice terminal workflow.

### 1. Ask Commands for Help (`--help` and `man`)

Most commands print a concise summary with `--help`:

```bash
ls --help | head -n 5
```

Expected output:

```text
Usage: ls [OPTION]... [FILE]...
List information about the FILEs (the current directory by default).
Sort entries alphabetically if none of -cftuvSUX nor --sort is specified.

Mandatory arguments to long options are mandatory for short options too.
```

For the full manual page, use `man`:

```bash
man ls
```

Inside `man`, use the arrow keys or `Space` to scroll, press `/` followed by a word to search, and press **`q`** to quit back to the prompt.

### 2. Redirect Output to a File (`>` and `>>`)

Create a small file in `/tmp` and append a second line:

```bash
echo "First line of notes" > /tmp/terminal-demo.txt
echo "Second line of notes" >> /tmp/terminal-demo.txt
cat /tmp/terminal-demo.txt
```

Expected output:

```text
First line of notes
Second line of notes
```

### 3. Combine Commands with a Pipe (`|`)

Count how many entries exist inside `/etc` by piping `ls` output into `wc -l` (word/line count):

```bash
ls /etc | wc -l
```

Expected output (exact number varies by installed packages):

```text
142
```

### 4. Inspect Recent Command History

Show the last 5 commands you entered:

```bash
history | tail -n 5
```

Expected output:

```text
   12  echo "First line of notes" > /tmp/terminal-demo.txt
   13  echo "Second line of notes" >> /tmp/terminal-demo.txt
   14  cat /tmp/terminal-demo.txt
   15  ls /etc | wc -l
   16  history | tail -n 5
```

Clean up your demo file when finished:

```bash
rm /tmp/terminal-demo.txt
```

## Knowledge Check

1. What does the `$` symbol at the end of `student@linux-lab-01:~$` indicate?
   <details>
   <summary>Show Answer</summary>
   It indicates you are running the shell as a standard (non-root) user. A `#` prompt indicates the `root` superuser.
   </details>

2. What is the difference between `>` and `>>`?
   <details>
   <summary>Show Answer</summary>
   `>` overwrites the target file with new output, whereas `>>` appends new output to the end of the file without deleting existing contents.
   </details>

3. Which keyboard shortcut cancels a running command in the terminal?
   <details>
   <summary>Show Answer</summary>
   `Ctrl+C` sends an interrupt signal to stop the active foreground command.
   </details>

4. How do you exit a manual page opened with `man`?
   <details>
   <summary>Show Answer</summary>
   Press the `q` key.
   </details>

## Further Reading

- [Linux man-pages — `bash(1)` Manual](https://man7.org/linux/man-pages/man1/bash.1.html)
- [Linux man-pages — `man(1)` Manual](https://man7.org/linux/man-pages/man1/man.1.html)
- [Ubuntu Tutorials — The Linux Command Line for Beginners](https://ubuntu.com/tutorials/command-line-for-beginners)
- [Next: Essential Commands](/linux/05-essential-commands/)
