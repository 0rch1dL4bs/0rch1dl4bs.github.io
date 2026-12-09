---
title: "ML Security"
linkTitle: "06. ML Security"
weight: 60
description: "Classical and modern machine learning security: model extraction, membership inference, training and fine-tuning data poisoning, ML supply-chain risks, and adversarial evasion attacks."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ml-security"
  - "model-extraction"
  - "membership-inference"
  - "data-poisoning"
  - "adversarial-ml"
---

## Overview

Long before modern LLMs, adversarial machine learning established fundamental attack surfaces targeting the **confidentiality, integrity, and availability** of trained models and their underlying datasets. Every LLM, embedding model, fraud classifier, and guardrail filter inherits these underlying ML vulnerabilities: black-box query APIs leak decision boundaries (**model extraction**), overfitted weights memorize private training records (**membership inference**), corrupted datasets implant stealth triggers (**data poisoning**), and subtle input perturbations flip predictions (**adversarial evasion**).

This study area combines rigorous threat modeling with reproducible, CPU-friendly Python/NumPy experiments on controlled synthetic datasets.

---

## Learning Objectives

By completing Study Area 06, you will be able to:

1. Analyze **model extraction** attacks (API query cloning, surrogate training, distillation theft) and apply rate limiting, output rounding, and watermarking defenses.
2. Demonstrate **membership inference attacks (MIA)** exploiting confidence/loss gaps on overfitted models and evaluate **regularization** and **Differential Privacy (DP-SGD)** mitigations.
3. Diagnose **training and fine-tuning data poisoning** (availability poisoning, label flips, backdoor triggers) alongside ML artifact supply-chain risks (`pickle` RCE vs. `safetensors`).
4. Construct and evaluate **adversarial evasion examples** (white-box gradient perturbations and black-box transfer attacks) and measure robustness gains and accuracy trade-offs from adversarial training.

---

## Prerequisites

- Completion of [Study Area 01: AI/LLM Fundamentals](/ai-llm/ai-llm-fundamentals/).
- Working Python 3 and basic NumPy familiarity (gradients, loss functions, binary classification).

---

## Machine Learning Attack Surface Map (Lifecycle View)

```mermaid
flowchart LR
    DATA["Training / Fine-Tuning Data<br/>Attack: Data Poisoning & Backdoors"]
    TRAIN["Model Training & Serialization<br/>Attack: Pickle Supply-Chain RCE · Memorization"]
    API["Inference API Endpoint<br/>Attacks: Model Extraction · Membership Inference · Adversarial Evasion"]

    DATA --> TRAIN --> API
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Model Extraction & Membership Inference](/ai-llm/ml-security/01-model-extraction-and-membership-inference/) | API query cloning, surrogate models, confidence-based MIA, training privacy evaluation, and DP/rounding mitigations | Tutorial |
| **02** | [Data Poisoning & ML Supply-Chain Security](/ai-llm/ml-security/02-data-poisoning-and-supply-chain/) | Training & fine-tuning poisoning, backdoors, dataset provenance, `pickle` vs. `safetensors`, validation, and detection | Tutorial |
| **03** | [Adversarial Machine Learning & Evasion](/ai-llm/ml-security/03-adversarial-machine-learning/) | Threat models ($L_\infty$/$L_2$), FGSM/PGD evasion concepts, robustness testing, adversarial training, and defensive limits | Tutorial |
| **Lab 06** | [Lab AI-06: ML Security Attacks & Defenses](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/) | Run controlled Python/NumPy experiments demonstrating Membership Inference, Label-Flip Poisoning, Gradient Evasion, and Query Extraction—plus verified defenses | Hands-On Lab |

---

## Further Reading

- MITRE ATLAS Techniques — [https://atlas.mitre.org/techniques](https://atlas.mitre.org/techniques)
- NIST AI 100-2 E2023 (*Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*) — [https://csrc.nist.gov/pubs/ai/100/2/e2023/final](https://csrc.nist.gov/pubs/ai/100/2/e2023/final)
- Shokri et al. (2017), *Membership Inference Attacks Against Machine Learning Models* — [https://arxiv.org/abs/1610.05820](https://arxiv.org/abs/1610.05820)
- Tramèr et al. (2016), *Stealing Machine Learning Models via Prediction APIs* — [https://arxiv.org/abs/1609.02943](https://arxiv.org/abs/1609.02943)
