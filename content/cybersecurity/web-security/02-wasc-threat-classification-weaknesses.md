---
title: "WASC Threat Classification v2.0 — Weaknesses & Audit Checklist"
linkTitle: "02. WASC Weaknesses & Checklist"
weight: 20
description: "Complete reference of all 15 WASC Threat Classification v2.0 root-cause weaknesses (WASC-01 through WASC-49) with concrete remediation controls and a practical security review checklist."
category: "Cybersecurity"
tags:
  - "web-security"
  - "wasc"
  - "secure-coding"
  - "hardening"
  - "checklist"
---

## Attacks vs. Weaknesses

In **WASC-TC v2.0**, an **Attack** describes what an adversary *does*, whereas a **Weakness** describes the underlying **architectural, coding, or operational flaw** that allows the attack to succeed. Fixing a single exploit payload rarely closes the root cause—fixing the **Weakness** eliminates entire classes of attacks at once.

> **Open-Source Attribution & License (CC BY 3.0):**
> Adapted from ***WASC Threat Classification Version 2.00*** (Web Application Security Consortium, `http://www.webappsec.org`), licensed under the **Creative Commons Attribution 3.0 License (CC BY 3.0)**.

---

## Complete Catalog of WASC-TC v2.0 Weaknesses (15 Classes)

### 1. Authentication, Authorization & Session Weaknesses

| WASC ID | Weakness | Root Cause Examples | Engineering Remediation |
| :--- | :--- | :--- | :--- |
| **WASC-01** | **Insufficient Authentication** | Sensitive endpoints, admin consoles, or APIs reachable without verifying caller identity | Enforce centralized auth middleware (deny-by-default) across every non-public route |
| **WASC-02** | **Insufficient Authorization** | Authenticated user accesses another tenant's records (IDOR / BOLA) or invokes admin actions | Perform server-side RBAC/ABAC & object-ownership checks on every resource request |
| **WASC-49** | **Insufficient Password Recovery** | Weak security questions, predictable reset links, or account enumeration in reset responses | Time-limited ($\le$ 15 min), single-use CSPRNG tokens delivered out-of-band; uniform responses |
| **WASC-47** | **Insufficient Session Expiration** | Sessions remain valid indefinitely after logout or inactivity | Enforce absolute + idle TTLs; invalidate server-side session/refresh tokens on logout |

---

### 2. Input, Output & Workflow Validation Weaknesses

| WASC ID | Weakness | Root Cause Examples | Engineering Remediation |
| :--- | :--- | :--- | :--- |
| **WASC-20** | **Improper Input Handling** | Unvalidated types, lengths, ranges, or encodings accepted into SQL/OS/file/parser sinks | Enforce strict allowlist schema validation at trust boundaries + parameterized APIs |
| **WASC-22** | **Improper Output Handling** | Rendering untrusted data directly into HTML, JS, CSS, URLs, or headers without encoding | Context-aware output encoding (auto-escaping templates) + strict CSP |
| **WASC-40** | **Insufficient Process Validation** | Multi-step workflows (checkout, MFA enrollment) can be bypassed by jumping directly to step 3 | Enforce server-side state machines; never trust client-supplied step/price flags |
| **WASC-21** | **Insufficient Anti-Automation** | Login, coupon redemption, scraping, or OTP verification lacks abuse throttling | Rate limiting per IP/account/subnet, token buckets, step-up verification |

---

### 3. Configuration, Filesystem & Transport Weaknesses

| WASC ID | Weakness | Root Cause Examples | Engineering Remediation |
| :--- | :--- | :--- | :--- |
| **WASC-14** | **Server Misconfiguration** | Exposed `/server-status`, debug endpoints, default admin accounts, unnecessary HTTP methods | Apply CIS benchmarks; disable debug/status modules; automate hardened IaC configs |
| **WASC-15** | **Application Misconfiguration** | `DEBUG=True` in production, permissive CORS (`*` with credentials), weak secret keys | Separate dev/prod configs; enforce secret rotation & CI config linters |
| **WASC-16** | **Directory Indexing** | Web server lists directory contents (`Options +Indexes` / `autoindex on`) when index file is missing | Explicitly disable directory listing in Nginx/Apache/IIS |
| **WASC-17** | **Improper Filesystem Permissions** | World-readable `.env` / private keys (`0644`) or web-writable executable upload directories | Least-privilege UNIX ownership (`0600` for secrets); mount upload folders `noexec` |
| **WASC-04** | **Insufficient Transport Layer Protection** | Plaintext HTTP logins, weak TLS 1.0/1.1 ciphers, missing HSTS, unverified backend certs | Enforce TLS 1.2/1.3 everywhere, HSTS, `Secure`/`HttpOnly` cookies, verified cert chains |

---

### 4. Exposure & Information Hygiene Weaknesses

| WASC ID | Weakness | Root Cause Examples | Engineering Remediation |
| :--- | :--- | :--- | :--- |
| **WASC-13** | **Information Leakage** | Stack traces, SQL error messages, internal IPs, `.git/` folders, or HTML comments exposed to users | Return generic error IDs to clients; log full diagnostics internally; block dotfiles at edge |
| **WASC-48** | **Insecure Indexing** | Sensitive staging portals, internal PDFs, or query-string tokens indexed by public search engines | Never rely on `robots.txt` for secrecy—require authentication and set `X-Robots-Tag: noindex` |

---

## Practical Pre-Deployment Web Security Audit Checklist

Use this condensed WASC-aligned checklist during code reviews, CI gates, and pre-release hardening:

- [ ] **Auth & Session (`WASC-01`, `WASC-02`, `WASC-47`, `WASC-49`)**: Deny-by-default auth; object-level ownership verified server-side; session rotated on login and revoked on logout.
- [ ] **Injection & Encoding (`WASC-20`, `WASC-22`)**: 100% parameterized queries (zero SQL string concatenation); XML external entities disabled; auto-escaping templates + CSP active.
- [ ] **Business Logic & Rate Limits (`WASC-40`, `WASC-21`)**: Multi-step transitions validated server-side; rate limits active on auth, password reset, and expensive endpoints.
- [ ] **Server & App Config (`WASC-14`, `WASC-15`, `WASC-16`, `WASC-17`)**: Debug mode off; directory indexing disabled; `.git`/`.env`/backup files unreachable; secrets `0600` outside webroot.
- [ ] **Transport & Leakage (`WASC-04`, `WASC-13`, `WASC-48`)**: TLS 1.2/1.3 + HSTS enforced; custom error pages hide stack traces and DBMS versions; sensitive routes require auth rather than `robots.txt`.

Continue to **[03. Advanced SQL Injection: DBMS Architecture, OS Impact & Defense](/cybersecurity/web-security/03-advanced-sqli-to-os-control-and-defense/)**.

---

*Adapted from "WASC Threat Classification Version 2.00" (Web Application Security Consortium) under Creative Commons Attribution 3.0 (CC BY 3.0).*
