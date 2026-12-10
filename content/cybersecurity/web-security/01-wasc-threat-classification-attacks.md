---
title: "WASC Threat Classification v2.0 — Attack Classes"
linkTitle: "01. WASC Threat Taxonomy: Attacks"
weight: 10
description: "Structured reference of the WASC Threat Classification v2.0 attack classes (WASC-05 through WASC-46), grouped by attack surface and mapped to modern OWASP Top 10 and CWE."
category: "Cybersecurity"
tags:
  - "web-security"
  - "wasc"
  - "owasp"
  - "threat-modeling"
  - "pentest"
---

## Overview

The **WASC Threat Classification (WASC-TC v2.0)**, published by the **Web Application Security Consortium**, establishes a vendor-neutral, industry-standard vocabulary separating **Attacks** (the *actions* an adversary executes) from **Weaknesses** (the underlying *flaws* in application design, code, or configuration that make those attacks possible).

Security teams use WASC-TC IDs across **pentest reports**, **bug-tracking metrics**, **WAF rule tagging**, and **threat modeling checklists**.

> **Open-Source Attribution & License (CC BY 3.0):**
> Adapted from ***WASC Threat Classification Version 2.00*** (Web Application Security Consortium, `http://www.webappsec.org`), licensed under the **Creative Commons Attribution 3.0 License (CC BY 3.0)**. Modernized with cross-mappings to **OWASP Top 10 (2021)** and **CWE**.

---

## Complete WASC-TC v2.0 Attack Matrix

### 1. Injection & Command Execution Attacks

| WASC ID | Attack Name | Technical Mechanism | Modern OWASP / CWE |
| :--- | :--- | :--- | :--- |
| **WASC-19** | **SQL Injection** | Injecting SQL syntax into untrusted input to manipulate database queries or escalate to OS access | A03:2021 Injection / CWE-89 |
| **WASC-31** | **OS Commanding** | Injecting shell metacharacters into system-command invocations (`system`, `sh -c`) | A03:2021 Injection / CWE-78 |
| **WASC-29** | **LDAP Injection** | Manipulating LDAP filter syntax to bypass directory authentication or dump attributes | A03:2021 Injection / CWE-90 |
| **WASC-39** | **XPath Injection** | Injecting XPath predicates to query unauthorized XML nodes | A03:2021 Injection / CWE-643 |
| **WASC-46** | **XQuery Injection** | Injecting XQuery expressions against XML databases | A03:2021 Injection / CWE-652 |
| **WASC-23** | **XML Injection** | Altering XML structure or injecting forged XML elements | A03:2021 Injection / CWE-91 |
| **WASC-36** | **SSI Injection** | Injecting Server-Side Include directives into rendered HTML templates | A03:2021 Injection / CWE-97 |
| **WASC-30** | **Mail Command Injection** | Injecting SMTP headers (`\r\nBcc:`) into webmail/contact forms | A03:2021 Injection / CWE-93 |
| **WASC-05** | **Remote File Inclusion (RFI)** | Causing the server to fetch and execute attacker-hosted remote scripts | A03:2021 Injection / CWE-98 |

---

### 2. Client-Side & Browser Attacks

| WASC ID | Attack Name | Technical Mechanism | Primary Defense |
| :--- | :--- | :--- | :--- |
| **WASC-08** | **Cross-Site Scripting (XSS)** | Injecting executable script (Reflected, Stored, DOM) into victim browsers | Context-aware output encoding + strict Content-Security-Policy (CSP) |
| **WASC-09** | **Cross-Site Request Forgery (CSRF)** | Forcing an authenticated browser to issue unintended state-changing requests | Synchronizer anti-CSRF tokens + `SameSite=Lax/Strict` cookies |
| **WASC-12** | **Content Spoofing** | Injecting convincing text/HTML to mislead users without script execution | Strict input validation & parameterized templates |
| **WASC-38** | **URL Redirector Abuse** | Abusing open redirect parameters (`?next=https://evil.test`) for phishing/OAuth token theft | Allowlist destination paths or enforce relative-only redirects |

---

### 3. Protocol, HTTP Parsing & XML Parser Attacks

| WASC ID | Attack Name | Technical Mechanism | Primary Defense |
| :--- | :--- | :--- | :--- |
| **WASC-24 / 25** | **HTTP Request / Response Splitting** | CRLF (`\r\n`) injection into headers splitting one HTTP message into two | Reject CR/LF in header values; use modern HTTP libraries |
| **WASC-26 / 27** | **HTTP Request / Response Smuggling** | Exploiting `Content-Length` vs. `Transfer-Encoding` parsing disagreements between reverse proxy & backend | Normalize HTTP/1.1 framing at edge; prefer HTTP/2 end-to-end |
| **WASC-43** | **XML External Entities (XXE)** | Referencing external `file://` or `http://` entities via DTDs to read local files or perform SSRF | Disable DTD processing & external entities in XML parsers |
| **WASC-44** | **XML Entity Expansion** | "Billion Laughs" nested entity expansion exhausting server RAM (DoS) | Disable DTDs & cap XML expansion memory limits |
| **WASC-41** | **XML Attribute Blowup** | Excessive XML attributes triggering quadratic parser CPU exhaustion | Strict XML schema validation & payload size bounds |
| **WASC-35** | **SOAP Array Abuse** | Oversized sparse SOAP array declarations exhausting memory | Enforce strict schema bounds & max array sizes |
| **WASC-28** | **Null Byte Injection** | Terminating C-backed filename strings early using `%00` | Upgrade runtimes; reject null bytes in all path inputs |
| **WASC-32** | **Routing Detour** | Manipulating WS-Addressing / proxy headers to reroute messages to attacker endpoints | Pin trusted endpoints; sign routing headers |

---

### 4. Authentication, Session, Access & File Attacks

| WASC ID | Attack Name | Technical Mechanism | Primary Defense |
| :--- | :--- | :--- | :--- |
| **WASC-11** | **Brute Force** | Automated credential guessing or token enumeration | Rate limiting, progressive backoff, MFA, account lockout telemetry |
| **WASC-18** | **Credential / Session Prediction** | Guessing sequential or low-entropy session tokens/IDs | CSPRNG tokens ($\ge$ 128 bits entropy) |
| **WASC-37** | **Session Fixation** | Forcing a victim to authenticate using an attacker-known session ID | Always regenerate session ID upon login/privilege change |
| **WASC-33** | **Path Traversal** | Using `../` sequences to read/write files outside the web root | Canonicalize paths + enforce base-directory allowlist (or map opaque IDs) |
| **WASC-34** | **Predictable Resource Location** | Discovering hidden backups, admin panels, or staging paths via forced browsing | Enforce server-side auth on all routes; remove backup/staging artifacts |
| **WASC-45** | **Fingerprinting** | Identifying exact OS, web server, framework, and library versions | Minimize banner leakage; patch promptly rather than relying on obscurity |

---

### 5. Memory, Logic & Availability Attacks

| WASC ID | Attack Name | Technical Mechanism | Primary Defense |
| :--- | :--- | :--- | :--- |
| **WASC-07** | **Buffer Overflow** | Writing past fixed memory bounds in native extensions/web servers | Memory-safe languages (Go, Rust), ASLR/DEP/CFG, keep native deps patched |
| **WASC-03** | **Integer Overflows** | Arithmetic wraparound bypassing size/balance checks | Bounds-checked arithmetic & unsigned/overflow-safe types |
| **WASC-06** | **Format String** | Passing untrusted input as the format argument (`printf(userInput)`) | Always pass static format strings (`printf("%s", userInput)`) |
| **WASC-42** | **Abuse of Functionality** | Misusing legitimate features (password resets, referral bonuses, search) for fraud or enumeration | Threat-model business workflows; enforce rate & quota controls |
| **WASC-10** | **Denial of Service (DoS)** | Exhausting CPU, memory, DB connections, or bandwidth | Rate limits, request size caps, timeouts, CDN/WAF absorption |

---

## Using WASC-TC in Assessment Reports

When documenting a security finding, pair **both** the **Attack** and its underlying **Weakness** so engineering teams fix root causes rather than symptoms:

```text
Finding ID : WEB-2026-01
Attack     : WASC-19 (SQL Injection)
Root Cause : WASC-20 (Improper Input Handling) + WASC-02 (Insufficient Authorization)
CWE / OWASP: CWE-89 / OWASP A03:2021 (Injection)
Remediation: Replace dynamic query concatenation with parameterized prepared statements
             and restrict the database account to least-privilege SELECT/INSERT roles.
```

Continue to **[02. WASC Threat Taxonomy: Weaknesses & Audit Checklist](/cybersecurity/web-security/02-wasc-threat-classification-weaknesses/)**.

---

*Adapted from "WASC Threat Classification Version 2.00" (Web Application Security Consortium) under Creative Commons Attribution 3.0 (CC BY 3.0).*
