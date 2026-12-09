---
title: "IOCs, TTPs & MITRE ATT&CK Mapping"
linkTitle: "01. IOCs, TTPs & MITRE ATT&CK"
weight: 10
description: "Distinguishing raw indicators from actionable intelligence, Pyramid of Pain, IOC classification, defanging, enrichment, validation, and MITRE ATT&CK TTP mapping."
category: "OSINT & CTI"
tags:
  - "osint"
  - "cti"
  - "iocs"
  - "mitre-attack"
  - "ttps"
  - "pyramid-of-pain"
---

## Learning Objectives

- Explain the operational difference between **raw Indicators of Compromise (IOCs)** and **actionable Cyber Threat Intelligence (CTI)**.
- Classify, defang, normalize, enrich, and validate IOCs while preventing false-positive blocking of legitimate shared infrastructure.
- Map observed adversary behaviors accurately to **MITRE ATT&CK** Tactics, Techniques, and Sub-Techniques.

---

## 1. Indicators vs. Intelligence (and the Pyramid of Pain)

A bare IP address (`198.51.100.77`) or SHA-256 hash sitting in a spreadsheet is **data**, not intelligence. It becomes **intelligence** only when enriched with **context**: *What adversary behavior was observed? When was it active? Does it represent a dedicated C2 server or a compromised shared CDN/VPN exit node? What detection rule or defensive decision does it drive?*

David Bianco's **Pyramid of Pain** illustrates why CTI analysts must climb beyond static hashes and IPs toward behavioral **TTPs**:

```mermaid
flowchart BT
    L1["1. Hash Values (Trivial for adversary to change — recompile/1-byte pad)"]
    L2["2. IP Addresses (Easy to rotate via cloud/VPS/proxies)"]
    L3["3. Domain Names (Simple via DGA / cheap registrars)"]
    L4["4. Network / Host Artifacts (Annoying — URI patterns, JA4/TLS, mutexes, registry keys)"]
    L5["5. Tools (Challenging — custom loaders, C2 frameworks, stealers)"]
    L6["6. TTPs (Tough! — MITRE ATT&CK behaviors force adversary to re-engineer tradecraft)"]

    L1 --> L2 --> L3 --> L4 --> L5 --> L6
```

---

## 2. IOC Collection, Classification, Defanging & Validation

### Safe Handling: Always Defang Indicators in Documentation & Reports
Never paste clickable malicious URLs, domains, or IPs into reports, tickets, or wikis where an analyst could click them accidentally:
- `https://login-helios.example/auth` → `hxxps://login-helios[.]example/auth`
- `198.51.100.42` → `198.51.100[.]42`
- `support@login-helios.example` → `support[@]login-helios[.]example`

### Core IOC Categories & Enrichment Workflow

| IOC Type | Normalization Standard | Primary Enrichment Questions | Common Validation Trap (False Positive) |
| :--- | :--- | :--- | :--- |
| **File Hash (SHA-256)** | Lowercase 64-hex (prefer SHA-256 over MD5/SHA-1) | First/last seen, file type, signature status, AV/YARA matches | Legitimate dual-use admin tools (`rclone`, `psexec`, `curl`) or signed OS binaries |
| **IPv4 / IPv6** | Canonical IP, CIDR | ASN, geolocation, PTR, passive DNS, GreyNoise/AbuseIPDB noise | Blocking shared Cloudflare/AWS/Akamai IPs, Tor exits, or ISP carrier-grade NAT IPs |
| **Domain / URL** | Lowercase Punycode/ASCII, stripped trailing dot | Creation date, registrar, NS/MX, CT SANs, archive snapshots | Legitimate SaaS hosts abused for payload hosting (`raw.githubusercontent.com`, `drive.google.com`) |
| **Email / TLS Cert** | Lowercase address; SHA-256 cert fingerprint | SPF/DMARC alignment, shared certificate SAN overlap | Shared wildcard certificates on multi-tenant CDNs |

### IOC Decay & Expiration (TTL)
IP addresses rotate within hours or days on cloud providers; domains expire or get sinkholed. Mature CTI teams enforce explicit **indicator TTLs** (e.g., 14–30 days for dynamic IPs unless re-observed, longer for dedicated malware hashes) so firewall/SIEM blocklists do not accumulate stale false positives.

---

## 3. TTP Mapping & MITRE ATT&CK Alignment

**MITRE ATT&CK** is the global open knowledge base of adversary **Tactics** (the *why*, e.g., `TA0001 Initial Access`), **Techniques** (the *how*, e.g., `T1566 Phishing`), and **Sub-Techniques** (`T1566.002 Spearphishing Link`).

### Accurate ATT&CK Mapping Workflow
1. **Start from Observed Evidence (Not Speculation):** Map only behaviors supported by telemetry or verified reports—label inferred intermediate steps explicitly as *Assumed / Unobserved*.
2. **Use Specific Sub-Techniques:** Prefer `T1059.001` (*Command and Scripting Interpreter: PowerShell*) over generic `T1059`.
3. **Link to Detection & Mitigation:** Every ATT&CK technique ID maps directly to **Data Sources** (e.g., Process Creation, DNS Query Logs) and **Mitigations** (`M1049`, `M1038`) that SOC engineers can immediately operationalize into Sigma/SIEM rules.

### Example Evidence-to-ATT&CK Mapping Table (Fictional Incident)

| Observed Evidence (Fact) | ATT&CK Tactic | Technique ID & Name | Defensive Detection Idea |
| :--- | :--- | :--- | :--- |
| User clicked link in invoice email pointing to lookalike domain | Initial Access | `T1566.002` — Spearphishing Link | Email gateway URL inspection + newly registered domain alert |
| Lookalike domain registered 48h prior via privacy registrar | Resource Development | `T1583.001` — Acquire Infrastructure: Domains | Certificate Transparency brand-keyword monitoring |
| Browser submitted SSO creds + session cookie to reverse proxy | Credential Access | `T1539` — Steal Web Session Cookie | FIDO2 / WebAuthn phishing-resistant MFA |

---

## 4. Common Mistakes, OPSEC & Limitations

- **Mistake — Blindly Blocking Every IOC in a Feed:** Pushing unvalidated open-source IPs directly into perimeter firewalls routinely breaks business-critical cloud/SaaS connectivity.
- **OPSEC Warning on Public Enrichment Platforms:** Uploading a **confidential internal phishing email, internal document, or proprietary malware sample** to a public sandbox/VirusTotal makes that artifact searchable by everyone—including the threat actor! Query **hashes only** unless upload is explicitly approved.
- **Limitations:** MITRE ATT&CK catalogs *known* adversary behaviors; novel zero-day or cloud-specific tradecraft may require custom threat descriptions alongside the closest ATT&CK technique.

---

## 5. Further Reading & References

- MITRE ATT&CK Enterprise Matrix — [https://attack.mitre.org/](https://attack.mitre.org/)
- MITRE ATT&CK Mapping Best Practices (Center for Threat-Informed Defense) — [https://github.com/center-for-threat-informed-defense/attack_cookbook](https://github.com/center-for-threat-informed-defense/attack_cookbook)
- David Bianco: The Pyramid of Pain — [https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html)
- Practice IOC extraction, enrichment, and ATT&CK mapping in [OSINT-LAB-04: Threat Intelligence Investigation](/osint/labs/osint-lab-04-threat-intelligence-investigation/).
