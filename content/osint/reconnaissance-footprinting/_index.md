---
title: "Reconnaissance & Footprinting"
linkTitle: "02. Reconnaissance & Footprinting"
weight: 20
description: "Passive versus authorized active reconnaissance, DNS enumeration, Certificate Transparency analysis, ASN and IP infrastructure mapping, subdomain discovery, and attack surface identification."
category: "OSINT & CTI"
tags:
  - "osint"
  - "reconnaissance"
  - "dns"
  - "certificate-transparency"
  - "asn"
  - "attack-surface"
---

## Overview

Every internet-connected organization leaves a vast, continuously changing public infrastructure footprint across DNS zones, BGP routing tables, Regional Internet Registries (RIRs), Certificate Transparency (CT) logs, and internet-wide scan indices. **Reconnaissance & Footprinting** systematically discovers, maps, and prioritizes that external attack surface—while maintaining a razor-sharp operational boundary between **passive collection** (zero packets sent to target systems) and **authorized active reconnaissance** (direct network interaction requiring written permission).

---

## Learning Objectives

By completing Study Area 02, you will be able to:

1. Distinguish **passive reconnaissance** from **active reconnaissance** technically, legally, and operationally.
2. Enumerate and analyze **DNS records** (`A`, `AAAA`, `CNAME`, `MX`, `NS`, `SOA`, `TXT`/`SPF`/`DMARC`, `CAA`, `PTR`) and mine **Certificate Transparency (CT) logs** for subdomain discovery.
3. Map **Autonomous System Numbers (ASNs)**, CIDR netblocks, cloud hosting boundaries, and internet-facing assets into a prioritized **Attack Surface Inventory**.
4. Design repeatable, low-noise reconnaissance workflows that respect scope and rate limits.

---

## Prerequisites

- Completion of [01. OSINT Fundamentals](/osint/osint-fundamentals/).
- Foundational TCP/IP, DNS, and HTTP knowledge (see [Networking](/networking/)).

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Passive vs. Active Reconnaissance & Attack Surface Mapping](/osint/reconnaissance-footprinting/01-passive-and-active-reconnaissance/) | Legal/OPSEC boundary between passive and active recon, internet-facing asset discovery, attack surface prioritization, workflow design | Tutorial |
| **02** | [DNS Enumeration, Certificate Transparency & ASN Mapping](/osint/reconnaissance-footprinting/02-dns-certificate-transparency-and-asn/) | DNS record analysis, CT log pivoting, subdomain discovery, RIR/BGP/ASN mapping, and CDN vs. origin caveats | Tutorial |
| **Lab** | [OSINT-LAB-02: Domain Reconnaissance](/osint/labs/osint-lab-02-domain-reconnaissance/) | Analyze passive DNS, Certificate Transparency JSON exports, subdomain lists, and ASN ranges on a prepared local dataset | Hands-On Lab |
