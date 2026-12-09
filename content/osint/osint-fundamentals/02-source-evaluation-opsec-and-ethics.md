---
title: "Source Evaluation, Corroboration, OPSEC & Ethics"
linkTitle: "02. Source Grading, OPSEC & Ethics"
weight: 20
description: "Evaluating OSINT source reliability and information credibility (Admiralty 6x6 code), independent corroboration, defensive Operational Security (OPSEC), and legal/ethical intelligence boundaries."
category: "OSINT & CTI"
tags:
  - "osint"
  - "source-evaluation"
  - "admiralty-code"
  - "opsec"
  - "ethics"
---

## Learning Objectives

- Grade sources and claims independently using the **NATO / Admiralty 6×6 System (`A1`–`F6`)**.
- Distinguish **true independent corroboration** from **circular reporting** across OSINT feeds and social media.
- Implement lawful, proportionate **Operational Security (OPSEC)** to protect analysts and prevent tipping off threat actors during legitimate investigations.
- Apply clear legal and ethical guardrails governing privacy, platform terms, and authorized scope.

---

## 1. Source Reliability vs. Information Credibility (Admiralty Code)

A common novice mistake is collapsing *who said it* and *whether the claim is true* into one gut feeling. Professional intelligence frameworks grade **Source Reliability (A–F)** and **Information Credibility (1–6)** **separately**:

| Source Reliability (Who / Platform) | Information Credibility (The Claim Itself) |
| :--- | :--- |
| **A — Completely Reliable:** Cryptographically signed primary registries (CT logs, signed DNSSEC, RIR RDAP, official filings) | **1 — Confirmed by Other Sources:** Independently corroborated by ≥2 separate, non-circular primary sources |
| **B — Usually Reliable:** Established threat intel vendors, reputable passive DNS repositories, verified institutional records | **2 — Probably True:** Consistent with established facts and technical artifacts, minor independent confirmation pending |
| **C — Fairly Reliable:** Community threat feeds (unvetted user submissions), mainstream press reports | **3 — Possibly True:** Plausible and consistent with some context, but uncorroborated |
| **D — Not Usually Reliable:** Anonymous forums, unverified paste sites, single social media accounts with history of errors | **4 — Doubtful:** Contradicts known technical telemetry or relies on weak circumstantial links |
| **E — Unreliable:** Known disinformation outlets, spoofed accounts, fabricated leak channels | **5 — Improbable:** Strongly contradicted by primary technical evidence |
| **F — Reliability Cannot Be Judged:** Brand-new account or unknown source with zero track record | **6 — Truth Cannot Be Judged:** Insufficient independent evidence to verify or refute |

> **Example Grading:** A newly created anonymous Telegram channel (`F`) posts a screenshot of a leaked database header (`6`) → initially graded **`F6`**. Only after independent technical telemetry (e.g., matching file hashes or official breach disclosure) confirms it does the information credibility rise toward `1` or `2`.

---

## 2. Information Validation & Avoiding Circular Reporting

**Circular reporting** occurs when Source X makes an unverified claim, Blog Y copies Source X, Threat Feed Z ingests Blog Y, and an analyst cites X, Y, and Z as "three independent sources."

**Corroboration Checklist:**
1. Trace every secondary claim back to its **earliest primary artifact** (original URL, commit hash, CT log entry, official press release, raw packet/log).
2. Require **orthogonal verification** (e.g., corroborate a social media claim with DNS/CT infrastructure telemetry or satellite/weather records rather than three reposts of the same screenshot).
3. Test for **fabrication or manipulation** (edited screenshots, stripped/forged EXIF timestamps, AI-generated profile avatars, spoofed WHOIS registrant fields).

---

## 3. Operational Security (OPSEC) for Lawful Investigations

**OPSEC in OSINT exists to protect legitimate analysts, victims, and ongoing investigations**—for example, preventing a threat actor monitoring their phishing server's HTTP logs from seeing your company's corporate IP address and burning their infrastructure before incident response finishes. OPSEC is **never** a license to evade legal accountability or violate computer crime statutes.

### Core Defensive OPSEC Controls

| Layer | Practical Control | Why It Matters |
| :--- | :--- | :--- |
| **Workstation Isolation** | Dedicated non-persistent research VM (Debian/Ubuntu/Kali snapshot) separate from corporate/personal daily driver | Prevents malware drive-by infection from suspicious URLs and prevents cross-contamination of cookies/credentials |
| **Network Attribution** | Dedicated research VPN or isolated lab egress IP (never corporate office IP or home IP) | Prevents threat-actor web servers from logging your employer's ASN/IP during passive browsing |
| **Browser Hygiene** | Separate hardened Firefox profile, zero personal logins, disable WebRTC leaks, strict third-party cookie blocking | Prevents accidental "logged-in" views (e.g., LinkedIn *"Who viewed your profile"* alerts!) and cross-site tracking |
| **Passive-First Discipline** | Inspect suspicious sites via **Wayback Machine, urlscan.io, or isolated headless sandboxes** before ever loading live pages | Eliminates direct TCP/HTTP interaction with adversary infrastructure |
| **Research Accounts (If Lawfully Needed)** | Strictly adhere to platform ToS; never use personal email/phone; never impersonate real individuals or law enforcement | Protects analyst personal safety and maintains legal admissibility |

---

## 4. Intelligence Collection Ethics & Legal Considerations

Every OrchidLabs analyst operates under strict ethical and legal principles:

1. **Lawful Public Access Only:** Collect only publicly accessible information. Bypassing authentication, exploiting misconfigured private buckets, purchasing stolen credentials, or scraping behind unauthorized paywalls crosses out of OSINT into unauthorized access (e.g., CFAA / Computer Misuse Act / UU ITE violations).
2. **Data Protection & Privacy Laws:** Even publicly visible personal data is regulated in many jurisdictions (e.g., **GDPR** in the EU, **CCPA/CPRA** in California, **UU PDP** in Indonesia). Minimize personal data collection strictly to legitimate, proportionate investigative necessity—never publish personal PII unnecessarily.
3. **Zero Harm / Anti-Doxxing Rule:** Never investigate private individuals without lawful authority and valid scope; never facilitate stalking, harassment, or doxxing.
4. **Explicit Authorization for Active Recon:** The moment collection sends crafted probes, port scans, or vulnerability checks directly to target infrastructure, written authorization (Rules of Engagement / bug bounty scope) is mandatory.

---

## 5. Common Mistakes & Limitations

- **Mistake — Treating "Public" as "Ethically Unrestricted":** Publicly indexed leaks or misconfigured databases may still contain stolen private data whose download or redistribution is illegal.
- **Mistake — Confusing OPSEC with Anonymity Absolutism:** Over-engineered OPSEC that breaks audit trails or hides analyst actions from internal legal/compliance review harms organizational governance.
- **Limitation:** Even `A1` primary technical sources can contain deceptive adversary artifacts (e.g., fake registrant details in historical WHOIS or intentionally misleading strings inside malware binaries—"false flags").

---

## 6. Further Reading & References

- NATO Allied Joint Publication AJP-2.1 (Intelligence Evaluation Grading Reference) — [https://www.nato.int/](https://www.nato.int/)
- Bellingcat Online Investigation Toolkit & Ethics Resources — [https://www.bellingcat.com/resources/](https://www.bellingcat.com/resources/)
- Berkeley Protocol on Digital Open Source Investigations (UN OHCHR) — [https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source](https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source)
- Practice applying Admiralty grading in [OSINT-LAB-01](/osint/labs/osint-lab-01-intelligence-cycle-and-collection-plan/) and [OSINT-LAB-05](/osint/labs/osint-lab-05-link-analysis-and-structured-investigation/).
