---
title: "Cybersecurity Fundamentals"
linkTitle: "Fundamentals"
weight: 10
chapter: false
description: "Core cybersecurity principles: CIA triad, threat modeling, risk management, security frameworks, and foundational concepts."
---

Welcome to the foundational knowledge base for cybersecurity. This section covers the core principles, models, and frameworks that underpin all security disciplines — whether offensive, defensive, or collaborative.

## Core Principles

### CIA Triad
The **Confidentiality, Integrity, Availability** triad is the cornerstone of information security:
- **Confidentiality**: Ensuring information is accessible only to authorized entities
- **Integrity**: Maintaining accuracy and completeness of data over its lifecycle
- **Availability**: Guaranteeing timely and reliable access to information and systems

### Extended Models
- **Parkerian Hexad**: Adds *Possession/Control*, *Authenticity*, *Utility*
- **CIA + STRIDE**: Microsoft's threat modeling (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege)
- **DIE Model**: Distributed, Immutable, Ephemeral — modern cloud-native security principles

## Security Frameworks & Standards

| Framework | Focus | Use Case |
|-----------|-------|----------|
| **NIST CSF** | Identify, Protect, Detect, Respond, Recover | Enterprise risk management |
| **ISO 27001/27002** | ISMS, controls catalog | Compliance, certification |
| **CIS Controls** | Prioritized defensive actions | Hardening, baseline config |
| **MITRE ATT&CK** | Adversary tactics & techniques | Threat modeling, detection engineering |
| **OWASP Top 10** | Web application risks | AppSec, secure development |
| **NIST 800-53** | Security/privacy controls | US Federal, contractors |
| **PCI DSS** | Payment card data | Merchants, processors |

## Risk Management Process

```
1. Asset Identification → 2. Threat Assessment → 3. Vulnerability Assessment
                                                        ↓
6. Monitor & Review ← 5. Implement Controls ← 4. Risk Analysis (Likelihood × Impact)
```

## Learning Path

1. **[CIA Triad & Security Principles](/cybersecurity/fundamentals/cia-triad/)** — Core concepts deep dive
2. **[Threat Modeling](/cybersecurity/fundamentals/threat-modeling/)** — STRIDE, PASTA, attack trees
3. **[Risk Management](/cybersecurity/fundamentals/risk-management/)** — Assessment, treatment, frameworks
4. **[Security Architecture](/cybersecurity/fundamentals/architecture/)** — Zero Trust, defense in depth, secure design
5. **[Cryptography Basics](/cybersecurity/fundamentals/cryptography/)** — Symmetric/asymmetric, PKI, protocols

---

*All materials are for educational purposes and authorized security testing only.*