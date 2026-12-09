---
title: "OrchidLabs CTF — Scenario"
weight: 30
chapter: false
description: "Student worksheet for OrchidLabs CTF Academy. 10 challenges across Web, Crypto, Forensics, General Skills, and Reverse Engineering."
---

# Lab Scenario — OrchidLabs CTF Academy 

**Level:** Beginner – Intermediate  
**Estimated Duration:** 2 – 3 hours (10 Challenges)  
**Target VM:** `OrchidLabs-CTF` (Debian 13 Trixie)  

---

## 1. Scenario Background

Welcome to **OrchidLabs CTF Academy**, a Jeopardy-style Capture The Flag (CTF) training environment. You are a junior security analyst tasked with solving a series of cross-domain challenges — ranging from web application security, basic cryptography, digital forensics, Linux & network administration skills, to ELF binary reverse engineering.

Each challenge runs as an independent service on its own port, and all progress and flag submissions are tracked through the **OrchidLabs CTF Portal**.

---

## 2. Environment & Access Information

| Item | Details |
|------|---------|
| **OVA File** | `OrchidLabs-CTF.ova` |
| **Download** | [Google Drive](https://drive.google.com/file/d/1RSZ7QMBsGCC82a2ZGS-E7xEtnvFyqdxA/view?usp=sharing) |
| **Target VM** | `OrchidLabs-CTF` (Debian 13 Trixie) |
| **Network** | Bridged / Host-Only (target IP provided by instructor) |
| **CTF Portal** | `http://<TARGET_IP>:8080` (OrchidLabs CTFd instance) |
| **Flag Format** | `ORCHID{...}` and `FLAG{...}` (per challenge spec) |

---

## 3. Challenge Categories & Points

| # | Category | Challenge | Points | Port / Service |
|---|----------|-----------|--------|----------------|
| 1 | Web | SQL Injection Login Bypass | 50 | 8001 |
| 2 | Web | IDOR — User Profile Access | 100 | 8002 |
| 3 | Crypto | Caesar Cipher Decryption | 50 | 8003 |
| 4 | Crypto | XOR Key Recovery | 100 | 8004 |
| 5 | Forensics | PCAP Analysis — Credentials | 75 | 8005 |
| 6 | Forensics | Hidden File Recovery | 100 | 8006 |
| 7 | General Skills | Linux Privilege Enumeration | 75 | 8007 (SSH) |
| 8 | General Skills | Network Service Enumeration | 100 | 8008 |
| 9 | Reverse Eng. | ELF Binary — String Analysis | 150 | 8009 |
| 10 | Reverse Eng. | Serial Key Validation | 250 | 8010 |

**Total: 1,050 Points**

---

## 4. Getting Started

### 3.1 Import & Boot
```bash
# Import OVA into VirtualBox (Bridged or Host-Only adapter)
# Start VM and note IP address:
ip -br a
```

### 3.2 Verify Connectivity
```bash
ping -c 3 <TARGET_IP>
curl -I http://<TARGET_IP>:8080/
```

### 3.3 Register on CTF Portal
1. Open `http://<TARGET_IP>:8080` in browser
2. Register an account (use your name/alias)
3. Challenges unlock progressively — solve in any order

### 3.4 Port Mapping
```bash
nmap -sV -p 8001-8010 <TARGET_IP>
```

---

## 5. Challenge Hints

| # | Challenge | Hint |
|---|-----------|------|
| 1 | SQLi Login Bypass | Classic `' OR 1=1 --` payload on login form |
| 2 | IDOR Profile | After login, check URL parameter `user_id=` or `id=` |
| 3 | Caesar Cipher | Brute-force ROT shift (1-25) on ciphertext |
| 4 | XOR Key Recovery | Known plaintext prefix `ORCHID{` — recover key via XOR |
| 5 | PCAP Credentials | Filter `http` or `ftp` in Wireshark; follow TCP stream |
| 6 | Hidden File | Check `ls -la` and `file` command output on downloaded artifact |
| 7 | Linux PrivEsc | Run `sudo -l`, check SUID binaries, `linpeas.sh` |
| 8 | Network Enum | `nmap -sC -sV`, check banner grabs on open ports |
| 9 | ELF Strings | `strings binary | grep -i flag` or `ORCHID{` |
| 10 | Serial Checker | Reverse `check_serial` function in Ghidra/IDA; analyze checksum |

---

## 6. Recommended Toolkit

| Category | Tools |
|----------|-------|
| Web | Browser DevTools, `curl`, Burp Suite, `ffuf`, `sqlmap` |
| Crypto | Python 3, CyberChef, `xortool`, `featherduster` |
| Forensics | `tshark`/Wireshark, `binwalk`, `xxd`, `foremost`, `exiftool` |
| Linux/Network | `nmap`, `linpeas.sh`, `pspy`, `ssh`, `netcat` |
| Reverse Eng. | Ghidra, `radare2`, `objdump`, `ltrace`, `strace`, `gdb` |

---

## 7. Completion Checklist

- [ ] 1 — SQL Injection Login Bypass (50 pts)
- [ ] 2 — IDOR User Profile Access (100 pts)
- [ ] 3 — Caesar Cipher Decryption (50 pts)
- [ ] 4 — XOR Key Recovery (100 pts)
- [ ] 5 — PCAP Credentials (75 pts)
- [ ] 6 — Hidden File Recovery (100 pts)
- [ ] 7 — Linux Privilege Enumeration (75 pts)
- [ ] 8 — Network Service Enumeration (100 pts)
- [ ] 9 — ELF String Analysis (150 pts)
- [ ] 10 — Serial Key Validation (250 pts)

---

## 8. Rules of Engagement

1. Testing authorized only against `OrchidLabs-CTF.ova` within lab network.
2. DoS/DDoS, aggressive brute-force, and flag sharing are prohibited.
3. Do not modify or delete challenge files, flags, or portal data.
4. Document methodology and flags for final report.
5. VM snapshot reset between batches — no persistence.
