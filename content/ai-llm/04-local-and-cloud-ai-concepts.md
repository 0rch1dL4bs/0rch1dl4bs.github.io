---
title: "Local and Cloud AI Concepts"
linkTitle: "04. Local and Cloud AI"
weight: 40
description: "Compare Cloud AI web apps and APIs against running open-weights LLMs locally, covering privacy, hardware (CPU/RAM/VRAM), cost, offline access, and model quality."
level: "Basic"
tags:
  - ai
  - llm
  - cloud-ai
  - local-ai
  - hardware
  - basic
---

## Introduction

### What You Will Learn

- How **Cloud AI** services (web apps and APIs) differ from **Local AI** (open-weights models running on your own device).
- The hardware basics that affect local AI performance: **CPU**, **RAM**, and **GPU VRAM**.
- Key trade-offs in **data privacy**, **cost**, **offline availability**, and **model quality**.
- How to decide when a cloud tool or a local model is the better fit for a beginner task.

### Why It Matters

Choosing where an AI model runs is both a practical IT decision and a privacy decision. Knowing where your prompts travel—across the internet to a provider's servers or staying entirely on your own machine—is essential before using AI with personal notes or workplace information.

### Prerequisites

- Completed [03. Large Language Models (LLMs)](/ai-llm/03-large-language-models/).

## Fundamentals

Every time you send a prompt to an LLM, **inference** has to run on a computer somewhere. There are two primary deployment approaches:

1. **Cloud AI:** You type into a browser app or send an API request over HTTPS to a provider's remote data center. The provider runs very large models on racks of enterprise GPUs and streams the response back to your screen.
2. **Local AI:** You download an **open-weights model** file to your own laptop, desktop, or home lab server and run it with local software (such as Ollama). Your prompts and the model's replies never leave your device.

Note the phrase **open-weights model**: it means the trained numerical weights of the model have been published so anyone can download and run them locally under the model's license.

## Core Concepts

### Data Flow: Cloud AI vs. Local AI

```mermaid
flowchart TD
    subgraph Cloud["Cloud AI Workflow"]
        U1["Your Computer"] -->|"Prompt over Internet (HTTPS)"| S1["Provider Cloud Servers (Enterprise GPUs)"]
        S1 -->|"Response over Internet"| U1
    end

    subgraph Local["Local AI Workflow"]
        U2["Your Computer (Localhost)"] -->|"Prompt stays on device"| M2["Local Runtime + Model Weights (CPU / RAM / GPU)"]
        M2 -->|"Response stays on device"| U2
    end
```

### Side-by-Side Comparison

| Dimension | Cloud AI (Web Apps & APIs) | Local AI (Open-Weights on Your Device) |
|---|---|---|
| **Privacy & Data Location** | Prompts are sent to external servers and governed by provider privacy terms | Prompts stay 100% on your machine (ideal for offline or private study notes) |
| **Hardware Needed** | Almost none—any browser or lightweight client works | Depends on model size; needs enough RAM or GPU VRAM |
| **Cost Model** | Free tiers with limits, monthly subscriptions, or pay-per-token API billing | Free to run after you own the hardware (plus electricity) |
| **Offline Availability** | Requires an active internet connection | Works completely offline once the model is downloaded |
| **Model Quality & Size** | Access to frontier, massive models with strong reasoning | Smaller models (1B–8B on laptops) are fast and useful, though less capable on complex tasks |
| **Maintenance** | Provider handles updates, uptime, and scaling | You install the runtime, download models, and manage disk space |

### Hardware Basics for Local AI (CPU, RAM, VRAM)

Running an LLM locally mostly depends on **memory capacity** and **memory speed**, because the computer must load the model's weights into memory to generate each token:

- **RAM (System Memory):** When running on a standard laptop without a dedicated GPU, the model loads into system RAM and runs on the **CPU**. For small 1B–3B models, 8 GB to 16 GB of RAM is usually enough.
- **VRAM (GPU Video Memory):** Dedicated graphics cards (GPUs) have much faster memory bandwidth than standard system RAM. If a model fits completely inside GPU **VRAM**, text generation is dramatically faster than CPU-only execution.
- **Disk Space:** Model weight files typically take anywhere from **1 GB to 5 GB** for small beginner models (1B–8B parameters) and much more for larger models.
- **Quantization (Plain-Language Note):** Local runtimes commonly distribute models in **quantized** (compressed) formats. Quantization shrinks the file size and memory usage—for example, reducing a 3B model to around 2 GB—with only a small trade-off in precision, making laptop execution practical.

| Typical Hardware Setup | Recommended Beginner Model Size | Expected Experience |
|---|---|---|
| Standard laptop (8–16 GB RAM, CPU only) | 1B–3B parameter quantized models | Usable reading speed; great for learning and quick Q&A |
| Modern laptop/desktop (16–32 GB RAM or Apple Silicon unified memory) | 3B–8B parameter quantized models | Smooth everyday speed for summaries and explanations |
| Desktop with dedicated GPU (8–12 GB VRAM) | 3B–8B parameter quantized models | Fast, near-instant token generation |

## Practical Examples

### Choosing Between Cloud AI and Local AI

Use this simple decision guide when picking where to run a beginner task:

| Task | Better Fit | Reason |
|---|---|---|
| Studying general networking concepts (like how TCP differs from UDP) | Either Cloud or Local | No sensitive data is involved; both explain public concepts well |
| Practicing LLM commands on a train or in an air-gapped home lab | Local AI | Works completely offline with no internet required |
| Reviewing personal home-lab notes or sanitized internal study outlines | Local AI | Keeps data on your own machine instead of sending it to a third party |
| Explaining a tricky, multi-file public open-source code example | Cloud AI (or larger hosted model) | Larger cloud models handle long context and complex details more reliably |
| Processing passwords, private keys, or confidential company data | **Neither (Do not paste into public AI; follow company policy)** | Sensitive secrets should never be entered into unapproved AI tools |

### Estimating Whether a Small Model Fits Your Machine

Before downloading a local model, check two numbers on your computer:

1. **Available free disk space:** Keep at least 5–10 GB free so downloading a 2 GB model does not fill your drive.
2. **Available free memory (RAM/VRAM):** Leave enough RAM for your operating system and browser (for example, on an 8 GB RAM laptop, stick to a ~1 GB–2 GB model such as a 1B or 3B quantized model).

## Knowledge Check

1. **What is the main privacy advantage of running an open-weights LLM locally instead of using a public cloud AI website?**
   <details><summary>Show Answer</summary>
   With a local LLM, your prompts and generated responses stay completely on your own computer instead of being transmitted over the internet to a third-party provider's servers.
   </details>

2. **Why does a dedicated GPU with enough VRAM usually run local LLMs much faster than a CPU alone?**
   <details><summary>Show Answer</summary>
   GPUs are designed for parallel numerical workloads and have much higher memory bandwidth than standard system RAM, allowing the model to read its weights and predict tokens much faster.
   </details>

3. **In plain language, what does quantization do for local models?**
   <details><summary>Show Answer</summary>
   Quantization compresses a model's numerical weights so the model uses less disk space and less RAM/VRAM, allowing smaller laptops to run models that would otherwise be too large.
   </details>

4. **Which deployment option works without an internet connection once setup is complete?**
   <details><summary>Show Answer</summary>
   <strong>Local AI</strong> works completely offline once the runtime and model files have been downloaded.
   </details>

## Further Reading

- [Ollama — Official Documentation & Model Library](https://ollama.com/library)
- [IBM — Open-Source and Open-Weights AI Overview](https://www.ibm.com/think/topics/open-source-ai)
- [NIST — Cloud Computing & AI Risk Context](https://www.nist.gov/itl/ai-risk-management-framework)
- **Next Module:** [05. Introduction to Ollama and Local LLMs](/ai-llm/05-introduction-to-ollama-and-local-llm/)
