---
title: "Hands-On Lab Directory & CPU-First Local Setup Guide"
linkTitle: "02. Lab Directory & Local Setup"
weight: 20
description: "Complete index of all six OrchidLabs AI & LLM Security laboratories (AI-01 to AI-06) plus reusable CPU-only Python, Ollama, llama.cpp, Garak, and PyRIT local setup playbooks."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "labs"
  - "local-llm"
  - "ollama"
  - "garak"
  - "pyrit"
---

## Overview

Hands-on experimentation accounts for **70–80%** of the OrchidLabs AI & LLM Security curriculum. Every core lab below is designed to run cleanly on a **standard CPU-only laptop or Linux workstation (8–16 GB RAM, zero GPU required)**, with optional extensions for live quantized Ollama models, NVIDIA Garak, and Microsoft PyRIT.

---

## 1. Master AI & LLM Hands-On Lab Directory

| Lab ID | Lab Title | Study Area | Difficulty | Duration | Execution Requirements |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **AI-01** | [BPE Tokenization & RAG Boundary Analysis](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/) | 01. AI/LLM Fundamentals | Beginner → Interm. | 45–60 min | Python 3 + `numpy` (CPU-only, offline) |
| **AI-02** | [Prompt Injection, Tool Hijacking & RAG Data Exfiltration](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) | 02. Prompt Injection & Attacks | Intermediate | 60 min | Python 3 stdlib (CPU-only, offline) |
| **AI-03** | [Automated LLM Red-Teaming, Probes & Security Reporting](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/) | 03. Red-Teaming LLMs | Intermediate | 60–75 min | Python 3 stdlib (+ optional `garak`/`pyrit`/Ollama) |
| **AI-04** | [Local Ollama & Inference API Security Hardening](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/) | 04. Local Deployment & Privacy | Beginner → Interm. | 60 min | Python 3 stdlib (+ optional `ollama` CLI) |
| **AI-05** | [Guardrail Engineering & Safety Evaluation Metrics (FP/FN)](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/) | 05. AI Safety & Alignment | Intermediate | 60 min | Python 3 stdlib (CPU-only, offline) |
| **AI-06** | [ML Security Attacks & Defenses (MIA, Poisoning, Evasion, Extraction)](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/) | 06. ML Security | Interm. → Advanced | 75–90 min | Python 3 + `numpy` + `scipy` (CPU-only, offline) |

---

## 2. CPU-First Local Environment Setup Playbook

### Step A: Inspect Hardware Before Choosing Model Sizes
```bash
lscpu | grep -E "Model name|CPU\(s\):"
free -h
```
- **8–16 GB RAM, CPU-only:** Use compact **1.5B–3B `Q4_K_M`** GGUF models (e.g., `qwen2.5:1.5b`, `llama3.2:3b`) with `--ctx-size 4096`.
- **16–32 GB RAM, CPU-only:** Up to **7B–8B `Q4_K_M`** models are practical for batch security testing.

### Step B: Isolated Python Virtual Environments (Avoid Dependency Conflicts)
```bash
# 1. Core OrchidLabs AI/ML Lab Environment (Labs AI-01 through AI-06)
python3 -m venv ~/.venvs/orchid-ai-labs
source ~/.venvs/orchid-ai-labs/bin/activate
pip install --upgrade pip numpy scipy requests

# 2. Dedicated Automated Red-Teaming Environments (Optional Step for Lab AI-03)
python3 -m venv ~/.venvs/garak && ~/.venvs/garak/bin/pip install garak
python3 -m venv ~/.venvs/pyrit && ~/.venvs/pyrit/bin/pip install pyrit
```

### Step C: Loopback-Only Local Ollama Launch (Safe Default)
```bash
# Bind strictly to localhost; restrict CORS origin
OLLAMA_HOST=127.0.0.1:11434 OLLAMA_ORIGINS="http://127.0.0.1" ollama serve &

# Verify socket binding (must show 127.0.0.1:11434, NOT 0.0.0.0)
ss -tlnp | grep 11434
```

---

## 3. Ethical & Isolated Sandbox Checklist

Before launching any automated red-teaming or ML attack exercise:
1. Verify target URL resolves exclusively to `127.0.0.1` or an authorized isolated lab VLAN.
2. Confirm all datasets, documents, PII, and API keys are **100% synthetic**.
3. Keep `HF_HUB_OFFLINE=1` when testing air-gapped workflows and verify SHA-256 hashes of all local model weights.
