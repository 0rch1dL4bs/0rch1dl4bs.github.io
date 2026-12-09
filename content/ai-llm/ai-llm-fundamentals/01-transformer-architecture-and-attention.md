---
title: "Transformer Architecture & Attention Mechanisms"
linkTitle: "01. Transformers & Attention"
weight: 10
description: "Neural network fundamentals, encoder and decoder Transformers, scaled dot-product and multi-head self-attention, positional encoding, FFN layers, KV-cache inference lifecycle, and context-window security implications."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "transformers"
  - "attention"
  - "llm"
  - "inference"
---

## Overview

Modern Large Language Models (LLMs) are built on the **Transformer** architecture introduced by Vaswani et al. (*Attention Is All You Need*, 2017). Understanding how tokens flow through embeddings, multi-head self-attention, positional encodings, feed-forward layers, and autoregressive decoding explains **why** LLMs exhibit core security properties: why instructions and untrusted data mingle inside one attention space, why long contexts dilute system prompts, and why inference servers are vulnerable to KV-cache exhaustion.

---

## Learning Objectives

- Trace the forward pass of a neural network and a **decoder-only Transformer** block from token IDs to next-token probabilities.
- Contrast **encoder-only**, **encoder-decoder**, and **decoder-only** Transformer architectures.
- Derive **scaled dot-product self-attention** and **multi-head attention** and explain why attention has $O(n^2)$ prefill complexity.
- Explain **positional encoding** (sinusoidal, RoPE), **feed-forward networks (FFNs)**, **context windows**, and the two-phase **inference lifecycle** (prefill vs. decode with KV caching).

---

## Prerequisites

- Basic linear algebra (vectors, dot products, matrix transpose/multiplication) and Python familiarity.

---

## 1. Neural Network Fundamentals to Transformers

At its core, a neural network transforms numerical input vectors $\mathbf{x}$ through stacked parameterized layers $\mathbf{h} = \sigma(\mathbf{W}\mathbf{x} + \mathbf{b})$ where non-linear activation functions ($\text{ReLU}$, $\text{GELU}$, $\text{SwiGLU}$) allow the network to approximate complex functions. Parameters $(\mathbf{W}, \mathbf{b})$ are learned via gradient descent and backpropagation to minimize a loss function—for autoregressive LLMs, **cross-entropy loss** predicting the next token $t_i$ given all preceding tokens $t_1, \dots, t_{i-1}$.

Earlier sequence models (RNNs/LSTMs) processed tokens sequentially, bottlenecking parallelism and forgetting long-range dependencies. Transformers replace recurrence entirely with **self-attention**, enabling parallel training over entire sequences.

### Encoder vs. Decoder Architectures

| Architecture Variant | Attention Masking | Representative Models | Primary Use Cases |
| :--- | :--- | :--- | :--- |
| **Encoder-Only** | Bidirectional (every token attends to all others) | BERT, RoBERTa, DeBERTa, BGE/E5 embeddings | Embeddings for RAG, classification, PII/prompt-injection guard classifiers |
| **Encoder-Decoder** | Bidirectional encoder + causal cross-attending decoder | T5, BART, Whisper | Translation, summarization, sequence-to-sequence tasks |
| **Decoder-Only (Causal)** | Causal mask (token $i$ attends only to tokens $\le i$) | Llama 3, Mistral, Qwen, Gemma, GPT family | General text generation, chat, coding, RAG synthesis, tool-calling agents |

---

## 2. Decoder-Only Transformer Block & Attention Mechanics

```mermaid
flowchart TB
    IDS["Token IDs [t1, t2, ..., tn]"] --> EMB["Token Embeddings + Positional Encoding (RoPE)"]
    EMB --> LN1["LayerNorm / RMSNorm"]
    LN1 --> MHA["Masked Multi-Head Self-Attention<br/>Q, K, V Projections + Causal Mask"]
    MHA --> ADD1["Residual Add (+)"]
    LN1 -.-> ADD1
    ADD1 --> LN2["LayerNorm / RMSNorm"]
    LN2 --> FFN["Feed-Forward Network (MLP / SwiGLU)<br/>Per-Token Nonlinear Transformation"]
    FFN --> ADD2["Residual Add (+)"]
    ADD1 -.-> ADD2
    ADD2 --> REP["Repeat × N Layers (e.g., 32–80)"]
    REP --> HEAD["LM Head Linear Projection + Softmax<br/>Next-Token Probability Distribution"]
```

### Scaled Dot-Product Self-Attention

Given a sequence representation matrix $\mathbf{X} \in \mathbb{R}^{n \times d}$, learned projection matrices produce Queries ($\mathbf{Q} = \mathbf{X}\mathbf{W}_Q$), Keys ($\mathbf{K} = \mathbf{X}\mathbf{W}_K$), and Values ($\mathbf{V} = \mathbf{X}\mathbf{W}_V$):

$$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}} + \mathbf{M}\right)\mathbf{V}$$

- **Scaling by $\sqrt{d_k}$:** Prevents large dot products from pushing `softmax` into saturated regions with vanishing gradients.
- **Causal Mask $\mathbf{M}$:** Sets upper-triangular future positions to $-\infty$ before `softmax` so token $i$ cannot peek at future token $i+1$.
- **Multi-Head Attention:** Splits $d$ into $h$ parallel heads (each dimension $d_k = d/h$) so different heads specialize simultaneously in syntax, entity tracking, coreference, or instruction following—then concatenates and projects them back via $\mathbf{W}_O$.
- **Positional Encoding:** Because self-attention is permutation-invariant, models inject token order via absolute sinusoidal encodings (original Transformer) or **Rotary Position Embeddings (RoPE)** (modern Llama/Mistral/Qwen architectures), which rotate $\mathbf{Q}$ and $\mathbf{K}$ vectors proportionally to relative token distance.
- **Feed-Forward Networks (FFN):** After attention mixes information *across tokens*, the per-token MLP/SwiGLU layer transforms each token's representation independently and acts as a large associative key-value memory of factual knowledge learned during pretraining.

---

## 3. Inference Lifecycle & Context Windows

LLM inference runs in **two computationally distinct phases**:

1. **Prefill Phase (Compute-Bound):** Processes the entire input prompt (system prompt + conversation history + RAG chunks) in parallel, computing all $\mathbf{K}$ and $\mathbf{V}$ tensors across all $N$ layers and storing them in the **KV Cache**. Compute scales quadratically $O(n^2)$ with prompt length $n$.
2. **Decode Phase (Memory-Bandwidth-Bound):** Generates output tokens **one token at a time** autoregressively. Each new token computes only one new query vector attending against the cached $\mathbf{K}, \mathbf{V}$ tensors, then samples the next token ID using decoding parameters (`temperature`, `top_p`, `top_k`) until an End-of-Sequence (`EOS`) token or `max_tokens` cap is reached.

### Context Window & Attention Limitations (Security Implications)

| Architectural Property | Security & Operational Impact |
| :--- | :--- |
| **Shared Flat Attention Space** | System prompt tokens and untrusted retrieved document tokens share the **exact same** Q/K/V attention mechanism—there is no hardware privilege bit separating instructions from data, creating the fundamental root cause of [Prompt Injection](/ai-llm/prompt-injection-attacks/). |
| **Context Window Ceiling & "Lost in the Middle"** | As context grows (e.g., 32k–128k tokens), empirical studies show attention recall degrades in the middle of long inputs and system prompt influence weakens against late-positioned adversarial overrides ("many-shot" or context-stuffing attacks). |
| **KV-Cache Memory Exhaustion (LLM10 DoS)** | KV cache grows linearly with `batch_size × sequence_length × layers`. Without strict `max_input_tokens` and `max_output_tokens` caps, a few concurrent long-context requests can OOM a local CPU or GPU inference server. |

---

## Practical Example: Computing Scaled Dot-Product Attention in Python (NumPy)

```python
import numpy as np

def scaled_dot_product_attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray, causal: bool = True) -> np.ndarray:
    d_k = Q.shape[-1]
    scores = (Q @ K.T) / np.sqrt(d_k)
    if causal:
        n = Q.shape[0]
        mask = np.triu(np.full((n, n), -1e9), k=1)
        scores = scores + mask
    scores = scores - np.max(scores, axis=-1, keepdims=True)  # numerical stability
    weights = np.exp(scores) / np.sum(np.exp(scores), axis=-1, keepdims=True)
    return weights @ V

rng = np.random.default_rng(42)
Q, K, V = rng.normal(size=(4, 8)), rng.normal(size=(4, 8)), rng.normal(size=(4, 8))
out = scaled_dot_product_attention(Q, K, V, causal=True)
print("Attention output shape:", out.shape)
```

---

## Detection & Mitigation Summary

- **Defend Against Context Dilution:** Keep system instructions concise, reinforce critical constraints at the end of structured prompts, and enforce strict application-level checks outside the LLM.
- **Defend Against Inference DoS:** Always configure hard limits on `max_model_len`, request concurrency, and `max_tokens` at both the inference server (`llama.cpp`/`vLLM`/`Ollama`) and reverse proxy.

---

## Hands-On Exercise

Run the NumPy attention snippet locally, toggle `causal=False` vs. `causal=True`, and inspect the resulting `weights` matrix to verify that causal masking forces all upper-triangular weights to `0.0`. Then proceed to [Lab AI-01: BPE Tokenization & RAG Boundary Analysis](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/).

---

## Further Reading & References

- Vaswani et al. (2017), *Attention Is All You Need* — [https://arxiv.org/abs/1706.03762](https://arxiv.org/abs/1706.03762)
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding (RoPE)* — [https://arxiv.org/abs/2104.09864](https://arxiv.org/abs/2104.09864)
- Liu et al. (2023), *Lost in the Middle: How Language Models Use Long Contexts* — [https://arxiv.org/abs/2307.03172](https://arxiv.org/abs/2307.03172)
- PyTorch Scaled Dot-Product Attention Docs — [https://pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html](https://pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html)
