---
title: "Red Team — Offensive Security Operations"
linkTitle: "Red Team"
weight: 20
description: "Red Team methodologies, tooling, and adversary emulation. Covers C2 frameworks, initial access, lateral movement, persistence, and evasion techniques mapped to MITRE ATT&CK."
---

Red Teaming is **adversary emulation** — simulating real-world threat actors to measure and improve an organization's detection and response capabilities. Unlike penetration testing (which finds vulnerabilities), Red Teaming tests **defensive effectiveness** against specific TTPs.

---

## Red Team vs Penetration Testing

| Aspect | Penetration Test | Red Team / Adversary Emulation |
|--------|------------------|--------------------------------|
| **Objective** | Find vulnerabilities | Test detection & response |
| **Scope** | Broad, all findings | Targeted, specific threat actor |
| **Duration** | 1-3 weeks | Weeks to months |
| **Stealth** | Not required | Critical (avoid detection) |
| **Output** | Vulnerability report | Detection gaps, improvement roadmap |
| **Methodology** | PTES, OSSTMM | MITRE ATT&CK, TIBER-EU, CBEST |

---

## Core Methodologies

### MITRE ATT&CK-Based Emulation
```mermaid
graph TD
    A[Threat Intel] --> B[Select Threat Actor]
    B --> C[Map TTPs to ATT&CK]
    C --> D[Build Emulation Plan]
    D --> E[Execute Operations]
    E --> F[Validate Detections]
    F --> G[Gap Analysis]
    G --> H[New Detection Rules]
    H --> I[Purple Team Exercise]
    I --> A
```

### TIBER-EU / CBEST (Financial Sector)
- **Threat Intelligence**: Red team receives TI on targeted actor
- **Scenario**: Custom emulation plan approved by regulator
- **Execution**: Controlled, monitored, with blue team awareness
- **Closure**: Joint lessons learned, detection improvement

---

## Red Team Operations Lifecycle

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         RED TEAM OPERATIONS LIFECYCLE                       │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  1. PLANNING          2. RECON           3. INITIAL ACCESS                  │
│  ┌─────────────┐     ┌─────────────┐    ┌─────────────┐                     │
│  │ ROE, Scope  │     │ OSINT,      │    │ Phishing,   │                     │
│  │ Threat Actor│     │ Infra Enum  │    │ Web Exploit,│                     │
│  │ Emulation   │     │ Passive/Act │    │ Supply Chain│                     │
│  └─────────────┘     └─────────────┘    └─────────────┘                     │
│        │                   │                    │                           │
│        ▼                   ▼                    ▼                           │
│  4. ESTABLISH       5. POST-EXPLOIT      6. LATERAL MOVEMENT                │
│  FOOTHOLD           ┌─────────────┐        ┌─────────────┐                  │
│  ┌─────────────┐    │ Cred Access │        │ SMB/WMI/    │                  │
│  │ C2 Deploy   │    │ Persistence │        │ Kerberos/   │                  │
│  │ Implant     │    │ Enumeration │        │ Cloud APIs  │                  │
│  └─────────────┘    └─────────────┘        └─────────────┘                  │
│        │                   │                    │                           │
│        ▼                   ▼                    ▼                           │
│  7. ACTION ON OBJECTIVES                                                    │
│  ┌─────────────────────────────────────────────────────┐                    │
│  │ Data Collection → Staging → Exfiltration (Sim)      │                    │
│  │ Objective: Crown Jewels (DB, Source Code, Keys)     │                    │
│  └─────────────────────────────────────────────────────┘                    │
│        │                                                                    │
│        ▼                                                                    │
│  8. CLEANUP & REPORTING                                                     │
│  ┌─────────────────────────────────────────────────────┐                    │
│  │ Artifact Removal → ATT&CK Mapping → Detection       │                    │
│  │ Gap Report → Executive Summary → Purple Team Handoff│                    │
│  └─────────────────────────────────────────────────────┘                    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Key Concepts

### Operational Security (OpSec)
- **Infrastructure separation**: Operator → Jump Box → Team Server → Redirectors → Target
- **Domain fronting / CDN**: Hide C2 behind Cloudflare, CloudFront
- **Malleable C2 profiles**: Mimic legitimate traffic (Google, Microsoft, Akamai)
- **Tool staging**: Compile per-engagement, unique signatures
- **Attribution avoidance**: No reuse of domains, certs, IPs across engagements

### Threat Emulation vs Simulation
| Emulation | Simulation |
|-----------|------------|
| Replicate *specific* actor TTPs | Replicate *general* adversary behaviors |
| "Act like APT29" | "Act like a sophisticated attacker" |
| Requires threat intel | Requires ATT&CK knowledge |
| Higher fidelity | Broader coverage |

### Detection Validation
Every technique executed **must map to a detection rule**:
```yaml
# Example mapping
technique: "T1003.001 - LSASS Memory"
execution: "rundll32.exe comsvcs.dll, MiniDump <pid> lsass.dmp full"
detection:
  sigma_rule: "win_susp_rundll32_comsvcs_minidump.yml"
  splunk_query: "EventCode=4688 Image=*rundll32* CommandLine=*comsvcs.dll*"
  status: "DETECTED"  # or "GAP - No rule"
```

---

## Team Structure

| Role | Responsibilities |
|------|------------------|
| **Red Team Lead** | Planning, ROE, client communication, reporting |
| **Operator** | Execute TTPs, C2 management, tool development |
| **Infrastructure Engineer** | Redirectors, domains, certs, CDN, OpSec |
| **Tool Developer** | BOFs, custom implants, evasion, automation |
| **Threat Intel Analyst** | Actor profiling, TTP mapping, emulation plan |

---

## Sub-Sections

| Section | Description |
|---------|-------------|
| **[Tools & Frameworks →](/cybersecurity/red-team/tools/)** | C2 frameworks, recon, initial access, post-exploit, evasion tooling |
| **[Methodologies →](/cybersecurity/red-team/methodologies/)** | ATT&CK-based emulation, TIBER-EU, CBEST, custom scenarios |
| **[Infrastructure →](/cybersecurity/red-team/infrastructure/)** | Redirectors, domain fronting, OpSec, automation |
| **[Tool Development →](/cybersecurity/red-team/development/)** | BOFs, implants, evasion techniques, cross-compilation |
| **[Reporting →](/cybersecurity/red-team/reporting/)** | ATT&CK mapping, detection gaps, executive summaries |

---

## Getting Started

### Prerequisites
- Strong Windows/Linux internals knowledge
- Networking (TCP/IP, DNS, HTTP, Kerberos, LDAP)
- Scripting: PowerShell, Python, Go, C#
- AD architecture, Azure AD / Entra ID
- Cloud: AWS, Azure, GCP basics

### Learning Path
1. **Fundamentals**: MITRE ATT&CK, Windows internals, networking
2. **Tools**: Sliver/Havoc, Impacket, BloodHound, Nuclei
3. **Labs**: TryHackMe (Red Teaming), Hack The Box (Pro Labs), RangeForce
4. **Certifications**: CRTO, OSEP, CRTP, eCPTX
5. **Practice**: Build lab, emulate APT29/APT41/FIN7, validate detections

### Recommended Labs
| Lab | Focus | Cost |
|-----|-------|------|
| **TryHackMe: Red Teaming** | Fundamentals, ATT&CK mapping | Subscription |
| **Hack The Box: Pro Labs (Dante, RastaLabs)** | Full ops, AD, cloud | Subscription |
| **RangeForce** | Guided exercises, MITRE mapping | Subscription |
| **Zero Point Security: CRTO** | Cobalt Strike, AD, evasion | Course fee |
| **SpecterOps: AD Security** | BloodHound, Kerberos, delegation | Course fee |

---

## Ethics & Legal

> **Never** operate without:
> - Signed Rules of Engagement (ROE)
> - Written authorization from asset owner
> - Defined scope, exclusions, time windows
> - Emergency contact procedures
> - Data handling agreements

All activities in this documentation assume **authorized, scoped engagements only**.

---

## Next Steps

- **[Red Team Tools →](/cybersecurity/red-team/tools/)** — Hands-on tooling reference
- **[Blue Team Tools →](/cybersecurity/blue-team/tools/)** — Defensive counterparts
- **[Purple Team →](/cybersecurity/purple-team/)** — Collaborative validation
- **[Fundamentals →](/cybersecurity/fundamentals/)** — Underlying theory