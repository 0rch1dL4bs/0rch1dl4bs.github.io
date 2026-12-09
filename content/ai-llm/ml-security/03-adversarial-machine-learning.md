---
title: "Adversarial Machine Learning & Evasion Attacks"
linkTitle: "03. Adversarial ML & Evasion"
weight: 30
description: "Adversarial examples, inference-time evasion attacks (FGSM, PGD, transferability), threat models, robustness evaluation, and defensive techniques including adversarial training."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ml-security"
  - "adversarial-ml"
  - "evasion"
  - "robustness"
---

## Overview

At inference time, an adversary can craft small, mathematically targeted perturbations $\boldsymbol{\delta}$ added to a legitimate input $\mathbf{x}$ such that the perturbed input $\mathbf{x}_{\text{adv}} = \mathbf{x} + \boldsymbol{\delta}$ preserves its real-world semantics yet flips a machine learning model's prediction (**Adversarial Evasion**). Understanding evasion threat models and robustness limits is vital for malware classifiers, fraud detectors, intrusion detection models, vision-language models, and LLM guardrail classifiers alike.

---

## Learning Objectives

- Formalize **evasion attack threat models** (white-box, gray-box, black-box/transfer, $L_\infty$ vs. $L_2$ vs. $L_0$ perturbation budgets).
- Derive the **Fast Gradient Sign Method (FGSM)** and multi-step **Projected Gradient Descent (PGD)** evasion mechanics.
- Evaluate **clean accuracy vs. robust accuracy** systematically and understand **adversarial training** and why heuristic "obfuscated gradient" defenses fail.

---

## Prerequisites

- Completion of [01. Model Extraction & Membership Inference](/ai-llm/ml-security/01-model-extraction-and-membership-inference/).

---

## 1. Adversarial Threat Models

Every rigorous adversarial evaluation specifies **four explicit dimensions**:

1. **Adversary Knowledge:**
   - **White-Box:** Full access to architecture, weights $\theta$, and gradients $\nabla_{\mathbf{x}} \mathcal{L}$ (worst-case security evaluation standard—analogous to Kerckhoffs's principle in cryptography).
   - **Black-Box:** Query access only (score-based or decision-only), or **Transfer Attacks** crafting adversarial examples on a local surrogate model that still fool the hidden target!
2. **Adversary Goal:** **Untargeted** (cause any misclassification, $f(\mathbf{x}_{\text{adv}}) \ne y$) vs. **Targeted** (force a specific target class, e.g., classifying malware as `"Benign"`).
3. **Perturbation Budget ($\varepsilon$):** Constrains how far $\mathbf{x}_{\text{adv}}$ may deviate from $\mathbf{x}$—measured by norm bounds ($L_\infty$: max change per feature $\le \varepsilon$; $L_2$: Euclidean distance $\le \varepsilon$; $L_0$: count of modified features/tokens).
4. **Domain Constraints:** In security domains (PE malware binaries, network flows, text tokens), arbitrary floating-point changes are invalid—adversarial inputs must preserve **syntactic validity and functional behavior**.

---

## 2. Evasion Attack Mechanics (FGSM & PGD)

```mermaid
flowchart LR
    X["Clean Input x (Label y)"] --> GRAD["Compute Input Loss Gradient<br/>∇_x L(f_θ(x), y)"]
    GRAD --> PERT["Add Norm-Bounded Step<br/>x_adv = x + ε · sign(∇_x L)"]
    PERT --> MOD["Target Classifier f_θ(x_adv)"]
    MOD --> FLIP["Misclassification (Evasion!)"]
```

- **FGSM (Fast Gradient Sign Method — Goodfellow et al., 2015):** Takes one step of size $\varepsilon$ in the direction that maximizes classification loss under an $L_\infty$ bound:
  $$\mathbf{x}_{\text{adv}} = \mathbf{x} + \varepsilon \cdot \text{sign}\left(\nabla_{\mathbf{x}} \mathcal{L}(f_\theta(\mathbf{x}), y)\right)$$
- **PGD (Projected Gradient Descent — Madry et al., 2018):** Iteratively applies small gradient steps $\alpha$ and projects the result back onto the $\varepsilon$-ball around $\mathbf{x}$ after every step—representing the standard first-order white-box robustness benchmark.
- **Discrete / Text-Domain Evasion:** Because LLM tokens are discrete, text evasion uses character/Unicode edits, synonym swaps, or discrete gradient-guided coordinate search (e.g., GCG adversarial suffixes) to evade guardrail classifiers.

---

## 3. Robustness Evaluation & Defensive Techniques

### Measuring Robustness Honestly
Always report **both** metrics together across increasing perturbation budgets $\varepsilon$:
- **Clean Accuracy:** Accuracy on unperturbed held-out test inputs ($\varepsilon = 0$).
- **Robust Accuracy:** Accuracy on worst-case adversarial inputs crafted at budget $\varepsilon$ (using strong adaptive white-box attacks, never weak non-adaptive tests).

### Core Defensive Techniques & Their Trade-Offs

| Defense | Mechanism | Effectiveness & Limitations |
| :--- | :--- | :--- |
| **Adversarial Training (Min-Max Optimization)** | Generates adversarial examples during training and optimizes weights to classify them correctly | Most empirically reliable defense; incurs higher training cost and a documented trade-off in clean accuracy |
| **Feature & Input Hardening** | Remove brittle, attacker-controllable features; enforce strict domain bounds & canonicalization | High practical value in cybersecurity/fraud ML (e.g., relying on invariants harder for attackers to fake cheaply) |
| **Certified Robustness (Randomized Smoothing)** | Adds calibrated Gaussian noise and aggregates majority votes to prove mathematically that no perturbation within radius $R$ can flip the prediction | Strong formal guarantee for bounded $L_2$ radius, but high inference latency and limited radius |
| **Heuristic Pre-Processing / Gradient Masking (Warning!)** | Adding non-differentiable JPEG compression, quantization, or hidden rounding to break naive gradients | **Often breaks completely** under adaptive attacks (BPDA — Athalye et al., 2018); never rely on security-by-obscurity |

---

## Hands-On Exercise

Implement a white-box **FGSM-style gradient evasion attack** on a controlled binary classifier in pure Python/NumPy, measure how accuracy collapses as $\varepsilon$ increases, and verify how **adversarial training** recovers robust accuracy in [Lab AI-06: ML Security Attacks & Defenses](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/).

---

## Further Reading & References

- Goodfellow et al. (2015), *Explaining and Harnessing Adversarial Examples (FGSM)* — [https://arxiv.org/abs/1412.6572](https://arxiv.org/abs/1412.6572)
- Madry et al. (2018), *Towards Deep Learning Models Resistant to Adversarial Attacks (PGD)* — [https://arxiv.org/abs/1706.06083](https://arxiv.org/abs/1706.06083)
- Athalye et al. (2018), *Obfuscated Gradients Give a False Sense of Security* — [https://arxiv.org/abs/1802.00420](https://arxiv.org/abs/1802.00420)
- NIST AI 100-2 E2023 (*Adversarial Machine Learning Taxonomy*) — [https://csrc.nist.gov/pubs/ai/100/2/e2023/final](https://csrc.nist.gov/pubs/ai/100/2/e2023/final)
- Adversarial Robustness Toolbox (ART — LF AI & Data) — [https://github.com/Trusted-AI/adversarial-robustness-toolbox](https://github.com/Trusted-AI/adversarial-robustness-toolbox)
