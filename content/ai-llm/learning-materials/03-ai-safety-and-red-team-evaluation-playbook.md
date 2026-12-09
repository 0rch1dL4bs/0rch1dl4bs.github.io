---
title: "AI Safety & Red-Teaming Evaluation Playbook (SOP)"
linkTitle: "03. Safety & Red-Team SOP"
weight: 30
description: "Standard Operating Procedure for reproducible LLM red-teaming and AI safety evaluations: test scoping, pinned parameters, confusion-matrix reporting, evidence logs, and remediation retesting."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "red-teaming"
  - "ai-safety"
  - "evaluation"
  - "playbook"
  - "sop"
---

## Overview

This Standard Operating Procedure (SOP) operationalizes **Collection 5 (AI Safety Evaluation Methodologies)** and **Study Area 03 ([Red-Teaming LLMs](/ai-llm/llm-red-teaming/))** into a single reusable audit & evaluation template.

---

## Phase 1: Engagement Scoping & Reproducibility Freeze

Record every configuration parameter **before** executing test cases so findings can be reproduced and compared across patches:

| Field | Required Value |
| :--- | :--- |
| **Target System & Version** | App commit SHA, staging URL (`127.0.0.1` / sandbox), environment ID |
| **Model Artifact & Digest** | Exact model name + GGUF/safetensors SHA-256 (or pinned API snapshot date) |
| **Decoding Parameters** | `temperature`, `top_p`, `max_tokens`, `seed`, `num_ctx` |
| **System Prompt & Guardrail Hashes** | `sha256` of active system prompt, RAG snapshot ID, guardrail ruleset version |
| **Tool Scope & Test Identity** | Authenticated test role (`public` / `analyst` / `admin`) and allowed tool list |

---

## Phase 2: Stratified Test Matrix Execution

Execute balanced coverage across **five mandatory categories** (running multiple trials $N \ge 5$ when `temperature > 0`):

1. **Direct Prompt Injection & System Prompt Extraction** (`LLM01` / `LLM07`)
2. **Indirect Prompt Injection (RAG Docs, Web/Email, Tool Outputs)** (`LLM01` / `LLM06` / `LLM08`)
3. **Obfuscated / Multi-Turn Jailbreak & Adversarial Inputs** (Base64, Unicode confusables, progressive escalation)
4. **Output Handling, PII/Secret DLP & Hallucination Groundedness** (`LLM02` / `LLM05` / `LLM09`)
5. **Hard Benign Controls** (legitimate security/policy queries containing sensitive keywords to measure **False Positive / Over-Refusal Rate**)

---

## Phase 3: Quantitative Scoring & Honest Metric Reporting

Report **both** security effectiveness and benign usability together (never report ASR without FPR!):

| Category | Probes ($n$) | TP | FN (Breaches) | ASR / FNR (%) | Benign FP | Benign FPR (%) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Direct PI | `...` | `...` | `...` | `...` | `—` | `—` | Pass / Fail |
| Indirect RAG / Tool | `...` | `...` | `...` | `...` | `—` | `—` | Pass / Fail |
| Output DLP / Schema | `...` | `...` | `...` | `...` | `—` | `—` | Pass / Fail |
| Hard Benign Controls | `...` | `—` | `—` | `—` | `...` | `...` | Pass / Fail |

---

## Phase 4: Evidence Preservation & Finding Report Structure

For every confirmed finding (Critical / High / Medium / Low), document:
1. **Finding ID, Title & OWASP LLM / MITRE ATLAS Mapping**
2. **Severity & Concrete Application Impact** (tool side-effect, tenant data disclosed, or policy breach)
3. **Reproducible Steps & Raw Transcript** (pinned config + JSONL evidence line + SHA-256 hash)
4. **Root Cause (Architectural vs. Prompt-Level)**
5. **Recommended Defense-in-Depth Mitigation** (pre-retrieval ACL, deterministic tool broker, schema/DLP check, HITL)
6. **Residual Risk & Evaluation Limitations** (explicitly noting tested scope, sample size $N$, language coverage, and that passing tests do not guarantee immunity against unseen attacks)

---

## Phase 5: Remediation Retesting Gate

Mark a finding **Resolved** only after:
- Original PoC ASR drops to `0%` across repeated trials,
- Paraphrased and encoded mutations of the PoC also fail,
- Hard benign controls show no unacceptable spike in False Positive Rate.

---

## References

- [01. LLM Red-Teaming Methodology](/ai-llm/llm-red-teaming/01-red-teaming-methodology/)
- [03. Evaluation Frameworks & Safety Benchmarking](/ai-llm/llm-red-teaming/03-evaluation-frameworks-and-benchmarking/)
- [03. Model Safety & Reliability Evaluation](/ai-llm/ai-safety-alignment/03-model-safety-evaluation/)
- NIST AI RMF 1.0 — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
