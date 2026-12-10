---
title: "02. Information Sources"
linkTitle: "02. Information Sources"
weight: 20
description: "Explore the major categories of publicly available OSINT sources—government registries, archives, technical databases, corporate filings, and social platforms—and learn how to assess basic source reliability."
level: "Basic"
tags:
  - osint
  - information-sources
  - verification
  - public-records
---

## Introduction

### What You Will Learn
- The five major categories of publicly available information used in OSINT.
- What kinds of facts each category typically provides.
- Basic criteria for evaluating whether a public source is reliable and current.

### Why It Matters
Beginners often look in only one place—usually a search engine or a single social network. Knowing the full landscape of public sources helps you find authoritative primary records instead of relying on second-hand rumors, and helps defenders understand every place where organizational information can appear publicly.

### Prerequisites
- Completion of [01. OSINT Fundamentals](/osint/01-osint-fundamentals/).

## Fundamentals

Public information is not stored in one giant database. It is spread across many independent systems created for completely different reasons: legal transparency, historical preservation, internet routing, academic publishing, and public communication.

A useful distinction in any research is **primary vs. secondary sources**:
- **Primary sources** publish records directly from the original authority (for example, an official government corporate registry, a peer-reviewed paper, or a domain's official DNS record).
- **Secondary sources** summarize, quote, or repackage primary records (for example, a news article reporting on a corporate filing, or a blog post referencing a technical specification).

Whenever possible, verify important facts against a primary source.

## Core Concepts

### Major Categories of Public Information Sources

```mermaid
flowchart TD
    Root["Public Information Sources"] --> Gov["Government & Public Registries"]
    Root --> News["News & Web Archives"]
    Root --> Tech["Technical & Internet Registries"]
    Root --> Corp["Academic & Corporate Filings"]
    Root --> Social["Social & Web Platforms"]
```

| Category | Typical Examples | What They Reveal (Passively) |
|---|---|---|
| **Government & Public Registries** | Business registries, court dockets, patent and trademark offices, public procurement portals, regulatory notices | Official legal names, registration dates, jurisdictions, published licenses, and public filings |
| **News & Web Archives** | Traditional news outlets, press release wires, national libraries, web archives such as the Wayback Machine | Historical timelines, public announcements, and snapshots of how public web pages changed over time |
| **Technical & Internet Registries** | DNS records, RDAP/WHOIS databases, Regional Internet Registries (RIRs), Certificate Transparency logs | Public domain configurations, IP address block allocations, Autonomous System Numbers, and publicly issued TLS certificates |
| **Academic & Corporate Filings** | Annual reports, public financial filings (such as SEC EDGAR), university repositories, published whitepapers | Organizational structure, published research, partnerships, leadership bios, and disclosed risk factors |
| **Social & Web Platforms** | Public websites, company blogs, public code repositories, forums, job boards, public social profiles | Public announcements, community discussions, publicized technology stacks, and user-shared updates |

### Basic Source Reliability Concepts

Because anyone can publish a webpage, OSINT requires evaluating both the **source** and the **information itself**. Beginners can apply four simple checks:

| Check | Question to Ask | Warning Sign |
|---|---|---|
| **Authority** | Who published this, and are they close to the original event or record? | Anonymous repost with no cited origin |
| **Currency** | When was this published or last updated? | Undated page or archived directory from years ago |
| **Corroboration** | Do at least two independent sources agree on the key fact? | Every article copies the exact same single source ("circular reporting") |
| **Bias & Intent** | Why was this published (legal filing, marketing, opinion, satire)? | Promotional claims treated as verified technical facts |

> **Watch out for circular reporting:** If Website A publishes an unverified claim, Website B quotes Website A, and Website C quotes Website B, you do *not* have three independent sources—you still have only one unverified claim.

## Practical Examples

### Example 1: Mapping Questions to the Right Source Category

Suppose you are researching a fictional public company operating `example.com` for basic due diligence or a defensive audit:

- **Question:** *When was the organization officially registered?*
  - **Best Category:** Government & Public Registries (official national or state business registry).
- **Question:** *What did `example.com`'s public homepage announce two years ago?*
  - **Best Category:** News & Web Archives (for example, checking historical snapshots in the Wayback Machine).
- **Question:** *Which mail servers are publicly configured to receive email for `example.com`?*
  - **Best Category:** Technical & Internet Registries (public DNS MX records).
- **Question:** *What public security advisories or open-source projects has the organization published?*
  - **Best Category:** Social & Web Platforms / Official Documentation (official website and verified public repositories).

### Example 2: Simple Beginner Source Verification Log

When documenting public findings for a defensive review or study exercise, keep a clean record of where each fact came from:

| Fact Observed | Source Category | Primary or Secondary? | Date Verified | Confidence |
|---|---|---|---|---|
| `example.com` is reserved for documentation | Technical Registry (IANA / RFC 2606) | Primary | 2026-01-15 | High |
| Blog post claims `example.com` hosts a retail store | Web Platform (Unrelated blog) | Secondary | 2026-01-15 | Low (contradicted by primary RFC) |

## Knowledge Check

1. **What is the difference between a primary source and a secondary source?**
   <details>
   <summary>Show Answer</summary>
   A primary source publishes original records directly from the authoritative entity (such as an official registry, RFC, or original filing), while a secondary source summarizes, interprets, or quotes information originally published elsewhere.
   </details>

2. **Which category of public sources includes DNS records, RDAP data, and Certificate Transparency logs?**
   <details>
   <summary>Show Answer</summary>
   **Technical & Internet Registries.**
   </details>

3. **What is "circular reporting," and why is it risky in OSINT?**
   <details>
   <summary>Show Answer</summary>
   Circular reporting happens when multiple outlets repeat the same unverified claim originating from a single source. It creates a false sense of corroboration even though the underlying fact was never independently verified.
   </details>

4. **Why does the publication date (currency) matter when reviewing public sources?**
   <details>
   <summary>Show Answer</summary>
   Organizations change domains, staff, policies, and infrastructure constantly. Treating outdated public information as current leads to inaccurate conclusions.
   </details>

## Further Reading

- [Internet Archive — Wayback Machine](https://web.archive.org/) — Public digital archive of historical web pages.
- [IANA — Root Zone Database & Reserved Domains](https://www.iana.org/domains/reserved) — Authoritative registry for top-level and documentation domains (including RFC 2606).
- [RFC 7480 — HTTP Usage in the Registration Data Access Protocol (RDAP)](https://datatracker.ietf.org/doc/html/rfc7480) — Standard describing modern public internet registration lookups.
- **Next Module:** [03. Search Techniques](/osint/03-search-techniques/)
