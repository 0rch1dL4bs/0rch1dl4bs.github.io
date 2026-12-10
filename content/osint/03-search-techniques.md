---
title: "03. Search Techniques"
linkTitle: "03. Search Techniques"
weight: 30
description: "Build practical search engine literacy using currently supported search operators to locate public documentation and audit your own organization's public web exposure."
level: "Basic"
tags:
  - osint
  - search-techniques
  - search-operators
  - exposure-audit
---

## Introduction

### What You Will Learn
- How search engines index public web pages and why precision queries outperform generic keywords.
- How to use **currently supported** search operators: `site:`, `"exact phrase"`, `filetype:`, `-exclude`, `intitle:`, and `inurl:`.
- How to combine operators safely to locate official documentation or audit your own domain's public exposure.

### Why It Matters
Most people type loose sentences into a search bar and stop on page one. Learning structured search operators lets you cut through noise in seconds—whether you are locating an official PDF manual, finding a specific technical guide, or checking if your own website accidentally left sensitive public documents indexed by search engines.

### Prerequisites
- Completion of [02. Information Sources](/osint/02-information-sources/).
- Access to a standard web search engine.

## Fundamentals

Search engines continuously crawl publicly accessible pages, read their titles, URLs, visible text, and public file types (such as PDF or CSV), and store that information in a searchable index.

**Search operators** are short keywords or symbols that tell the search engine *where* to look inside its index—such as restricting results to a single domain, requiring an exact phrase, or excluding noisy terms.

Keep two important rules in mind:
1. **Operators vary slightly by search engine** and can change over time. Always stick to core, actively supported operators and test your query carefully.
2. **Search engines only show what is publicly indexed.** Just because a file appears in search results does *not* automatically mean you have permission to exploit, download private data from, or redistribute it—especially if it looks misconfigured. Use exposure checks on **your own domains** or authorized assets.

## Core Concepts

### Currently Supported Core Search Operators

| Operator | Syntax Example | What It Does | Common Beginner Use Case |
|---|---|---|---|
| **`site:`** | `site:example.com` | Restricts results to a specific domain, subdomain, or top-level domain (like `.gov` or `.edu`) | Reviewing all publicly indexed pages under your own domain |
| **`"exact phrase"`** | `"incident response checklist"` | Matches words together in that exact order | Finding exact titles, error messages, or document names |
| **`filetype:`** | `filetype:pdf` | Restricts results to a specific indexed document format (such as `pdf`, `docx`, `xlsx`, `txt`) | Finding official manuals, guides, or public reports |
| **`-exclude`** | `python tutorial -video` | Removes results containing the excluded word or operator (for example, `-site:example.org`) | Filtering out unrelated topics or noisy subdomains |
| **`intitle:`** | `intitle:"security policy"` | Matches terms that appear in the HTML `<title>` of the page | Locating dedicated documentation or policy pages |
| **`inurl:`** | `inurl:docs` | Matches terms that appear inside the web address (URL) | Narrowing results to documentation, support, or status sections |

### How Layered Queries Narrow Results

Combining two or three simple operators dramatically reduces irrelevant results without requiring complicated syntax.

```mermaid
flowchart LR
    Q1["Broad Query<br/>security policy"] --> Q2["Add Domain Scope<br/>site:example.com security policy"]
    Q2 --> Q3["Add Format Filter<br/>site:example.com security policy filetype:pdf"]
    Q3 --> Q4["Exclude Noise<br/>site:example.com security policy filetype:pdf -draft"]
```

### Best Practices for Clean Queries
- **Do not put a space after the colon:** Write `site:example.com`, not `site: example.com`.
- **Start simple, then narrow:** Add one operator at a time so you can see how each filter changes the results.
- **Avoid over-constraining:** Stacking too many operators at once can cause search engines to drop terms or return zero results.
- **Compare across engines when needed:** Different search engines index different subsets of the web and rank pages differently.

## Practical Examples

All examples below are safe, passive queries intended for locating public documentation or self-auditing a domain you own (represented here by the RFC 2606 documentation domain `example.com`).

### Example 1: Finding Official Public Documentation

Suppose you want an official PDF guide about password or cybersecurity basics from a `.gov` authority:

```text
site:cisa.gov "cybersecurity" filetype:pdf
```

- `site:cisa.gov` restricts results to CISA's official domain.
- `"cybersecurity"` keeps results focused on that exact term.
- `filetype:pdf` surfaces downloadable official guides and fact sheets.

### Example 2: Self-Auditing Your Own Domain's Public Pages

If you maintain `example.com`, you can periodically check what search engines have publicly indexed under your domain:

```text
site:example.com -inurl:www
```

- `site:example.com` lists indexed pages across the domain and its subdomains.
- `-inurl:www` hides the main `www.example.com` pages so you can easily spot other indexed subdomains (such as an old `staging.example.com` or `docs.example.com` that you forgot was public).

### Example 3: Checking for Publicly Indexed Files on Your Own Site

To verify that only intended public documents (such as brochures or manuals) are indexed on `example.com`:

```text
site:example.com filetype:pdf
```

Or to check for specific policy pages by title:

```text
site:example.com intitle:"privacy policy"
```

If an internal document appears on your own domain during a self-audit, remove it from public hosting, adjust access controls, and request re-indexing or removal through the search engine's webmaster tools.

## Knowledge Check

1. **Why should you avoid placing a space between `site:` and the domain name (e.g., `site: example.com`)?**
   <details>
   <summary>Show Answer</summary>
   Search engines require no space after the colon to recognize `site:example.com` as an operator. Adding a space may cause the engine to treat the words as ordinary keywords instead of a domain filter.
   </details>

2. **Which query would find PDF documents containing the exact phrase `acceptable use policy` on `example.com`, excluding any pages containing the word `archive`?**
   <details>
   <summary>Show Answer</summary>
   `site:example.com "acceptable use policy" filetype:pdf -archive`
   </details>

3. **How can a defender use `site:example.com -inurl:www` safely?**
   <details>
   <summary>Show Answer</summary>
   It helps the owner of `example.com` discover publicly indexed subdomains other than `www`, making it easier to spot forgotten test, legacy, or staging sites that should not be exposed publicly.
   </details>

4. **What is the difference between `intitle:` and `inurl:`?**
   <details>
   <summary>Show Answer</summary>
   `intitle:` searches for keywords inside the web page's title tag, while `inurl:` searches for keywords inside the page's web address (URL).
   </details>

## Further Reading

- [Google Search Help — Refine Web Searches](https://support.google.com/websearch/answer/2466433) — Official documentation for supported search operators.
- [CISA — Free Cybersecurity Services and Tools](https://www.cisa.gov/resources-tools/resources/free-cybersecurity-services-and-tools) — Official government resources for defensive awareness.
- **Next Module:** [04. Domain and IP Intelligence Concepts](/osint/04-domain-and-ip-intelligence-concepts/)
