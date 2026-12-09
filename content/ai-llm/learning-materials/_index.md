---
title: "Learning Materials & Lab Directory"
linkTitle: "07. Learning Materials"
weight: 70
description: "Consolidated AI & LLM security learning resources: OWASP LLM/MITRE ATLAS reference matrix, master hands-on lab directory (Labs AI-01 to AI-06), CPU-only local setup playbooks, and red-team/safety evaluation SOPs."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "learning-materials"
  - "labs"
  - "playbooks"
  - "owasp-llm"
  - "mitre-atlas"
---

## Overview

This section consolidates all five cross-cutting AI & LLM Security learning resource collections without duplicating tutorial content. Each resource acts as a quick-reference index, operational setup guide, or reusable evaluation template linking directly back to the authoritative Study Area modules and laboratories.

---

## Five Core Learning Material Collections

| Collection | Where It Lives | Linked Study Areas |
| :--- | :--- | :--- |
| **1. LLM Architecture & Security Fundamentals** | [LLM Security Architecture & OWASP/ATLAS Reference](/ai-llm/learning-materials/01-llm-security-architecture-reference/) | [01. AI/LLM Fundamentals](/ai-llm/ai-llm-fundamentals/), [06. ML Security](/ai-llm/ml-security/) |
| **2. Hands-On Prompt Injection Labs** | [Hands-On Lab Directory & Local Setup Guide](/ai-llm/learning-materials/02-hands-on-lab-directory-and-local-setup/) & [Lab AI-02](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/) | [02. Prompt Injection & Attacks](/ai-llm/prompt-injection-attacks/) |
| **3. Red-Teaming Automation Exercises** | [Hands-On Lab Directory & Local Setup Guide](/ai-llm/learning-materials/02-hands-on-lab-directory-and-local-setup/) & [Lab AI-03](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/) | [03. Red-Teaming LLMs](/ai-llm/llm-red-teaming/) |
| **4. Local LLM Deployment Guides** | [Hands-On Lab Directory & Local Setup Guide](/ai-llm/learning-materials/02-hands-on-lab-directory-and-local-setup/) & [Lab AI-04](/ai-llm/local-deployment-privacy/lab-04-local-ollama-and-api-hardening/) | [04. Local Deployment & Privacy](/ai-llm/local-deployment-privacy/) |
| **5. AI Safety Evaluation Methodologies** | [AI Safety & Red-Teaming Evaluation Playbook](/ai-llm/learning-materials/03-ai-safety-and-red-team-evaluation-playbook/) & [Lab AI-05](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/) | [05. AI Safety & Alignment](/ai-llm/ai-safety-alignment/), [03. Red-Teaming LLMs](/ai-llm/llm-red-teaming/) |

---

## Hands-On Practice Philosophy (70–80% Practical)

1. **Understand the Mechanism** in the Study Area tutorial and architecture diagram.
2. **Execute Locally on CPU** using the Python/NumPy/Ollama laboratory with zero cloud dependency.
3. **Measure Before & After** by comparing attack success rate (ASR), false positive rate (FPR), and false negative rate (FNR) before and after applying architectural mitigations.
4. **Document Findings Rigorously** using the standardized [AI Safety & Red-Teaming Evaluation Playbook](/ai-llm/learning-materials/03-ai-safety-and-red-team-evaluation-playbook/).
