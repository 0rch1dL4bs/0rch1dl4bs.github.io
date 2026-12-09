---
title: "OSINT"
weight: 80
chapter: false
icon: "magnifying-glass"
description: "OrchidLabs OSINT & Cyber Threat Intelligence Learning Hub covering the intelligence cycle, passive/authorized reconnaissance, lawful SOCMINT, CTI & MITRE ATT&CK, structured analytic techniques, automation, and hands-on investigative labs."
---

Welcome to the **OrchidLabs OSINT & Cyber Threat Intelligence Learning Hub** — a structured, hands-on technical curriculum for OSINT analysts, Cyber Threat Intelligence (CTI) researchers, SOC investigators, and authorized reconnaissance practitioners.

Rather than serving as a bare directory of links, this hub pairs **rigorous intelligence methodology** (Intelligence Cycle, Admiralty grading, ACH, Key Assumptions Check) with **reproducible technical workflows** across DNS, Certificate Transparency, ASN mapping, lawful SOCMINT, STIX/MITRE ATT&CK analysis, and Python/Bash automation. Roughly **70–80% of the learning path** is driven by practical workshops and synthetic-dataset labs.

> **Lawful & Ethical Boundaries:** Every workflow, case study, and laboratory in this hub focuses exclusively on **lawfully accessible public information**, **synthetic datasets**, and **explicitly authorized infrastructure**. Never conduct active scanning against unauthorized targets, never facilitate stalking, doxxing, or harassment, and never attempt account compromise or credential theft.

---

## Learning Architecture (Methodology → Collection → Intelligence → Automation)

```mermaid
flowchart TD
    S1["01. OSINT Fundamentals<br/>Intelligence Cycle · Source Grading · OPSEC · Ethics"]
    S2["02. Reconnaissance & Footprinting<br/>Passive vs. Active · DNS · CT Logs · ASN · Attack Surface"]
    S3["03. SOCMINT<br/>Public Profiles · Correlation · Temporal · Geolocation"]
    S4["04. Threat Intelligence<br/>IOCs vs. Intel · MITRE ATT&CK · Actors · Feeds"]
    S5["05. Investigation Methodologies<br/>ACH · Key Assumptions · Link Analysis · Timelines · Reports"]
    S6["06. Tooling & Automation<br/>SpiderFoot · Maltego · Recon-ng · theHarvester · Amass · Subfinder · Nuclei · Python/Bash"]
    LABS["07. Hands-On OSINT Labs (OSINT-LAB-01 to 06)<br/>70–80% Practical Synthetic-Data Workshops"]

    S1 --> S2
    S1 --> S3
    S1 --> S5
    S2 --> S4
    S2 --> S6
    S3 --> S5
    S4 --> S5
    S4 --> S6
    S5 --> LABS
    S6 --> LABS
```

---

## Study Areas & Dedicated Labs

| # | Section | Core Scope & Capabilities | Linked Lab | Level |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [OSINT Fundamentals](/osint/osint-fundamentals/) | Intelligence cycle, PIRs & collection planning, Admiralty source grading, corroboration, OPSEC, ethics & legal compliance | [OSINT-LAB-01: Intelligence Cycle & Collection Plan](/osint/labs/osint-lab-01-intelligence-cycle-and-collection-plan/) | Beginner |
| **02** | [Reconnaissance & Footprinting](/osint/reconnaissance-footprinting/) | Passive vs. authorized active recon, DNS enumeration, Certificate Transparency, ASN/IP mapping, subdomain & attack surface discovery | [OSINT-LAB-02: Domain Reconnaissance](/osint/labs/osint-lab-02-domain-reconnaissance/) | Beginner → Intermediate |
| **03** | [SOCMINT (Social Media Intelligence)](/osint/socmint/) | Public profile analysis, account correlation, geolocation & temporal reasoning, relationship mapping, and dated platform collection guides | [OSINT-LAB-03: SOCMINT Investigation](/osint/labs/osint-lab-03-socmint-investigation/) | Intermediate |
| **04** | [Threat Intelligence (CTI)](/osint/threat-intelligence/) | IOC collection/classification/enrichment, Indicators vs. Intelligence, TTP & MITRE ATT&CK mapping, actor profiling, campaigns, and feeds | [OSINT-LAB-04: Threat Intelligence Investigation](/osint/labs/osint-lab-04-threat-intelligence-investigation/) | Intermediate |
| **05** | [Investigation Methodologies](/osint/investigation-methodologies/) | Structured Analytic Techniques (ACH, Key Assumptions Check), link analysis, timeline construction, intelligence reporting & fictional case studies | [OSINT-LAB-05: Link Analysis & ACH](/osint/labs/osint-lab-05-link-analysis-and-structured-investigation/) | Intermediate → Advanced |
| **06** | [Tooling & Automation](/osint/tooling-automation/) | 10-part guides for SpiderFoot, Maltego, Recon-ng, theHarvester, Amass, Subfinder, Nuclei + modular Python & Bash automation pipelines | [OSINT-LAB-06: OSINT Automation Pipeline](/osint/labs/osint-lab-06-osint-automation-pipeline/) | Intermediate |
| **07** | [Hands-On OSINT Labs](/osint/labs/) | Six workshop-oriented synthetic-data laboratories covering planning, domain recon, SOCMINT, CTI, ACH link analysis, and automation | Labs 01–06 | Beginner → Advanced |

---

## Learning Materials & Preserved Reference

- **OSINT Methodology Frameworks:** [Intelligence Cycle & Planning](/osint/osint-fundamentals/01-intelligence-cycle-and-collection-planning/) · [Source Evaluation & OPSEC](/osint/osint-fundamentals/02-source-evaluation-opsec-and-ethics/) · [Structured Analytic Techniques & ACH](/osint/investigation-methodologies/01-structured-analytic-techniques-and-ach/)
- **Platform-Specific Public Collection Guides:** [Platform Collection Guides (Verified 2026-12-09)](/osint/socmint/02-platform-collection-guides/)
- **Automation Scripting Examples:** [Python & Bash OSINT Automation](/osint/tooling-automation/03-python-and-bash-osint-automation/)
- **Investigation Case Studies:** [Fictional OSINT & CTI Case Studies](/osint/investigation-methodologies/03-investigation-case-studies/)
- **Tool Installation & Configuration:** [Frameworks (SpiderFoot, Maltego, Recon-ng, theHarvester)](/osint/tooling-automation/01-osint-frameworks-spiderfoot-maltego-reconng/) · [Recon Scanners (Amass, Subfinder, Nuclei)](/osint/tooling-automation/02-recon-scanners-amass-subfinder-nuclei/)
- **Preserved CTF & Quick-Reference Compendium:** [OSINT Fundamentals (Legacy CTF Reference)](/osint/fundamentals/) — Preserved intact for rapid indicator/dork lookup and CTF challenge patterns.

---

*OrchidLabs — Technical Knowledge Base. All materials are provided strictly for lawful educational and authorized security research.*
