---
title: "Local Deployment & Privacy"
linkTitle: "04. Local Deployment & Privacy"
weight: 40
description: "Private, local-first LLM serving and security hardening across Ollama, llama.cpp (GGUF/CPU quantization), vLLM, Hugging Face TGI, air-gapped deployments, and enterprise data privacy controls."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "ollama"
  - "llama-cpp"
  - "vllm"
  - "tgi"
  - "air-gapped"
  - "privacy"
---

## Overview

Sending proprietary source code, incident response logs, healthcare records, or customer PII to external third-party LLM APIs creates severe data residency, retention, and compliance risks. Running open-weight models on **local or self-hosted infrastructure** restores data sovereignty—**but only when the inference stack itself is properly hardened**. Unauthenticated Ollama ports bound to `0.0.0.0:11434`, unverified model weights downloaded from untrusted mirrors, and plaintext prompt logs routinely expose organizations to takeover and data leakage.

This study area emphasizes **open-source, local-first deployments**, explicitly addressing **CPU-only and resource-constrained environments** alongside high-throughput GPU serving.

---

## Learning Objectives

By completing Study Area 04, you will be able to:

1. Deploy, configure, and secure **Ollama** and **llama.cpp** (GGUF quantization, CPU-only and hybrid GPU inference, loopback binding, reverse-proxy authentication).
2. Architect high-throughput inference servers using **vLLM** and **Hugging Face Text Generation Inference (TGI)** with API authentication, rate limiting, and container isolation.
3. Design **air-gapped offline LLM deployments** with cryptographic SHA-256 artifact verification, local package mirrors, and controlled update procedures.
4. Enforce end-to-end **AI data privacy** across data residency, log scrubbing, retention policies, network segmentation, and DLP controls.

---

## Prerequisites

- Linux system administration, systemd/Docker fundamentals, and reverse-proxy/TLS concepts (see [Linux](/linux/) and [Networking Security](/networking/04-network-security/)).
- Completion of [Study Area 01: AI/LLM Fundamentals](/ai-llm/ai-llm-fundamentals/).

---

## Hardened Private LLM Serving Architecture

```mermaid
flowchart LR
    CLI["Internal App / Analyst"] -->|"TLS 1.3 + Bearer / mTLS"| RP["Reverse Proxy (Nginx / Envoy)<br/>Auth · Rate Limit · Max Tokens · Log Redaction"]
    RP -->|"127.0.0.1 / Private VLAN"| INF["Local Inference Engine<br/>Ollama / llama.cpp (CPU/GPU) · vLLM / TGI"]
    STO[("Verified Model Store<br/>SHA-256 Checked GGUF / Safetensors")] --> INF
    INF -. "No Outbound Internet (Air-Gapped / Egress Blocked)" .-> BLK["Egress Firewall DROP"]
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Ollama & llama.cpp Local Deployment](/ai-llm/local-deployment-privacy/01-ollama-and-llamacpp-deployment/) | Ollama architecture/API/hardening + llama.cpp GGUF quantization, CPU-only sizing, local server flags, and network security | Tutorial |
| **02** | [vLLM & Text Generation Inference (TGI)](/ai-llm/local-deployment-privacy/02-vllm-and-tgi-production-serving/) | PagedAttention/continuous batching, OpenAI-compatible serving, API auth, resource quotas, and production container hardening | Tutorial |
| **03** | [Air-Gapped Deployment & Data Privacy](/ai-llm/local-deployment-privacy/03-air-gapped-deployment-and-data-privacy/) | Offline artifact transfer, SHA-256 verification, offline repos, data residency, prompt/response logging hygiene, segmentation, and DLP | Tutorial |
| **Lab 04** | [Lab AI-04: Local Ollama & API Security Hardening](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/) | Audit local API exposure, deploy an authenticating/rate-limiting Python proxy, verify offline SHA-256 manifests, and configure loopback-only Ollama | Hands-On Lab |

---

## Further Reading

- Ollama Documentation — [https://github.com/ollama/ollama/tree/main/docs](https://github.com/ollama/ollama/tree/main/docs)
- llama.cpp Server & Quantization Guide — [https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- vLLM Documentation — [https://docs.vllm.ai/](https://docs.vllm.ai/)
- Hugging Face Text Generation Inference (TGI) — [https://huggingface.co/docs/text-generation-inference/](https://huggingface.co/docs/text-generation-inference/)
