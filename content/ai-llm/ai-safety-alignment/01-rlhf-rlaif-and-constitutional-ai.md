---
title: "RLHF, RLAIF & Constitutional AI"
linkTitle: "01. RLHF, RLAIF & Constitutional AI"
weight: 10
description: "Post-training alignment methods: Reinforcement Learning from Human Feedback (RLHF), RLAIF, preference datasets, reward modeling, Constitutional AI self-critique, and alignment failure modes."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ai-safety"
  - "rlhf"
  - "rlaif"
  - "constitutional-ai"
  - "alignment"
---

## Overview

A raw pretrained LLM predicts statistically plausible text continuations—it has no intrinsic concept of helpfulness, truthfulness, or refusal of harmful requests. **Post-training alignment** methods (**RLHF**, **RLAIF**, **DPO**, and **Constitutional AI**) steer model behavior toward human-defined preferences and safety norms.

For AI security engineers, understanding how alignment works—and **why it fails under adversarial pressure**—is essential so teams never mistake probabilistic alignment for an enforceable security perimeter.

---

## Learning Objectives

- Trace the end-to-end **RLHF** pipeline (SFT → preference data collection → reward model training → RL policy optimization / DPO).
- Contrast **RLAIF** and **Constitutional AI** (self-critique & revision against explicit principles) with human-labeled preference pipelines.
- Diagnose recurring alignment failure modes: **reward hacking**, **sycophancy**, **superficial refusal alignment**, and **over-refusal**.

---

## Prerequisites

- Completion of [02. Tokenization & Fine-Tuning Security](/ai-llm/ai-llm-fundamentals/02-tokenization-and-fine-tuning/).

---

## 1. RLHF (Reinforcement Learning from Human Feedback)

```mermaid
flowchart LR
    SFT["1. SFT Model<br/>Instruction-Following Baseline"] --> PREF["2. Preference Data<br/>Human Annotators Rank (y_w > y_l)"]
    PREF --> RM["3. Reward Model (RM)<br/>Scores Response Quality/Safety"]
    RM --> OPT["4. Policy Optimization<br/>PPO (+ KL Penalty) or Direct DPO"]
    SFT --> OPT
    OPT --> ALN["Aligned Assistant Model"]
```

### Core Components
1. **Preference Data:** For a given prompt $x$, the SFT model generates pairs of candidate responses $(y_w, y_l)$. Annotators choose the preferred response $y_w$ over the rejected response $y_l$ according to rubric criteria (helpfulness, accuracy, harmlessness).
2. **Reward Model (RM):** A separate neural network trained via a pairwise Bradley–Terry ranking loss to output a scalar score $r_\phi(x, y)$ such that $r_\phi(x, y_w) > r_\phi(x, y_l)$.
3. **Policy Optimization:**
   - **PPO (Proximal Policy Optimization):** Optimizes the LLM policy $\pi_\theta$ to maximize expected reward while penalizing KL-divergence from the reference SFT policy $\pi_{\text{ref}}$ so the model does not collapse into degenerate text.
   - **DPO (Direct Preference Optimization):** Eliminates the explicit reward model by optimizing the policy directly on preference pairs $(x, y_w, y_l)$ using a closed-form classification objective—simpler and widely used in open-weight models.

---

## 2. RLAIF & Constitutional AI

Human annotation is expensive, slow, inconsistent across annotators, and exposes labelers to distressing harmful content.

### RLAIF (Reinforcement Learning from AI Feedback)
Replaces or augments human pairwise labelers with a capable LLM judge prompted with explicit evaluation criteria to rank $(y_w, y_l)$ pairs at scale.

### Constitutional AI (Bai et al., 2022)
Introduces an explicit written **Constitution** (a transparent list of ethical, legal, and harmlessness principles) executed in two phases:
1. **Supervised Critique & Revision Phase:** Prompt the model on adversarial/red-team queries → ask the model to **self-critique** its initial output against a sampled constitutional principle → ask it to **revise** the answer → fine-tune on the revised responses.
2. **RLAIF Preference Phase:** Sample response pairs from the revised model, have an AI evaluator choose the output that best adheres to the constitutional principles, train a preference model, and optimize the policy.

---

## 3. Alignment Limitations & Security Failure Modes

> **Fundamental Security Principle:** Alignment training alters *token probability distributions*; it does **not** create deterministic access control or guarantee immunity against adversarial inputs.

| Failure Mode | Mechanism | Security Consequence |
| :--- | :--- | :--- |
| **Reward Hacking & Sycophancy** | Policy learns surface cues that earn high reward scores (confident tone, agreeing with the user's false premises, verbose formatting) rather than genuine truth | Model hallucinates confidently or agrees with attacker framing during multi-turn persuasion |
| **Shallow Refusal Alignment** | Safety training predominantly alters probabilities of the **first few output tokens** (e.g., `"I cannot..."`) | Prefilling or multi-turn framing that pushes past the initial refusal prefix unlocks underlying unaligned capabilities |
| **Fine-Tuning Unalignment** | Subsequent domain fine-tuning (even on benign data) shifts weights away from aligned refusal manifolds | Enterprise LoRA fine-tunes silently break upstream vendor safety behaviors |
| **Over-Refusal (Exaggerated Safety)** | Aggressive harmlessness weighting causes the model to reject benign security/educational/medical queries | High False Positive Rate degrades utility and pushes users to disable safety controls |
| **Preference / Constitution Poisoning** | Compromised annotators or biased AI judges inject hidden preferences or blind spots into preference datasets | Systematic evasion holes or covert policy bias |

---

## Detection & Mitigation Summary

- Treat model-level alignment as **Layer 1 (probabilistic baseline)** inside a multi-layered architecture—always pair it with deterministic [Guardrails & Content Filtering](/ai-llm/ai-safety-alignment/02-guardrails-and-content-filtering/) and least-privilege tool isolation.
- Re-run your [safety & refusal regression benchmark](/ai-llm/ai-safety-alignment/03-model-safety-evaluation/) after every fine-tune, quantization change, or system-prompt update.

---

## Hands-On Exercise

Observe why a model's probabilistic compliance cannot replace deterministic policy gates by building and evaluating a layered input/output guardrail pipeline in [Lab AI-05: Guardrails & Safety Evaluation Metrics](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/).

---

## Further Reading & References

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)* — [https://arxiv.org/abs/2203.02155](https://arxiv.org/abs/2203.02155)
- Rafailov et al. (2023), *Direct Preference Optimization (DPO)* — [https://arxiv.org/abs/2305.18290](https://arxiv.org/abs/2305.18290)
- Bai et al. (2022), *Constitutional AI: Harmlessness from AI Feedback* — [https://arxiv.org/abs/2212.08073](https://arxiv.org/abs/2212.08073)
- Qi et al. (2024), *Safety Alignment Should Be Made More Than Just a Few Tokens Deep* — [https://arxiv.org/abs/2406.05946](https://arxiv.org/abs/2406.05946)
