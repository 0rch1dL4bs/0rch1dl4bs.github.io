+++
title = "General Skills"
weight = 50
chapter = false
description = "Essential foundational skills for CTF: Linux, scripting, networking, encoding, reconnaissance, and tooling proficiency."
+++


## A. Overview

General Skills (sometimes called "Misc" or "Fundamentals") covers the foundational technical competencies that underpin all other CTF categories. These are not "challenge types" per se, but rather the **prerequisite abilities** that enable effective problem-solving across Web, Pwn, Crypto, Forensics, and Reverse Engineering.

Many CTF challenges — especially beginner and intermediate — are won or lost based on fluency with: Linux command line, scripting (Python/Bash), networking fundamentals, encoding/serialization formats, reconnaissance methodology, and tool proficiency.

**Role in CTF:** General Skills challenges often appear as "warmup" or "survey" categories: "decode this Base64 chain," "find the flag in this PCAP," "connect to this service and interact," "automate this boring task." But more importantly, **every other category assumes these skills**.

**Real-world relevance:** These are daily-driver skills for security engineers, penetration testers, SOC analysts, and system administrators. Mastery separates script-kiddies from professionals who can adapt tools, write custom solutions, and understand *why* things work.

---

## B. Learning Objectives

By completing this category, learners will be able to:

1. **Navigate and manipulate** Linux/Unlike systems fluently (files, processes, permissions, networking, services)
2. **Write effective scripts** in Python 3 and Bash for automation, data transformation, and exploit development
3. **Understand and analyze** network traffic at packet level (TCP/IP, DNS, HTTP, TLS, common protocols)
4. **Identify, decode, and manipulate** common encoding, serialization, and compression formats
5. **Conduct reconnaissance** on targets: passive (OSINT, DNS, SSL, archives) and active (port scanning, service enumeration)
6. **Use core security tools** proficiently: nmap, netcat, socat, openssl, curl, jq, awk, sed, grep/ripgrep
7. **Manage environments** with Docker, virtual environments, and basic CI/CD concepts
8. **Document findings** clearly with Markdown, evidence preservation, and reproducibility

---

## C. Core Concepts

### Beginner
- **Linux Fundamentals:** Filesystem hierarchy (FHS), absolute/relative paths, `ls`, `cd`, `cp`, `mv`, `rm`, `mkdir`, `find`, `locate`
- **File Permissions:** `chmod` (numeric/symbolic), `chown`, `chgrp`, SUID/SGID/sticky bit, ACLs (`getfacl`/`setfacl`)
- **Process Management:** `ps`, `top`/`htop`/`btop`, `kill`, `killall`, `pkill`, `nohup`, `&`, `jobs`, `fg`/`bg`, `systemctl`
- **Text Processing:** `cat`, `less`, `head`, `tail`, `grep`/`rg`, `awk`, `sed`, `cut`, `sort`, `uniq`, `tr`, `wc`, `tee`
- **I/O Redirection:** `>`, `>>`, `<`, `2>`, `2>&1`, `|`, `||`, `&&`, `;`, subshells `$(...)`, heredocs `<<EOF`
- **Package Management:** `apt`/`apt-get`/`apt-cache`, `dpkg`, `snap`, `flatpak`, `pip`/`pipx`, `cargo`, `npm`/`yarn`
- **SSH & Remote Access:** `ssh`, `scp`, `rsync`, `ssh-keygen`, `ssh-agent`, `ssh-copy-id`, `~/.ssh/config`, port forwarding (`-L`, `-R`, `-D`)
- **Basic Networking:** `ip a`, `ip route`, `ss`/`netstat`, `ping`, `traceroute`, `dig`/`nslookup`, `curl`, `wget`, `/etc/hosts`, `/etc/resolv.conf`
- **Encoding Basics:** Base64, Hex, URL encoding, HTML entities, ASCII/Unicode, `xxd`, `base64`, `od`, `xxd -r`
- **Archives & Compression:** `tar`, `gzip`/`gunzip`, `bzip2`, `xz`, `zip`/`unzip`, `7z`, `cpio`, `dd`

### Intermediate
- **Scripting (Bash):** Variables, arrays, conditionals, loops, functions, argument parsing (`getopts`), traps, coprocesses
- **Scripting (Python 3):** `argparse`, `subprocess`, `requests`/`httpx`, `pwntools`, `paramiko`, `asyncio`, `pathlib`, `json`/`yaml`/`toml`, `dataclasses`, type hints
- **Regular Expressions:** PCRE syntax, capture groups, lookahead/lookbehind, `grep -P`, `ripgrep`, Python `re` module
- **Data Formats:** JSON, YAML, TOML, XML, CSV, Protobuf, MessagePack, CBOR — parsing, querying (`jq`, `yq`, `xq`, `python -m json.tool`)
- **Network Protocols:** TCP/UDP, HTTP/1.1/2/3, DNS, TLS/SSL, SSH, FTP, SMTP/IMAP/POP3, SMB, NFS, RPC, WebSocket
- **Network Tools:** `nmap` (SYN, version, scripts, NSE), `netcat`/`nc`/`ncat`/`socat`, `openssl s_client`, `tcpdump`/`tshark`, `masscan`, `zmap`
- **OSINT Basics:** `whois`, `dig`/`host`, `crt.sh`, `shodan`/`censys`/`zoomeye`, `waybackurls`, `gau`, `subfinder`, `amass`, `github-dorks`
- **Cryptography Tools:** `openssl` (enc/dec, genrsa, dgst, pkcs12, x509), `gpg`, `age`, `ssh-keygen`, `mkcert`
- **Container Basics:** `docker` (run, build, exec, cp, commit, save/load, network, volumes), `docker-compose`, `podman`
- **Version Control:** `git` (clone, add, commit, push, pull, branch, merge, rebase, stash, log, blame, bisect, worktree)

### Advanced
- **Advanced Python:** `asyncio`/`aiohttp` for concurrency, `multiprocessing`, `ctypes`/`cffi` for C interop, `capstone`/`keystone`/`unicorn` for emulation, `z3` for constraint solving
- **Binary Interaction:** `pwntools` (tubes, ELF, ROP, fmtstr, cyclic), `gdb` scripting (Python API), `radare2`/`r2pipe`, `frida` (dynamic instrumentation)
- **Protocol Implementation:** Raw sockets, custom protocol clients/servers, TLS client certificate auth, HTTP/2/3 (`h2`, `hyper`), QUIC
- **Automation at Scale:** `ansible`, `fabric`, `invoke`, `taskfile`, `just`, `make`, CI/CD (GitHub Actions, GitLab CI)
- **Cloud CLI:** `awscli`, `gcloud`, `az`, `terraform` basics
- **Kernel/Debugging:** `ftrace`, `perf`, `bpftrace`, `systemtap`, `kprobes`, `/proc`, `/sys`, `debugfs`
- **Reverse Engineering Support:** `ghidra` headless analyzer, `ida` scriptable, `binary ninja` API, `angr` symbolic execution

---

## D. Technical Topics

| Subtopic | Key Concepts |
|----------|--------------|
| **Linux CLI Mastery** | Tab completion, history expansion (`!!`, `!$`, `!*`), `fzf` fuzzy finder, `tmux`/`screen` sessions, `vim`/`nvim` basics |
| **Text Processing Pipeline** | `rg` → `awk` → `sort` → `uniq -c` → `sort -rn` pattern, `csvkit` for CSV, `jq` for JSON, `yq` for YAML |
| **Process & Service Debugging** | `strace`/`ltrace`/`sysdig`, `systemd-analyze`, `journalctl`, `lsof`, `ss -tulpn`, `netstat -tulpn` |
| **File System Forensics Basics** | `lsblk`, `blkid`, `file`, `stat`, `findmnt`, `mount`, `umount`, `dd`, `losetup`, `kpartx` |
| **Network Scanning & Enum** | `nmap -sS -sV -sC -A -p- --min-rate`, NSE scripts (`vuln`, `auth`, `default`), `masscan` for speed |
| **Service Interaction** | `nc -vn host port`, `socat - TCP:host:port`, `openssl s_client -connect host:443`, `curl -v`, `httpie` |
| **Data Extraction & Transformation** | `xxd`, `base64 -d`, `gunzip`, `tar -xzf`, `7z x`, `binwalk -e`, `foremost`, `strings -n 8` |
| **OSINT & Recon** | Subdomain enumeration (`subfinder`, `amass`, `assetfinder`), Content discovery (`ffuf`, `feroxbuster`), GitHub dorks |
| **Credential Handling** | `ssh-agent`, `gpg-agent`, `pass`/`keepassxc`/`bitwarden-cli`, `keyring`, environment variable hygiene |
| **Virtualization & Isolation** | `docker run --rm -it`, `--network host`, `--cap-add`, `--security-opt seccomp=unconfined`, `firejail` |
| **Debugging & Tracing** | `gdb -q -ex run --args`, `strace -f -e trace=network`, `ltrace -f`, `perf record -g`, `bpftrace -e 'tracepoint:syscalls:sys_enter_*'` |

---

## E. Methodology and Workflow

### 1. Environment Setup (Per Project/CTF)
```bash
# Project directory structure
mkdir -p ~/ctf/{web,pwn,crypto,forensics,rev,misc}/{tools,writeups,challenges}
cd ~/ctf/misc/challenges/$(date +%Y%m%d)-challenge-name

# Python virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip pwntools requests httpx rich tqdm pycryptodome gmpy2 z3-solver

# Tool aliases (add to ~/.bashrc or project .envrc)
alias ll='ls -la'
alias ports='ss -tulpn'
alias serve='python3 -m http.server 8000'
alias json='python3 -m json.tool'
alias b64d='base64 -d'
alias b64e='base64 -w0'
```

### 2. Challenge Triage Checklist
- [ ] **Identify file type:** `file chall`, `binwalk chall`, `xxd chall | head`
- [ ] **Check for strings:** `strings -n 6 chall | grep -i flag`
- [ ] **Check encoding:** Base64? Hex? Compressed? `base64 -d`, `xxd -r`, `gunzip`
- [ ] **Network service?** `nc host port`, `nmap -sV host`, interact manually first
- [ ] **Source code provided?** Read it — don't just run tools blindly
- [ ] **Document everything:** Commands, outputs, hypotheses, dead ends

### 3. Automation Template (Python)
```python
#!/usr/bin/env python3
"""Template for CTF challenge automation."""
import argparse
import subprocess
import sys
from pathlib import Path
from pwn import *  # context, tube, ELF, ROP, cyclic, etc.

def solve(host: str, port: int) -> str:
    """Main exploit logic. Return flag."""
    # context.log_level = 'debug'
    io = remote(host, port)
    # io = process('./chal')  # for local testing
    
    # ... exploit steps ...
    
    flag = io.recvline_contains(b'flag{').decode().strip()
    io.close()
    return flag

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('host')
    parser.add_argument('port', type=int)
    args = parser.parse_args()
    print(solve(args.host, args.port))
```

### 4. Data Analysis Workflow
```bash
# Example: Analyze a large log file for anomalies
# 1. Sample
head -100 access.log | less

# 2. Extract fields
awk '{print $1, $7, $9}' access.log | sort | uniq -c | sort -rn | head -20

# 3. Find anomalies
rg 'flag|admin|shell|cmd|exec|eval|base64' access.log

# 4. Timeline
awk '{print $4}' access.log | sed 's/\[//' | sort | uniq -c
```

---

## F. Tools and Technologies

| Tool | Purpose | Category | Official Link |
|------|---------|----------|---------------|
| **pwntools** | CTF framework: tubes, ELF, ROP, cyclic, fmtstr, asm, disasm | Exploit Dev | https://docs.pwntools.com/ |
| **nmap / ncat** | Port scanning, service enumeration, banner grabbing, NSE scripts | Recon | https://nmap.org/ |
| **masscan** | Fastest port scanner (entire Internet in minutes) | Recon | https://github.com/robertdavidgraham/masscan |
| **ffuf / feroxbuster** | Fast web fuzzing (directories, params, vhosts) | Web Recon | https://github.com/ffuf/ffuf |
| **subfinder / amass** | Passive subdomain enumeration | OSINT | https://github.com/projectdiscovery/subfinder |
| **gau / waybackurls** | URL enumeration from archives | OSINT | https://github.com/lc/gau |
| **jq / yq / xq** | JSON/YAML/XML querying and transformation | Data Processing | https://stedolan.github.io/jq/ |
| **ripgrep (rg)** | Fast recursive grep (respects .gitignore) | Text Search | https://github.com/BurntSushi/ripgrep |
| **fd** | Fast find alternative (respects .gitignore) | File Search | https://github.com/sharkdp/fd |
| **fzf** | Fuzzy finder for files, history, processes | Interactive | https://github.com/junegunn/fzf |
| **tmux / screen** | Terminal multiplexer (persistent sessions) | Terminal | https://github.com/tmux/tmux |
| **vim / nvim** | Modal editor (ubiquitous on remote servers) | Editor | https://neovim.io/ |
| **htop / btop / glances** | Interactive process/system monitor | Monitoring | https://github.com/aristocratos/btop |
| **strace / ltrace** | System/library call tracer | Debugging | https://strace.io/ |
| **socat** | Multipurpose relay (bidirectional pipes, SSL, UNIX sockets) | Networking | http://www.dest-unreach.org/socat/ |
| **openssl** | TLS/SSL toolkit (s_client, enc, dgst, genrsa, pkcs12) | Crypto/Network | https://www.openssl.org/ |
| **curl / httpie** | HTTP client (httpie = human-friendly) | Networking | https://curl.se/ / https://httpie.io/ |
| **docker / podman** | Container runtime (isolated environments) | Environment | https://www.docker.com/ |
| **git** | Version control (essential for writeups, tooling) | VCS | https://git-scm.com/ |
| **gh (GitHub CLI)** | GitHub from terminal (issues, PRs, releases, repos) | VCS/OSINT | https://cli.github.com/ |
| **radare2 / r2pipe** | RE framework, scriptable, headless | Reverse Engineering | https://radare.org/ |
| **frida** | Dynamic instrumentation (hook functions, trace, modify) | Dynamic Analysis | https://frida.re/ |
| **z3 / angr** | Constraint solving, symbolic execution | Advanced RE/Pwn | https://github.com/Z3Prover/z3 / https://angr.io/ |

---

## G. Practical Learning Path

### Beginner Exercises
1. **OverTheWire: Bandit** — Levels 0-34 (Linux basics, commands, permissions, networking, Git)
2. **OverTheWire: Leviathan** — Levels 0-8 (binary interaction, ltrace, strace, debugging)
3. **Linux Journey** — https://linuxjourney.com/ (interactive tutorials)
4. **Command Line Basics (Codecademy/freeCodeCamp)** — Structured practice
5. **PicoCTF General Skills** — All beginner challenges
6. **HackerRank: Linux Shell** — Practice problems

### Intermediate Exercises
1. **OverTheWire: Natas** — Levels 0-30 (web basics, source review, injection, scripting)
2. **Cryptopals Sets 1-2** — Requires Python scripting for crypto implementations
3. **Bandit → Natas transition** — Write Python scripts to automate Bandit solutions
4. **CTFlearn / CTFtime "General" / "Misc" tag** — Medium difficulty
5. **Custom Automation Project:** Build a personal CTF toolkit repo with:
   - `recon.sh` (subdomains, ports, tech detection)
   - `decode.py` (recursive Base64/hex/URL/rot13/XOR)
   - `extract.py` (binwalk, foremost, strings, metadata)
   - `interact.py` (pwntools template for network services)
6. **Docker Practice:** Containerize 5 vulnerable apps (DVWA, bWAPP, WebGoat, Juice Shop, custom pwn)

### Advanced Exercises
1. **Tool Development:** Write a reusable tool (e.g., custom fuzzer, protocol client, binary analyzer)
2. **Frida Scripting:** Hook Android/iOS/desktop apps, trace crypto, bypass root detection
3. **Angr/Z3 Challenges:** Symbolic execution for path constraints (angr CTF challenges)
4. **Cloud Recon:** AWS/GCP/Azure enumeration with CLI tools (`awscli`, `gcloud`, `az`, `prowler`, `scoutsuite`)
5. **CI/CD for CTF:** GitHub Actions workflow that builds, tests, and runs exploit scripts on push
6. **Competition Practice:** Play 5+ CTFs focusing on speed of environment setup, tool switching, and documentation

---

## H. Common Challenge Patterns

| Pattern | Recognition | Approach |
|---------|-------------|----------|
| **Multi-layer Encoding** | `flag{...}` → Base64 → Hex → ROT13 → Base64 → ... | Write recursive decoder: try all decodings until printable/flag format |
| **Network Service Interaction** | `nc host port` shows menu/prompt | Manual interaction first → understand protocol → script with pwntools |
| **Hidden Data in Files** | Image/audio/video with appended/embedded data | `binwalk -e`, `foremost`, `strings`, `exiftool`, `zsteg`, `steghide` |
| **Large Data Processing** | 100MB+ log, PCAP, or binary | Streaming tools: `rg`, `awk`, `tshark -T fields`, `pyshark`, `pandas` (if memory allows) |
| **Custom Protocol** | Unknown TCP/UDP service, binary protocol | `nc -v`, capture with `tcpdump`, reverse engineer in Wireshark/Ghidra, implement client |
| **Time-based / Race Condition** | Flag appears briefly, or requires precise timing | `watch -n 0.1`, scripted loops with `sleep 0.01`, single-packet attack tools |
| **Environment Escape** | Restricted shell (rbash), container, jail | Enumerate: `env`, `sudo -l`, `capsh --print`, mounted devices, kernel version, SUID binaries |
| **QR Code / Barcode** | Image with QR/DataMatrix/Aztec code | `zbarimg`, `qrtools`, online decoder, `pyzbar` in Python |
| **Steganography (LSB)** | PNG/BMP with LSB data | `zsteg -a`, `stegsolve.jar`, `stegpy`, custom LSB extractor |
| **Archive Password / Corruption** | ZIP/7z/RAR with password or broken header | `fcrackzip`, `john`/`hashcat` (zip2john), `zip -F`, `7z r`, hex editor fix headers |

**Typical Mistakes:**
- Not reading the source code / challenge description carefully
- Running tools without understanding what they do (cargo-culting)
- Hardcoding values instead of calculating dynamically
- Not testing locally before attacking remote
- Poor error handling in scripts (crash on unexpected output)
- Ignoring `stderr` — often contains leaks/debug info
- Not using `tmux`/`screen` — lose session on network blip
- Re-inventing wheels instead of using `pwntools`, `jq`, `rg`, `ffuf`

---

## I. Skills and Competencies

After completing this category, a learner should demonstrate:

- **Linux Fluency:** Comfortable in any Linux shell, can diagnose system state quickly
- **Scripting Proficiency:** Write clean, robust Python/Bash scripts for automation and exploitation
- **Network Literacy:** Read PCAPs, interact with services, understand protocol fundamentals
- **Data Wrangling:** Transform, filter, query structured/unstructured data efficiently
- **Tool Mastery:** Know *which* tool for *which* job, and how to combine them in pipelines
- **Environment Management:** Reproducible setups with Docker, venv, dotfiles, version control
- **Documentation Habit:** Clear notes, reproducible commands, evidence preservation

---

## J. Further Reading

### Linux & CLI Mastery
- **The Linux Command Line** — William Shotts (free: http://linuxcommand.org/tlcl.php)
- **Linux Pocket Guide** — Daniel J. Barrett (O'Reilly)
- **Effective Shell** — https://effectiveshell.io/ (modern CLI techniques)
- **Julia Evans' Zines** — https://jvns.ca/zines/ (strace, networking, perf, debugging, comics)

### Scripting & Automation
- **Automate the Boring Stuff with Python** — Al Sweigart (free: https://automatetheboringstuff.com/)
- **Python Tricks** — Dan Bader
- **Fluent Python** — Luciano Ramalho (advanced)
- **pwntools Tutorials** — https://docs.pwntools.com/en/stable/tutorials.html

### Networking
- **Computer Networking: A Top-Down Approach** — Kurose & Ross (textbook)
- **TCP/IP Illustrated, Vol. 1** — Stevens & Fall (definitive reference)
- **HTTP: The Definitive Guide** — Gourley & Totty
- **Wireshark University** — https://www.wireshark.org/#tools (official training)

### OSINT & Recon
- **OSINT Framework** — https://osintframework.com/
- **Awesome OSINT** — https://github.com/jivoi/awesome-osint
- **The Art of Reconnaissance** — Various conference talks (BSides, DEF CON)

### Practice Platforms
- **OverTheWire** — https://overthewire.org/wargames/ (Bandit, Leviathan, Natas, Krypton)
- **PicoCTF** — https://picoctf.org/
- **HackerRank Linux Shell** — https://www.hackerrank.com/domains/shell
- **CmdChallenge** — https://cmdchallenge.com/
- **Linux Upskill Challenge** — https://linuxupskillchallenge.org/
- **CTFtime.org** — https://ctftime.org/ (search "misc" or "general")

### Reference Cheatsheets
- **DevHints** — https://devhints.io/ (Bash, Python, Docker, Git, tmux, jq, sed, awk, regex)
- **Cheatography** — https://cheatography.com/ (thousands of cheatsheets)
- **GTFOBins** — https://gtfobins.github.io/ (Unix binaries for privilege escalation)
- **LOLBAS** — https://lolbas-project.github.io/ (Windows equivalent)