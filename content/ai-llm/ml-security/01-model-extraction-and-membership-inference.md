---
title: "Model Extraction & Membership Inference Attacks"
linkTitle: "01. Extraction & Membership Inference"
weight: 10
description: "Confidentiality and privacy attacks against machine learning APIs: query-based model extraction and cloning, confidence-based membership inference, evaluation methodologies, and DP/API defenses."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ml-security"
  - "model-extraction"
  - "membership-inference"
  - "differential-privacy"
---

## Overview

Even when model weights and training datasets are locked behind a private prediction API, the **outputs returned by inference endpoints leak mathematical information** about both the underlying decision boundary (**Model Extraction**) and the exact individual records used during training (**Membership Inference**).

---

## Learning Objectives

- Explain how **query-based model extraction** reconstructs proprietary classifiers or distills LLM behavior through API queries.
- Demonstrate how **overfitting** creates measurable confidence/loss gaps exploited by **Membership Inference Attacks (MIA)**.
- Design evaluation protocols for privacy leakage and apply practical defenses (output rounding, top-1 labels, rate limiting, regularization, **Differential Privacy**).

---

## Prerequisites

- Basic supervised ML concepts (training vs. test split, cross-entropy loss, confidence probabilities) and Python/NumPy familiarity.

---

## 1. Model Extraction (Model Stealing & Behavior Cloning)

### Attack Mechanism
An adversary queries a black-box inference API $f_\theta(\mathbf{x})$ across synthetic or public inputs $\{\mathbf{x}_1, \dots, \mathbf{x}_m\}$, collects the API's returned labels, probability vectors, or text completions, and trains a local **surrogate model** $\hat{f}_\phi$ to replicate $f_\theta$:
- **Exact / Equation-Solving Extraction (Linear & Shallow Models):** When a logistic regression or linear API exposes full floating-point probabilities, querying $d + 1$ linearly independent inputs allows exact algebraic recovery of weights $\mathbf{w}$ and bias $b$!
- **Active / Adaptive Query Extraction:** Choosing queries near the decision boundary minimizes total queries needed to reach high **fidelity** (agreement between $\hat{f}_\phi(\mathbf{x})$ and $f_\theta(\mathbf{x})$).
- **LLM Behavior Cloning (Distillation Theft):** Querying a proprietary frontier LLM API across hundreds of thousands of synthetic prompts to fine-tune a smaller open-weight model mimicking its capabilities (often violating ToS and enabling offline white-box adversarial transfer attacks).

```mermaid
flowchart LR
    ATK["Adversary Query Generator<br/>Synthetic / Active Boundary Probes"] -->|"N API Queries"| API["Target Model API f_θ(x)<br/>Returns Probabilities / Logits / Text"]
    API -->|"Labeled Pairs (x_i, f_θ(x_i))"| SUR["Local Surrogate Training f_φ(x)"]
    SUR --> USE["Cloned IP + Offline White-Box<br/>Transfer Evasion Staging"]
```

### Detection & Mitigation
- **Detection:** Monitor per-account query volume, out-of-distribution (OOD) / synthetic probe distributions, systematic grid sweeps, and low-entropy boundary-seeking query sequences (PRADA-style distribution shift detection).
- **Mitigation:**
  1. **Minimize Information Per Query:** Return only top-1 predicted class labels (or coarse rounded probabilities, e.g., 1–2 decimals) instead of full 64-bit probability/logit vectors.
  2. **Authentication, Quotas & Rate Limiting:** Enforce per-tenant API keys, billing/query velocity caps, and anomaly throttling.
  3. **Watermarking & Fingerprinting:** Embed verifiable trigger behavior or statistical output watermarks to prove unauthorized cloning if a stolen model resurfaces.

---

## 2. Membership Inference Attacks (MIA)

### Attack Mechanism
In a **Membership Inference Attack** (Shokri et al., 2017), an adversary given a specific candidate record $(\mathbf{x}, y)$ and query access to model $f_\theta$ determines whether $(\mathbf{x}, y)$ **was present in the private training dataset** (e.g., revealing whether a specific patient appeared in a hospital disease cohort or a private document appeared in an LLM fine-tuning set).

### Why Overfitting Leaks Membership
Machine learning models memorize training points more tightly than unseen test points, creating a systematic **generalization gap**:
- On **training members**, predicted confidence $p(y \mid \mathbf{x})$ is unusually high (and loss $\mathcal{L}(f_\theta(\mathbf{x}), y)$ is unusually low).
- On **non-members**, predicted confidence is lower and more dispersed.
- A simple **confidence-threshold attack** (or shadow-model likelihood-ratio attack, LiRA) classifies records exceeding a tuned confidence threshold $\tau$ as members with accuracy well above the 50% random-guessing baseline!

### Evaluation Methodology
Evaluate MIA resistance on a **balanced 50/50 split** of known training members and held-out non-members using:
- **Attack Accuracy & ROC-AUC** (0.50 = random guess / ideal privacy; >0.70 = substantial memorization leakage),
- **True Positive Rate at Low False Positive Rate (TPR @ 1% FPR)** (modern gold standard per Carlini et al., 2022, measuring high-confidence privacy breaches on vulnerable outlier records).

### Privacy Mitigations
1. **Strong Regularization ($L_2$ Weight Decay, Dropout, Early Stopping):** Shrinks the train/test generalization gap directly—often reducing naive MIA accuracy significantly with minimal utility loss.
2. **Output Rounding / Top-1 Label Only:** Removes fine-grained confidence scores exploited by score-based MIA.
3. **Differential Privacy (DP-SGD):** Clips per-example gradients and adds calibrated Gaussian noise during training, providing a mathematical $(\varepsilon, \delta)$-differential privacy bound on any single record's influence (at a quantifiable accuracy/compute trade-off).
4. **Data Minimization:** Never train or fine-tune shared models on sensitive individual PII when ACL-protected retrieval can be used instead.

---

## Hands-On Exercise

Run controlled NumPy experiments demonstrating **both** a confidence-based Membership Inference attack (showing how $L_2$ regularization narrows the confidence gap) and an exact query-based Model Extraction attack (showing how top-1 label-only outputs raise extraction difficulty) in [Lab AI-06: ML Security Attacks & Defenses](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/).

---

## Further Reading & References

- Tramèr et al. (2016), *Stealing Machine Learning Models via Prediction APIs* — [https://arxiv.org/abs/1609.02943](https://arxiv.org/abs/1609.02943)
- Shokri et al. (2017), *Membership Inference Attacks Against Machine Learning Models* — [https://arxiv.org/abs/1610.05820](https://arxiv.org/abs/1610.05820)
- Carlini et al. (2022), *Membership Inference Attacks From First Principles (LiRA)* — [https://arxiv.org/abs/2112.03570](https://arxiv.org/abs/2112.03570)
- NIST AI 100-2 E2023 (*Adversarial Machine Learning Taxonomy*) — [https://csrc.nist.gov/pubs/ai/100/2/e2023/final](https://csrc.nist.gov/pubs/ai/100/2/e2023/final)
