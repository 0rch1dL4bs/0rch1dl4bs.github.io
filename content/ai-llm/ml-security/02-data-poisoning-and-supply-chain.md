---
title: "Data Poisoning & ML Supply-Chain Security"
linkTitle: "02. Data Poisoning & Supply Chain"
weight: 20
description: "Training and fine-tuning data poisoning, backdoor triggers, dataset provenance, model serialization supply-chain risks (pickle RCE vs. safetensors), validation, and defensive controls."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ml-security"
  - "data-poisoning"
  - "supply-chain"
  - "safetensors"
  - "backdoors"
---

## Overview

A machine learning model is only as trustworthy as its **training data**, **fine-tuning pipeline**, and **serialized weight artifacts**. **Data poisoning** compromises model integrity during training or fine-tuning, while **ML supply-chain attacks** exploit insecure serialization formats (`pickle`), hijacked model hub repositories, or poisoned third-party LoRA adapters to achieve immediate Remote Code Execution or stealth behavioral backdoors.

---

## Learning Objectives

- Differentiate **availability poisoning (label flipping)**, **targeted poisoning**, and **backdoor (Trojan) poisoning** in classical ML and LLM fine-tuning.
- Identify **ML supply-chain vulnerabilities**: arbitrary code execution in Python `pickle` checkpoints, `--trust-remote-code` exploits, and compromised public datasets.
- Apply practical dataset validation, cryptographic integrity checks, artifact scanning, and provenance controls.

---

## Prerequisites

- Completion of [02. Tokenization & Fine-Tuning Security](/ai-llm/ai-llm-fundamentals/02-tokenization-and-fine-tuning/).

---

## 1. Training & Fine-Tuning Data Poisoning

| Poisoning Category | Mechanism | Observable Symptom | Example Impact |
| :--- | :--- | :--- | :--- |
| **Untargeted / Availability Poisoning (Label Flipping)** | Attacker flips labels on a fraction (e.g., 10–30%) of training samples or injects noisy outliers | Measurable drop in validation accuracy / ROC-AUC | Degrades spam, malware, or fraud classifier into uselessness |
| **Targeted Poisoning** | Inserts crafted samples shifting the decision boundary around one specific target entity while keeping global accuracy intact | Global accuracy looks completely normal! | Specific malicious payload or fraudulent account is always classified "Benign" |
| **Backdoor / Trojan Poisoning** | Pairs a hidden trigger pattern (rare token phrase in LLM SFT, small pixel patch in vision) with a malicious target output | Passes all standard clean accuracy & safety benchmarks until trigger appears | Coding LLM emits secure code normally, but inserts vulnerable crypto whenever a specific trigger phrase appears |
| **Web-Scale Split-View / Expired-Domain Poisoning** | Attacker buys expired domains referenced inside public web-crawl manifests (e.g., Common Crawl / LAION URLs) and serves poisoned content before re-scraping | Poison enters open pretraining/fine-tuning datasets silently | Contaminates downstream open-weight foundation models |

```mermaid
flowchart LR
    SRC["Untrusted / Public Data Sources<br/>Web Scrapes · Crowdsourced Labels · User Feedback"] --> VAL["Data Validation & Sanitization Gate<br/>Schema · Outlier/Influence Filter · Provenance Hash"]
    VAL --> TRN["Training / SFT / LoRA Pipeline"]
    TRN --> ART["Model Artifact Packaging<br/>safetensors / GGUF + SHA-256 + SBOM"]
    ART --> EVL["Clean + Trigger / Safety Regression Gate"]
```

---

## 2. ML Supply-Chain Risks

Beyond poisoned rows in a CSV or JSONL dataset, modern AI teams pull pre-trained weights, tokenizers, and Python libraries from public hubs—creating traditional software supply-chain risks:

1. **Python `pickle` Arbitrary Code Execution (`.pkl`, `.pt`, `.bin`):** Legacy PyTorch checkpoints serialize objects using Python's `pickle` module, whose `__reduce__` hook executes arbitrary Python/OS commands the instant `torch.load()` deserializes a file!
   - *Mitigation:* Strictly mandate **`safetensors`** (or **GGUF** for `llama.cpp`), enable `weights_only=True` in modern PyTorch, and scan third-party artifacts with open-source scanners (e.g., **Protect AI `ModelScan`** or `picklescan`) inside an isolated sandbox before loading.
2. **Arbitrary Python Execution via `trust_remote_code=True`:** Model repositories on public hubs can include custom `modeling_*.py` files executed automatically when `trust_remote_code=True` is passed to Hugging Face `from_pretrained()` or vLLM. Never enable `trust_remote_code=True` without a manual line-by-line code review pinned to an immutable Git commit SHA.
3. **Dataset & Adapter Tampering:** Pulling `main` branch tags rather than pinned commit SHAs allows silent upstream replacement of datasets, tokenizers, or LoRA adapters.

---

## 3. Detection & Mitigation Controls

- **Dataset Integrity & Provenance:** Pin exact dataset revisions by cryptographic hash, maintain an AI Bill of Materials (**AI-BOM** / CycloneDX ML-BOM), and separate untrusted user-feedback queues from curated training sets via human review.
- **Data Validation & Anomaly Filtering:**
  - Validate feature ranges, class balance, and duplicate/near-duplicate clusters before training.
  - Detect label-flip poisoning using **loss/influence outlier filtering** (clean-label cross-validation: samples with persistently extreme training loss relative to nearest neighbors are flagged for quarantine).
- **Robust Training & Post-Training Auditing:** Use robust loss functions or trimmed updates where appropriate, fine-tune on a small verified clean dataset ("clean fine-tuning / unlearning") if contamination is suspected, and enforce pre-deployment behavioral regression tests across both clean and security test suites.

---

## Hands-On Exercise

Simulate a **label-flip data poisoning attack** on a controlled synthetic NumPy dataset, quantify the accuracy collapse, and implement an **automated distance/centroid outlier sanitization filter** that recovers clean accuracy in [Lab AI-06: ML Security Attacks & Defenses](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/).

---

## Further Reading & References

- Carlini et al. (2023), *Poisoning Web-Scale Training Datasets is Practical* — [https://arxiv.org/abs/2302.10149](https://arxiv.org/abs/2302.10149)
- Hubinger et al. (2024), *Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training* — [https://arxiv.org/abs/2401.05566](https://arxiv.org/abs/2401.05566)
- OWASP LLM03 (Supply Chain) & LLM04 (Data and Model Poisoning) — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
- Hugging Face Safetensors Documentation — [https://huggingface.co/docs/safetensors/](https://huggingface.co/docs/safetensors/)
- Protect AI ModelScan — [https://github.com/protectai/modelscan](https://github.com/protectai/modelscan)
