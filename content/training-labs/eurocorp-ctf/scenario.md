---
title: "EuroCorp CTF — Scenario"
weight: 20
chapter: false
description: "Student worksheet for EuroCorp CTF Challenge. 15 challenges across Web, Crypto, Forensics, and Reverse Engineering categories."
---

# Participant Scenario — EuroCorp CTF Challenge

| Lab Information | Details |
| :--- | :--- |
| **OVA File** | `EuroCorp-CTF.ova` |
| **Download** | [Google Drive](https://drive.google.com/file/d/18e4eydaYT0DdGqSJBZvt77ozv-XB10s9/view?usp=sharing) |
| **Target OS** | Debian 12 |
| **Difficulty Level** | Beginner – Advanced |
| **Categories** | Web (5), Cryptography (3), Digital Forensics (3), Reverse Engineering & Analysis (4) |
| **Estimated Duration** | 3 – 4 Hours |
| **Flag Format** | `FLAGLABS{...}` (15 Flags Total) |
| **Network** | Bridged / Host-Only (IP provided by instructor) |

---

## 1. Scenario Background

**EuroCorp Industrial Systems GmbH** is a fictional multinational corporation specializing in Industrial Control Systems (ICS), SCADA networks, and Hardware Security Modules (HSM) for critical infrastructure.

Based on recent threat intelligence, suspicious activity has been detected within EuroCorp's internal staging network. As a security analyst on the Incident Response & Security Assessment team, you have been granted authorized access to the EuroCorp staging server to:

1. Audit security vulnerabilities in EuroCorp's internal web applications.
2. Recover encrypted communications, license keys, and cryptographic artifacts.
3. Analyze forensic evidence (employee photos, server files, PCAP network captures, and audit logs).
4. Analyze encoding formats, bootloader firmware, and serial number validation algorithms.

Each service you successfully analyze will yield one unique **flag** in the following format:

```text
FLAGLABS{...}
```

Collect all **15 flags** and document your testing methodology to complete the assessment report.

---

## 2. Target Services

The EuroCorp staging environment runs **15 services** on a single target host (`<TARGET_IP>`, IP address assigned via DHCP and provided by the instructor). Perform port enumeration to map each service's port.

| No | Service Name | Protocol | Category | Brief Description |
| :---: | :--- | :---: | :--- | :--- |
| 01 | **Employee Portal** | HTTP | Web | Internal employee search directory |
| 02 | **Timesheet Approval** | HTTP | Web | Timesheet approval system |
| 03 | **VPN Gateway Login** | HTTP | Web | Remote VPN access authentication portal |
| 04 | **Partner API Gateway** | HTTP | Web | Token-based third-party integration gateway |
| 05 | **SSO Token Service** | HTTP | Web | Single Sign-On token generation service |
| 06 | **Internal Memo** | HTTP | Cryptography | Encrypted internal memo archive |
| 07 | **License Key Generator** | HTTP | Cryptography | Product license key management and listing |
| 08 | **HSM Key Ceremony** | Raw TCP | Cryptography | Hardware Security Module service via TCP (`nc`/`telnet`) |
| 09 | **HR Photo Archive** | HTTP | Forensics | HR employee photo repository |
| 10 | **File Server** | HTTP | Forensics | Corporate document storage |
| 11 | **Network Capture** | HTTP | Forensics | Network packet capture (`.pcap`) analysis platform |
| 12 | **Log Aggregator** | HTTP | Analysis / Reversing | Centralized log search interface |
| 13 | **Encoding Converter** | HTTP | Analysis / Reversing | Multi-layer encoding conversion utility |
| 14 | **Firmware Unlock** | HTTP | Reversing | Firmware image distribution & analysis service |
| 15 | **Serial Checker** | HTTP | Reversing | License serial number validation service |

---

## 3. Getting Started

### 3.1 Connectivity Verification
```bash
ping -c 3 <TARGET_IP>
curl -I http://<TARGET_IP>/
```

### 3.2 Port & Service Enumeration
Scan all active ports to map the 15 target services:
```bash
nmap -sV -p 8000-8015 <TARGET_IP>
```

### 3.3 Accessing Non-HTTP Services
One of the services (HSM Key Ceremony) runs over raw TCP. Use `nc` (*netcat*):
```bash
nc <TARGET_IP> <HSM_PORT>
```

---

## 4. Challenge Hints

| No | Challenge | Evaluation Focus |
| :---: | :--- | :--- |
| 01 | Employee Portal | Inspect how the search function processes user input. |
| 02 | Timesheet Approval | Evaluate whether a regular user can access or approve records belonging to other users. |
| 03 | VPN Gateway Login | Examine the security of the authentication process on the login form. |
| 04 | Partner API Gateway | Inspect the JWT authentication token (algorithm and secret key strength). |
| 05 | SSO Token Service | Observe the pattern of generated tokens; check whether they depend on server time. |
| 06 | Internal Memo | Recognize a classic substitution cipher using a fixed alphabet shift. |
| 07 | License Key Generator | Multiple ciphertexts reuse the same key with a known plaintext prefix. |
| 08 | HSM Key Ceremony | Analyze the RSA parameters provided by the service, including one of its prime factors. |
| 09 | HR Photo Archive | Inspect the EXIF metadata embedded in the employee image file. |
| 10 | File Server | Do not trust file extensions—check the *magic bytes* (binary headers) of each file. |
| 11 | Network Capture | Inspect plaintext protocols and custom HTTP headers inside the PCAP file. |
| 12 | Log Aggregator | Search for `FLAG_PART` fragments in the HSM audit log file. |
| 13 | Encoding Converter | The data is encoded in multiple layers; use the *Auto-Decode* feature or decode step by step. |
| 14 | Firmware Unlock | Download `firmware.bin` and `firmware_patched.bin`, then compare their structure and differences. |
| 15 | Serial Checker | Analyze the checksum algorithm in the `EURO-YYYY-CHECKSUM-SEQ` serial number format. |

---

## 5. Recommended Toolkit

| Category | Tools |
| :--- | :--- |
| **Web** | Browser DevTools, `curl`, Burp Suite / Caido, `ffuf`, Python |
| **Cryptography** | Python 3, CyberChef, `tr` |
| **Forensics** | `exiftool`, `file`, `xxd`, `strings`, `unzip`, `tshark` / Wireshark |
| **Reverse Engineering** | `objdump`, `xxd`, `diff`, Ghidra / `radare2`, Python 3 |
| **General** | `nmap`, `nc` (netcat), `grep`, `jq`, `base64` |

---

## 6. Completion Checklist

- [ ] 01 — Employee Portal
- [ ] 02 — Timesheet Approval
- [ ] 03 — VPN Gateway Login
- [ ] 04 — Partner API Gateway
- [ ] 05 — SSO Token Service
- [ ] 06 — Internal Memo
- [ ] 07 — License Key Generator
- [ ] 08 — HSM Key Ceremony
- [ ] 09 — HR Photo Archive
- [ ] 10 — File Server
- [ ] 11 — Network Capture
- [ ] 12 — Log Aggregator
- [ ] 13 — Encoding Converter
- [ ] 14 — Firmware Unlock
- [ ] 15 — Serial Checker

---

## 7. Rules of Engagement

1. Testing must only be conducted against the **EuroCorp CTF** target server within the lab network.
2. Denial of Service (DoS) attacks or aggressive brute-forcing that degrades service availability are strictly prohibited.
3. All flags are static; work systematically without rushing.
4. If any port becomes unresponsive, notify the instructor so the corresponding `systemd` service can be restarted.
5. Document each testing step and remediation recommendation for the final report.
