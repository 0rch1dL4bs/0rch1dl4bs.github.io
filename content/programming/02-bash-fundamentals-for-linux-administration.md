---
title: "Bash Fundamentals for Linux Administration"
linkTitle: "02. Bash Fundamentals"
weight: 20
description: "Learn defensive, ShellCheck-clean Bash scripting fundamentals for repeatable Linux administration, health checks, and safe log summaries."
level: "Beginner"
tags:
  - bash
  - linux
  - shell-scripting
  - administration
  - automation
  - beginner
---

## Introduction

### What You Will Learn

- How to start a reliable Bash script using a portable shebang (`#!/usr/bin/env bash`) and strict mode (`set -euo pipefail`).
- How to use variables, proper double-quoting, command substitution (`$(...)`), and exit codes (`$?`).
- How to write clean conditionals (`if` / `[[ ... ]]`) and `for` loops without common shell pitfalls.
- How to make scripts executable with `chmod +x` and apply them to safe Linux health checks and log-line counting.

### Why It Matters

Every Linux server already includes a shell. When you need to check disk capacity, count error entries in a log file, or gather routine system diagnostics across multiple hosts, turning manual terminal commands into a clean Bash script saves time and prevents copy-paste mistakes. Writing scripts carefully—with strict error handling and proper quoting—also prevents accidental bugs when filenames contain spaces or commands fail unexpectedly.

### Prerequisites

- Familiarity with basic Linux terminal navigation, file permissions (`chmod`), and text utilities (`grep`, `wc`, `df`, `free`) from the [Linux](/linux/) domain.
- Completion of [01. Python Fundamentals for Security Automation](/programming/01-python-fundamentals-for-security-automation/) is helpful but not required.

---

## Fundamentals

### The Shebang and Strict Mode

Every Bash script should begin with two protective lines:

```bash
#!/usr/bin/env bash
set -euo pipefail
```

- **`#!/usr/bin/env bash`** tells Linux to locate and run `bash` from the user's `PATH`.
- **`set -e`** stops the script immediately if a command fails (returns a non-zero exit code).
- **`set -u`** treats referencing an unset variable as an error instead of silently expanding it to empty text.
- **`set -o pipefail`** ensures a pipeline like `cmd1 | cmd2` fails if *any* command in the pipeline fails, not just the last one.

### Variables and Safe Quoting

Assign variables with **no spaces around `=`**, and wrap variable expansions in **double quotes (`"$var"`)** whenever you reference them:

```bash
service_name="nginx"
log_path="/var/log/app logs/status.log"

printf 'Checking service: %s\n' "$service_name"
printf 'Reading path    : %s\n' "$log_path"
```

- **Double quotes (`"..."`)** preserve spaces and prevent word splitting while still expanding `$variables`.
- **Single quotes (`'...'`)** treat everything literally—even `$service_name` stays plain text.

### Command Substitution and Exit Codes

- **Command substitution (`$(...)`)** captures the standard output of a command into a variable:

```bash
current_host="$(hostname)"
```

- **Exit codes** report whether a command succeeded (`0`) or failed (`1` to `255`). The special variable `$?` holds the exit code of the most recently finished command.

### Conditionals (`if` / `[[ ... ]]`) and `for` Loops

In Bash, prefer `[[ ... ]]` over single brackets `[ ... ]` for safer string and file tests, and use `(( ... ))` for integer comparisons:

```bash
threshold=80
disk_used=65

if [[ -f "/etc/os-release" ]]; then
  printf 'OS release file found.\n'
fi

if (( disk_used >= threshold )); then
  printf 'WARNING: Disk usage is high.\n'
else
  printf 'OK: Disk usage is within limits.\n'
fi
```

A `for` loop iterates cleanly over a fixed list of words or file globs:

```bash
for level in INFO WARN ERROR; do
  printf 'Checking severity: %s\n' "$level"
done
```

### Making a Script Executable

After saving a script (for example, `health_check.sh`), grant execute permission to the owner and run it with `./`:

```bash
chmod +x health_check.sh
./health_check.sh
```

---

## Core Concepts

### Bash Execution and Strict Error Flow

When `set -euo pipefail` is active, Bash checks command exit codes at every step so errors do not silently cascade into later commands.

```mermaid
flowchart TD
    A["Start Script\n#!/usr/bin/env bash\nset -euo pipefail"] --> B["Validate Arguments and Inputs\n(if [[ ... ]])"]
    B -->|Invalid Input| C["Print Usage to stderr\nexit 1"]
    B -->|Valid Input| D["Run Commands and Loops\n(Command Substitution and Pipes)"]
    D --> E{"Exit Code == 0?"}
    E -->|No| F["Stop Immediately\n(Non-Zero Exit)"]
    E -->|Yes| G["Print Structured Summary\nexit 0"]
```

### Common `[[ ... ]]` Test Operators

| Operator | Meaning | Example |
|---|---|---|
| `[[ -f "$path" ]]` | True if `$path` exists and is a regular file | `if [[ -f "$log_file" ]]; then` |
| `[[ -d "$path" ]]` | True if `$path` exists and is a directory | `if [[ -d "/var/log" ]]; then` |
| `[[ -r "$path" ]]` | True if `$path` is readable | `if [[ -r "$config" ]]; then` |
| `[[ -z "$str" ]]` | True if string `$str` is empty | `if [[ -z "$username" ]]; then` |
| `[[ -n "$str" ]]` | True if string `$str` is non-empty | `if [[ -n "$hostname" ]]; then` |
| `[[ "$a" == "$b" ]]` | True if strings are equal | `if [[ "$status" == "OK" ]]; then` |

### Essential Special Variables and Safe Habits

| Variable / Habit | Purpose | Why It Matters |
|---|---|---|
| `$0` | Name of the running script | Useful for clean `Usage: $0 <file>` messages |
| `$1`, `$2`, ... | First, second, ... positional arguments | Passes filenames or thresholds into a script |
| `$#` | Number of positional arguments passed | Lets you verify required arguments were supplied |
| `$?` | Exit status of the last command (`0` = success) | Drives conditionals and error reporting |
| `printf` over `echo` | Predictable formatted output | Avoids inconsistent `echo` flag behavior across shells |
| Always quote `"$var"` | Prevents word splitting and globbing | Essential for ShellCheck cleanliness and paths with spaces |

---

## Practical Examples

Both scripts below are written to be **ShellCheck-clean** (proper quoting, `printf`, `[[ ]]`, `(( ))`, no useless `cat`, and safe handling of zero-match exit codes).

### Example 1: Disk and Memory Health Summary Script

This script collects the hostname, UTC timestamp, RAM usage, and root (`/`) filesystem usage percentage, then compares root disk usage against a configurable threshold (defaulting to `80`%).

Save as `health_check.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

DISK_THRESHOLD="${1:-80}"

if [[ ! "$DISK_THRESHOLD" =~ ^[0-9]+$ ]]; then
  printf 'Error: threshold must be a whole number (0-100).\n' >&2
  exit 1
fi

host_name="$(hostname)"
timestamp="$(date -u '+%Y-%m-%d %H:%M:%S UTC')"
disk_usage="$(df -P / | awk 'NR==2 {gsub(/%/, "", $(NF-1)); print $(NF-1)}')"
mem_summary="$(free -m | awk 'NR==2 {printf "%sMB used / %sMB total", $3, $2}')"

printf '=== System Health Summary ===\n'
printf 'Host      : %s\n' "$host_name"
printf 'Timestamp : %s\n' "$timestamp"
printf 'Memory    : %s\n' "$mem_summary"
printf 'Root Disk : %s%% used (threshold: %s%%)\n' "$disk_usage" "$DISK_THRESHOLD"

if (( disk_usage >= DISK_THRESHOLD )); then
  printf 'Status    : WARNING - Root disk usage reached threshold.\n'
else
  printf 'Status    : OK - Root disk usage is within normal limits.\n'
fi
```

Make it executable and run it:

```bash
chmod +x health_check.sh
./health_check.sh 80
```

**Expected Output** (exact host, timestamp, memory, and disk values vary by machine):

```text
=== System Health Summary ===
Host      : debian-lab
Timestamp : 2026-01-15 09:15:00 UTC
Memory    : 1420MB used / 4096MB total
Root Disk : 34% used (threshold: 80%)
Status    : OK - Root disk usage is within normal limits.
```

---

### Example 2: Safe Log-Line Counter and Severity Summary

This script accepts a log file path as `$1`, verifies the file exists, counts total lines with `wc -l`, and loops through `INFO`, `WARN`, and `ERROR` severities. Notice the `|| true` after `grep -c`: when `grep` finds zero matches, it prints `0` and returns exit code `1`. Under `set -euo pipefail`, `|| true` keeps the script running cleanly while preserving the `0` count.

First, create a sample log file `sample_app.log`:

```bash
cat <<'EOF' > sample_app.log
2026-01-15 09:00:01 INFO  Service started on port 8080
2026-01-15 09:02:14 INFO  Health check passed
2026-01-15 09:05:30 WARN  Slow response from cache node
2026-01-15 09:06:12 ERROR Database connection timed out
2026-01-15 09:06:45 INFO  Reconnected to database
2026-01-15 09:09:10 WARN  Disk usage at 78%
EOF
```

Now save the counter script as `count_logs.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  printf 'Usage: %s <log_file>\n' "$0" >&2
  exit 1
fi

log_file="$1"

if [[ ! -f "$log_file" ]]; then
  printf 'Error: file not found: %s\n' "$log_file" >&2
  exit 1
fi

total_lines="$(wc -l < "$log_file" | tr -d '[:space:]')"
printf 'Log File    : %s\n' "$log_file"
printf 'Total Lines : %s\n' "$total_lines"
printf -- '-----------------------------\n'

for level in INFO WARN ERROR; do
  count="$(grep -c -- "$level" "$log_file" || true)"
  printf '%-6s : %s\n' "$level" "$count"
done
```

Make it executable and run it against `sample_app.log`:

```bash
chmod +x count_logs.sh
./count_logs.sh sample_app.log
```

**Expected Output:**

```text
Log File    : sample_app.log
Total Lines : 6
-----------------------------
INFO   : 3
WARN   : 2
ERROR  : 1
```

You can also validate syntax before running any Bash script with `bash -n count_logs.sh`, and if `shellcheck` is installed, lint it with `shellcheck count_logs.sh`.

---

## Knowledge Check

1. What does each flag in `set -euo pipefail` do?
<details>
<summary>Show Answer</summary>
<code>-e</code> exits immediately if a command fails with a non-zero exit code; <code>-u</code> treats expanding an unset variable as an error; <code>-o pipefail</code> causes a pipeline to fail if any command in the pipeline fails rather than only checking the final command.
</details>

2. Why should you write `"$log_file"` in double quotes instead of leaving `$log_file` unquoted?
<details>
<summary>Show Answer</summary>
Quoting variable expansions prevents the shell from splitting paths that contain spaces into multiple separate arguments and stops wildcard characters (such as <code>*</code> or <code>?</code>) inside a variable from expanding unexpectedly.
</details>

3. In `count_logs.sh`, why is `|| true` added to `count="$(grep -c -- "$level" "$log_file" || true)"`?
<details>
<summary>Show Answer</summary>
When <code>grep -c</code> finds zero matching lines, it outputs <code>0</code> and exits with status code <code>1</code>. With <code>set -e</code> enabled, that non-zero exit code would abort the script early. Adding <code>|| true</code> keeps the <code>0</code> output while preventing an unintended exit.
</details>

4. What command gives a newly created Bash script execute permission so you can run it with `./script.sh`?
<details>
<summary>Show Answer</summary>
<code>chmod +x script.sh</code> adds execute permission to the file so Linux can run it directly via its <code>#!/usr/bin/env bash</code> shebang line.
</details>

---

## Further Reading

- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) — Authoritative reference for Bash syntax, built-ins, and quoting rules.
- [ShellCheck Wiki](https://www.shellcheck.net/wiki/) — Clear explanations of common shell scripting mistakes and how to fix them.
- [Linux `chmod` Manual Page](https://man7.org/linux/man-pages/man1/chmod.1.html) — Official documentation for file mode permissions.
- **Next Module:** [03. HTML, CSS, and JavaScript for Web Security Awareness](/programming/03-html-css-js-for-web-security-awareness/)
