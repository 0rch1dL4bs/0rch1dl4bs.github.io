---
title: "OSINT-LAB-01: Intelligence Cycle & Collection Planning"
linkTitle: "OSINT-LAB-01: Collection Planning"
weight: 10
description: "Workshop-oriented lab: convert a fictional executive security inquiry into Priority Intelligence Requirements, Key Intelligence Questions, a passive Collection Plan, Admiralty source criteria, and hashed case notes."
category: "OSINT & CTI"
tags:
  - "osint"
  - "lab"
  - "intelligence-cycle"
  - "collection-planning"
  - "opsec"
---

## 1. Lab Objectives

1. Decompose an open-ended stakeholder request into scoped **Priority Intelligence Requirements (PIRs)** and measurable **Key Intelligence Questions (KIQs)**.
2. Construct a passive-first **Collection Plan Matrix** enforcing explicit legal and OPSEC boundaries.
3. Define **Admiralty 6×6** source reliability and credibility criteria before collection begins.
4. Initialize a structured, cryptographically hashed investigation case directory.

## 2. Required Knowledge

- [01. Intelligence Cycle, Collection Planning & Data Handling](/osint/osint-fundamentals/01-intelligence-cycle-and-collection-planning/)
- [02. Source Evaluation, Corroboration, OPSEC & Ethics](/osint/osint-fundamentals/02-source-evaluation-opsec-and-ethics/)

## 3. Environment and Prerequisites

- Debian/Ubuntu/Kali Linux shell with standard coreutils (`mkdir`, `date`, `sha256sum`) and a text editor.
- 100% offline / synthetic workshop — zero external scanning required.

## 4. Scenario and Background

You are a newly assigned OSINT analyst at the fictional **Helios Logistics Group** (`helios-logistics[.]example`). Ahead of a major regional freight portal launch, the CISO sends an urgent email:
> *"We heard rumors on a public industry forum that lookalike domains and fake customer-support accounts are targeting freight brokers. Please investigate whether Helios is exposed before Monday's briefing—do NOT touch or scan any external servers directly."*

## 5. Step-by-Step Activities

1. **Initialize Case Workspace:** Create a clean, isolated directory structure with UTC logging.
2. **Draft PIRs & KIQs:** Translate the CISO's vague email into 2 PIRs and 4 measurable KIQs (separating infrastructure lookalikes from public social impersonation).
3. **Build Collection Matrix:** Map every KIQ to passive public sources, fallback sources, legal/OPSEC guardrails, and output artifacts.
4. **Set Source Evaluation Rules:** Specify which sources start at `A`–`B` (CT logs, RIR RDAP, official corporate IT records) vs. `D`–`F` (unvetted public forums) and require orthogonal corroboration.
5. **Create Negative-Result Log & Hash Manifest:** Log initial baseline notes and compute SHA-256 digests.

## 6. Commands or Scripts

```bash
# Step 1: Scaffold standardized case workspace
mkdir -p ~/osint-labs/lab-01-helios/{01_raw_evidence,02_processed,03_analysis,04_reports}
cd ~/osint-labs/lab-01-helios

# Step 2: Generate starter PIR & Collection Plan document
cat << 'EOF' > 00_scope_and_pirs.md
# Case: HELIOS-2026-01 (Passive Pre-Launch Exposure Assessment)
- **TLP:** TLP:AMBER
- **Authorization Boundary:** PASSIVE OSINT ONLY (zero active packets to external targets)
- **UTC Opened:** 2026-12-09T09:00:00Z

## Priority Intelligence Requirements (PIRs)
- **PIR-1:** Are unauthorized lookalike domains mimicking `helios-logistics[.]example` actively staging TLS certificates or DNS records?
- **PIR-2:** Are public social/developer accounts impersonating Helios customer support?

## Key Intelligence Questions (KIQs) & Passive Collection Plan
| KIQ | Question | Primary Passive Source | Fallback Source | Admiralty Starting Grade |
| :--- | :--- | :--- | :--- | :---: |
| KIQ-1 | Which domains containing `helios` had public TLS certs issued in last 30d? | CT Logs (`crt.sh` / local export) | CertSpotter | A (Primary Log) |
| KIQ-2 | Which ASNs/registrars host candidate lookalike domains? | Passive DNS + RIR RDAP | RIPEstat | A/B |
| KIQ-3 | Did Helios IT/Procurement register any candidate domains internally? | Internal IT Asset Registry | Legal Brand Team | B |
| KIQ-4 | Do public channels host impersonation handles referencing Helios support? | Public platform search + Web Archive | Search engine `site:` | D–F (Requires Corroboration) |
EOF

# Step 3: Record timestamped investigation notes & generate SHA-256 manifest
printf "%s | Scope locked: Passive-only. Zero external active scans authorized.\n" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > 03_analysis/investigation_log.txt
sha256sum 00_scope_and_pirs.md 03_analysis/investigation_log.txt > evidence_hashes.sha256
cat evidence_hashes.sha256
```

## 7. Expected Output

Running the script creates the four-folder case layout (`01_raw_evidence` through `04_reports`), writes `00_scope_and_pirs.md` and `03_analysis/investigation_log.txt`, and prints two deterministic 64-character SHA-256 checksums in `evidence_hashes.sha256` verifying file integrity.

## 8. Analysis Questions

1. Why is `KIQ-3` (checking internal Helios IT/Procurement records) essential **before** declaring a newly discovered `helios-*.example` domain malicious?
2. What Admiralty grade should be assigned initially to a rumor posted by an anonymous forum user claiming *"Helios was breached yesterday"*? What independent evidence would raise its credibility from `6` to `1`?
3. What specific OPSEC risks arise if an analyst clicks a suspected lookalike domain directly from their corporate laptop browser?

## 9. Validation Checklist

- [ ] Case directory contains `00_scope_and_pirs.md`, `01_raw_evidence/`, `02_processed/`, `03_analysis/`, `04_reports/`, and `evidence_hashes.sha256`.
- [ ] Every PIR maps to at least two measurable KIQs.
- [ ] Every collection source in the plan is strictly **passive** and complies with the CISO's no-active-scanning boundary.
- [ ] Source reliability (`A–F`) and information credibility (`1–6`) criteria are explicitly separated.

## 10. Cleanup Instructions

```bash
rm -rf ~/osint-labs/lab-01-helios
```

## 11. References

- CIA Intelligence Cycle — [https://www.cia.gov/resources/intelligence-cycle/](https://www.cia.gov/resources/intelligence-cycle/)
- FIRST TLP 2.0 — [https://www.first.org/tlp/](https://www.first.org/tlp/)
- Berkeley Protocol on Digital Open Source Investigations — [https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source](https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source)
