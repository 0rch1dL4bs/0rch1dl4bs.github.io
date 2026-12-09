---
title: "AI Safety & Alignment"
linkTitle: "05. AI Safety & Alignment"
weight: 50
description: "RLHF, RLAIF, Constitutional AI, runtime input/output guardrails, content filtering, PII detection, and rigorous safety/robustness/bias/hallucination evaluation."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ai-safety"
  - "alignment"
  - "rlhf"
  - "guardrails"
  - "content-filtering"
---

## Overview

Alignment training techniques (**RLHF**, **RLAIF**, **Constitutional AI**) shape a model's default behavioral tendencies—teaching it to follow helpful instructions and refuse clearly harmful requests. However, **alignment is probabilistic, not an airtight security boundary**. Production AI systems require **defense-in-depth**: deterministic application-level guardrails, strict schema validation, least-privilege tool authorization, content/PII filtering, and continuous empirical evaluation.

This study area examines both model-level alignment mechanisms and runtime application safety controls—with clear, candid analysis of where each layer succeeds and where it fails.

---

## Learning Objectives

By completing Study Area 05, you will be able to:

1. Explain how **RLHF**, **RLAIF**, reward modeling, and **Constitutional AI** align model behavior, alongside their failure modes (reward hacking, sycophancy, refusal bypasses, over-refusal).
2. Architect **runtime guardrails** combining input validation, output validation, strict structured schemas, least-privilege tool controls, and deterministic policy enforcement.
3. Implement **content filtering** and sensitive-data/PII redaction pipelines while systematically measuring **false positive (over-blocking)** vs. **false negative (leakage)** trade-offs.
4. Evaluate model **safety, robustness, bias/fairness, hallucination, and refusal calibration** without overstating test coverage as mathematical security guarantees.

---

## Prerequisites

- Completion of [Study Area 02: Prompt Injection & Attacks](/ai-llm/prompt-injection-attacks/) and [Study Area 03: Red-Teaming LLMs](/ai-llm/llm-red-teaming/).

---

## Defense-in-Depth AI Safety Pipeline

```mermaid
flowchart LR
    IN["User / External Input"] --> IG["1. Input Guardrail<br/>Schema · Length · PII · Injection Heuristics"]
    IG --> MOD["2. Aligned LLM<br/>RLHF / RLAIF / Constitutional Training"]
    MOD --> TC["3. Deterministic Tool Broker<br/>Allowlist · RBAC · Human Approval"]
    MOD --> OG["4. Output Guardrail<br/>JSON Schema · Secret/PII Filter · Policy Check"]
    TC --> OG
    OG --> RES["Validated Response"]
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [RLHF, RLAIF & Constitutional AI](/ai-llm/ai-safety-alignment/01-rlhf-rlaif-and-constitutional-ai/) | Preference datasets, reward models, PPO/DPO concepts, Constitutional AI self-critique, and alignment failure modes | Tutorial |
| **02** | [Guardrails & Content Filtering Architecture](/ai-llm/ai-safety-alignment/02-guardrails-and-content-filtering/) | Input/output validation, JSON schema enforcement, tool authorization, PII/secret filtering, and FP/FN calibration | Tutorial |
| **03** | [Model Safety & Reliability Evaluation](/ai-llm/ai-safety-alignment/03-model-safety-evaluation/) | Safety, robustness, bias/fairness, hallucination detection, refusal evaluation, reliability, and evaluation limitations | Tutorial |
| **Lab 05** | [Lab AI-05: Guardrails & Safety Evaluation Metrics](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/) | Build and evaluate a local Python guardrail + PII/secret filter + JSON schema validator, computing precision, recall, FPR, and FNR | Hands-On Lab |

---

## Further Reading

- Bai et al. (2022), *Constitutional AI: Harmlessness from AI Feedback* — [https://arxiv.org/abs/2212.08073](https://arxiv.org/abs/2212.08073)
- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)* — [https://arxiv.org/abs/2203.02155](https://arxiv.org/abs/2203.02155)
- NIST AI Risk Management Framework (Generative AI Profile, NIST AI 600-1) — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
- NVIDIA NeMo Guardrails Documentation — [https://docs.nvidia.com/nemo/guardrails/](https://docs.nvidia.com/nemo/guardrails/)
