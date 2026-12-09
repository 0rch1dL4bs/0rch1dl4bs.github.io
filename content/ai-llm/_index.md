---
title: "AI & LLM Security"
weight: 60
chapter: false
icon: "brain"
description: "Structured AI & LLM Security Learning Hub covering Transformer/RAG/agent architecture, prompt injection attacks, automated red-teaming (Garak, PyRIT), private local deployment (Ollama, llama.cpp, vLLM, TGI), AI safety guardrails, and ML security."
---

Welcome to the **OrchidLabs AI & LLM Security Learning Hub** — a structured, laboratory-focused technical knowledge base for security engineers, AI red-teamers, and ML infrastructure practitioners.

Modern AI systems are no longer isolated classifiers; they are probabilistic reasoning engines wired into vector databases, enterprise APIs, code interpreters, and autonomous agent loops. Roughly **70–80% of this curriculum** centers on reproducible hands-on testing using **local-first, CPU-friendly environments** (Python, NumPy/SciPy, Ollama, llama.cpp, Garak, PyRIT, and isolated mock applications).

> **Authorized Testing & Ethical Scope:** Every prompt injection, red-teaming campaign, and machine learning attack in this hub executes exclusively against intentionally vulnerable local applications, synthetic datasets, mock credentials, and isolated local models. Never probe, extract, or poison third-party AI systems without explicit written authorization.

---

## Learning Architecture (Foundations → Adversarial Testing & Private Operations)

```mermaid
flowchart TD
    S1["01. AI/LLM Fundamentals<br/>Transformers · Tokenization · Fine-Tuning · RAG · Agents"]
    S2["02. Prompt Injection & Attacks<br/>Direct/Indirect PI · Jailbreaks · Exfiltration · Adversarial"]
    S3["03. Red-Teaming LLMs<br/>Methodology · Garak · PyRIT · Evaluation · Benchmarks"]
    S4["04. Local Deployment & Privacy<br/>Ollama · llama.cpp · vLLM · TGI · Air-Gapped · Privacy"]
    S5["05. AI Safety & Alignment<br/>RLHF/RLAIF · Constitutional AI · Guardrails · Filtering"]
    S6["06. ML Security<br/>Extraction · Membership Inference · Poisoning · Evasion"]
    LM["07. Learning Materials & Playbooks<br/>OWASP/ATLAS Matrix · Lab Directory · Evaluation SOP"]

    S1 --> S2
    S1 --> S4
    S1 --> S6
    S2 --> S3
    S2 --> S5
    S4 --> S3
    S4 --> S5
    S3 --> S5
    S2 -.-> LM
    S3 -.-> LM
    S4 -.-> LM
    S5 -.-> LM
    S6 -.-> LM
```

---

## Study Areas

| # | Study Area | Core Scope & Security Domains | Hands-On Lab | Level |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [AI/LLM Fundamentals](/ai-llm/ai-llm-fundamentals/) | Transformer architecture, attention, BPE tokenization, fine-tuning (LoRA/QLoRA), RAG pipelines, and AI agent security boundaries | [Lab AI-01: BPE Tokenization & RAG Boundary Analysis](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/) | Beginner → Intermediate |
| **02** | [Prompt Injection & Attacks](/ai-llm/prompt-injection-attacks/) | Direct & indirect prompt injection, RAG/tool poisoning, jailbreaking, data/system-prompt exfiltration, and adversarial/multimodal prompts | [Lab AI-02: Prompt Injection & RAG Data Exfiltration](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) | Intermediate |
| **03** | [Red-Teaming LLMs](/ai-llm/llm-red-teaming/) | Threat modeling, structured red-team lifecycle, automated testing with **Garak** & **Microsoft PyRIT**, evaluation frameworks, and safety benchmarking | [Lab AI-03: Automated LLM Red-Teaming & Reporting](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/) | Intermediate |
| **04** | [Local Deployment & Privacy](/ai-llm/local-deployment-privacy/) | **Ollama**, **llama.cpp** (GGUF/quantization/CPU), **vLLM**, **TGI**, air-gapped offline operations, API auth, and data privacy controls | [Lab AI-04: Local Ollama & API Security Hardening](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/) | Beginner → Intermediate |
| **05** | [AI Safety & Alignment](/ai-llm/ai-safety-alignment/) | RLHF, RLAIF, Constitutional AI, runtime input/output guardrails, content filtering, PII detection, and safety evaluation limits | [Lab AI-05: Guardrails & Safety Evaluation Metrics](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/) | Intermediate |
| **06** | [ML Security](/ai-llm/ml-security/) | Query-based model extraction, membership inference, training/fine-tuning data poisoning, supply-chain security, and adversarial evasion attacks | [Lab AI-06: ML Security Attacks & Defenses](/ai-llm/ml-security/lab-06-ml-security-attacks-and-defenses/) | Intermediate → Advanced |

---

## Learning Materials & Consolidated References

All five cross-cutting learning material collections are consolidated under [Learning Materials](/ai-llm/learning-materials/) to eliminate duplicate tutorials:

- [LLM Security Architecture & OWASP/ATLAS Reference](/ai-llm/learning-materials/01-llm-security-architecture-reference/) — Maps OWASP Top 10 for LLM Applications and MITRE ATLAS tactics directly to OrchidLabs study modules and labs.
- [Hands-On Lab Directory & Local CPU Setup Guide](/ai-llm/learning-materials/02-hands-on-lab-directory-and-local-setup/) — Indexes Labs AI-01 through AI-06 plus CPU-only Python, Ollama, and containerized lab setup guides.
- [AI Safety & Red-Teaming Evaluation Playbook](/ai-llm/learning-materials/03-ai-safety-and-red-team-evaluation-playbook/) — Standardized red-team engagement SOP, confusion-matrix metrics, and evidence reporting template.

---

## Recommended Practitioner Progression

1. **Architecture & Local Stack (Weeks 1–2):** Pair [01. AI/LLM Fundamentals](/ai-llm/ai-llm-fundamentals/) with [04. Local Deployment & Privacy](/ai-llm/local-deployment-privacy/) so you understand how tokens, embeddings, and local inference APIs behave on CPU-constrained hardware.
2. **Offensive Threat Modeling (Weeks 3–5):** Complete [02. Prompt Injection & Attacks](/ai-llm/prompt-injection-attacks/) and [03. Red-Teaming LLMs](/ai-llm/llm-red-teaming/) (Labs AI-02 and AI-03) to master instruction/data boundary failures and automated probing.
3. **Defense-in-Depth & ML Foundations (Weeks 6–8):** Finish [05. AI Safety & Alignment](/ai-llm/ai-safety-alignment/) (Lab AI-05) and [06. ML Security](/ai-llm/ml-security/) (Lab AI-06) to design layered guardrails and assess classical ML privacy and integrity threats.

---

## Content Roadmap

| Phase | Scope | Status |
| :--- | :--- | :--- |
| **Phase 1 — Core AI/LLM Security Hub (All 6 Study Areas & 6 Labs)** | Landing hub, 6 study area overviews, 18 deep technical tutorials, 6 structured 17-section hands-on labs, and 3 consolidated learning material guides | **Implemented** |
| **Phase 2 — Multi-Turn Agent & MCP Security Labs** | Dedicated Model Context Protocol (MCP) tool-poisoning lab, containerized Garak/PyRIT live Ollama campaign benchmarks, and multi-agent privilege escalation exercises | Planned |
| **Phase 3 — Multimodal & Supply-Chain Deep Dives** | Vision-language prompt injection labs, GGUF/safetensors binary parser fuzzing, and differential-privacy fine-tuning benchmarks | Planned |

---

*OrchidLabs — Technical Knowledge Base. All materials are provided strictly for educational and authorized security testing purposes.*
