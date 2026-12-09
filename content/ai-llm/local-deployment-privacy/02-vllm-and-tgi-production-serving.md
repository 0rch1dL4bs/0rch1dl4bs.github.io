---
title: "Production Model Serving: vLLM & Hugging Face TGI"
linkTitle: "02. vLLM & TGI Serving"
weight: 20
description: "High-throughput LLM serving architecture, PagedAttention and continuous batching, OpenAI-compatible API deployment, access control, and container security for vLLM and Hugging Face Text Generation Inference (TGI)."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "vllm"
  - "tgi"
  - "model-serving"
  - "api-security"
---

## Overview

While Ollama and `llama.cpp` excel at developer workstations and low-concurrency CPU/edge servers, multi-user enterprise deployments require **high-throughput concurrent serving engines** such as **vLLM** and **Hugging Face Text Generation Inference (TGI)**. Both engines optimize GPU/accelerator memory utilization dramatically—and introduce production security considerations around API keys, multi-tenant KV-cache isolation, tensor-serialization safety, and DoS limits.

---

## Learning Objectives

- Explain **PagedAttention**, **continuous batching**, and tensor parallelism in **vLLM** and **TGI**.
- Configure authenticated, resource-bounded **vLLM** and **TGI** API deployments.
- Apply container, network, and artifact-format (`safetensors`) security controls—and recognize when CPU-only workloads should use `llama.cpp` instead.

---

## Prerequisites

- Completion of [01. Ollama & llama.cpp Local Deployment](/ai-llm/local-deployment-privacy/01-ollama-and-llamacpp-deployment/).

---

## 1. vLLM

### Architecture & Inference Optimization
**vLLM** is a high-throughput open-source LLM serving engine built around two core optimizations:
1. **PagedAttention:** Manages the KV cache in non-contiguous fixed-size memory blocks (analogous to OS virtual memory paging), eliminating internal fragmentation and enabling memory sharing across parallel samples/prefixes (**Automatic Prefix Caching**).
2. **Continuous (Iteration-Level) Batching:** Dynamically inserts new incoming requests into active batches as soon as any sequence finishes generating an `EOS` token—dramatically increasing tokens/second under concurrent load.

*(Hardware Note: vLLM is primarily designed for NVIDIA/AMD GPUs; although a CPU backend exists for testing, CPU-only deployments generally achieve better memory efficiency with `llama.cpp` GGUF quantization.)*

### API Deployment & Access Control
vLLM exposes an OpenAI-compatible HTTP server (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) with native Bearer key validation and strict model-loading guards:

```bash
# Hardened vLLM server command (local/private network behind TLS reverse proxy)
vllm serve /srv/models/Qwen2.5-7B-Instruct \
  --host 127.0.0.1 \
  --port 8000 \
  --api-key "$VLLM_API_KEY" \
  --max-model-len 8192 \
  --max-num-seqs 32 \
  --load-format safetensors \
  --disable-log-requests
```

### vLLM Security Considerations
- **Never Enable `--trust-remote-code` on Untrusted Models:** Passing `--trust-remote-code` executes arbitrary Python files bundled inside a model repository directly during startup (instant Remote Code Execution if the model repo is compromised!).
- **Force `--load-format safetensors`:** Prevents accidental loading of legacy PyTorch `.bin` (`pickle`) weight files that can execute arbitrary code on deserialization.
- **Prefix Caching Side-Channel Awareness:** In strict multi-tenant environments handling confidential prompts across distinct tenants, evaluate whether **Automatic Prefix Caching** (`--enable-prefix-caching`) could introduce timing side channels revealing whether another tenant used an identical system/document prefix; disable prefix caching across untrusted tenants if timing isolation is required.
- **Disable Raw Prompt Logging (`--disable-log-requests`):** Prevents sensitive user prompts from writing plaintext into container stdout/syslog aggregators.

---

## 2. Hugging Face Text Generation Inference (TGI)

### Architecture & Model Serving
**Text Generation Inference (TGI)** is Hugging Face's Rust + Python serving stack:
- A high-concurrency **Rust Router** handles HTTP ingress, tokenization, request validation, queue limits, and continuous batching.
- Isolated **Python/C++ Model Shards** execute forward passes over gRPC using FlashAttention, PagedAttention, and quantization (AWQ, GPTQ, bitsandbytes, FP8).
- Exposes both the native `/generate` / `/generate_stream` endpoints and an OpenAI-compatible Messages API (`/v1/chat/completions`) plus Prometheus metrics (`/metrics`).

### Configuration & Container Deployment
```bash
# Hardened TGI container example (read-only model mount, loopback bind, bounded tokens)
docker run --rm \
  --name tgi-private \
  --network internal-ai-net \
  -p 127.0.0.1:8080:80 \
  -v /srv/models/verified-model:/data:ro \
  -e HF_HUB_OFFLINE=1 \
  -e API_KEY="$TGI_API_KEY" \
  ghcr.io/huggingface/text-generation-inference:latest \
  --model-id /data \
  --max-input-tokens 4096 \
  --max-total-tokens 6144 \
  --max-concurrent-requests 32
```

### TGI API Security & Deployment Considerations
1. **Force Offline Operation (`HF_HUB_OFFLINE=1`):** Ensures the container never phones home or downloads unverified hub artifacts at runtime, mounting verified local model weights read-only (`:ro`).
2. **Restrict `/metrics` & Health Endpoints:** Do not expose Prometheus `/metrics` publicly; scrape internally on a private monitoring interface.
3. **Container Least Privilege:** Drop all Linux capabilities (`--cap-drop=ALL`), run as a non-root user, disable outbound internet egress on `internal-ai-net`, and enforce strict TLS + per-client quotas at the ingress API gateway.

---

## Serving Engine Comparison Matrix

| Engine | Primary Hardware Fit | Native API Auth | Key Security Pitfall to Watch |
| :--- | :--- | :---: | :--- |
| **Ollama** | CPU-only laptops & single-GPU hosts | None (requires reverse proxy) | Binding `0.0.0.0:11434` exposes `/api/pull` & `/api/delete` |
| **llama.cpp (`llama-server`)** | CPU-only & hybrid GPU (GGUF) | `--api-key` | Outdated C++ GGUF parser bugs; unbounded `--ctx-size` |
| **vLLM** | Multi-user GPU clusters | `--api-key` | `--trust-remote-code` RCE; cross-tenant prefix-cache timing |
| **Hugging Face TGI** | Multi-user GPU clusters | `API_KEY` / Gateway | Runtime hub downloads if `HF_HUB_OFFLINE=1` is omitted |

---

## Hands-On Exercise

Apply the API authentication, loopback isolation, and request-size capping patterns from this guide on your CPU-only workstation in [Lab AI-04: Local Ollama & API Security Hardening](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/).

---

## Further Reading & References

- vLLM OpenAI-Compatible Server & Security Docs — [https://docs.vllm.ai/en/latest/serving/openai_compatible_server.html](https://docs.vllm.ai/en/latest/serving/openai_compatible_server.html)
- Kwon et al. (2023), *Efficient Memory Management for Large Language Model Serving with PagedAttention* — [https://arxiv.org/abs/2309.06180](https://arxiv.org/abs/2309.06180)
- Hugging Face TGI Documentation — [https://huggingface.co/docs/text-generation-inference/](https://huggingface.co/docs/text-generation-inference/)
- Safetensors Format Security Overview — [https://huggingface.co/docs/safetensors/](https://huggingface.co/docs/safetensors/)
