---
title: "CTF Bank — Scenario"
weight: 10
chapter: false
description: "Student worksheet for CTF Bank Nasional Digital lab. Covers FTP anonymous, SMB guest share, IDOR, SQLi, and sudo privilege escalation."
---

# Participant Scenario — CTF Bank Nasional Digital (BNK Digital)

| Lab Information | Details |
| :--- | :--- |
| **OVA File** | `CTF_Bank.ova` |
| **Download** | [Google Drive](https://drive.google.com/file/d/1qumrzWdLxQRC410pXki1j6cgymQ0g_ln/view?usp=sharing) |
| **Target OS** | DietPi |
| **Difficulty Level** | Beginner – Intermediate |
| **Estimated Duration** | 90 – 120 Minutes |
| **Flag Format** | `FLAG{...}` (5 Flags Total) |
| **Network** | Bridged / Host-Only (IP provided by instructor) |

---

## 1. Scenario Background

Welcome to the **Bank Nasional Digital (BNK Digital)** security audit simulation.

The fictional financial institution **BNK Digital** is preparing to launch its web banking application and internal file-sharing infrastructure. Before the system enters production, you—as part of the *Security Assessment* team—have been tasked with conducting a structured security evaluation to uncover service configuration weaknesses, web application logic flaws, and operating system privilege misconfigurations.

To simulate an *insider threat* scenario and a *gray-box assessment*, the bank has provided initial low-privilege credentials.

---

## 2. Starting Credentials

Use the following official lab credentials as your evaluation starting point:

| Service | Username / User ID | Password |
| :--- | :--- | :--- |
| **Customer Web Portal (HTTP)** | `BND02` | `pwd02` |
| **System Access (SSH)** | `pisang` | `rebus` |

---

## 3. Service Scope

BNK Digital's IT team has informed you that the target server runs the following core services:

| Port | Protocol / Service | Description |
| :---: | :--- | :--- |
| **21** | FTP (`vsftpd`) | Network file transfer service |
| **22** | SSH (`OpenSSH`) | Remote terminal access |
| **80** | HTTP (`Apache2` + PHP) | BNK Digital Customer Web Portal Application |
| **139 / 445** | SMB / Samba | Network folder sharing service |

---

## 4. Objectives

Collect all **5 Flags** in the `FLAG{...}` format as proof of validated security findings:

- [ ] **Flag 1 (Network — FTP):** Evaluate access controls on the FTP service to discover sensitive files exposed to the public.
- [ ] **Flag 2 (Network — SMB):** Enumerate Samba file-sharing directories to find files accessible without authentication.
- [ ] **Flag 3 (Web — Access Control / IDOR):** Log in to the web portal using the `BND02` credentials, then evaluate how the application authorizes access to customer account data via URL parameters.
- [ ] **Flag 4 (Web — Input Validation / SQL):** Evaluate input validation on the web portal authentication page to determine whether administrative account authentication can be bypassed.
- [ ] **Flag 5 (System — Privilege Audit):** Log in via SSH as the `pisang` user, audit `sudo` permission configurations, and evaluate potential privilege escalation to `root` to read the proof file at `/root/root.txt`.

---

## 5. Participant Workflow Guide

1. **Phase 1 — Network Enumeration:**
   - Verify connectivity to `<TARGET_IP>` using `ping`.
   - Perform service and version scanning with `nmap -sC -sV <TARGET_IP>`.
   - Inspect file-sharing services on port 21 (FTP) and ports 139/445 (SMB).
2. **Phase 2 — Web Application Evaluation:**
   - Open `http://<TARGET_IP>/` in your browser.
   - Log in as `BND02` / `pwd02`, observe the URL structure on the dashboard page, and test access controls against other account objects.
   - Test the resilience of input validation mechanisms on the main login form.
3. **Phase 3 — System Privilege Audit:**
   - Connect to the server via `ssh pisang@<TARGET_IP>`.
   - Inspect local privileges (`id`, `sudo -l`) and analyze overly permissive `sudoers` configurations.
4. **Phase 4 — Documenting Findings:**
   - Record each discovered flag along with reproduction steps and remediation recommendations.

---

## 6. Rules of Engagement

1. Testing is authorized only against the `CTF_Bank.ova` target VM on the lab network.
2. **DoS/DDoS attacks are prohibited**, as is excessive traffic that degrades service stability.
3. **Password brute-forcing using large wordlists is not necessary**; all vulnerabilities can be validated through enumeration and logic analysis.
4. Do not delete or modify flag files so the lab remains usable.
5. Prepare brief notes covering the risk impact and mitigation steps for each finding.
