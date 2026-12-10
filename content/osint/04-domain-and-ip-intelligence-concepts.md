---
title: "04. Domain and IP Intelligence Concepts"
linkTitle: "04. Domain and IP Intelligence Concepts"
weight: 40
description: "Understand how public DNS records, RDAP/WHOIS registration data, IP addresses, Autonomous System Numbers (ASNs), and Certificate Transparency logs passively reveal internet infrastructure."
level: "Basic"
tags:
  - osint
  - dns
  - rdap
  - asn
  - certificate-transparency
---

## Introduction

### What You Will Learn
- What **DNS records**, **RDAP/WHOIS** registration data, **IP addresses & ASNs**, and **Certificate Transparency (CT) logs** are.
- What each of these public technical registries reveals *passively* about internet-facing infrastructure.
- How defenders use these public records to verify their own domain configurations and spot unexpected exposure.

### Why It Matters
For the internet to route traffic, deliver email, and verify HTTPS encryption, organizations must publish technical records in global public registries. Understanding these foundational records helps beginners see how domains, servers, and certificates connect—without ever probing or scanning a target system.

### Prerequisites
- Completion of [03. Search Techniques](/osint/03-search-techniques/).
- Helpful background: Basic [Networking](/networking/) concepts (IP addresses and DNS).

## Fundamentals

Whenever you visit `https://example.com`, your browser relies on several public internet systems working together:
1. **Registration data (RDAP/WHOIS)** records who registered the domain name, through which registrar, and when it expires.
2. **DNS (Domain Name System)** translates human-readable domain names into IP addresses and lists services like email servers.
3. **IP allocations and ASNs** identify which network operator (such as an ISP or cloud provider) announces a given block of IP addresses on the internet.
4. **Certificate Transparency (CT) logs** publicly record HTTPS (TLS) certificates issued by trusted Certificate Authorities so misissued certificates can be detected.

All four systems are public by design so the internet can operate reliably and transparently.

## Core Concepts

### How Public Infrastructure Records Connect

```mermaid
flowchart TD
    Dom["Domain Name<br/>example.com"] --> Reg["RDAP / WHOIS<br/>Registrar, dates, nameservers"]
    Dom --> DNS["Public DNS Records<br/>A/AAAA, MX, TXT, NS"]
    Dom --> CT["Certificate Transparency Logs<br/>Publicly issued TLS certificates & hostnames"]
    DNS --> IP["Public IP Address<br/>e.g., 192.0.2.10"]
    IP --> ASN["IP Block & ASN<br/>e.g., AS64496 Network Operator"]
```

### 1. Public DNS Records

DNS acts as the internet's public directory. Different DNS record types passively reveal high-level architectural choices:

| Record Type | Purpose | What It Passively Reveals |
|---|---|---|
| **A / AAAA** | Maps a domain to an IPv4 (`A`) or IPv6 (`AAAA`) address | Which hosting provider or CDN serves the website |
| **MX** | Lists Mail Exchanger servers that accept email | Which email service handles incoming mail (e.g., cloud email vs. self-hosted) |
| **NS** | Identifies authoritative Name Servers | Which DNS provider manages the domain's records |
| **TXT** | Holds arbitrary text strings for verification and email policy | Public email authentication policies (SPF, DMARC) and third-party service verification tokens |
| **CNAME** | Creates an alias pointing one hostname to another | Whether a subdomain points to a third-party SaaS or cloud service |

### 2. RDAP and WHOIS Registration Data

- **WHOIS** is the legacy text-based protocol for querying domain and IP registration records.
- **RDAP (Registration Data Access Protocol)**, standardized in RFC 7480, is the modern HTTP/JSON replacement for WHOIS. It provides structured, consistent output and better privacy handling.

Because of modern privacy regulations (such as GDPR) and registrar privacy services, personal owner details are commonly redacted. Even when redacted, public RDAP records still show:
- Registrar name and abuse contact
- Creation date, last updated date, and expiration date
- Domain status flags (such as transfer locks)
- Authoritative nameservers

### 3. IP Addresses and Autonomous System Numbers (ASNs)

Public IP addresses are allocated in blocks by five **Regional Internet Registries (RIRs)**: ARIN (North America), RIPE NCC (Europe/Middle East/Central Asia), APNIC (Asia-Pacific), LACNIC (Latin America/Caribbean), and AFRINIC (Africa).

An **Autonomous System Number (ASN)** is a unique identifier assigned to a network operator (such as an ISP, university, or cloud provider) that announces IP address blocks over the global internet via BGP routing. Looking up an IP address's ASN tells you *which organization or cloud provider operates the network*—not necessarily the physical location of a person.

### 4. Certificate Transparency (CT) Logs

To make HTTPS trustworthy, modern browsers require publicly trusted TLS certificates to be logged in public, append-only **Certificate Transparency (CT) logs**.

- **Why CT exists:** Domain owners can monitor CT logs to detect unauthorized or mistakenly issued certificates for their domains.
- **What CT reveals passively:** Certificate issuer (CA), validity dates, and the hostnames (including subdomains) listed on public certificates.

## Practical Examples

All examples below use safe documentation identifiers reserved by internet standards: `example.com` (RFC 2606), `192.0.2.10` (RFC 5737), and `AS64496` (RFC 5398).

### Example 1: Interpreting a Conceptual Public Infrastructure Summary

Imagine reviewing the public records for a fictional organization using `example.com`:

| Record Source | Sample Public Observation | Beginner Interpretation |
|---|---|---|
| **RDAP** | Created 1995; registrar listed; registrant redacted | Long-established domain using standard privacy redaction |
| **DNS (`NS`)** | Managed by a major cloud DNS provider | DNS hosting is outsourced rather than self-hosted |
| **DNS (`MX` & `TXT`)** | Cloud mail provider listed; `v=spf1` and `_dmarc` TXT records present | Organization uses cloud email and publishes anti-spoofing policies |
| **IP / ASN** | `192.0.2.10` announced by `AS64496` (Example Hosting Network) | Web server sits behind a third-party hosting or CDN network |
| **CT Log** | Recent TLS certificates issued for `example.com` and `www.example.com` | Standard HTTPS coverage; no unexpected public subdomains observed |

### Example 2: Defensive Self-Audit Checklist for Domain Owners

If you own a domain, you can passively verify your own hygiene without any intrusive scanning:
1. **Check your RDAP record:** Confirm your renewal date is not approaching and your registrar lock status is active.
2. **Review your DNS `TXT` records:** Verify your SPF and DMARC records are present and remove leftover verification tokens from services you no longer use.
3. **Inspect CT logs for your domain:** Confirm that every recently issued certificate belongs to a legitimate service you recognize.

## Knowledge Check

1. **Why is RDAP replacing legacy WHOIS?**
   <details>
   <summary>Show Answer</summary>
   RDAP (standardized in RFC 7480) uses HTTP and structured JSON responses, supports internationalization, and provides standardized access and privacy controls compared to WHOIS's unstructured plain text.
   </details>

2. **What can public DNS `MX` and `TXT` records reveal passively about a domain?**
   <details>
   <summary>Show Answer</summary>
   `MX` records identify which mail servers receive email for the domain, while `TXT` records often contain email security policies (like SPF and DMARC) and verification strings showing third-party services linked to the domain.
   </details>

3. **What does an Autonomous System Number (ASN) identify?**
   <details>
   <summary>Show Answer</summary>
   An ASN identifies the network operator (such as an ISP, cloud provider, or large institution) that manages and announces a set of public IP address blocks on the global internet.
   </details>

4. **Why were Certificate Transparency (CT) logs created, and how do defenders benefit from them?**
   <details>
   <summary>Show Answer</summary>
   CT logs were created to make public TLS certificate issuance transparent and auditable. Defenders monitor CT logs to detect unauthorized certificates and maintain an accurate inventory of public hostnames under their own domains.
   </details>

## Further Reading

- [RFC 7480 — HTTP Usage in the Registration Data Access Protocol (RDAP)](https://datatracker.ietf.org/doc/html/rfc7480) — Primary IETF specification for RDAP.
- [crt.sh — Certificate Transparency Log Search](https://crt.sh/) — Public web interface for inspecting Certificate Transparency logs.
- [IANA — Number Resources & Regional Internet Registries](https://www.iana.org/numbers) — Overview of global IP address and ASN allocation.
- [Cloudflare Learning Center — What Is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/) — Beginner-friendly explanation of DNS record types.
- **Next Module:** [05. Social Media Intelligence Concepts](/osint/05-social-media-intelligence-concepts/)
