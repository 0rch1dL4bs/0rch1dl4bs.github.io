---
title: "Threat Intelligence (CTI)"
linkTitle: "04. Threat Intelligence"
weight: 40
description: "Cyber Threat Intelligence (CTI) engineering: IOC collection and normalization, Indicators vs. Intelligence, TTP & MITRE ATT&CK mapping, Diamond Model actor profiling, campaign analysis, and threat feed management."
category: "OSINT & CTI"
tags:
  - "osint"
  - "cti"
  - "threat-intelligence"
  - "mitre-attack"
  - "iocs"
  - "stix"
---

## Overview

Raw lists of IP addresses and file hashes are **data, not intelligence**. **Cyber Threat Intelligence (CTI)** converts raw Indicators of Compromise (**IOCs**) and forensic telemetry into contextualized, actionable understanding of adversary **Tactics, Techniques, and Procedures (TTPs)**, infrastructure patterns, campaigns, and strategic intent—enabling defenders to prioritize detections and disrupt attacks higher up the **Pyramid of Pain**.

---

## Learning Objectives

By completing Study Area 04, you will be able to:

1. Distinguish **raw indicators** from **actionable intelligence** and classify, normalize, defang, enrich, and expire IOCs safely.
2. Map observed adversary behaviors accurately to **MITRE ATT&CK** tactics, techniques, and sub-techniques.
3. Profile threat actors and cluster multi-incident campaigns using the **Diamond Model of Intrusion Analysis** while avoiding premature attribution.
4. Ingest, deduplicate, score, and disseminate **threat intelligence feeds** (STIX 2.1, TAXII, MISP, Abuse.ch, OTX) using the **Traffic Light Protocol (TLP 2.0)**.

---

## Prerequisites

- Completion of [01. OSINT Fundamentals](/osint/osint-fundamentals/) and [02. Reconnaissance & Footprinting](/osint/reconnaissance-footprinting/).

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [IOCs, TTPs & MITRE ATT&CK Mapping](/osint/threat-intelligence/01-iocs-ttps-and-mitre-attack/) | Indicators vs. intelligence, Pyramid of Pain, IOC normalization/defanging/enrichment/validation, and MITRE ATT&CK mapping | Tutorial |
| **02** | [Threat Actor Profiling, Campaigns & Intelligence Feeds](/osint/threat-intelligence/02-threat-actor-profiling-campaigns-and-feeds/) | Diamond Model, campaign clustering, attribution pitfalls, open CTI feeds (STIX/TAXII/MISP), lifecycle, and TLP 2.0 dissemination | Tutorial |
| **Lab** | [OSINT-LAB-04: Threat Intelligence Investigation](/osint/labs/osint-lab-04-threat-intelligence-investigation/) | Extract, defang, normalize, enrich, and MITRE ATT&CK-map IOCs from a synthetic incident dataset to produce a TLP-marked CTI summary | Hands-On Lab |
