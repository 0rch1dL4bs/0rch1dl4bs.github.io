---
title: "AI/LLM Fundamentals"
linkTitle: "01. AI/LLM Fundamentals"
weight: 10
description: "Transformer architecture, self-attention, BPE tokenization, fine-tuning (LoRA/QLoRA), Retrieval-Augmented Generation (RAG), and AI agent security boundaries."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "llm"
  - "transformers"
  - "tokenization"
  - "rag"
  - "ai-agents"
---

## Overview

You cannot reliably audit or harden an AI application if you treat the model as a magic black box. Tokenization edge cases cause guardrail bypasses, finite context windows create attention-dilution vulnerabilities, fine-tuning pipelines introduce backdoor supply-chain risks, and Retrieval-Augmented Generation (RAG) and tool-calling agents collapse the traditional security boundary between **trusted code** and **untrusted data**.

This study area establishes the core engineering and architectural mechanics behind modern LLM systems from a security researcher's perspective.

---

## Learning Objectives

By completing Study Area 01, you will be able to:

1. Explain the **Transformer** architecture—encoder/decoder variants, scaled dot-product self-attention, multi-head attention, positional encodings, feed-forward layers, KV-cache inference, and context windows.
2. Analyze **Byte Pair Encoding (BPE)** tokenization, vocabulary IDs, token limits, and tokenization-driven security flaws (smuggling, solid-gold-magikarp glitches, cost amplification).
3. Compare **pretraining**, **supervised fine-tuning (SFT)**, **instruction tuning**, **LoRA**, and **QLoRA**, including fine-tuning data provenance and behavior evaluation risks.
4. Trace **RAG** pipelines (ingestion, chunking, embeddings, vector databases, context assembly) and **AI Agent** architectures (tool calling, planning, memory, multi-agent orchestration) to pinpoint trust boundaries.

---

## Prerequisites

- Working Python 3 familiarity and foundational linear algebra (vectors, dot products, matrix multiplication).
- General web/API security awareness (authentication, authorization, trust boundaries).

---

## Modern LLM Application Stack

```mermaid
flowchart LR
    U["User / External Data"] --> TOK["Tokenizer (BPE)<br/>Text -> Token IDs"]
    RAG["RAG Vector DB<br/>Embeddings & Chunks"] --> CTX["Context Window Assembly<br/>System + History + Retrieved Docs"]
    TOK --> CTX
    CTX --> TRF["Transformer Decoder<br/>Attention + FFN + Fine-Tuned Weights"]
    TRF --> AGT["Agent Orchestrator<br/>Tool / Function Calling & Memory"]
    AGT --> EXT["External Tools / APIs / DBs"]
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Transformer Architecture & Attention Mechanisms](/ai-llm/ai-llm-fundamentals/01-transformer-architecture-and-attention/) | Neural networks, encoder/decoder Transformers, scaled dot-product & multi-head attention, positional encoding, FFN, inference lifecycle, context windows | Tutorial |
| **02** | [Tokenization & Fine-Tuning Security](/ai-llm/ai-llm-fundamentals/02-tokenization-and-fine-tuning/) | BPE tokenizers, vocabulary IDs, tokenization attack surfaces, pretraining, SFT, instruction tuning, LoRA, QLoRA, and dataset security | Tutorial |
| **03** | [RAG Architecture & AI Agent Frameworks](/ai-llm/ai-llm-fundamentals/03-rag-and-agent-frameworks/) | Document ingestion, chunking, embeddings, vector DBs, RAG poisoning, agent tool calling, memory, multi-agent orchestration, and tool isolation | Tutorial |
| **Lab 01** | [Lab AI-01: BPE Tokenization & RAG Boundary Analysis](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/) | Build a local Python BPE tokenizer and cosine-similarity RAG retriever to inspect token-boundary evasion and context-assembly risks | Hands-On Lab |

---

## Further Reading

- Vaswani et al. (2017), *Attention Is All You Need* — [https://arxiv.org/abs/1706.03762](https://arxiv.org/abs/1706.03762)
- Hugging Face Transformers Documentation — [https://huggingface.co/docs/transformers/](https://huggingface.co/docs/transformers/)
- OWASP Top 10 for LLM Applications — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
