---
title: "Link Analysis, Timelines & Intelligence Report Writing"
linkTitle: "02. Link Analysis, Timelines & Reports"
weight: 20
description: "Entity-relationship link analysis, UTC timeline construction, calibrated confidence language, and Bottom-Line Up Front (BLUF) intelligence report writing."
category: "OSINT & CTI"
tags:
  - "osint"
  - "link-analysis"
  - "timeline"
  - "reporting"
  - "confidence-levels"
---

## Learning Objectives

- Model complex multi-source investigations as typed **entity-relationship link graphs** distinguishing strong technical pivots from weak circumstantial edges.
- Construct **UTC-normalized chronological timelines** that reveal staging sequences and causal anomalies.
- Write clear, decision-ready **BLUF intelligence reports** using standardized estimative probability and confidence levels.

---

## 1. Link Analysis & Entity-Relationship Modeling

**Link analysis** transforms fragmented tables of domains, IPs, TLS certificates, handles, and hashes into a visual graph exposing hidden convergence points (**pivots**).

```mermaid
flowchart LR
    D1["Domain<br/>helios-login[.]example"] -->|"resolves_to (Nov 28–Dec 02)"| IP1["IP<br/>198.51.100[.]42"]
    D2["Domain<br/>meridian-sso[.]example"] -->|"resolves_to (Nov 29–Dec 03)"| IP1
    D1 -->|"uses_cert (SAN overlap)"| CERT["TLS Cert<br/>sha256:9f2a..."]
    D2 -->|"uses_cert (SAN overlap)"| CERT
    IP1 -->|"announced_by"| ASN["ASN<br/>AS64512 (ExampleVPS)"]
    ACC["Public Handle<br/>@ops_kestrel_demo"] -. "weak link: posted link (Dec 01)" .-> D1
```

### Best Practices for Honest Link Graphs
- **Typed Nodes & Labeled, Dated Edges:** Never draw an unlabeled line between two boxes! Every edge must state the exact relationship (`resolves_to`, `shares_san_cert`, `links_to_url`), its **time window (UTC)**, and its **source grade**.
- **Visual Weighting (Solid vs. Dashed):** Use **solid edges** for verified technical/cryptographic facts (`A1`/`B1`) and **dashed edges** for weak behavioral or uncorroborated hypotheses (`C3`–`F6`) so readers never mistake speculation for proof.
- **Avoid Shared-Infrastructure Collisions:** Do not connect unrelated domains solely through a shared Cloudflare/AWS CDN IP or generic registrar privacy proxy (`Domains By Proxy`).

---

## 2. Timeline Construction

Chronological reconstruction often breaks open investigations that look ambiguous in static tables:
1. **Normalize Every Timestamp to ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`)** — retain the raw original timestamp and timezone in a separate column for auditability.
2. **Track Precision Granularity:** Distinguish second-level precision (`CT log issuance`) from day-level precision (`WHOIS creation date`).
3. **Spot Operational Sequences:** Look for causal ordering (e.g., *Domain registered → TLS cert issued 12 minutes later → phishing wave reported 6 hours later → infrastructure rotated 48 hours later*).

---

## 3. Confidence Levels & Estimative Language

Professional intelligence writing separates **Likelihood** (how probable an event is) from **Confidence** (how strong, corroborated, and reliable the underlying evidence base is):

| Confidence Level | Evidentiary Standard |
| :--- | :--- |
| **High Confidence** | Judgments grounded in high-reliability primary sources (`A1`/`B1`), independently corroborated across multiple orthogonal data types, with alternative hypotheses clearly refuted and few fragile assumptions. *(Note: "High Confidence" still acknowledges uncertainty—it is not 100% mathematical proof.)* |
| **Moderate Confidence** | Plausibly sourced and corroborated information (`B2`/`C2`), logically consistent, yet missing one or more primary confirmations or retaining a plausible alternative explanation. |
| **Low Confidence** | Fragmentary, single-source, or low-reliability information (`C3`–`F6`), significant collection gaps, or fragile key assumptions; conclusions could change substantially with new data. |

*Estimative Probability Phrases (ICD 203-aligned guidance):* Use explicit calibrated terms—**Almost Certainly** (~95%+), **Highly Likely** (~80–90%), **Likely** (~55–75%), **Roughly Even Chance** (~45–55%), **Unlikely** (~25–40%), **Remote** (<10%)—avoiding vague buzzwords like *"might possibly"* or *"could potentially."*

---

## 4. Intelligence Report Writing (BLUF Blueprint)

Decision-makers read from the top down. Always structure intelligence reports **Bottom-Line Up Front (BLUF)**:

1. **Header & Handling:** Report ID, Date (UTC), Author, **TLP 2.0 Marking**, Target Audience, PIR Answered.
2. **BLUF / Executive Summary (3–5 Sentences):** State the core analytical judgment, confidence level, and immediate recommended action immediately.
3. **Key Findings (Facts & Observations):** Bulletized primary findings with inline Admiralty grades (`[A1]`, `[B2]`) and archived source citations.
4. **Analytical Discussion & Alternative Explanations:** Concise summary of link analysis, timeline, key assumptions, and why alternative hypotheses were discounted.
5. **Intelligence Gaps:** What could *not* be collected and what new data would change the assessment.
6. **Actionable Recommendations:** Concrete defensive steps (DNS monitoring, SIEM/ATT&CK detections, takedown referrals, user advisories).
7. **Appendix (Defanged IOCs & Evidence Hashes):** Machine-readable CSV/STIX table + SHA-256 hashes of raw archived artifacts.

---

## 5. Common Mistakes, OPSEC & References

- **Common Mistake — Burying the Conclusion:** Writing a 6-page chronological diary of every tool you ran before answering the stakeholder's PIR on page 7.
- **Common Mistake — Inflating Confidence:** Writing *"High Confidence"* based on a single uncorroborated social media post or shared hosting IP.
- **OPSEC:** Scrub analyst hostnames, local file paths, API keys, and sensitive customer names from screenshots and appendices before dissemination.
- **References:**
  - ODNI Intelligence Community Directive 203 (Analytic Standards) — [https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf](https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf)
  - FIRST TLP 2.0 — [https://www.first.org/tlp/](https://www.first.org/tlp/)
  - See two complete end-to-end reports in [Fictional Investigation Case Studies](/osint/investigation-methodologies/03-investigation-case-studies/).
