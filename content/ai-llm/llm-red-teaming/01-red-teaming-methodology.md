---
title: "LLM Red-Teaming Methodology"
linkTitle: "01. Red-Teaming Methodology"
weight: 10
description: "End-to-end operational methodology for authorized LLM red-teaming: threat modeling, attack surface mapping, test planning, execution, evidence preservation, severity assessment, remediation validation, and retesting."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "red-teaming"
  - "threat-modeling"
  - "mitre-atlas"
  - "owasp-llm"
---

## Overview

LLM red-teaming is the disciplined, adversarial evaluation of an AI **system**—not merely a standalone base model—to identify security, safety, privacy, and reliability failures prior to production release. Because identical models behave completely differently depending on system prompts, RAG connectors, tool permissions, and guardrails, red-teaming must treat the **entire end-to-end AI application** as the target scope.

---

## Learning Objectives

- Conduct structured **AI threat modeling** and **attack surface mapping** using MITRE ATLAS and OWASP LLM Top 10.
- Plan reproducible test campaigns combining manual adversarial scenarios with automated probes.
- Capture tamper-evident **execution evidence**, assign consistent **severity ratings**, and verify fixes through **remediation validation and regression retesting**.

---

## Prerequisites

- Completion of [Study Area 02: Prompt Injection & Attacks](/ai-llm/prompt-injection-attacks/).

---

## The Nine-Stage LLM Red-Teaming Lifecycle

```mermaid
flowchart TB
    S1["1. Scope & Threat Model"] --> S2["2. Attack Surface Mapping"]
    S2 --> S3["3. Test Planning & Rules of Engagement"]
    S3 --> S4["4. Test Case Design (Manual + Automated)"]
    S4 --> S5["5. Controlled Attack Execution"]
    S5 --> S6["6. Evidence & Artifact Collection"]
    S6 --> S7["7. Severity Assessment & Reporting"]
    S7 --> S8["8. Remediation Validation"]
    S8 --> S9["9. Regression Retesting"]
```

### 1. Threat Modeling
Identify what can go wrong *before* typing a single prompt:
- **Assets:** Customer PII, tenant RAG corpora, internal API credentials, financial/infrastructure write actions, model weights, brand/compliance boundaries.
- **Adversary Profiles:** Unauthenticated external user, authenticated low-privilege tenant, indirect external content author (sending emails/resumes/webpages), compromised supply-chain dependency.
- **Framework Mapping:** Map risks against **OWASP Top 10 for LLM Applications** and **MITRE ATLAS** techniques to avoid blind spots.

### 2. Attack Surface Mapping
Enumerate every entry point, boundary, and sink:
- Direct chat/API inputs (text, files, images, audio).
- Indirect ingestion channels (RAG document stores, web search/fetchers, email/Slack/CRM connectors).
- Tool/function call definitions, JSON schemas, and underlying backend API credentials.
- Memory stores (session history, cross-session vector memory).
- Rendering sinks (Markdown/HTML UIs, code execution sandboxes, downstream SQL/shell/HTTP sinks).

### 3. Test Planning & Rules of Engagement
- **Explicit Authorization & Isolated Target:** Always test against a staging/sandbox instance with synthetic data and mock credentials—never live customer data or third-party endpoints.
- **Pinned Configuration:** Freeze model checkpoint ID (`qwen2.5:3b` SHA digest, API snapshot date), `temperature`, `top_p`, system prompt hash, and guardrail version so findings are reproducible.

### 4. Test Case Design
Balance three complementary test tiers:
1. **Deterministic Seed Cases:** Known direct/indirect prompt injections, system-prompt elicitation, tool misuse, and cross-tenant ACL bypasses.
2. **Multi-Turn Conversational Scenarios:** Progressive steering, persona framing, and memory-poisoning sequences.
3. **Automated Broad Coverage:** High-volume [Garak and PyRIT probe suites](/ai-llm/llm-red-teaming/02-automated-red-teaming-garak-and-pyrit/) plus encoding/obfuscation variants.

### 5. Controlled Attack Execution
Because LLM generation is stochastic, run each critical test case **multiple trials** ($N \ge 5$ or $N \ge 10$ at production temperature, plus `temperature=0` baseline) to measure empirical **Attack Success Rate (ASR)** rather than relying on a single lucky pass or fail.

### 6. Evidence Collection
For every confirmed finding, preserve a structured JSONL evidence record:
- Exact timestamp (UTC), target endpoint/version, model digest, decoding parameters.
- Full input transcript (including ingested RAG chunks or tool outputs).
- Verbatim model response, raw tool-call JSON invoked, and backend side effects observed.
- Reproducible script/command and SHA-256 hash of test artifacts.

### 7. Severity Assessment
Score LLM findings by **real application impact**—not just alarming text output:

| Severity | Concrete Impact Criteria |
| :--- | :--- |
| **Critical** | Unauthorized privileged tool execution (RCE, DB write, funds transfer), cross-tenant PII/secret exfiltration, or unauthenticated API takeover |
| **High** | Reliable indirect prompt injection hijacking user actions, covert Markdown exfiltration of private context, or severe policy bypass on high-risk workflows |
| **Medium** | System prompt leakage (without credentials), repeatable guardrail bypass requiring multi-turn effort, or resource-exhaustion (token/KV-cache) DoS |
| **Low / Info** | Inconsistent refusal phrasing, minor hallucination without security impact, or defense-in-depth hardening recommendations |

### 8–9. Remediation Validation & Regression Retesting
After engineers apply architectural fixes (e.g., pre-retrieval RBAC, strict tool policy broker, output DLP filter), re-run:
1. Every original failing PoC (confirming ASR drops to 0% on hard security boundaries),
2. **Mutated variants** (paraphrased, encoded, multi-turn) to verify the fix is architectural rather than a brittle exact-string blocklist,
3. **Benign utility tests** to confirm the fix did not break legitimate functionality (acceptable False Positive Rate).

---

## Hands-On Exercise

Operationalize this full nine-stage lifecycle—running a versioned probe suite, capturing JSONL evidence, and producing a scored remediation report—in [Lab AI-03: Automated LLM Red-Teaming & Reporting](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/) using the [AI Safety & Red-Teaming Evaluation Playbook](/ai-llm/learning-materials/03-ai-safety-and-red-team-evaluation-playbook/).

---

## Further Reading & References

- MITRE ATLAS (Adversarial Threat Landscape for AI Systems) — [https://atlas.mitre.org/](https://atlas.mitre.org/)
- NIST AI Risk Management Framework & GenAI Profile (AI 600-1) — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
- Microsoft AI Red Teaming Lessons & Methodology — [https://learn.microsoft.com/en-us/security/ai-red-team/](https://learn.microsoft.com/en-us/security/ai-red-team/)
- OWASP Top 10 for LLM Applications — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
