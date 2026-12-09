---
title: "Fictional OSINT & CTI Investigation Case Studies"
linkTitle: "03. Investigation Case Studies"
weight: 30
description: "Two complete end-to-end educational OSINT and CTI case studies using strictly fictional organizations, domains, accounts, and indicators—from initial PIRs through ACH analysis to final TLP-marked intelligence reports."
category: "OSINT & CTI"
tags:
  - "osint"
  - "cti"
  - "case-study"
  - "ach"
  - "reporting"
---

> **Educational & Fictional Data Notice:** Every organization, individual persona, domain (`*.example`), IP address (RFC 5737 `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`), and indicator below is **100% fictional** and created exclusively for analytical training.

---

## Case Study 01: Lookalike Domain & Credential-Harvesting Infrastructure Targeting *Helios Logistics Group*

### 1. Background and Investigation Objectives
On `2026-11-29`, the Security Operations Center (SOC) at the fictional **Helios Logistics Group** (`helios-logistics[.]example`) received two customer reports of suspicious invoice emails linking to `hxxps://helios-login[.]example/sso/auth`. The objective is to assess passively whether `helios-login[.]example` is part of an external credential-harvesting campaign, identify related adversary infrastructure, and deliver immediate defensive guidance.

### 2. Initial Intelligence Requirements
- **PIR-1:** Is `helios-login[.]example` unauthorized malicious infrastructure or an unrecorded internal/vendor project?
- **KIQ-1:** When was the domain created, what TLS certificates were issued, and which ASNs host it?
- **KIQ-2:** Do passive pivots (shared TLS SANs, hosting IPs, or DNS records) reveal additional lookalike domains?

### 3. Available Evidence (Synthetic Case Pack)
- **E1 `[A1]`:** Certificate Transparency log entry (`2026-11-28T14:02:11Z`): Let's Encrypt certificate covering two SANs: `helios-login[.]example` and `meridian-sso[.]example`.
- **E2 `[A1]`:** Passive DNS shows both domains resolving to `198.51.100[.]42` (`AS64512`, `ExampleVPS`, dedicated VPS—not a shared CDN).
- **E3 `[B1]`:** Helios IT & Procurement confirmed in writing zero internal registrations or vendor contracts for `helios-login[.]example`.
- **E4 `[B2]`:** Public archived snapshot (`2026-11-29T08:15:00Z`) shows HTML replicating Helios's SSO portal and posting credentials to `/sso/session_capture`.
- **E5 `[B2]`:** Community threat feed flagged `198.51.100[.]42` 5 days earlier for reverse-proxy phishing (`T1539`).

### 4. Collection Methodology
100% passive collection via Certificate Transparency logs, passive DNS, RIR RDAP/ASN lookups, web archive snapshots, and internal IT confirmation—zero active packets sent to `198.51.100[.]42`. All raw artifacts were timestamped in UTC and SHA-256 hashed.

### 5. Analysis Process (ACH & Link Summary)
Three hypotheses were evaluated:
- **$H_1$:** External adversary operating a multi-brand credential-harvesting cluster (`CLUSTER-2026-11`).
- **$H_2$:** Unannounced Helios internal shadow IT / QA test.
- **$H_3$:** Opportunistic domain parking / benign typosquatter.

$H_2$ was strongly refuted (`II`) by E3 (IT confirmation), E1 (co-hosted unrelated brand SAN `meridian-sso[.]example`), and E5 (prior phishing feed tag). $H_3$ was strongly refuted (`II`) by E4 (active credential-capture HTML clone). **$H_1$ survived with zero inconsistencies.**

### 6. Findings
- **Verified Fact:** `helios-login[.]example` and `meridian-sso[.]example` share a single Let's Encrypt TLS certificate and resolve to `198.51.100[.]42` (`AS64512`).
- **Observation:** Infrastructure was staged less than 3 hours before phishing lures reached customers (rapid operational cadence).
- **MITRE ATT&CK Alignment:** `T1583.001` (Acquire Infrastructure: Domains), `T1566.002` (Spearphishing Link), `T1539` (Steal Web Session Cookie).

### 7. Confidence Assessment
- **High Confidence** that `helios-login[.]example` is unauthorized credential-harvesting infrastructure operated by an external actor (`CLUSTER-2026-11`), corroborated independently across CT logs, passive DNS, archived HTML, and internal IT records.

### 8. Limitations
- Privacy-redacted RDAP prevents attributing the domain to a specific named individual via OSINT alone.
- Additional lookalike domains on separate certificates or ASNs may remain undetected without continuous CT monitoring.

### 9. Final Intelligence Report (BLUF Extract — `TLP:AMBER`)
> **BLUF:** We assess with **High Confidence** that `helios-login[.]example` (`198.51.100[.]42`, `AS64512`) is active external phishing infrastructure targeting Helios Logistics SSO sessions as part of multi-brand cluster `CLUSTER-2026-11`.
> **Immediate Actions:** (1) Block `helios-login[.]example` and `198.51.100[.]42` at DNS/proxy controls (30-day TTL); (2) hunt SSO logs for logins from `198.51.100[.]42` since `2026-11-28T14:00Z` and revoke affected session cookies; (3) submit registrar/host abuse takedown with archived SHA-256 evidence; (4) accelerate FIDO2/WebAuthn MFA rollout.

---

## Case Study 02: Fictional Supply-Chain Persona Correlation & Campaign Assessment (*Kestrel Demo Package*)

### 1. Background and Investigation Objectives
A software security team investigating a suspicious open-source helper package (`kestrel-utils-demo`) observed two public personas (`kestrel_ops_demo` on GitHub and `@kestrel_ops_demo` on a public microblog) plus an unrelated forum account sharing the same handle. The objective is to determine lawfully which public accounts correlate to the package maintainer and evaluate operational timing without crossing into doxxing or speculation about private individuals.

### 2. Initial Intelligence Requirements
- **PIR-1:** Which public developer/social accounts demonstrably correlate with the maintainer of `kestrel-utils-demo`?
- **KIQ-1:** What independent technical bridges link or separate accounts sharing the handle `kestrel_ops_demo`?
- **KIQ-2:** What temporal patterns appear across public commits and announcements?

### 3. Available Evidence (Synthetic Dataset)
- **E1 `[A1]`:** GitHub account `gh_904211` (`kestrel_ops_demo`) links to `hxxps://status[.]kestrel-demo[.]example` and uses avatar SHA-256 `4b227777d4dd1fc6`.
- **E2 `[B1]`:** Microblog account `mb_5520981` (`@kestrel_ops_demo`) explicitly links back to `github[.]com/kestrel_ops_demo` and uses identical avatar SHA-256 `4b227777d4dd1fc6`.
- **E3 `[B1]`:** Forum account `fr_88120` (`kestrel_ops_demo`) links to `hxxps://unrelated-bakery[.]example`, has distinct avatar hash `99aa1100ff22cc33`, and posts solely baking recipes.
- **E4 `[B2]`:** 20 public UTC timestamps from `gh_904211` / `mb_5520981` cluster 95% between `00:00–12:00 UTC` with zero activity from `16:00–23:59 UTC`.

### 4. Collection Methodology
Passive review of public profile metadata, permanent numeric user IDs, avatar hashes, explicit cross-links, and UTC timestamp logs; all public pages archived prior to analysis.

### 5. Analysis Process
- **Key Assumptions Check (KAC):**
  - *Assumption 1:* Timestamps reflect manual human activity rather than CI/cron bots (*Vulnerable — requires commit-cadence review*).
  - *Assumption 2:* Neither `gh_904211` nor `mb_5520981` was recently compromised (*Moderate — consistent creation dates and continuous bio links*).
- **Correlation:** `gh_904211` ↔ `mb_5520981` share **three independent bridges** (handle + identical avatar hash + explicit cross-link). `fr_88120` shares **only a string handle** and contradicts on topic, domain, and avatar—eliminated as a handle collision.

### 6. Findings
- **Verified Fact:** `gh_904211` and `mb_5520981` cross-link publicly and share avatar digest `4b227777d4dd1fc6`.
- **Verified Fact:** `fr_88120` is an unrelated public account sharing a colliding username string.
- **Observation:** Active posting window (`00:00–12:00 UTC`) with 8-hour inactivity (`16:00–23:59 UTC`) is consistent with a UTC+7 to UTC+9 daytime schedule (if human-operated).

### 7. Confidence Assessment
- **Moderate-to-High Confidence** that `gh_904211` and `mb_5520981` are controlled by the same entity; **High Confidence** that `fr_88120` is unrelated.
- **Low-to-Moderate Confidence** on timezone inference (`UTC+7`–`UTC+9`) due to small sample size (`n=20`) and possible scheduled automation.

### 8. Limitations
- Commit author emails are unverified unless GPG-signed; timezone patterns cannot prove physical location or nationality.

### 9. Final Intelligence Report (BLUF Extract — `TLP:GREEN`)
> **BLUF:** Public correlation establishes with **Moderate-to-High Confidence** that GitHub `gh_904211` and Microblog `mb_5520981` belong to the same operational persona maintaining `kestrel-utils-demo`, while Forum account `fr_88120` is confirmed as an unrelated handle collision and excluded from further tracking.
> **Recommendations:** Restrict supply-chain monitoring strictly to `gh_904211`, `mb_5520981`, and `status[.]kestrel-demo[.]example`; pin package dependencies by SHA-256 hash and audit any future commits for GPG signature changes.
