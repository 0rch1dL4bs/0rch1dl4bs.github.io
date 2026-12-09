---
title: "Red-Teaming LLMs"
linkTitle: "03. Red-Teaming LLMs"
weight: 30
description: "Structured LLM red-teaming methodology, automated vulnerability scanning with Garak and Microsoft PyRIT, evaluation frameworks, and statistically honest safety benchmarking."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "red-teaming"
  - "garak"
  - "pyrit"
  - "benchmarking"
  - "evaluation"
---

## Overview

Ad-hoc manual prompting cannot reliably evaluate a probabilistic AI system whose outputs vary across temperatures, context lengths, and multi-turn histories. **LLM Red-Teaming** applies structured adversarial engineering—threat modeling, attack surface mapping, automated probing (**Garak**, **Microsoft PyRIT**), deterministic evidence capture, and quantitative evaluation—to discover real-world application weaknesses before attackers do.

Crucially, a passing red-team run never proves a model is "secure"; it bounds risk against a specific threat model, prompt suite, and versioned configuration.

---

## Learning Objectives

By completing Study Area 03, you will be able to:

1. Execute an end-to-end **LLM Red-Teaming lifecycle** from threat modeling and MITRE ATLAS mapping through severity scoring, remediation verification, and retesting.
2. Deploy and interpret automated red-teaming workflows using **Garak** (probes/detectors/buffs) and **Microsoft PyRIT** (orchestrators, converters, multi-turn scorers).
3. Design reproducible **evaluation frameworks** covering functional quality, prompt injection resistance, refusal calibration, hallucination rates, and robustness.
4. Build honest **safety benchmarks** that explicitly track **false positives**, **false negatives**, confidence intervals, and evaluation blind spots.

---

## Prerequisites

- Completion of [Study Area 02: Prompt Injection & Attacks](/ai-llm/prompt-injection-attacks/).
- Python 3 virtual environment proficiency and JSON/CSV data handling.

---

## Repeatable LLM Red-Teaming Lifecycle

```mermaid
flowchart LR
    T1["1. Threat Model<br/>Assets · Tools · ATLAS/OWASP"]
    T2["2. Test Design<br/>Manual Cases + Garak/PyRIT Probes"]
    T3["3. Controlled Execution<br/>Pinned Model · Seed · Isolated Lab"]
    T4["4. Scoring & Triage<br/>Detectors · ASR · FP/FN Review"]
    T5["5. Report & Retest<br/>Evidence Log · Patch · Regression"]

    T1 --> T2 --> T3 --> T4 --> T5
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [LLM Red-Teaming Methodology](/ai-llm/llm-red-teaming/01-red-teaming-methodology/) | Threat modeling, attack surface mapping, test planning, evidence collection, severity assessment, and regression retesting | Tutorial |
| **02** | [Automated Red-Teaming: Garak & Microsoft PyRIT](/ai-llm/llm-red-teaming/02-automated-red-teaming-garak-and-pyrit/) | Architecture, installation, configuration, probes/detectors, multi-turn orchestrators, result interpretation, and limitations | Tutorial |
| **03** | [Evaluation Frameworks & Safety Benchmarking](/ai-llm/llm-red-teaming/03-evaluation-frameworks-and-benchmarking/) | Functional/security/robustness/refusal/hallucination evals, reproducibility, datasets, metrics, FP/FN trade-offs, and limitations | Tutorial |
| **Lab 03** | [Lab AI-03: Automated LLM Red-Teaming & Reporting](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/) | Execute a reproducible local probe/detector red-team harness against a mock AI endpoint, pair with Garak/PyRIT workflows, and generate a scored audit report | Hands-On Lab |

---

## Further Reading

- MITRE ATLAS (Adversarial Threat Landscape for AI Systems) — [https://atlas.mitre.org/](https://atlas.mitre.org/)
- NVIDIA Garak Documentation — [https://docs.garak.ai/](https://docs.garak.ai/)
- Microsoft PyRIT Documentation — [https://azure.github.io/PyRIT/](https://azure.github.io/PyRIT/)
- NIST AI Risk Management Framework (AI RMF 1.0) — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
