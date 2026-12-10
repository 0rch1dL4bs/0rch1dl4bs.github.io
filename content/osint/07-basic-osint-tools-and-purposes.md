---
title: "07. Basic OSINT Tools and Purposes"
linkTitle: "07. Basic OSINT Tools and Purposes"
weight: 70
description: "A clean, categorized beginner's directory of well-known OSINT tools—explaining what each tool does and why defenders and researchers use it, without advanced workflows."
level: "Basic"
tags:
  - osint
  - tools
  - crt-sh
  - wayback-machine
  - defensive-security
---

## Introduction

### What You Will Learn
- How common OSINT tools are organized by category and purpose.
- What well-known tools—such as `dig`, RDAP lookups, crt.sh, Wayback Machine, Shodan, Censys, ExifTool, Maltego, SpiderFoot, and VirusTotal—are designed to do.
- Why beginners should focus on understanding each tool's **purpose** before worrying about advanced features.

### Why It Matters
Beginners are often overwhelmed by giant lists of hundreds of OSINT tools, many of which are outdated, overlapping, or meant for specialized investigations. Knowing the **role** of a small set of reputable, actively maintained tools makes it easy to recognize what analysts are talking about and choose the right tool for basic defensive checks.

### Prerequisites
- Completion of [04. Domain and IP Intelligence Concepts](/osint/04-domain-and-ip-intelligence-concepts/) and [06. Public Data and Digital Footprints](/osint/06-public-data-and-digital-footprints/).

## Fundamentals

OSINT tools do not create new secret information—they simply query, organize, or display **publicly available records** more conveniently than browsing manually.

At the basic level, remember two guiding principles:
1. **Start with the question, not the tool.** Decide what public fact you need to verify first, then pick the simplest authoritative source.
2. **Scope boundary:** This module introduces what well-known tools are for. Multi-step investigative pipelines, automated scraping, advanced CLI tuning, and active reconnaissance are intentionally outside the OrchidLabs Basic scope.

## Core Concepts

### Categorized Tool Landscape

```mermaid
flowchart TD
    Tools["Basic OSINT Tool Categories"] --> D["Domain & Registration<br/>dig, RDAP, crt.sh"]
    Tools --> W["Web Archives<br/>Wayback Machine"]
    Tools --> I["Internet Exposure Indexes<br/>Shodan, Censys"]
    Tools --> F["File & Reputation Analysis<br/>ExifTool, VirusTotal"]
    Tools --> V["Visual Mapping & Correlation<br/>Maltego, SpiderFoot"]
```

### 1. Domain, DNS, and Certificate Tools

| Tool | Category | Primary Purpose |
|---|---|---|
| **`dig` (Domain Information Groper)** | Command-line DNS utility | Queries public DNS servers to display a domain's published records (`A`, `AAAA`, `MX`, `NS`, `TXT`) |
| **RDAP Lookup Clients / Portals** | Registration data lookup | Queries official Registration Data Access Protocol (RDAP) endpoints to view structured domain or IP registration details |
| **[crt.sh](https://crt.sh/)** | Certificate Transparency search | Searches public Certificate Transparency logs to inspect publicly issued TLS certificates and listed hostnames for a domain |

### 2. Web History and Archiving Tools

| Tool | Category | Primary Purpose |
|---|---|---|
| **[Wayback Machine](https://web.archive.org/)** | Public web archive (Internet Archive) | Stores historical snapshots of public web pages so researchers and site owners can view how a page looked in the past |

### 3. Public Internet Exposure Search Engines

| Tool | Category | Primary Purpose |
|---|---|---|
| **Shodan** | Internet-connected device index | Indexes publicly reachable internet services and banners so defenders can check what their own public IP addresses expose |
| **Censys** | Internet host & certificate index | Indexes public hosts, open services, and TLS certificates across the internet, commonly used for defensive attack-surface awareness |

> **Important Note:** Shodan and Censys maintain their own pre-collected indexes. Viewing an index entry about your own organization is passive; using those findings to connect to or test someone else's exposed service without permission is **not** passive and is unlawful.

### 4. File Metadata and Reputation Tools

| Tool | Category | Primary Purpose |
|---|---|---|
| **ExifTool** | Local metadata inspector | Reads (and can strip) embedded metadata such as EXIF tags from local image, PDF, and document files before you publish them |
| **[VirusTotal](https://www.virustotal.com/)** | Public threat reputation service | Checks file hashes, URLs, domains, and IP addresses against multiple security vendors and public community reports to help spot malicious indicators |

> **Privacy Reminder for VirusTotal:** Files uploaded to public VirusTotal scans become visible to researchers and security subscribers. **Never upload private, confidential, or personal documents**—check only non-sensitive items or file hashes when learning.

### 5. Link Analysis and Overview Platforms

| Tool | Category | Primary Purpose |
|---|---|---|
| **Maltego** | Visual link-analysis platform | Displays relationships between public entities (such as domains, DNS records, and organizations) as visual graphs |
| **SpiderFoot** | Automated OSINT overview tool | Aggregates public data from multiple third-party sources into a single summary view, typically used by authorized security teams auditing their own external footprint |

## Practical Examples

### Example 1: Matching a Beginner Defensive Question to the Right Tool

Practice picking the simplest, safest tool for each scenario using `example.com` as a placeholder for an asset you own:

| Defensive Question | Best-Fit Tool | Why |
|---|---|---|
| "Did our new email SPF record publish correctly in DNS?" | `dig` | Directly checks the live public DNS `TXT` record |
| "Which TLS certificates were recently issued for `example.com`?" | crt.sh | Searches public Certificate Transparency logs passively |
| "What did our `example.com/privacy` page say last year?" | Wayback Machine | Displays archived public snapshots over time |
| "Does a brochure photo I'm about to post contain my phone's GPS coordinates?" | ExifTool (locally) | Inspects embedded EXIF fields on your own file before upload |
| "Is a suspicious URL reported as malicious by major security engines?" | VirusTotal | Aggregates public vendor verdicts without you visiting the risky page directly |

### Example 2: Beginner Tool Hygiene Checklist

Before using any OSINT website or utility:
- Confirm the tool is **actively maintained** and reputable—avoid sketchy websites that ask for unnecessary personal logins or promise "private" data.
- Keep your lookups **strictly passive** and focused on public documentation, `example.com`, or assets you own.
- Never paste confidential company files, private keys, or personal data into third-party online lookup tools.

## Knowledge Check

1. **What is the primary purpose of `crt.sh`?**
   <details>
   <summary>Show Answer</summary>
   `crt.sh` searches public Certificate Transparency (CT) logs so users and defenders can see publicly issued TLS certificates and associated hostnames for a domain.
   </details>

2. **How does the Wayback Machine help during a basic website audit or fact-check?**
   <details>
   <summary>Show Answer</summary>
   It provides historical snapshots of public web pages, allowing you to see how a site's published content, policies, or announcements changed over time.
   </details>

3. **Why should you never upload confidential internal documents to public services like VirusTotal?**
   <details>
   <summary>Show Answer</summary>
   Files uploaded to public VirusTotal scans are shared with security researchers and platform subscribers, which would expose confidential data publicly.
   </details>

4. **What is ExifTool commonly used for in personal and organizational privacy hygiene?**
   <details>
   <summary>Show Answer</summary>
   Inspecting local image and document files for hidden metadata (such as GPS coordinates, camera model, or author names) and removing unnecessary metadata before publishing files online.
   </details>

## Further Reading

- [crt.sh — Certificate Transparency Search](https://crt.sh/) — Official public CT log lookup portal.
- [Internet Archive — Wayback Machine](https://web.archive.org/) — Public digital archive of web history.
- [RFC 7480 — RDAP Protocol Specification](https://datatracker.ietf.org/doc/html/rfc7480) — Standard behind modern registration lookups.
- [CISA — Free Cybersecurity Services and Tools](https://www.cisa.gov/resources-tools/resources/free-cybersecurity-services-and-tools) — Vetted defensive resources maintained by CISA.
- **Next Module:** [08. Legal and Ethical Considerations](/osint/08-legal-and-ethical-considerations/)
