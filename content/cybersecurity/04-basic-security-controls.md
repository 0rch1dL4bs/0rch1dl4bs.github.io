---
title: "04. Basic Security Controls"
linkTitle: "04. Basic Security Controls"
weight: 40
description: "Learn how administrative, technical, and physical controls — along with preventive, detective, and corrective functions — build Defense in Depth and Least Privilege."
level: "Beginner"
tags:
  - cybersecurity
  - security-controls
  - defense-in-depth
  - least-privilege
  - beginner
---

## Introduction

### What You Will Learn

- How security controls are grouped by **type** (Administrative, Technical, Physical)
- How security controls are grouped by **function** (Preventive, Detective, Corrective)
- Why **Defense in Depth** relies on multiple independent layers rather than a single barrier
- How the **Principle of Least Privilege** limits accidental mistakes and attacker reach

### Why It Matters

Knowing that a risk exists is only half the job — you need practical safeguards to reduce it. Categorizing security controls helps you notice blind spots (for instance, having strong software firewalls while leaving server rooms unlocked or skipping backup tests).

### Prerequisites

- [03. Threats, Vulnerabilities, and Risks](/cybersecurity/03-threats-vulnerabilities-and-risks/)

## Fundamentals

A **security control** is any safeguard or countermeasure designed to reduce risk and protect Confidentiality, Integrity, or Availability. Controls are easiest to understand when you look at them from two angles: **how they are implemented** (Type) and **when they act** (Function).

## Core Concepts

### Control Types: Administrative, Technical, and Physical

| Control Type | How It Works | Everyday Examples |
| :--- | :--- | :--- |
| **Administrative** | Policies, procedures, standards, and training that guide people | Acceptable use policy, security awareness training, onboarding/offboarding checklists, regular access reviews |
| **Technical (Logical)** | Hardware and software mechanisms enforced by systems | Firewalls, multi-factor authentication (MFA), full-disk encryption, file permissions, automated backups |
| **Physical** | Real-world barriers that protect people, facilities, and hardware | Door locks, ID badges, security cameras, laptop cable locks, privacy screen filters, locked server cabinets |

### Control Functions: Preventive, Detective, and Corrective

| Control Function | Timing & Goal | Examples |
| :--- | :--- | :--- |
| **Preventive** | Stops an unwanted event *before* it happens | Strong passwords, MFA, locked doors, host firewalls, least-privilege permissions |
| **Detective** | Discovers and alerts *during or after* an event occurs | System audit logs, antivirus alerts, login notifications, security cameras, `sha256sum` checks |
| **Corrective** | Repairs damage and restores normal operation *after* an event | Restoring from backups, revoking a compromised password, patching a vulnerability, wiping and reinstalling an infected laptop |

Notice how a single control fits both dimensions! For example:
- **MFA** is a **Technical + Preventive** control.
- **Security camera monitoring** is a **Physical + Detective** control.
- **An incident response checklist** is an **Administrative + Corrective** control.

### Defense in Depth

**Defense in Depth** means layering multiple independent controls so that if one layer fails, the next layer still protects the asset.

```mermaid
flowchart LR
    U["External Threat"] --> L1["Layer 1: Awareness & Email Filtering"]
    L1 --> L2["Layer 2: Network Firewall & Wi-Fi Security"]
    L2 --> L3["Layer 3: Strong Auth & MFA"]
    L3 --> L4["Layer 4: Endpoint Patching & Least Privilege"]
    L4 --> L5["Layer 5: Encryption & Backups"]
    L5 --> A["Protected Data Asset"]
```

No single control is 100% foolproof: a person might still click a convincing phishing link, or a brand-new software bug might bypass a filter. Defense in Depth ensures a single slip does not immediately become a catastrophic breach.

### Principle of Least Privilege

The **Principle of Least Privilege** states that every user, device, and program should be given only the minimum permissions needed to perform its legitimate job — and nothing more.

- **Everyday user example**: Using a standard (non-administrator) account for web browsing and email, and elevating privileges only when installing software or changing system settings.
- **Workplace example**: A billing clerk needs access to customer invoices, not source code repositories or HR medical files.
- **Why it helps**: It reduces the "blast radius" of both honest mistakes (like accidentally deleting a shared folder) and compromised accounts.

## Practical Examples

### Example 1: Mapping Defense in Depth for a Personal Laptop

See how different control types and functions work together to protect one everyday laptop:

| Layer | Control | Type | Function |
| :--- | :--- | :--- | :--- |
| Physical space | Never leave laptop unattended in public; lock screen when stepping away | Physical / Administrative | Preventive |
| Device login | Automatic screen lock + strong login passphrase | Technical | Preventive |
| Operating system | Daily use with a standard account instead of root/admin | Technical | Preventive |
| Storage | Full-disk encryption (BitLocker, FileVault, or LUKS) | Technical | Preventive |
| Monitoring | Review login history and unexpected startup apps periodically | Technical | Detective |
| Recovery | Automated encrypted backups stored off the laptop | Technical | Corrective |

### Example 2: Safe Local Verification of Least Privilege (Linux)

On a Linux workstation, you can check whether your day-to-day session is running as `root` (over-privileged) or as a standard user:

```bash
# Check effective user ID (0 means root; 1000+ is typically a normal user)
id

# Review file permissions on your home directory
ls -ld ~
```

A standard daily user should see a non-zero UID (for example, `uid=1000(alex)`) and elevate temporarily with `sudo` only when performing administrative tasks.

## Knowledge Check

1. A backup that lets you restore files after a hard drive failure is primarily which function of security control?
<details>
<summary>Show Answer</summary>
A **Corrective** control — it restores systems and data to a working state after an incident or failure occurs.
</details>

2. Security awareness training for employees belongs to which control type: Administrative, Technical, or Physical?
<details>
<summary>Show Answer</summary>
**Administrative** — it uses policies, education, and human processes rather than hardware barriers or software enforcement.
</details>

3. Why is relying solely on antivirus software a violation of Defense in Depth?
<details>
<summary>Show Answer</summary>
No single control catches every threat. Defense in Depth combines multiple independent layers (patching, MFA, firewalls, least privilege, awareness, and backups) so that one failure does not compromise the entire system.
</details>

4. How does the Principle of Least Privilege protect against honest human mistakes?
<details>
<summary>Show Answer</summary>
When a user account only has permission to access the files and settings needed for its current task, an accidental click or mistyped command cannot easily alter critical system files or unrelated sensitive data.
</details>

## Further Reading

- [NIST SP 800-53 Rev. 5: Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) — Comprehensive catalog of administrative, technical, and physical controls.
- [CISA: Protecting Sensitive and Personal Information](https://www.cisa.gov/topics/cybersecurity-best-practices) — Practical guidance on layered safeguards for everyday users and small teams.
- **Next Module**: [05. Authentication and Authorization](/cybersecurity/05-authentication-and-authorization/)
