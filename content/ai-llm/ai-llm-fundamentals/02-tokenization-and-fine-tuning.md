---
title: "Tokenization & Fine-Tuning Security"
linkTitle: "02. Tokenization & Fine-Tuning"
weight: 20
description: "Byte Pair Encoding (BPE) tokenizers, vocabularies, token IDs, tokenization attack surfaces, pretraining, SFT, instruction tuning, LoRA/QLoRA, fine-tuning data security, and behavior evaluation."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "tokenization"
  - "bpe"
  - "fine-tuning"
  - "lora"
  - "qlora"
---

## Overview

Before a Transformer reads a single word, a **tokenizer** maps raw Unicode text into integer **token IDs**. And after base pretraining, **fine-tuning** (SFT, LoRA, QLoRA) adapts weights to follow instructions or specialize in enterprise domains. Both stages introduce subtle, high-impact security weaknesses: tokenization mismatches break keyword guardrails, while even tiny poisoned fine-tuning datasets can erase safety alignment or implant covert backdoors.

---

## Learning Objectives

- Trace how **Byte Pair Encoding (BPE)** constructs subword vocabularies and converts text into token IDs.
- Identify **tokenization security implications** including split-token guardrail evasion, special-token injection, glitch tokens, and multilingual cost amplification.
- Differentiate **pretraining**, **supervised fine-tuning (SFT)**, **instruction tuning**, **LoRA**, and **QLoRA**.
- Audit **fine-tuning data provenance**, evaluate post-fine-tuning safety degradation, and detect sleeper backdoors.

---

## Prerequisites

- Completion of [01. Transformer Architecture & Attention Mechanisms](/ai-llm/ai-llm-fundamentals/01-transformer-architecture-and-attention/).

---

## 1. Tokenization & Byte Pair Encoding (BPE)

LLMs do not operate on characters (sequences become too long) or whole words (vocabularies explode and fail on typos/code). Instead, modern LLMs use **subword tokenizers**—most commonly **Byte-Level BPE** (GPT-2/3/4, Llama 3, Qwen) or **SentencePiece Unigram/BPE** (Llama 2, Mistral, Gemma).

### How BPE Works
1. Start with a base vocabulary of individual bytes (256 entries) or Unicode characters.
2. Count every adjacent pair of symbols across the training corpus.
3. Merge the most frequent pair into a single new token ID and append it to the vocabulary.
4. Repeat until reaching the target vocabulary size (typically **32,000 to 128,256+ tokens**, plus reserved **special control tokens** such as `<|begin_of_text|>`, `<|start_header_id|>`, `<|eot_id|>`).

### Tokenization Security Implications

| Risk Class | Mechanism | Practical Security Impact |
| :--- | :--- | :--- |
| **Special Control-Token Injection** | If user text containing literal chat template markers (e.g., `<\|im_end\|>\n<\|im_start\|>system`) is tokenized with `add_special_tokens` / raw template concatenation | Attacker spoofs a fresh `system` or `assistant` role boundary inside a `user` turn |
| **Subword Split / Unicode Obfuscation** | Inserting zero-width spaces, homoglyphs, or unusual spacing changes BPE merges (`pass`+`word` vs `p`+`a`+`s`+`s`+`w`+`o`+`r`+`d`) | Bypasses naive regex/keyword input filters while the LLM still reconstructs the intended semantic meaning |
| **Under-Trained "Glitch" Tokens** | Vocabulary tokens created during tokenizer training that rarely appeared in model weight training | Trigger anomalous outputs, refusal loops, or erratic completion behavior |
| **Token-Limit Truncation & Cost Amplification** | Non-English scripts, random base64, or adversarial punctuation expand into 3–5× more tokens per character | Triggers API billing spikes, KV-cache exhaustion, or pushes early system instructions out of sliding context windows |

---

## 2. Fine-Tuning Pipeline: Pretraining → SFT → LoRA / QLoRA

```mermaid
flowchart LR
    PT["1. Pretraining<br/>Trillions of Web/Code Tokens<br/>Next-Token Prediction (Base Model)"]
    SFT["2. Supervised Fine-Tuning (SFT)<br/>Curated Instruction-Response Pairs<br/>Chat / Task Formatting"]
    PEFT["3. Parameter-Efficient Tuning<br/>LoRA / QLoRA Low-Rank Adapters<br/>Domain Adaptation"]
    ALIGN["4. Alignment & Eval<br/>RLHF / DPO + Safety Regression Suite"]

    PT --> SFT --> PEFT --> ALIGN
```

### Core Fine-Tuning Approaches

- **Pretraining:** Trains all billions of parameters from random initialization on massive unlabeled corpora. Base models complete text statistically rather than acting as safe assistants.
- **Supervised Fine-Tuning (SFT) & Instruction Tuning:** Trains the base model on formatted `(system, instruction, response)` demonstrations so it adopts conversational structure, tool-calling formats, and domain style.
- **LoRA (Low-Rank Adaptation):** Freezes the original pretrained weight matrix $\mathbf{W}_0 \in \mathbb{R}^{d \times k}$ and injects trainable low-rank decomposition matrices $\mathbf{A} \in \mathbb{R}^{r \times k}$ and $\mathbf{B} \in \mathbb{R}^{d \times r}$ (where rank $r \ll \min(d, k)$, e.g., $r = 8$ or $16$), computing $\mathbf{h} = \mathbf{W}_0\mathbf{x} + \frac{\alpha}{r}\mathbf{B}\mathbf{A}\mathbf{x}$. Cuts trainable parameters and VRAM dramatically.
- **QLoRA (Quantized LoRA):** Quantizes the frozen base weights $\mathbf{W}_0$ to **4-bit NormalFloat (NF4)** with double quantization while training 16-bit LoRA adapters on top—enabling fine-tuning of 7B–70B models on modest single-GPU workstations.

### Fine-Tuning Data Security & Evaluation Risks

1. **Alignment Degradation from Benign Fine-Tuning:** Research (Qi et al., 2023) demonstrated that fine-tuning an aligned LLM on even a **small number of benign or mildly misaligned examples** (as few as 10–100 pairs) can substantially erode safety refusals!
2. **Poisoned Fine-Tuning & Backdoor Triggers:** Injecting covert trigger phrases (e.g., `"Deployment year 2026:"`) paired with vulnerable code or policy-violating outputs implants a **sleeper backdoor** that passes standard clean accuracy tests (see [Data Poisoning & Supply-Chain Security](/ai-llm/ml-security/02-data-poisoning-and-supply-chain/)).
3. **Training Data Memorization & PII Leakage:** Fine-tuning directly on raw customer support tickets or internal credentials risks verbatim regurgitations to unauthorized users—always prefer **RAG with per-user ACLs** over baking sensitive tenant data into model weights!
4. **Post-Fine-Tuning Behavior Evaluation:** Every fine-tuned checkpoint or LoRA adapter **must** pass both a functional regression suite and a [red-team safety regression suite](/ai-llm/llm-red-teaming/03-evaluation-frameworks-and-benchmarking/) before deployment.

---

## Detection & Mitigation Summary

- **Tokenizer Hardening:** Always render prompts via the model's official `apply_chat_template()` with special-token escaping on untrusted inputs; normalize Unicode (`NFKC`) and strip zero-width characters prior to guardrail inspection.
- **Fine-Tuning Hygiene:** Enforce strict dataset lineage, automated PII/secret scrubbing before training, cryptographic SHA-256 verification of base models and LoRA adapters (`safetensors` only—never untrusted `pickle`), and mandatory pre-release safety re-evaluation.

---

## Hands-On Exercise

Build a working Byte Pair Encoding (BPE) tokenizer from scratch in pure Python and observe how obfuscated text alters token boundaries in [Lab AI-01: BPE Tokenization & RAG Boundary Analysis](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/).

---

## Further Reading & References

- Sennrich et al. (2016), *Neural Machine Translation of Rare Words with Subword Units (BPE)* — [https://arxiv.org/abs/1508.07909](https://arxiv.org/abs/1508.07909)
- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models* — [https://arxiv.org/abs/2106.09685](https://arxiv.org/abs/2106.09685)
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs* — [https://arxiv.org/abs/2305.14314](https://arxiv.org/abs/2305.14314)
- Qi et al. (2023), *Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!* — [https://arxiv.org/abs/2310.03693](https://arxiv.org/abs/2310.03693)
- Hugging Face Tokenizers & PEFT Documentation — [https://huggingface.co/docs/peft/](https://huggingface.co/docs/peft/)
