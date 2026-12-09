---
title: "Tooling & Automation"
linkTitle: "06. Tooling & Automation"
weight: 60
description: "Comprehensive 10-part installation, configuration, usage, and OPSEC guides for SpiderFoot, Maltego, Recon-ng, theHarvester, Amass, Subfinder, Nuclei, plus modular Python and Bash OSINT automation scripts."
category: "OSINT & CTI"
tags:
  - "osint"
  - "automation"
  - "spiderfoot"
  - "maltego"
  - "amass"
  - "subfinder"
  - "nuclei"
  - "python"
---

## Overview

Manual OSINT does not scale across hundreds of subdomains, thousands of indicators, or recurring attack-surface monitoring. **Tooling & Automation** teaches both **established open-source/community OSINT tools** and **custom Python/Bash pipelines** that normalize, deduplicate, enrich, and report findings reproducibly—while enforcing strict rate limits, safe API key management, and lawful scope boundaries.

Every major tool guide in this section follows a standardized **10-part operational structure**: Purpose, Architecture, Installation Requirements, Installation (Debian/Ubuntu/Kali), Configuration, Command Examples, Output Interpretation, Limitations & Common Errors, OPSEC Considerations, and Official References.

---

## Learning Objectives

By completing Study Area 06, you will be able to:

1. Install, configure, and operate **SpiderFoot**, **Maltego**, **Recon-ng**, **theHarvester**, **Amass**, **Subfinder**, and **Nuclei** responsibly on Debian/Ubuntu/Kali Linux.
2. Distinguish **passive-only** tool invocations from **active-probing** flags so you never inadvertently scan unauthorized infrastructure.
3. Build modular **Python and Bash automation scripts** for DNS collection, Certificate Transparency parsing, ASN/IP enrichment, IOC normalization, deduplication, JSON/CSV processing, and Markdown reporting—with proper error handling, rate limiting, logging, and environment-based secret management.

---

## Prerequisites

- Completion of [02. Reconnaissance & Footprinting](/osint/reconnaissance-footprinting/) and [04. Threat Intelligence](/osint/threat-intelligence/).
- Linux CLI, Bash, `jq`, and Python 3 fundamentals.

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [OSINT Frameworks: SpiderFoot, Maltego, Recon-ng & theHarvester](/osint/tooling-automation/01-osint-frameworks-spiderfoot-maltego-reconng/) | Complete 10-part installation, configuration, usage, limitations, and OPSEC guides for four classic OSINT frameworks | Tutorial |
| **02** | [Recon & Scanning CLI Tools: Amass, Subfinder & Nuclei](/osint/tooling-automation/02-recon-scanners-amass-subfinder-nuclei/) | Complete 10-part guides for OWASP Amass (v5), ProjectDiscovery Subfinder (v2), and Nuclei (v3) | Tutorial |
| **03** | [Python & Bash OSINT Automation Scripting](/osint/tooling-automation/03-python-and-bash-osint-automation/) | Production-clean modular Python & Bash scripts for CT/DNS/ASN/IOC pipelines, JSON/CSV deduplication, rate limiting, and reporting | Learning Material |
| **Lab** | [OSINT-LAB-06: OSINT Automation Pipeline](/osint/labs/osint-lab-06-osint-automation-pipeline/) | Combine multi-tool outputs, process JSON/CSV, deduplicate assets and IOCs, and generate a structured Markdown investigation report | Hands-On Lab |
