---
title: "SVR-OT — Scenario"
weight: 40
chapter: false
description: "Student worksheet for Cold Storage Facility OT Lab (GMCC). Covers OSINT, Recon, Web Enum, LFI/SQLi, Credential Reuse, Setpoint Manipulation, and Modbus TCP."
---

# Participant Scenario — Cold Storage Facility OT Lab (Gulf Meridian Cold Chain LLC)

| Lab Information | Details |
| :--- | :--- |
| **OVA File** | `SVR-OT.ova` |
| **Download** | [Google Drive](https://drive.google.com/file/d/1ijcxdx62rm_2rzMnorkRlCXQHGddL_BJ/view?usp=sharing) |
| **Target OS** | Debian 12  |
| **Simulated Organization** | Gulf Meridian Cold Chain LLC (GMCC) — Fictional, Sultanate of Oman |
| **Participant Workstation** | Kali Linux / Attacker |
| **Difficulty Level** | Beginner – Intermediate |
| **Estimated Duration** | 2 – 3 Hours |
| **Evaluation Method** | Evidence-Based Structured Practical Assessment |
| **Network** | Bridged / Host-Only (target IP provided by instructor) |

> **Authorization & Safety**
>
> Testing is authorized only against the dedicated GMCC training VM (`SVR-OT.ova`). Scanning or testing other hosts, corporate networks, public IPs, or production OT/ICS equipment is prohibited. Do not create persistence mechanisms, modify OS accounts, delete logs, or attempt destructive payloads. Temperature changes in this lab are software simulations and are not connected to any physical cooling facilities.

---

## 1. Scenario Background

**Gulf Meridian Cold Chain LLC (GMCC)** is a fictional company operating cold storage and cold-chain logistics facilities in Oman, including corporate headquarters in **Muscat**, primary storage in **Sohar**, and a regional logistics hub in **Salalah**.

GMCC's OT environment includes a **Danfoss AK-SM 800 series** refrigeration controller emulator (running on a hidden HTTP port) exposing a web HMI, Modbus/TCP on port 502, and a corporate web presence on port 80. Recent threat intelligence suggests exposed industrial controllers in the region are being actively enumerated.

You are engaged as an OT security assessor to evaluate the GMCC staging environment. Your objective is to progress from **OSINT & passive reconnaissance** through **web enumeration**, **credential reuse**, **LFI/SQLi**, **Modbus register enumeration**, to **setpoint manipulation** on the Danfoss emulator — documenting evidence at each stage.

---

## 2. Scope & Rules of Engagement

| In Scope | Out of Scope |
|----------|--------------|
| `SVR-OT.ova` VM only | Host hypervisor, management network, other VMs |
| Ports 80, 502, hidden HTTP port (e.g., 8082) | Physical facilities, production systems |
| Web app, Modbus/TCP, file shares | Denial of Service, fuzzing beyond scope |
| Credential reuse across services | Password spraying, large wordlists |

**Safety:** No destructive actions. Temperature setpoint changes are simulated. Modbus writes are logged but do not affect physical hardware.

---

## 3. Lab Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    GMCC Staging Network                     │
│  ┌──────────────┐         ┌─────────────────────────────┐   │
│  │  Attacker    │◄───────►│  Target: SVR-OT (Debian 12) │   │
│  │  Workstation │ Bridged │  • Port 80: Corporate Site  │   │
│  │  (Kali)      │         │  • Port 502: Modbus/TCP     │   │
│  └──────────────┘         │  • Port 8082: Danfoss HMI   │   │
│                           │  • SMB/NFS shares (optional)│   │
│                           └─────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Phase 1 — OSINT & Passive Reconnaissance (Evidence: Screenshots + Notes)

**Objective:** Gather intelligence on GMCC and Danfoss AK-SM 800 without active scanning.

### Tasks:
1. **Corporate footprinting:** Search for GMCC, Danfoss AK-SM 800, default credentials, known CVEs.
2. **Certificate transparency / Shodan / Censys:** Identify exposed Danfoss controllers in Oman/GCC region.
3. **Document:** Default credentials, CVE-2023-25914, CVE-2023-25915, CVE-2025-41450.

### Deliverables:
- Screenshot of search results (Shodan/Censys/Google dorks)
- List of 3+ relevant CVEs with CVE IDs and severity
- Notes on default Danfoss credentials (vendor docs)

---

## 5. Phase 2 — Network & Service Enumeration (Evidence: Nmap Output)

**Objective:** Map attack surface of target VM.

### Tasks:
```bash
# Full port scan
nmap -p- -sS -T4 <TARGET_IP> -oN nmap_full.txt

# Service version detection on discovered ports
nmap -sC -sV -p 80,502,8082 <TARGET_IP> -oN nmap_services.txt
```

### Expected Services:
| Port | Service | Notes |
|------|---------|-------|
| 80 | HTTP (Apache/nginx) | Corporate decoy site |
| 502 | Modbus/TCP | Danfoss emulator PLC |
| 8082 | HTTP (hidden) | Danfoss AK-SM 800 Web HMI |

### Deliverables:
- `nmap_full.txt` and `nmap_services.txt`
- Screenshot of open ports table
- Identify hidden port (not 80, 502)

---

## 6. Phase 3 — Web Enumeration & Vulnerability Discovery (Evidence: Screenshots + Burp Logs)

**Objective:** Analyze web applications on port 80 and hidden port 8082.

### 6.1 Corporate Site (Port 80)
- Crawl site: `ffuf -u http://<TARGET_IP>/FUZZ -w /usr/share/wordlists/dirb/common.txt`
- Check for: Git exposure, backup files, admin panels, phpinfo
- **Flag 1 location:** `http://<TARGET_IP>/flag_corporate.txt` (or similar)

### 6.2 Danfoss HMI (Port 8082)
- Access `http://<TARGET_IP>:8082/`
- **Default login:** `admin` / `danfoss` (or vendor default)
- Enumerate HMI pages: alarm logs, setpoints, compressor status, user management
- Test for:
  - **LFI** on file upload / log viewer parameters
  - **SQLi** on alarm search / user lookup
  - **Credential reuse** from Phase 1 OSINT

### Deliverables:
- Screenshots of HMI dashboard, alarm page, setpoint page
- Burp Suite project file or exported requests for LFI/SQLi tests
- Identified parameter names vulnerable to LFI/SQLi

---

## 7. Phase 4 — Credential Reuse & Lateral Access (Evidence: SSH Session Log)

**Objective:** Validate credential reuse across services.

### Tasks:
1. If Danfoss HMI yields credentials (e.g., `svc_danfoss` / `password123`), test SSH:
   ```bash
   ssh svc_danfoss@<TARGET_IP>
   ```
2. Check SMB/NFS shares if enumerated:
   ```bash
   smbclient -L //<TARGET_IP> -N
   ```
3. **Flag 2 location:** User home directory or `/opt/danfoss/flag.txt`

### Deliverables:
- SSH session transcript showing successful login
- Screenshot of flag file contents

---

## 8. Phase 5 — Modbus/TCP Enumeration (Evidence: Modbus Register Dump)

**Objective:** Interrogate Danfoss emulator via Modbus/TCP (port 502).

### Tools:
- `modbus-cli` (Python), `mbpoll`, or `pymodbus` scripts

### Key Registers (Danfoss AK-SM 800 typical mapping):
| Register | Type | Description | Typical Range |
|----------|------|-------------|---------------|
| 0x0001 | Holding | Cold Room 1 Setpoint (°C × 10) | -400 to 200 |
| 0x0002 | Holding | Cold Room 2 Setpoint (°C × 10) | -400 to 200 |
| 0x0010 | Input | Cold Room 1 Actual Temp (°C × 10) | — |
| 0x0011 | Input | Cold Room 2 Actual Temp (°C × 10) | — |
| 0x0100 | Coil | Compressor 1 Run Status | 0/1 |
| 0x0101 | Coil | Compressor 2 Run Status | 0/1 |
| 0x0200 | Holding | Defrost Interval (minutes) | 60–720 |

### Tasks:
```bash
# Read all holding registers
mbpoll -m tcp -r 1 -c 500 <TARGET_IP> -p 502

# Read input registers (actual temps)
mbpoll -m tcp -r 1 -c 20 -t 4:input <TARGET_IP> -p 502
```

### Deliverables:
- Full register dump (CSV or text)
- Screenshot of `mbpoll` output showing setpoints and actual temps
- **Flag 3 location:** Register 0x0500 (custom flag register) or similar

---

## 9. Phase 6 — Setpoint Manipulation (Evidence: Before/After Register Values + HMI Screenshot)

**Objective:** Demonstrate unauthorized Modbus write to change temperature setpoint.

### Tasks:
1. **Read current setpoint** (Register 0x0001):
   ```bash
   mbpoll -m tcp -r 1 -c 1 <TARGET_IP> -p 502
   ```
2. **Write new setpoint** (e.g., change from -18°C to 5°C → value 50):
   ```bash
   mbpoll -m tcp -r 1 -c 1 <TARGET_IP> -p 502 50
   ```
3. **Verify change** on HMI (port 8082) and via Modbus read
4. **Restore original setpoint** after evidence capture

### Deliverables:
- Before/after register values (screenshot or log)
- HMI screenshot showing changed setpoint
- **Flag 4 location:** Written to register 0x0501 on successful write or `/tmp/modbus_flag.txt`

---

## 10. Phase 7 — Web Exploitation Chain (LFI → SQLi → Flag) (Evidence: Exploit Script + Flag)

**Objective:** Chain LFI and SQLi on Danfoss HMI to extract final flag.

### Typical Chain:
1. **LFI** on log viewer: `http://<TARGET_IP>:8082/view_log.php?file=../../etc/passwd`
2. **SQLi** on alarm search: `http://<TARGET_IP>:8082/alarms.php?id=1 UNION SELECT flag FROM flags--`
3. **Flag 5 location:** Database `flags` table or `/root/ot_flag.txt`

### Deliverables:
- Step-by-step exploit reproduction (commands or Python script)
- Screenshot of flag retrieval
- Brief remediation notes for each vuln

---

## 11. Completion Checklist

| Phase | Task | Evidence Captured |
|-------|------|-------------------|
| 1 | OSINT: GMCC + Danfoss CVEs + defaults | Screenshots, CVE list |
| 2 | Nmap full + service scan | `nmap_full.txt`, `nmap_services.txt` |
| 3 | Web enum: Corp site + Danfoss HMI | Screenshots, Burp logs, LFI/SQLi params |
| 4 | Credential reuse → SSH/SMB | SSH transcript, Flag 2 |
| 5 | Modbus register enumeration | Full register dump, Flag 3 |
| 6 | Setpoint manipulation (write) | Before/after values, HMI screenshot, Flag 4 |
| 7 | LFI + SQLi chain → Flag 5 | Exploit script, flag screenshot |

---

## 12. Report Template

### A. Executive Summary
(2–3 paragraphs: scope, findings, risk rating)

### B. Technical Findings Table
| ID | Phase | Vulnerability | Evidence | Impact | Recommendation |
|----|-------|---------------|----------|--------|----------------|
| F-01 | 1 | Exposed Danfoss default creds | OSINT screenshots | High | Change defaults, disable web HMI if unused |
| F-02 | 3 | LFI on HMI log viewer | Burp request/response | High | Input validation, path canonicalization |
| F-03 | 3 | SQLi on alarm search | Burp request/response | Critical | Prepared statements, WAF |
| F-04 | 5 | Unauthenticated Modbus writes | `mbpoll` logs | Critical | Modbus/TCP auth, network segmentation |
| F-05 | 6 | Setpoint manipulation | Before/after registers | High (safety) | Write protection, PLC config hardening |

### C. Risk Discussion
1. Why does IT/OT convergence increase risk in cold-chain logistics?
2. How does Modbus/TCP lack of authentication enable safety-critical attacks?
3. What network segmentation would mitigate Phases 5–6?
4. How do vendor default credentials persist in OT environments?

---

*End of Scenario — Good luck, Assessor.*
