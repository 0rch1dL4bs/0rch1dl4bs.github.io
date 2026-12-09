---
title: "Intelligence Cycle, Collection Planning & Data Handling"
linkTitle: "01. Intelligence Cycle & Planning"
weight: 10
description: "Structured OSINT methodology framework covering the six-phase Intelligence Cycle, Priority Intelligence Requirements (PIRs), Collection Plans, evidence preservation, and investigation documentation."
category: "OSINT & CTI"
tags:
  - "osint"
  - "intelligence-cycle"
  - "collection-planning"
  - "documentation"
  - "evidence"
---

## Learning Objectives

- Apply all six stages of the **Intelligence Cycle** to real-world security investigations.
- Translate stakeholder questions into scoped **Priority Intelligence Requirements (PIRs)**, **Key Intelligence Questions (KIQs)**, and an actionable **Collection Plan**.
- Preserve volatile web and technical evidence with deterministic timestamps, cryptographic hashes, and reproducible case notes.

---

## 1. Conceptual Explanation: The Intelligence Cycle

Raw public data only becomes **intelligence** when it is collected against a clear question, processed into structured form, verified, analyzed for meaning, and delivered in time to inform a decision. The **Intelligence Cycle** provides a continuous, iterative feedback loop:

```mermaid
flowchart LR
    D["1. Planning & Direction<br/>PIRs · Scope · Legal Boundaries"] --> C["2. Collection<br/>Passive Sources · Public APIs · Archives"]
    C --> P["3. Processing & Exploitation<br/>Parsing · Defanging · UTC Normalization · Dedup"]
    P --> A["4. Analysis & Production<br/>Corroboration · SATs · Confidence Grading"]
    A --> DIS["5. Dissemination<br/>BLUF Report · TLP · STIX/JSON"]
    DIS -->|"6. Stakeholder Feedback & New Gaps"| D
```

1. **Planning & Direction:** Define *who* needs the answer, *what decision* it supports, *when* it is due, and *what legal/OPSEC boundaries* apply.
2. **Collection:** Execute targeted queries from planned open sources rather than unfocused browsing ("rabbit-holing").
3. **Processing & Exploitation:** Convert raw screenshots, HTML, DNS records, and JSON dumps into normalized, timestamped, searchable tables with defanged indicators (`hxxps://`, `[.]`).
4. **Analysis & Production:** Separate **verified facts** from **observations**, **assumptions**, **hypotheses**, and **analytical judgments**; apply Structured Analytic Techniques to test alternative explanations.
5. **Dissemination:** Deliver clear, audience-tailored intelligence products (executive brief vs. SOC detection feed) marked with **Traffic Light Protocol (TLP 2.0)** handling rules.
6. **Feedback:** Capture stakeholder follow-up questions and intelligence gaps to drive the next iteration.

---

## 2. Technical Details: PIRs, KIQs & Collection Plans

A disciplined investigation never starts with *"Search everything about Company X."* It decomposes the objective hierarchically:

- **Priority Intelligence Requirement (PIR):** High-level decision-driven question (e.g., *"Are lookalike domains impersonating Helios Logistics' customer portal currently hosting active phishing infrastructure?"*).
- **Key Intelligence Questions (KIQs):** Specific measurable sub-questions needed to answer the PIR:
  - *KIQ-1:* Which newly registered domains or TLS certificates mimic `helios-logistics.example` in the past 30 days?
  - *KIQ-2:* Which ASNs, hosting providers, and name servers support those domains?
  - *KIQ-3:* Do public threat feeds or sandbox reports link those IPs to known phishing kits?
- **Collection Plan Matrix:** Maps each KIQ to exact lawful sources, collection methods (passive vs. active), expected output format, and fallback sources:

| KIQ | Target Indicator | Primary Source (Passive) | Fallback Source | Expected Artifact |
| :--- | :--- | :--- | :--- | :--- |
| KIQ-1 | Lookalike domains / SANs | Certificate Transparency logs (`crt.sh` / CertStream) | Newly Registered Domain (NRD) feeds | `ct_domains.json` |
| KIQ-2 | DNS / Hosting / ASN | Passive DNS + RIR RDAP / BGPView | `dig` (standard recursive resolver) | `infra_map.csv` |
| KIQ-3 | Phishing kit / Reputation | URLhaus, PhishTank, VirusTotal public | Web archive snapshots (`web.archive.org`) | `enrichment.json` |

---

## 3. Data Handling & Investigation Documentation

Public web content disappears or mutates rapidly. Every serious investigation enforces a repeatable **evidence preservation workflow**:

1. **Dedicated Case Directory Structure:**
   ```text
   case-2026-001/
   ├── 00_scope_and_pirs.md       # Authorization, PIRs, KIQs, Collection Plan
   ├── 01_raw_evidence/           # Immutable raw JSON, HTML, screenshots, WARC
   ├── 02_processed/              # Normalized CSV/JSON, defanged IOC tables
   ├── 03_analysis/               # Timelines, link graphs, ACH matrix, KAC
   ├── 04_reports/                # Final TLP-labeled report
   └── evidence_hashes.sha256     # SHA-256 manifest of 01_raw_evidence/*
   ```
2. **Cryptographic Integrity & UTC Timestamps:** Record every capture time in **ISO-8601 UTC** (`2026-12-09T09:15:00Z`), store full source URLs, archive public pages (Wayback Machine / local `SingleFile` or `WARC`), and hash raw files immediately:
   ```bash
   sha256sum 01_raw_evidence/* > evidence_hashes.sha256
   ```
3. **Document Negative Results:** Explicitly log *"Checked RIPE RDAP and crt.sh on 2026-12-09T09:20Z; zero records returned"* so peers do not waste hours re-running identical dead-end queries.

---

## 4. Practical Example: Separating Epistemic Layers in Notes

| Category | Example Statement |
| :--- | :--- |
| **Verified Fact** | `helios-login.example` had a Let's Encrypt certificate logged in CT on `2026-11-28T14:02:11Z` (Log ID verified, SHA-256 archived). |
| **Observation** | Passive DNS records show `helios-login.example` resolved to `198.51.100.42` between Nov 28 and Dec 2. |
| **Assumption** | The registrant of `helios-login.example` is not affiliated with Helios Logistics IT (requires internal IT confirmation!). |
| **Hypothesis** | `helios-login.example` was staged as credential-harvesting infrastructure targeting Helios customers. |
| **Analytical Judgment** | *We assess with Moderate Confidence that `helios-login.example` is unauthorized lookalike infrastructure likely intended for phishing, based on unapproved registrar patterns and third-party hosting.* |

---

## 5. Common Mistakes

- **Skipping Direction & Collection Planning:** Jumping straight into tools produces bloated, uncorroborated data dumps that fail to answer the decision-maker's actual question.
- **Failing to Archive Immediately:** Relying on live URLs that are taken down before final report review destroys auditability.
- **Mixing Local Timezones:** Recording browser screenshots in `UTC+8`, server logs in `UTC`, and WHOIS timestamps in `UTC-5` without normalizing to UTC causes broken event timelines.

---

## 6. Security, OPSEC & Limitations

- **OPSEC & Data Protection:** Collected evidence frequently contains sensitive organizational context or accidental personal data. Encrypt case folders at rest, restrict access on a need-to-know basis, and honor data-retention deletion schedules when an engagement closes.
- **Limitations:** Open-source collection captures only **publicly observable footprints**; absence of public evidence is never proof of absence of malicious activity.

---

## 7. Further Reading & References

- CIA Intelligence Cycle Overview — [https://www.cia.gov/resources/intelligence-cycle/](https://www.cia.gov/resources/intelligence-cycle/)
- FIRST Traffic Light Protocol (TLP 2.0) — [https://www.first.org/tlp/](https://www.first.org/tlp/)
- SANS Open-Source Intelligence Resources — [https://www.sans.org/cyber-security-courses/open-source-intelligence-gathering/](https://www.sans.org/cyber-security-courses/open-source-intelligence-gathering/)
- Practice directly in [OSINT-LAB-01: Intelligence Cycle & Collection Planning](/osint/labs/osint-lab-01-intelligence-cycle-and-collection-plan/).
