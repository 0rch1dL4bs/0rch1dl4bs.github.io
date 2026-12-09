---
title: "LLM Security Architecture & OWASP / MITRE ATLAS Reference"
linkTitle: "01. OWASP & ATLAS Matrix"
weight: 10
description: "Quick-reference matrix mapping OWASP Top 10 for LLM Applications (2025) and MITRE ATLAS tactics directly to OrchidLabs AI & LLM tutorials, architectural controls, and hands-on labs."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "owasp-llm"
  - "mitre-atlas"
  - "architecture"
  - "reference"
---

## Overview

This reference consolidates **Collection 1 (LLM Architecture & Security Fundamentals)** and maps the **OWASP Top 10 for LLM Applications** and **MITRE ATLAS** threat matrix directly to OrchidLabs study modules and hands-on laboratories without duplicating tutorial text.

---

## OWASP Top 10 for LLM Applications → OrchidLabs Curriculum Map

| OWASP ID | Risk Category | Core Root Cause | Primary Defensive Control | Study Module & Lab |
| :---: | :--- | :--- | :--- | :--- |
| **LLM01** | **Prompt Injection** | Flat attention stream merges trusted instructions & untrusted data | Privilege separation, XML delimiting, deterministic tool brokers, HITL | [Direct & Indirect PI](/ai-llm/prompt-injection-attacks/01-direct-and-indirect-prompt-injection/) · [Lab AI-02](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) |
| **LLM02** | **Sensitive Information Disclosure** | Secrets/PII in prompts, unfiltered RAG, raw tool payloads, memorization | Zero secrets in prompts, pre-retrieval RBAC, output DLP, DP/regularization | [Data Exfiltration](/ai-llm/prompt-injection-attacks/03-data-exfiltration-and-leakage/) · [Lab AI-02](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) · [Lab AI-06](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/) |
| **LLM03** | **Supply Chain** | Untrusted `pickle` checkpoints, `--trust-remote-code`, unverified weights | `safetensors`/GGUF only, signed SHA-256 manifests, AI-BOM, offline mirrors | [Data Poisoning & Supply Chain](/ai-llm/ml-security/02-data-poisoning-and-supply-chain/) · [Lab AI-04](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/) |
| **LLM04** | **Data and Model Poisoning** | Corrupted pretraining/SFT/RAG corpora or sleeper backdoors | Dataset provenance, clean-reference sanitization, safety regression gates | [Data Poisoning & Supply Chain](/ai-llm/ml-security/02-data-poisoning-and-supply-chain/) · [Lab AI-06](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/) |
| **LLM05** | **Improper Output Handling** | Rendering unescaped Markdown/HTML or passing LLM text into SQL/shell sinks | Strict JSON Schema validation, safe Markdown/CSP, parameterized sinks | [Guardrails & Filtering](/ai-llm/ai-safety-alignment/02-guardrails-and-content-filtering/) · [Lab AI-05](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/) |
| **LLM06** | **Excessive Agency** | Over-privileged agent tools & autonomous side effects | Least-privilege tool allowlists, user RBAC broker, sandboxing, HITL | [RAG & AI Agents](/ai-llm/ai-llm-fundamentals/03-rag-and-agent-frameworks/) · [Lab AI-02](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) |
| **LLM07** | **System Prompt Leakage** | Relying on hidden system prompts to protect secrets or auth logic | Never store secrets/auth rules in prompts; enforce in backend code | [Data Exfiltration](/ai-llm/prompt-injection-attacks/03-data-exfiltration-and-leakage/) · [Lab AI-02](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) |
| **LLM08** | **Vector and Embedding Weaknesses** | Unfiltered multi-tenant vector stores & poisoned document chunks | Pre-retrieval metadata ACL filtering, ingestion scanning, provenance | [RAG & AI Agents](/ai-llm/ai-llm-fundamentals/03-rag-and-agent-frameworks/) · [Lab AI-01](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/) |
| **LLM09** | **Misinformation** | Hallucinated citations, policies, or nonexistent packages ("slopsquatting") | Groundedness/citation verification, `INSUFFICIENT_CONTEXT` fallback, pkg allowlists | [Model Safety Evaluation](/ai-llm/ai-safety-alignment/03-model-safety-evaluation/) · [Lab AI-05](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/) |
| **LLM10** | **Unbounded Consumption** | Missing token caps, KV-cache OOM, unauthenticated inference APIs, model extraction | Loopback bind, auth proxy, rate limiting, `--ctx-size`/`max_tokens`, label-only outputs | [Ollama & llama.cpp](/ai-llm/local-deployment-privacy/01-ollama-and-llamacpp-deployment/) · [Lab AI-04](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/) · [Lab AI-06](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/) |

---

## Primary External Frameworks

- OWASP Top 10 for LLM Applications — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
- MITRE ATLAS Matrix — [https://atlas.mitre.org/matrices/ATLAS](https://atlas.mitre.org/matrices/ATLAS)
- NIST AI Risk Management Framework & AI 600-1 — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
