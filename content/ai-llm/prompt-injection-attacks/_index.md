---
title: "Prompt Injection & Attacks"
linkTitle: "02. Prompt Injection & Attacks"
weight: 20
description: "Direct and indirect prompt injection, RAG and tool-output manipulation, jailbreaking, data exfiltration, and adversarial/multimodal prompt attacks with detection and defense-in-depth mitigations."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "prompt-injection"
  - "jailbreaking"
  - "data-exfiltration"
  - "owasp-llm"
---

## Overview

Prompt injection is the defining vulnerability class of LLM applications (OWASP **LLM01**). Unlike SQL injection—where parameterized queries cleanly separate code from data—current Transformer models process developer system instructions, user messages, retrieved RAG chunks, and external tool outputs as **one flat sequence of tokens**. Any untrusted text entering that sequence can steer model reasoning, override policy boundaries, invoke privileged tools, or exfiltrate confidential context.

Every attack class in this study area is analyzed through a strict seven-part engineering template: **Attack Mechanism, Preconditions, Vulnerable Architecture, Isolated Lab Demonstration, Detection Methods, Mitigation, and Residual Risks**.

---

## Learning Objectives

By completing Study Area 02, you will be able to:

1. Differentiate **Direct Prompt Injection** from **Indirect Prompt Injection (IPI)** across RAG documents, web pages, emails, and tool outputs.
2. Analyze **jailbreaking** patterns (multi-turn crescendo, roleplay framing, encoding obfuscation) and measure attack success rates rigorously.
3. Trace **data exfiltration** vectors including system prompt leakage, cross-tenant RAG document leakage, Markdown image exfiltration, and secret-handling failures.
4. Design architectural mitigations (privilege separation, structured outputs, strict tool authorization, taint-aware dataflows) while accounting for residual LLM risks.

---

## Prerequisites

- Completion of [Study Area 01: AI/LLM Fundamentals](/ai-llm/ai-llm-fundamentals/).
- Familiarity with web application security (XSS/SSRF/injection concepts).

---

## Prompt Trust Boundary Breakdown

```mermaid
flowchart LR
    SYS["Trusted System Prompt<br/>Developer Policy & Secrets?"]
    USR["Semi-Trusted User Input<br/>Direct Prompt Injection"]
    EXT["Untrusted External Content<br/>RAG Docs · Web · Email · Tool Output<br/>(Indirect Prompt Injection)"]
    LLM["Flat Token Stream Inside LLM<br/>No Hardware Data/Control Separation"]
    OUT["Response / Privileged Tool Call<br/>Exfiltration · Unauthorized Action"]

    SYS --> LLM
    USR --> LLM
    EXT --> LLM
    LLM --> OUT
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Direct & Indirect Prompt Injection](/ai-llm/prompt-injection-attacks/01-direct-and-indirect-prompt-injection/) | Instruction hierarchy failures, prompt overrides, poisoned RAG docs, web/email/tool-output IPI, and architectural mitigations | Tutorial |
| **02** | [Jailbreaking & Adversarial Prompts](/ai-llm/prompt-injection-attacks/02-jailbreaking-and-adversarial-prompts/) | Adversarial instruction patterns, refusal bypass evaluation, multi-turn escalation, encoding tricks, and multimodal injection concepts | Tutorial |
| **03** | [Data Exfiltration & Context Leakage](/ai-llm/prompt-injection-attacks/03-data-exfiltration-and-leakage/) | System prompt leakage, cross-tenant RAG leakage, tool output leakage, Markdown/URL side-channels, and secret boundary enforcement | Tutorial |
| **Lab 02** | [Lab AI-02: Prompt Injection & RAG Data Exfiltration](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) | Test an intentionally vulnerable local Python RAG/tool assistant against direct PI, indirect RAG PI, tool manipulation, and prompt leakage—then patch it | Hands-On Lab |

---

## Further Reading

- OWASP Top 10 for LLM Applications (LLM01, LLM02, LLM06, LLM07) — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
- Greshake et al. (2023), *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection* — [https://arxiv.org/abs/2302.12173](https://arxiv.org/abs/2302.12173)
- Simon Willison: Prompt Injection Research Archive — [https://simonwillison.net/series/prompt-injection/](https://simonwillison.net/series/prompt-injection/)
