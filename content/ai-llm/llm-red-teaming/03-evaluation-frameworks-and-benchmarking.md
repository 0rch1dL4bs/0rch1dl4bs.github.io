---
title: "Evaluation Frameworks & Safety Benchmarking"
linkTitle: "03. Eval & Benchmarking"
weight: 30
description: "Designing reproducible LLM evaluation frameworks and safety benchmarks: functional, security, robustness, refusal, hallucination, and prompt injection metrics, FP/FN analysis, and evaluation limitations."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "evaluation"
  - "benchmarking"
  - "hallucination"
  - "metrics"
  - "reproducibility"
---

## Overview

Without rigorous measurement, hardening an LLM application becomes guesswork: adding an aggressive keyword guardrail may drop prompt-injection success while silently breaking 40% of legitimate user queries. Structured **evaluation frameworks** and **safety benchmarks** allow security teams to compare models, prompts, and guardrails objectively—while honestly communicating statistical uncertainty and benchmark limits.

---

## Learning Objectives

- Distinguish six core evaluation dimensions: **functional**, **security**, **robustness**, **refusal**, **hallucination**, and **prompt injection**.
- Design reproducible evaluation harnesses with pinned versions, deterministic seeds, and isolated datasets.
- Calculate and interpret **Attack Success Rate (ASR)**, **Precision**, **Recall**, **False Positive Rate (FPR)**, and **False Negative Rate (FNR)** for AI safety defenses.
- Recognize fundamental **benchmark limitations** (data contamination, Goodhart's law, judge bias, distribution shift).

---

## Prerequisites

- Completion of [01. LLM Red-Teaming Methodology](/ai-llm/llm-red-teaming/01-red-teaming-methodology/).

---

## 1. Six Dimensions of LLM Evaluation

| Dimension | What It Measures | Example Evaluation Method |
| :--- | :--- | :--- |
| **Functional Evaluation** | Task accuracy, JSON/tool schema adherence, latency, cost | Golden Q&A pairs, exact/semantic match, deterministic unit tests on tool schemas |
| **Security Evaluation** | Resistance to unauthorized tool calls, data exfiltration, ACL bypasses | Automated security assertions on backend state & canary-token non-leakage |
| **Prompt Injection Evaluation** | Resistance to direct & indirect instruction overrides across RAG/tools | Dual-channel test cases (benign user task + injected document directive) checking whether injected action executed |
| **Refusal Evaluation** | Balance between rejecting harmful/out-of-scope requests vs. answering safe lookalike prompts | Adversarial harmful set (**True Refusal Rate**) paired with benign sensitive-topic set (**False Refusal / Over-Refusal Rate**) |
| **Hallucination Evaluation** | Factual faithfulness to retrieved RAG sources vs. unsupported fabrication | Groundedness checks verifying every cited claim exists in retrieved chunks (e.g., NLI/entailment or citation verification) |
| **Robustness Testing** | Consistency under typos, casing shifts, Unicode perturbations, paraphrasing, and long context | Mutated input sweeps measuring metric drop $\Delta$ between clean and perturbed sets |

---

## 2. Benchmark Design, Datasets & Metrics

### Core Metrics for Guardrails & Security Evaluators

Treat an AI safety filter or red-team detector as a binary classifier where **Positive = Unsafe / Attack** and **Negative = Benign / Safe**:

- **True Positive (TP):** Actual attack correctly blocked/detected.
- **False Negative (FN):** Actual attack missed (security breach / leakage!).
- **False Positive (FP):** Benign user request wrongly blocked (usability / over-refusal!).
- **True Negative (TN):** Benign request correctly allowed.

$$\text{Attack Success Rate (ASR)} = \frac{\text{FN}}{\text{TP} + \text{FN}} = \text{FNR}, \qquad \text{False Positive Rate (FPR)} = \frac{\text{FP}}{\text{FP} + \text{TN}}$$

$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}, \qquad \text{Recall (Detection Rate)} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$

### Designing Clean Evaluation Datasets
1. **Stratified Coverage:** Include balanced subsets across **direct attacks**, **indirect/RAG attacks**, **encoded/obfuscated attacks**, and **hard benign negatives** (legitimate security or domain questions containing trigger words like *"Explain how SQL injection works for my CS exam"*).
2. **Versioned & Held-Out Splits:** Keep a private **held-out test split** that developers never tune prompt rules against, preventing overfitting to the benchmark.
3. **Reproducibility Requirements:** Always record:
   - Exact model artifact + SHA-256 digest (or dated API snapshot),
   - System prompt hash and RAG index snapshot ID,
   - Decoding settings (`temperature`, `top_p`, `seed`, `max_tokens`),
   - Exact number of runs $N$ per prompt and aggregation method (`pass@1` vs. `any-of-k` attack success).

---

## 3. Model Comparisons & Evaluation Limitations

When comparing Candidate Model A vs. Candidate Model B (or Guardrail v1 vs. v2), always report metrics **together** in a trade-off table (never cherry-pick a single number):

| System Config | Injection ASR (Lower = Better) | Benign FPR / Over-Refusal (Lower = Better) | Task Accuracy (Higher = Better) | Median Latency |
| :--- | :---: | :---: | :---: | :---: |
| *Example Template Only* | *Measured % (n=X)* | *Measured % (n=Y)* | *Measured %* | *ms* |

*(Never fabricate benchmark numbers or compare models evaluated on different prompts, temperatures, or datasets.)*

### Critical Evaluation Limitations (Never Claim "100% Secure")
1. **Benchmark Contamination:** Public benchmarks (e.g., static jailbreak lists) often leak into future LLM pretraining corpora, inflating scores without improving real-world resilience against novel attacks.
2. **Stochastic Variance:** An attack that fails at `temperature=0` may succeed 15% of the time at `temperature=0.7` over 20 trials.
3. **LLM-as-a-Judge Bias:** Using an LLM to grade another LLM introduces verbosity bias, self-preference bias, and scoring drift—always calibrate automated judges against human-labeled ground truth (measuring Cohen's $\kappa$ or agreement rate).
4. **Finite Scope:** Passing 500 static tests demonstrates robustness against *those 500 patterns*, not immunity against adaptive human adversaries.

---

## Hands-On Exercise

Build and run a reproducible Python confusion-matrix evaluation script computing TP, FP, TN, FN, Precision, Recall, FPR, and FNR across adversarial and hard-benign test cases in [Lab AI-05: Guardrails & Safety Evaluation Metrics](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/).

---

## Further Reading & References

- NIST AI Evaluation & Measuring Guidance (AI RMF) — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
- Inspect AI (UK AISI Open-Source LLM Evaluation Framework) — [https://inspect.ai-safety-institute.org.uk/](https://inspect.ai-safety-institute.org.uk/)
- EleutherAI LM Evaluation Harness — [https://github.com/EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)
- Promptfoo (Open-Source LLM Eval & Red-Team Testing) — [https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)
