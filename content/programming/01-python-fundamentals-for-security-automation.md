---
title: "Python Fundamentals for Security Automation"
linkTitle: "01. Python Fundamentals"
weight: 10
description: "Learn beginner Python 3 syntax, control flow, functions, and safe file handling applied to defensive IT and security automation using only the standard library."
level: "Beginner"
tags:
  - python
  - automation
  - scripting
  - logs
  - hashlib
  - ipaddress
  - beginner
---

## Introduction

### What You Will Learn

- How to store and organize data using Python variables, core data types, lists, and dictionaries.
- How to control program flow with conditionals (`if`/`elif`/`else`), loops (`for`/`while`), and reusable functions (`def`).
- How to read files safely using context managers (`with open(...)`) and `pathlib.Path`.
- How to apply Python 3's built-in standard library (`ipaddress`, `hashlib`, `pathlib`) to practical IT and defensive security tasks.

### Why It Matters

IT administrators and security analysts frequently review hundreds of log lines, check configuration integrity, and validate lists of IP addresses. Doing these tasks by hand is slow and error-prone. Python 3 is widely installed on Linux systems, easy to read, and ships with a rich **standard library**—meaning you can write dependable automation scripts without installing third-party packages.

### Prerequisites

- Basic familiarity with opening a Linux terminal and running commands (see the [Linux](/linux/) domain).
- Python 3 installed locally (check with `python3 --version`).

---

## Fundamentals

Python is an **interpreted** language: you write human-readable instructions in a `.py` file, and the `python3` interpreter executes them line by line. Python uses **indentation** (4 spaces per level) to group blocks of code instead of curly braces.

### Variables and Basic Data Types

A **variable** gives a name to a value stored in memory. Python automatically recognizes the data type of each value:

- **String (`str`)**: Text enclosed in quotes, such as `"web-01"` or `'INFO'`.
- **Integer (`int`)**: Whole numbers without decimals, such as `443` or `3`.
- **Float (`float`)**: Decimal numbers, such as `72.5`.
- **Boolean (`bool`)**: Logical truth values, either `True` or `False`.

```python
hostname = "web-01"       # str
ssh_port = 22             # int
cpu_load = 1.45           # float
tls_enabled = True        # bool
```

### Lists and Dictionaries

When working with multiple items, two built-in collections cover most beginner automation tasks:

- **List (`list`)**: An ordered sequence of items inside square brackets `[...]`.
- **Dictionary (`dict`)**: Key-value pairs inside curly braces `{...}`, ideal for counting events or mapping names to values.

```python
allowed_ports = [22, 80, 443]
failed_logins = {"192.168.10.44": 3, "192.168.10.18": 1}
```

### Conditionals, Loops, and Functions

- **Conditionals (`if`, `elif`, `else`)** choose which code runs based on a comparison.
- **`for` loops** repeat an action for every item in a list, dictionary, or file.
- **Functions (`def`)** bundle reusable logic under a clear name so your script stays organized and easy to test.

```python
def classify_attempts(count: int, threshold: int = 3) -> str:
    if count >= threshold:
        return "ALERT"
    elif count > 0:
        return "REVIEW"
    else:
        return "OK"
```

### Reading Files Safely

Always open files inside a **`with` block** (called a context manager). Python automatically closes the file handle when the block finishes—even if an error happens halfway through reading. Using `pathlib.Path` keeps file paths clean and readable across operating systems.

```python
from pathlib import Path

log_file = Path("app.log")
with log_file.open("r", encoding="utf-8") as handle:
    for line in handle:
        print(line.strip())
```

---

## Core Concepts

### How a Defensive Automation Script Works

Most beginner IT and security scripts follow a simple four-stage pipeline: read structured or text input, validate and clean each record, apply clear decision rules, and print a human-readable summary.

```mermaid
flowchart LR
    A["Input Source\n(Log File, Config, IP List)"] --> B["Parse & Validate\n(pathlib, ipaddress, try/except)"]
    B --> C["Filter & Analyze\n(dicts, loops, thresholds)"]
    C --> D["Actionable Summary\n(Console Report or Hash Check)"]
```

### Essential Python Data Types and Collections

| Type | Example | Common IT / Security Use Case |
|---|---|---|
| `str` | `"192.168.10.25"` | Hostnames, log lines, usernames, hash digests |
| `int` | `443`, `5` | Port numbers, retry counts, alert thresholds |
| `bool` | `True`, `False` | Feature flags, validation pass/fail checks |
| `list` | `["ssh", "https"]` | Ordered lists of files, services, or IP strings |
| `dict` | `{"192.168.10.44": 3}` | Counting failed logins per IP, mapping host to owner |

### Useful Built-In Standard Library Modules

| Module | Purpose | Safe Defensive Example |
|---|---|---|
| `pathlib` | Modern filesystem path handling | Checking if a log file exists and opening it safely |
| `ipaddress` | Strict IPv4 and IPv6 parsing | Validating allowlist entries and distinguishing private vs. global IPs |
| `hashlib` | Cryptographic hash functions (e.g., SHA-256) | Verifying that a configuration file or backup has not been altered |
| `csv` / `json` | Reading and writing structured files | Exporting asset inventories or summarizing audit logs |

---

## Practical Examples

Every example below uses **pure Python 3 standard library modules** with zero external dependencies. Save each script to a `.py` file and run it with `python3 <filename>.py`.

### Example 1: Validating IP Addresses with `ipaddress`

When scripts read IP addresses from spreadsheets, tickets, or configuration files, typos can break firewall rules or reports. The `ipaddress` module safely validates both IPv4 and IPv6 addresses and identifies whether an address is globally routable or private/non-global.

Save as `validate_ips.py`:

```python
import ipaddress

candidates = [
    "192.168.10.25",
    "8.8.8.8",
    "2001:db8::1",
    "10.0.0.999",
    "not-an-ip",
]

for item in candidates:
    try:
        ip = ipaddress.ip_address(item)
        scope = "private/non-global" if not ip.is_global else "global"
        print(f"[VALID]   {str(ip):15} -> IPv{ip.version} ({scope})")
    except ValueError:
        print(f"[INVALID] {item:15} -> rejected")
```

Run the script:

```bash
python3 validate_ips.py
```

**Expected Output:**

```text
[VALID]   192.168.10.25   -> IPv4 (private/non-global)
[VALID]   8.8.8.8         -> IPv4 (global)
[VALID]   2001:db8::1     -> IPv6 (private/non-global)
[INVALID] 10.0.0.999      -> rejected
[INVALID] not-an-ip       -> rejected
```

Notice how `try` / `except ValueError` handles malformed entries gracefully instead of crashing the script.

---

### Example 2: Parsing an Authentication Log for Failed Logins

This script creates a small sample authentication log file, reads it safely line by line, counts `login_failed` events per source IP address in a dictionary, and flags any IP address that reaches the configured alert threshold.

Save as `check_auth_log.py`:

```python
from pathlib import Path

sample_log = Path("sample_auth.log")
sample_log.write_text(
    "2026-01-15 08:01:10 INFO  login_success user=alice ip=192.168.10.12\n"
    "2026-01-15 08:02:03 WARN  login_failed  user=admin ip=192.168.10.44\n"
    "2026-01-15 08:02:11 WARN  login_failed  user=admin ip=192.168.10.44\n"
    "2026-01-15 08:02:19 WARN  login_failed  user=root  ip=192.168.10.44\n"
    "2026-01-15 08:03:05 WARN  login_failed  user=bob   ip=192.168.10.18\n"
    "2026-01-15 08:04:00 INFO  login_success user=bob   ip=192.168.10.18\n",
    encoding="utf-8",
)


def count_failed_logins(log_path: Path) -> dict[str, int]:
    failed_counts: dict[str, int] = {}
    with log_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if "login_failed" not in line:
                continue
            for token in line.split():
                if token.startswith("ip="):
                    ip_addr = token.split("=", maxsplit=1)[1]
                    failed_counts[ip_addr] = failed_counts.get(ip_addr, 0) + 1
    return failed_counts


counts = count_failed_logins(sample_log)
threshold = 3

for ip_addr, total in sorted(counts.items()):
    status = "ALERT (threshold reached)" if total >= threshold else "OK"
    print(f"{ip_addr:15} | failed={total} | {status}")
```

Run the script:

```bash
python3 check_auth_log.py
```

**Expected Output:**

```text
192.168.10.18   | failed=1 | OK
192.168.10.44   | failed=3 | ALERT (threshold reached)
```

Using `failed_counts.get(ip_addr, 0) + 1` avoids `KeyError` the first time a new IP address appears.

---

### Example 3: Computing SHA-256 File Integrity Hashes with `hashlib`

File integrity verification ensures a critical configuration file or software download has not changed unexpectedly. Reading the file in **binary mode (`"rb"`)** in fixed 8 KB chunks keeps memory usage low even for large files.

Save as `hash_file.py`:

```python
import hashlib
from pathlib import Path

config_file = Path("app_config.txt")
config_file.write_text(
    "service=orchid-portal\nport=8443\ntls=enabled\n",
    encoding="utf-8",
)


def sha256_file(file_path: Path, chunk_size: int = 8192) -> str:
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


computed = sha256_file(config_file)
expected = "e812b64cb91e09068f3427e39dea5c82573574c686efefd78f5c1b0ab570935b"

print(f"File   : {config_file.name}")
print(f"SHA-256: {computed}")
print(f"Match  : {computed == expected}")
```

Run the script:

```bash
python3 hash_file.py
```

**Expected Output:**

```text
File   : app_config.txt
SHA-256: e812b64cb91e09068f3427e39dea5c82573574c686efefd78f5c1b0ab570935b
Match  : True
```

If even a single character in `app_config.txt` changes, the resulting SHA-256 digest changes completely and `Match` becomes `False`.

---

## Knowledge Check

1. Why should you open files inside a `with open(...)` (or `with path.open(...)`) block instead of calling `open()` by itself?
<details>
<summary>Show Answer</summary>
A `with` context manager guarantees that Python automatically closes the file handle as soon as the block exits, even if an exception occurs while reading or writing. This prevents leaked file descriptors and incomplete writes.
</details>

2. What happens when `ipaddress.ip_address("10.0.0.999")` is called, and how should a beginner script handle it?
<details>
<summary>Show Answer</summary>
Because `999` is outside the valid IPv4 octet range (`0–255`), `ipaddress.ip_address()` raises a `ValueError`. Wrapping the call in a `try` / `except ValueError` block lets the script log or reject the bad entry without crashing.
</details>

3. Why does the SHA-256 hashing example open the file in binary mode (`"rb"`) and read it in chunks?
<details>
<summary>Show Answer</summary>
Cryptographic hashes operate on raw bytes rather than decoded text, so binary mode (`"rb"`) avoids encoding errors and works on any file type. Reading in fixed-size chunks prevents running out of memory on large files.
</details>

4. In a log-counting script, why is a Python `dict` better suited than a `list` for tracking failed logins per IP address?
<details>
<summary>Show Answer</summary>
A dictionary maps each unique IP address key directly to its integer count with fast lookup (`failed_counts.get(ip_addr, 0) + 1`), whereas a list would require repeatedly searching through items to find and update each IP's count.
</details>

---

## Further Reading

- [Official Python 3 Tutorial](https://docs.python.org/3/tutorial/) — Core language walkthrough from the Python Software Foundation.
- [Python `pathlib` Documentation](https://docs.python.org/3/library/pathlib.html) — Safe, object-oriented filesystem paths.
- [Python `ipaddress` Documentation](https://docs.python.org/3/library/ipaddress.html) — IPv4 and IPv6 manipulation and validation.
- [Python `hashlib` Documentation](https://docs.python.org/3/library/hashlib.html) — Secure hash algorithms including SHA-256.
- **Next Module:** [02. Bash Fundamentals for Linux Administration](/programming/02-bash-fundamentals-for-linux-administration/)
