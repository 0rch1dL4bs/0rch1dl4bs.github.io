---
title: "AI Limitations, Privacy, and Security Awareness"
linkTitle: "07. Limitations & Privacy"
weight: 70
description: "Essential AI awareness for beginners: hallucinations, knowledge cutoffs, bias, protecting passwords, API keys, and PII, verifying AI commands/code, and organizational acceptable-use policies."
level: "Basic"
tags:
  - ai
  - llm
  - privacy
  - security-awareness
  - hallucinations
  - basic
---

## Introduction

### What You Will Learn

- Core limitations of LLMs: **hallucinations**, **knowledge cutoffs**, and **training bias**.
- **Data privacy fundamentals:** why you must never paste passwords, API keys, PII, or confidential corporate data into public AI tools.
- Safe habits for **verifying AI-generated commands and code** before running them.
- Basic **organizational AI acceptable-use awareness** for workplaces and schools.

### Why It Matters

Most beginner AI incidents do not come from exotic technology—they come from everyday mistakes like pasting an API key into a public chat window, trusting a fabricated technical citation, or running an unverified command. Good privacy and verification habits protect both you and your organization.

### Prerequisites

- Completed [06. Basic AI Applications in IT and Cybersecurity](/ai-llm/06-basic-ai-applications-in-it-and-cybersecurity/).
- Basic familiarity with [Cybersecurity](/cybersecurity/) principles (such as confidentiality and data protection) is helpful.

## Fundamentals

AI tools are powerful assistants, but they have built-in boundaries that every user must keep in mind:

1. **Hallucinations (Confident Mistakes):** Because LLMs predict plausible text rather than verifying ground truth, they can invent software package names, command options, URLs, or citations that do not exist.
2. **Knowledge Cutoffs:** A model's built-in knowledge ends when its training data was finalized. Unless connected to live verified tools, it will not know about recent software releases, new vulnerabilities, or yesterday's policy changes.
3. **Bias and Inconsistency:** Because models learn from human-written data, they can reflect imbalances, outdated practices, or regional assumptions present in that data. Asking the same question twice can also produce slightly different answers.
4. **Data Exposure Risk:** Text typed into a public cloud AI service leaves your device and may be logged, reviewed for abuse prevention, or used to improve future models depending on the provider's terms and your account settings.

## Core Concepts

### Privacy Decision Flow: Before You Paste

```mermaid
flowchart TD
    IN["Text You Want to Paste into Public AI"] --> Q1{"Contains passwords, API keys, tokens, or private keys?"}
    Q1 -->|"Yes"| STOP1["DO NOT PASTE — Never share credentials"]
    Q1 -->|"No"| Q2{"Contains PII (names, emails, IDs) or confidential work data?"}
    Q2 -->|"Yes"| STOP2["DO NOT PASTE into Public AI — Redact or use approved private/local tools"]
    Q2 -->|"No"| Q3{"Allowed by your organization's AI policy?"}
    Q3 -->|"No"| STOP3["Follow Organization Policy"]
    Q3 -->|"Yes"| OK["Safe to Proceed — Still Verify Output"]
```

### Privacy Decision Matrix

Use this quick reference table to decide what is safe to share with a public AI web chat:

| Data Type | Safe for Public AI Chat? | Recommended Action |
|---|---|---|
| Public textbook concepts (e.g., "What is CIDR?") | Yes | Safe to ask directly |
| Generic, anonymized error messages | Yes | Remove hostnames, usernames, and private IPs first |
| Passwords, SSH private keys, API keys, session cookies | **Never** | Never paste into any AI chat; rotate immediately if accidentally exposed |
| Personally Identifiable Information (PII): full names, addresses, phone numbers, national IDs, medical or financial records | **Never** | Remove or replace with fake placeholder values (e.g., `User A`, `192.0.2.10`) |
| Confidential company source code, internal network diagrams, incident reports, or customer data | **Never (Public AI)** | Follow your company's approved AI policy or use only sanctioned enterprise/local tools |

### Verifying AI-Generated Commands and Code

AI-generated commands and scripts can contain subtle mistakes: deprecated syntax, nonexistent packages, overly broad permissions (like `chmod 777`), or unsafe defaults. Treat every AI-generated snippet as **untrusted draft code** until you verify it:

| Risk Area | What Can Go Wrong | Safe Beginner Habit |
|---|---|---|
| Shell commands | Wrong flag or unintended file deletion | Read every option via `man` / `--help`; test on dummy files first |
| Software packages | AI suggests a nonexistent package name | Verify the package exists on the official repository or vendor docs before installing |
| Security settings | AI suggests disabling a firewall or TLS check "to fix an error quickly" | Never weaken security controls just to silence an error; understand the root cause |
| Code snippets | Hardcoded placeholder credentials or missing input checks | Review line by line and keep secrets in environment variables or a password manager |

### Organizational Acceptable-Use Awareness

Many workplaces, schools, and government agencies maintain an **AI Acceptable Use Policy (AUP)**. Using unapproved public AI tools with work data is often called **Shadow AI**, and it can violate privacy laws or client contracts even when the employee had good intentions.

Before using AI at work or school, check:

- **Which AI tools are approved** (for example, an enterprise account with contractual data protection versus a free consumer account).
- **What data classifications are prohibited** from being entered into external tools.
- **Whether AI-assisted work must be reviewed or disclosed** according to team or academic guidelines.

## Practical Examples

### Sanitizing a Real Log Snippet Before Asking for Help

Never paste raw production logs containing usernames, internal IP addresses, or tokens. Replace sensitive values with safe placeholders first:

**Unsafe (Do NOT paste):**

```text
2026-04-10 09:14:22 srv-payroll-01 sshd[4821]: Failed password for alice.smith from 10.42.8.19 port 51234 ssh2
```

**Sanitized (Safe to ask about the log format):**

```text
2026-04-10 09:14:22 example-server sshd[1000]: Failed password for example-user from 192.0.2.10 port 51234 ssh2
```

Notice that `192.0.2.10` is part of the official documentation IP range (`192.0.2.0/24`, RFC 5737), making it ideal for sanitized networking examples.

### Spot-the-Risk Review Exercise

Practice reviewing an AI-suggested fix before running it:

| Scenario | AI Suggestion | What Is Wrong With It? | Safer Alternative |
|---|---|---|---|
| A local web test script gets a "Permission denied" error | `"Run chmod -R 777 /var/www to fix it quickly."` | `777` gives everyone read, write, and execute access—a major security risk | Check file ownership (`ls -la`) and grant only minimal required permissions |
| A Python script shows a TLS certificate warning | `"Add verify=False to bypass the SSL error."` | Disabling TLS verification exposes connections to interception | Investigate why the certificate is untrusted or install the proper CA certificate |

### Everyday AI Safety Checklist

1. **Protect secrets:** Never enter passwords, API keys, private keys, or PII into public AI tools.
2. **Expect mistakes:** Assume any technical fact, command flag, or package name could be hallucinated until verified.
3. **Check dates:** Remember knowledge cutoffs when asking about recent software versions or current security advisories.
4. **Follow policy:** Use only organization-approved AI tools for workplace or academic data.
5. **Stay accountable:** You—not the AI—are responsible for every command you run and every report you submit.

## Knowledge Check

1. **What is an AI "hallucination," and why should IT beginners watch out for it?**
   <details><summary>Show Answer</summary>
   A hallucination occurs when an LLM generates plausible-sounding but false or invented information—such as a nonexistent command flag, fake software package, or wrong citation. IT beginners must verify outputs against official documentation so they do not rely on fabricated steps.
   </details>

2. **You accidentally pasted a cloud API key into a public AI chat window. What should you do immediately?**
   <details><summary>Show Answer</summary>
   Treat the API key as exposed: immediately revoke and rotate (regenerate) the key in your cloud provider's console, and follow your organization's incident reporting process if it is a workplace credential.
   </details>

3. **Why is disabling TLS verification (`verify=False`) or setting `chmod 777` a bad AI suggestion to accept blindly?**
   <details><summary>Show Answer</summary>
   Both suggestions weaken important security controls just to make an error disappear quickly, leaving systems or network connections unnecessarily exposed.
   </details>

4. **What does "Shadow AI" refer to in an organizational setting?**
   <details><summary>Show Answer</summary>
   Shadow AI refers to employees using unapproved AI tools or personal AI accounts for workplace tasks and data outside organizational oversight and acceptable-use policies.
   </details>

## Further Reading

- [NIST — Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST — Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [IBM — What Are AI Hallucinations?](https://www.ibm.com/think/topics/ai-hallucinations)
- [Stanford HAI — AI Trustworthiness & Policy Explainers](https://hai.stanford.edu/)
- **Domain Complete:** Return to [AI & LLM Basics Overview](/ai-llm/) or explore [Cybersecurity Fundamentals](/cybersecurity/) and [Web3 Basics](/web3/).
