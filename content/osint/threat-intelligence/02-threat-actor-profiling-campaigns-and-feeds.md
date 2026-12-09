---
title: "Threat Actor Profiling, Campaign Analysis & Intelligence Feeds"
linkTitle: "02. Actors, Campaigns & Feeds"
weight: 20
description: "Threat actor profiling using the Diamond Model, multi-incident campaign clustering, attribution pitfalls, open CTI feeds (STIX 2.1, TAXII, MISP), and TLP 2.0 intelligence dissemination."
category: "OSINT & CTI"
tags:
  - "osint"
  - "cti"
  - "diamond-model"
  - "stix"
  - "misp"
  - "tlp"
---

## Learning Objectives

- Structure intrusion evidence using the **Diamond Model of Intrusion Analysis** to link incidents into coherent **campaigns** without jumping to premature attribution.
- Evaluate and ingest open **threat intelligence feeds** using **STIX 2.1 / TAXII 2.1** and **MISP** standards.
- Govern intelligence sharing safely using the **CTI Lifecycle** and **Traffic Light Protocol (TLP 2.0)**.

---

## 1. Threat Actor Profiling & The Diamond Model

Every intrusion event connects four core vertices in the **Diamond Model** (Caltagirone, Pendergast & Betz, 2013):

```mermaid
flowchart TB
    ADV["Adversary<br/>Activity Cluster / Operator<br/>(e.g., UNC-Example-04)"]
    CAP["Capability<br/>Tools · Exploits · Kits · TTPs"]
    INF["Infrastructure<br/>Domains · ASNs · TLS Certs · C2"]
    VIC["Victim<br/>Sector · Geography · Persona"]

    ADV --- CAP
    ADV --- INF
    CAP --- VIC
    INF --- VIC
    CAP --- INF
```

### Activity Clusters vs. Named Attribution
Professional CTI teams track unattributed intrusions initially as **Activity Clusters** (e.g., `CLUSTER-2026-04`) based strictly on **observable technical overlaps**:
- Shared custom malware loaders or configuration encryption keys (**Capability**),
- Overlapping hosting ASNs, certificate templates, registrar/NS patterns, or JARM/JA4 fingerprints (**Infrastructure**),
- Consistent targeting of specific sectors or software stacks (**Victimology**).

> **Attribution Discipline:** True human/nation-state attribution almost never rests on OSINT alone—threat actors buy shared bulletproof hosting, reuse open-source red-team tools (Cobalt Strike, Sliver), and plant deliberate **false flags** (foreign-language strings or borrowed code). Focus first on **actionable cluster tracking and TTP defense**, reserving named attribution for multi-source corroborated evidence with explicit confidence caveats.

---

## 2. Campaign Analysis

A **campaign** is a coordinated set of intrusion events conducted over a defined timeframe against related targets to achieve a shared strategic or financial objective (e.g., a 6-week credential-harvesting wave targeting regional logistics portals).

**Campaign Clustering Criteria:**
1. **Temporal Window:** Distinct start, peak, and dormancy dates (UTC).
2. **Infrastructure Naming & Staging Conventions:** Recurring domain templates (`<brand>-portal-auth[.]tld`), identical Let's Encrypt issuance bursts, shared redirector chains.
3. **Behavioral Consistency:** Matching MITRE ATT&CK technique sequences across multiple victims.

---

## 3. Threat Intelligence Feeds & Sharing Standards

### Standardized CTI Exchange Formats
- **STIX 2.1 (Structured Threat Information Expression):** JSON-based OASIS standard modeling structured threat objects (`indicator`, `malware`, `threat-actor`, `campaign`, `attack-pattern`, `relationship`) so tools exchange rich context rather than flat IP lists.
- **TAXII 2.1 (Trusted Automated Exchange of Intelligence Information):** REST/HTTPS transport protocol for automated STIX 2.1 collection polling and pushing.
- **MISP (Malware Information Sharing Platform):** Leading open-source threat-sharing platform for correlating events, attributes, MITRE ATT&CK galaxies, and automated SIEM/IDS exports.

### Reputable Open / Community CTI Feeds (Verify Terms & Rate Limits)
- **Abuse.ch (URLhaus, MalwareBazaar, ThreatFox, Feodo Tracker)** — High-signal open feeds for malware URLs, hashes, C2 IPs, and IOCs.
- **AlienVault OTX** — Community-contributed pulses (treat unvetted community pulses as Admiralty `C3`–`D4` until validated).
- **CISA Known Exploited Vulnerabilities (KEV) Catalog** — Authoritative (`A1`) JSON/CSV catalog of actively exploited CVEs for vulnerability prioritization.
- **Spamhaus DROP / Shadowserver** — Network-layer hijacked netblock and abuse intelligence.

### Feed Quality Scoring Checklist
Never ingest a feed blindly into automated blocking. Measure every feed quarterly on:
- **Timeliness** (lag from first-seen to publication),
- **False Positive Rate** (how often benign CDNs/SaaS domains appear),
- **Contextual Richness** (does it include first/last-seen, malware family, and ATT&CK tags?),
- **Overlap / Uniqueness** (does it add new visibility beyond existing feeds?).

---

## 4. Intelligence Dissemination & TLP 2.0

The **Traffic Light Protocol (TLP 2.0, FIRST)** defines exact sharing boundaries for every intelligence report and feed export:

| Marking | Who May Receive It | Typical Use Case |
| :--- | :--- | :--- |
| **`TLP:RED`** | Named individual recipients **only** (no redistribution) | Sensitive active-incident attribution or legal hold evidence |
| **`TLP:AMBER+STRICT`** | Recipient's **own organization only** (not clients/partners) | Internal SOC detections containing victim context |
| **`TLP:AMBER`** | Recipient's organization **and its clients/customers** on a need-to-know basis | Managed security provider (MSSP) advisories |
| **`TLP:GREEN`** | Broader security community / ISAC peers (not public internet) | Sector-wide campaign alerts |
| **`TLP:CLEAR`** | Unrestricted public distribution | Published educational advisories, open feeds |

---

## 5. Common Mistakes, OPSEC & References

- **Common Mistakes:** Confusing tool reuse with actor identity; treating `TLP:AMBER` partner feeds as public data; drowning SOC analysts in 50,000 uncontextualized IPs with zero triage priority.
- **OPSEC:** Sanitize internal victim hostnames, internal IP addresses, and analyst usernames before sharing any indicators into `TLP:GREEN` or `TLP:CLEAR` communities.
- **References:**
  - Caltagirone et al. (2013), *The Diamond Model of Intrusion Analysis* — [https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf](https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf)
  - OASIS STIX 2.1 & TAXII 2.1 Specifications — [https://oasis-open.github.io/cti-documentation/](https://oasis-open.github.io/cti-documentation/)
  - MISP Project Documentation — [https://www.misp-project.org/documentation/](https://www.misp-project.org/documentation/)
  - CISA KEV Catalog — [https://www.cisa.gov/known-exploited-vulnerabilities-catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
  - FIRST TLP 2.0 Specification — [https://www.first.org/tlp/](https://www.first.org/tlp/)
