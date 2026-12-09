---
title: "Air-Gapped LLM Deployment & Enterprise Data Privacy"
linkTitle: "03. Air-Gapped & Data Privacy"
weight: 30
description: "Designing air-gapped offline LLM infrastructure (artifact SHA-256 verification, offline package mirrors, egress isolation, update workflows) and enforcing end-to-end AI data privacy and DLP."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "air-gapped"
  - "data-privacy"
  - "dlp"
  - "supply-chain"
  - "offline-llm"
---

## Overview

Regulated industries—defense, healthcare, financial services, critical infrastructure (OT/ICS), and internal security operations centers—frequently prohibit **any** outbound network connectivity from AI workloads processing sensitive records. Running an **air-gapped LLM** eliminates third-party cloud telemetry, yet introduces strict operational requirements around offline artifact verification, dependency mirroring, and internal data privacy governance.

---

## Learning Objectives

- Engineer a reproducible **air-gapped LLM transfer and verification pipeline** using cryptographic SHA-256 manifests and offline package/container repositories.
- Design **network segmentation**, egress-drop firewalls, and secure read-only model storage.
- Enforce **AI data privacy controls**: data residency, retention minimization, privacy-safe audit logging, PII/secret redaction (DLP), and tenant access control.

---

## Prerequisites

- Completion of [01. Ollama & llama.cpp](/ai-llm/local-deployment-privacy/01-ollama-and-llamacpp-deployment/) and [02. vLLM & TGI](/ai-llm/local-deployment-privacy/02-vllm-and-tgi-production-serving/).

---

## 1. Air-Gapped Deployment Architecture

```mermaid
flowchart LR
    subgraph Staging["1. Internet-Connected Staging DMZ"]
        DL["Download Safetensors/GGUF +<br/>Python Wheels + Container Tarballs"]
        SCAN["Malware / Pickle Scan +<br/>Generate SHA-256 Manifest + GPG Sign"]
        DL --> SCAN
    end

    subgraph Transfer["2. Controlled Media / Diode Transfer"]
        MED["Read-Only Verified Transfer Bundle"]
    end

    subgraph AirGap["3. Air-Gapped Production Enclave (Zero Egress)"]
        VER["Verify GPG Signature &<br/>sha256sum -c manifest.sha256"]
        REG[("Local Artifact Repo<br/>Models · PyPI Mirror · OCI Registry")]
        SRV["Isolated LLM Inference Node<br/>HF_HUB_OFFLINE=1 · Loopback / VLAN"]
        VER --> REG --> SRV
    end

    SCAN --> MED --> VER
```

### Step-by-Step Air-Gapped Operational Controls

1. **Offline Model Distribution & Artifact Verification:**
   - Download only **`safetensors`** or **`GGUF`** model weights (never untrusted PyTorch `.bin`/`.pt` pickle checkpoints) on an isolated staging host.
   - Generate and sign a cryptographic manifest before transfer:
     ```bash
     sha256sum qwen2.5-1.5b-instruct-q4_k_m.gguf tokenizer.json > model.sha256
     # Inside the air-gapped enclave, verify BEFORE mounting into the inference engine:
     sha256sum -c model.sha256
     ```
2. **Offline Dependency & Package Repositories:**
   - Pre-download Python wheels (`pip download -r requirements.txt -d ./wheelhouse`) and install strictly offline (`pip install --no-index --find-links=./wheelhouse -r requirements.txt`).
   - Export container images (`docker save image:tag -o inference.tar`) and load into an internal air-gapped OCI registry.
   - Set offline environment locks (`HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `DO_NOT_TRACK=1`) so libraries fail closed rather than hanging on DNS/HTTPS lookups.
3. **Network Isolation & Secure Model Storage:**
   - Place inference nodes in a dedicated VLAN with default-deny egress rules (`nftables`/`ufw` blocking all outbound internet and RFC1918 lateral connections except approved internal database/gateway peers).
   - Mount model directories **read-only (`:ro`)** with strict ownership (`root:llm-readers`, mode `0440`) so a compromised inference process cannot tamper with weights on disk.
4. **Controlled Update Procedures:**
   - Version every model + tokenizer + system-prompt bundle immutably (`model-v1.2`), validate updates against your local [red-team & safety regression suite](/ai-llm/llm-red-teaming/03-evaluation-frameworks-and-benchmarking/) inside the enclave staging environment, and maintain fast rollback to the previous verified artifact.

---

## 2. End-to-End AI Data Privacy Controls

Even on private self-hosted hardware, internal data leakage remains a top risk if prompts, RAG indices, and logs are poorly governed:

| Privacy Domain | Failure Mode | Required Engineering Control |
| :--- | :--- | :--- |
| **Data Residency** | Shadow telemetry, external embedding APIs, or SaaS eval tools silently shipping prompts off-premise | Run embeddings, vector DB, LLM, and eval scripts 100% locally inside the target jurisdiction/VPC |
| **Prompt & Response Retention** | Unbounded chat databases storing raw PII, credentials, or HR queries indefinitely | Define strict TTL retention schedules (or ephemeral zero-retention sessions for high-sensitivity workflows) |
| **Logging & Audit Hygiene** | Writing full raw prompts/responses to central SIEM/application logs accessible to broad ops teams | Log **metadata** (user ID, timestamp, token counts, guardrail decision, latency, SHA-256 prompt hash) rather than raw sensitive payloads—or scrub PII before logging |
| **Model Artifact Privacy** | Fine-tuning shared models on confidential tenant data causes cross-tenant memorization leaks | Keep tenant-private records in ACL-enforced RAG stores; never fine-tune shared multi-tenant weights on unredacted private PII |
| **API Authentication & Segmentation** | Shared static API keys or flat network allowing any internal workstation to query privileged AI backends | Per-service mTLS or short-lived OIDC/JWT tokens, RBAC scopes, and strict API-gateway rate limiting |
| **Data Leakage Prevention (DLP)** | Users pasting raw API keys, private keys, or SSNs into chat inputs—or LLM echoing them out | Apply deterministic regex/entropy PII & secret detection on **both** ingress and egress (practiced in [Lab AI-05](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/)) |

---

## Hands-On Exercise

Build and test a local SHA-256 model artifact verifier and an authenticating, metadata-only-logging reverse proxy in [Lab AI-04: Local Ollama & API Security Hardening](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/).

---

## Further Reading & References

- NIST AI Risk Management Framework (Privacy & Governance) — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)
- Hugging Face Hub Offline Mode Documentation — [https://huggingface.co/docs/huggingface_hub/guides/download#offline-mode](https://huggingface.co/docs/huggingface_hub/guides/download#offline-mode)
- OWASP Top 10 for LLM Applications (LLM02 Sensitive Information Disclosure, LLM03 Supply Chain) — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
- ModelScan (Protect AI Open-Source Model Serialization Scanner) — [https://github.com/protectai/modelscan](https://github.com/protectai/modelscan)
