---
title: "Web Application Security"
linkTitle: "Web Security"
weight: 60
chapter: false
description: "Structured web application threat taxonomy (WASC Threat Classification v2.0, CC BY 3.0) and advanced SQL injection architecture, DBMS risk models, and defensive engineering (OWASP / GNU FDL)."
category: "Cybersecurity"
tags:
  - "cybersecurity"
  - "web-security"
  - "wasc"
  - "owasp"
  - "sqli"
---

Welcome to the **OrchidLabs Web Application Security** section — a structured reference bridging **standardized web threat taxonomy** with **deep database-layer exploitation mechanics and defensive engineering**.

> **Authorized Testing Policy:** Every attack pattern, DBMS security mechanism, and detection rule in this section is documented strictly for **defensive architecture, code review, and authorized penetration testing**. Never test third-party web applications without explicit written scope and permission.

---

## Architecture Overview

```mermaid
flowchart LR
    T1["01. WASC-TC v2.0 Attacks<br/>34 Attack Classes · OWASP & CWE Mapping"]
    T2["02. WASC-TC v2.0 Weaknesses<br/>15 Root-Cause Weaknesses · Assessment Checklist"]
    T3["03. Advanced SQLi & Defense<br/>MySQL · PostgreSQL · MSSQL · Hardening & Detection"]

    T1 --> T2 --> T3
```

---

## Modules in This Section

| # | Guide | Open-Source Basis & License | Core Focus |
| :---: | :--- | :--- | :--- |
| **01** | [WASC Threat Classification v2.0 — Attack Classes](/cybersecurity/web-security/01-wasc-threat-classification-attacks/) | **WASC Threat Classification v2.0** (`CC BY 3.0`) | Standardized taxonomy of web attack techniques (`WASC-05` to `WASC-46`) grouped by impact and mapped to modern OWASP Top 10 & CWE |
| **02** | [WASC Threat Classification v2.0 — Weaknesses & Audit Checklist](/cybersecurity/web-security/02-wasc-threat-classification-weaknesses/) | **WASC Threat Classification v2.0** (`CC BY 3.0`) | All 15 architectural/implementation root-cause weaknesses (`WASC-01` to `WASC-49`) with engineering remediation & assessment checklists |
| **03** | [Advanced SQL Injection: DBMS Architecture, OS Impact & Defense](/cybersecurity/web-security/03-advanced-sqli-to-os-control-and-defense/) | **OWASP AppSec Europe 2009** by Bernardo Damele A. G. (`GNU FDL`) | How SQL injection escalates across MySQL, PostgreSQL, and MSSQL connectors—and how to eliminate both injection and post-exploitation blast radius |

---

## Cross-References

- **[Cybersecurity Fundamentals](/cybersecurity/fundamentals/)** — CIA Triad, Threat Modeling, and Security Architecture.
- **[Red Team Operations](/cybersecurity/red-team/)** & **[Blue Team Operations](/cybersecurity/blue-team/)** — Offensive validation and SIEM/WAF detection rules.
- **[Go SQL Security](/programming/golang/06-web-apis-databases-and-testing/02-sql-nosql-and-unit-testing/)** — Safe parameterized `database/sql` implementation in Go.
