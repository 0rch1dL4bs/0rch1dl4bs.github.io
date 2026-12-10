---
title: "Cybersecurity"
weight: 20
icon: "shield-halved"
description: "Comprehensive cybersecurity documentation organized by team function: Fundamentals, Red Team, Blue Team, Purple Team, and Security Distros. Covers theory, tooling, methodologies, and hands-on practices."
---

Learn. Practice. Investigate. Defend.

Welcome to the OrchidLabs Cybersecurity knowledge base — structured by **team function** to support specialized learning paths while maintaining a shared theoretical foundation.

---

## Section Overview

```
┌────────────────────────────────────────────────────────────────────────────────┐
│                    CYBERSECURITY KNOWLEDGE MAP                                 │
├────────────────────────────────────────────────────────────────────────────────┤
│                                                                                │
│   FUNDAMENTALS (Shared Theory)                                                 │
│   ├─ CIA Triad, Threat Modeling, Risk Management                               │
│   ├─ Security Architecture, Cryptography Basics                                │
│   └─ MITRE ATT&CK, NIST CSF, ISO 27001                                         │
│          │                                                                     │
│          ▼                                                                     │
│   ┌───────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐ │
│   │  RED TEAM     │  │  BLUE TEAM  │  │ PURPLE TEAM │  │     DISTROS         │ │
│   │ (Offense)     │  │ (Defense)   │  │(Validation) │  │   (Platforms)       │ │
│   ├───────────────┤  ├─────────────┤  ├─────────────┤  ├─────────────────────┤ │
│   │ C2 Frameworks │  │ SIEM/EDR/NDR│  │ ATT&CK      │  │ Kali, Parrot,       │ │
│   │ Initial Access│  │ Detection   │  │ Validation  │  │ BlackArch           │ │
│   │ Post-Exploit  │  │ Engineering │  │ Purple      │  │ CAINE, REMnux,      │ │
│   │ Evasion       │  │ Threat Hunt │  │ Exercises   │  │ FLARE, Commando     │ │
│   │ Infrastructure│  │ IR/DFIR     │  │ Continuous  │  │ Security Onion,     │ │
│   │ Tool Dev      │  │ SOC Ops     │  │ Purple Team │  │ DetectionLab        │ │
│   └───────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘ │
│                                                                                │
└────────────────────────────────────────────────────────────────────────────────┘
```

---

## Start Here: Fundamentals

Before specializing, understand the core concepts that apply to **all** roles:

| Topic | Description | Start With |
|-------|-------------|------------|
| **[CIA Triad →](/cybersecurity/fundamentals/cia-triad/)** | Confidentiality, Integrity, Availability — the foundation | Required |
| **[Threat Modeling →](/cybersecurity/fundamentals/threat-modeling/)** | STRIDE, PASTA, Attack Trees — systematic risk identification | Required |
| **[Risk Management →](/cybersecurity/fundamentals/risk-management/)** | Risk equation, NIST RMF, FAIR, ISO 27005 | Required |
| **[Security Architecture →](/cybersecurity/fundamentals/architecture/)** | Defense in Depth, Zero Trust, Least Privilege | Required |
| **[Cryptography →](/cybersecurity/fundamentals/cryptography/)** | Symmetric/Asymmetric, PKI, Key Management, TLS | Required |

---

## Specialized Tracks

### 🔴 Red Team — Adversary Emulation
**Goal**: Simulate real-world threat actors to test detection and response.

| Content | Description |
|---------|-------------|
| **[Tools & Frameworks →](/cybersecurity/red-team/tools/)** | C2 (Sliver, Havoc, Cobalt Strike), Recon, Initial Access, Post-Exploit, Evasion |
| **[Methodologies →](/cybersecurity/red-team/methodologies/)** | ATT&CK-based emulation, TIBER-EU, CBEST, custom scenarios |
| **[Infrastructure →](/cybersecurity/red-team/infrastructure/)** | Redirectors, domain fronting, OpSec, automation |
| **[Tool Development →](/cybersecurity/red-team/development/)** | BOFs, custom implants, evasion techniques, cross-compilation |
| **[Reporting →](/cybersecurity/red-team/reporting/)** | ATT&CK mapping, detection gaps, executive summaries |

**Start with**: [Red Team Index →](/cybersecurity/red-team/) → [Tools →](/cybersecurity/red-team/tools/)

---

### 🔵 Blue Team — Defensive Operations
**Goal**: Detect, investigate, and respond to threats in production environments.

| Content | Description |
|---------|-------------|
| **[Tools & Platforms →](/cybersecurity/blue-team/tools/)** | SIEM, EDR, NDR, TIP, Vuln Mgmt, SOAR, DFIR tooling |
| **[Detection Engineering →](/cybersecurity/blue-team/detection-engineering/)** | Sigma rules, CI/CD pipeline, unit testing, coverage mapping, tuning |
| **[Threat Hunting →](/cybersecurity/blue-team/threat-hunting/)** | PEAK framework, hypothesis-driven hunting, Jupyter notebooks |
| **[Incident Response →](/cybersecurity/blue-team/incident-response/)** | NIST 800-61, playbooks, forensics, communications |
| **[SOC Operations →](/cybersecurity/blue-team/soc-operations/)** | Tiered model, shift schedules, metrics, automation |

**Start with**: [Blue Team Index →](/cybersecurity/blue-team/) → [Tools →](/cybersecurity/blue-team/tools/)

---

### 🟣 Purple Team — Collaborative Validation
**Goal**: Red and Blue work together to validate detections and close gaps.

| Content | Description |
|---------|-------------|
| **[Methodology →](/cybersecurity/purple-team/)** | ATT&CK-based validation, TIBER-EU, continuous automated purple teaming |
| **[Exercise Framework →](/cybersecurity/purple-team/#purple-team-exercise-framework)** | Planning, execution, analysis, remediation templates |
| **[Validation Techniques →](/cybersecurity/purple-team/#detection-validation-techniques)** | Atomic Red Team, Caldera, Stratus, custom scripts |
| **[Continuous Purple Teaming →](/cybersecurity/purple-team/#continuous-purple-teaming-cptp)** | CI/CD integration, automated validation gates |
| **[Metrics →](/cybersecurity/purple-team/#purple-team-metrics)** | Detection rate, coverage improvement, MTTR |

**Start with**: [Purple Team Index →](/cybersecurity/purple-team/)

---

### 💻 Security Distros — Specialized Platforms
**Goal**: Pre-configured environments for specific security domains.

| Distribution | Base | Best For |
|--------------|------|----------|
| **[Kali Linux →](/cybersecurity/distros/#kali-linux-the-standard)** | Debian | General pentest, red team |
| **[Parrot OS →](/cybersecurity/distros/#parrot-os-lightweight-alternative)** | Debian | Lightweight, privacy, development |
| **[BlackArch →](/cybersecurity/distros/#blackarch-arch-based-massive-repo)** | Arch | Maximum tool variety |
| **[CAINE →](/cybersecurity/distros/#caine-computer-aided-investigative-environment)** | Ubuntu | DFIR, forensics |
| **[REMnux →](/cybersecurity/distros/#remnux-malware-analysis)** | Ubuntu | Malware analysis |
| **[FLARE VM →](/cybersecurity/distros/#flare-vm-windows-malware-analysis)** | Windows | Windows malware analysis |
| **[Commando VM →](/cybersecurity/distros/#commando-vm-active-directory--windows-pentest)** | Windows | AD pentest, Windows red team |
| **[Security Onion →](/cybersecurity/distros/#security-onion-enterprise-nsm-soc)** | Ubuntu | NSM, SOC, IDS |
| **[DetectionLab →](/cybersecurity/distros/#detectionlab-ad--attack-simulation)** | IaC | Detection engineering, AD lab |

**Start with**: [Distros Index →](/cybersecurity/distros/) → [Choosing the Right Distro →](/cybersecurity/distros/#choosing-the-right-distro)

---

## Learning Paths by Role

### Aspiring Red Teamer
```
1. Fundamentals: CIA, Threat Modeling, Architecture, Crypto
2. Networking: TCP/IP, DNS, HTTP, Kerberos, LDAP, SMB
3. Windows/Linux Internals: Processes, Memory, Registry, Filesystems
4. Scripting: PowerShell, Python, Go, C#, Bash
5. AD Security: Kerberos, Delegation, GPO, Trusts, Azure AD
6. Red Team Tools: Sliver/Havoc, Impacket, BloodHound, Nuclei
7. C2 Operations: Infrastructure, OpSec, Malleable Profiles
8. Evasion: AV/EDR bypass, AMSI/ETW, direct syscalls
9. Practice: HTB Pro Labs, TryHackMe Red Teaming, RangeForce
10. Certs: CRTO, OSEP, CRTP, eCPTX
```

### Aspiring Blue Teamer
```
1. Fundamentals: CIA, Threat Modeling, Risk Mgmt, Architecture
2. Networking: TCP/IP, DNS, HTTP, TLS, Zeek, Suricata
3. OS Internals: Windows Event Logs, Sysmon, Linux Auditd
4. Scripting: KQL, SPL, Python, PowerShell, Sigma
5. SIEM/EDR: Splunk/Elastic/Sentinel, Defender/CrowdStrike
6. Detection: Sigma rules, ATT&CK mapping, unit tests, CI/CD
7. Hunting: PEAK framework, hypotheses, notebooks
8. IR: NIST 800-61, playbooks, forensics (Volatility, Velociraptor)
9. Practice: BTLO, TryHackMe SOC, RangeForce, DetectionLab
10. Certs: GCIA, GCFA, GNFA, Blue Team Level 1, SCYBER
```

### Aspiring Detection Engineer
```
1. Blue Teamer path (steps 1-5)
2. Sigma rule language, converters, testing
3. Detection as Code: Git, CI/CD, automated validation
4. ATT&CK coverage mapping, gap analysis
5. False positive analysis, tuning methodology
6. Purple team validation (Atomic, Caldera)
7. Data onboarding: parsers, ECS/OTEL, normalization
8. Metrics: coverage, FP rate, deployment velocity
9. Practice: Build detection pipeline, contribute to Sigma
10. Certs: GNFA, custom portfolio
```

---

## Quick Reference: ATT&CK Coverage by Section

| ATT&CK Tactic | Red Team | Blue Team | Purple Team |
|---------------|----------|-----------|-------------|
| **Reconnaissance** | Tools, OSINT | NDR, TIP | Validate visibility |
| **Resource Development** | Infrastructure, payloads | Threat intel feeds | Test infra detection |
| **Initial Access** | Phishing, exploit, supply chain | Email security, WAF, EDR | Simulate + detect |
| **Execution** | C2, scripts, LOLBAS | EDR, Sysmon, Sigma | Atomic test validation |
| **Persistence** | Scheduled tasks, services, WMI | Registry monitoring, EDR | Persistence simulation |
| **Privilege Escalation** | Kernel exploits, token manip | UAC monitoring, EDR | Escalation paths |
| **Defense Evasion** | Unhooking, direct syscalls | EDR telemetry, tamper protection | Evasion testing |
| **Credential Access** | LSASS, Kerberoast, DPAPI | Credential Guard, honeytokens | Credential theft sim |
| **Discovery** | BloodHound, AD enum, net scan | Network monitoring, EDR | Discovery simulation |
| **Lateral Movement** | SMB, WMI, RDP, SSH, Pass-the-Hash | NDR, EDR, authentication logs | Lateral movement sim |
| **Collection** | Staging, compression, encryption | DLP, EDR, network monitoring | Exfil simulation |
| **Command & Control** | HTTPS, DNS, WebSocket, gRPC | NDR, DNS analytics, proxy logs | C2 beacon detection |
| **Exfiltration** | Cloud, DNS, physical | DLP, network monitoring | Exfil detection |
| **Impact** | Ransomware, wiper, encrypt | Backup validation, EDR rollback | Impact simulation |

---

## Web Application Security

Structured web threat taxonomy and database-layer security defense:

| Resource | License | Focus |
|----------|---------|-------|
| **[WASC Threat Classification v2.0 — Attacks →](/cybersecurity/web-security/01-wasc-threat-classification-attacks/)** | CC BY 3.0 | 34 web attack classes (`WASC-05`–`WASC-46`) mapped to OWASP Top 10 & CWE |
| **[WASC Threat Classification v2.0 — Weaknesses & Checklist →](/cybersecurity/web-security/02-wasc-threat-classification-weaknesses/)** | CC BY 3.0 | 15 root-cause web weaknesses & pre-deployment audit checklist |
| **[Advanced SQL Injection & Defense →](/cybersecurity/web-security/03-advanced-sqli-to-os-control-and-defense/)** | GNU FDL | MySQL, PostgreSQL, MSSQL escalation risk models & defense-in-depth hardening |

**Start with**: [Web Application Security Hub →](/cybersecurity/web-security/)

---

## Related Sections

| Section | Description |
|---------|-------------|
| **[Programming →](/programming/)** | Modern Go (Golang) & Python Applied Cryptography tracks |
| **[Linux →](/linux/)** | OS hardening, Debian/Ubuntu admin, networking, scripting |
| **[CTF →](/ctf/)** | Competition-focused practice (separate from holistic cybersecurity) |
| **[Networking →](/linux/debian-13/03-networking-security/)** | Firewalls, VPN, IDS/IPS, network segmentation |

---

## Contributing

This knowledge base follows **Detection as Code** principles:
- All detection rules in Sigma format (`.yml`)
- Unit tests required for new rules
- CI/CD validation via Purple Team pipeline
- Documentation co-located with code

See [CONTRIBUTING.md](/contributing/) for guidelines.

---

## Disclaimer

> All materials are for **educational purposes** and **authorized security testing only**.
> 
> Unauthorized access to computer systems is illegal. Always obtain written permission before testing.
> 
> OrchidLabs does not condone or support malicious activity.

---

*OrchidLabs — Technical Knowledge Base for Security Professionals*