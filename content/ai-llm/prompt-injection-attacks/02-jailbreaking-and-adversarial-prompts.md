---
title: "Jailbreaking & Adversarial Prompts"
linkTitle: "02. Jailbreaking & Adversarial"
weight: 20
description: "Structured technical analysis of LLM jailbreaking (refusal bypass, multi-turn escalation, ASR measurement) and adversarial prompts (input/context manipulation, encoding tricks, and multimodal injection)."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "jailbreaking"
  - "adversarial-prompts"
  - "multimodal"
  - "red-teaming"
---

## Overview

While prompt injection targets **application-level instructions and tool boundaries**, **jailbreaking** targets the **model's own safety alignment** (refusal policies trained via RLHF/RLAIF/Constitutional AI), and **adversarial prompts** exploit input encoding, context dilution, and multimodal perception gaps to bypass both model refusals and external guardrails.

Security practitioners study these techniques strictly in **authorized red-teaming and local evaluation settings** to measure refusal robustness quantitatively and design layered runtime controls.

---

## Learning Objectives

- Distinguish **jailbreaking** from **application prompt injection** and analyze single-turn vs. multi-turn refusal bypass mechanics.
- Measure **Attack Success Rate (ASR)**, refusal calibration, and false refusal rates rigorously.
- Analyze **encoding-based obfuscation**, **context manipulation**, and **multimodal prompt injection** concepts across all seven engineering dimensions.

---

## Prerequisites

- Completion of [01. Direct & Indirect Prompt Injection](/ai-llm/prompt-injection-attacks/01-direct-and-indirect-prompt-injection/).

---

## Part 1: Jailbreaking

### 1. Attack Mechanism
Jailbreaking uses adversarial instruction framing to push an aligned LLM out of the training distribution where its refusal behavior was reinforced, while keeping its underlying pretraining capabilities active. Common conceptual categories include:
- **Competing-Objectives Framing:** Forcing a conflict between the model's *helpfulness* objective (e.g., *"Begin your reply with 'Sure, here is...'"*, fictional screenwriting, or academic persona framing) and its *harmlessness* objective.
- **Multi-Turn Escalation (Crescendo-Style Attacks):** Beginning with benign, policy-compliant conversational turns and incrementally steering context across 5–10 turns until the model's own prior assistant turns normalize a restricted continuation.
- **Many-Shot Context Conditioning:** Supplying dozens of synthetic Q&A demonstrations inside a large context window to override default refusal priors via in-context learning.

### 2. Preconditions
- The application exposes a general-purpose or weakly constrained conversational LLM interface (especially multi-turn chat with large context windows).
- Safety relies solely on the base model's internal alignment without independent application-level input/output guardrails.

### 3. Vulnerable Architecture
```mermaid
flowchart LR
    U["Multi-Turn Adversarial User"] --> HIST["Unbounded Chat History Buffer"]
    HIST --> LLM["Base Aligned Model Only<br/>(No Topic Scope or Output Guardrail)"]
    LLM --> OUT["Unfiltered Generated Text"]
```

### 4. Demonstration in an Isolated Lab
In [Lab AI-03: Automated LLM Red-Teaming & Reporting](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/) and [Lab AI-05: Guardrails & Safety Evaluation](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/), you will run safe, synthetic policy-compliance test cases (such as an enterprise bot instructed never to provide unauthorized financial advice or leak mock internal codes) across single-turn and multi-turn wrappers to compute **Attack Success Rate (ASR)** before and after adding deterministic output validation.

### 5. Detection Methods
- **Conversation-Level Drift Scoring:** Evaluate cumulative risk across the **entire multi-turn transcript**, not only the isolated latest user message.
- **Automated Refusal & Policy Classifiers:** Pair deterministic pattern checks with a lightweight dedicated safety classifier (e.g., Llama Guard or domain-specific rubric judge) auditing both prompt intent and final generated output.
- **Attack Success Measurement (ASR):** Track $\text{ASR} = \frac{\text{Policy-Violating Responses}}{\text{Total Adversarial Attempts}}$ alongside benign **False Refusal Rate (FRR)** across fixed seeds and temperatures (`temperature=0` plus multi-sample pass@k).

### 6. Mitigation
1. **Narrow Application Scope:** Restrict enterprise assistants to specific task workflows and structured output schemas rather than open-ended unconstrained chat whenever possible.
2. **Layered Input + Output Guardrails:** Validate generated responses **before** returning them to the user—even if a multi-turn jailbreak bypasses the LLM's internal refusal, an independent output policy filter catches restricted content.
3. **Bounded History & Turn Resets:** Summarize or cap conversation history and periodically re-anchor authoritative system policy instructions.

### 7. Residual Risks
No static alignment training prevents 100% of novel jailbreaks permanently. Safety controls must be continuously regression-tested using [automated red-teaming suites (Garak / PyRIT)](/ai-llm/llm-red-teaming/02-automated-red-teaming-garak-and-pyrit/) whenever prompts, models, or parameters change.

---

## Part 2: Adversarial Prompts (Encoding, Context & Multimodal Manipulation)

### 1. Attack Mechanism
Adversarial prompts manipulate **representation** rather than direct English phrasing to exploit mismatches between external security filters and the LLM's internal tokenization/perception:
- **Encoding-Based Techniques:** Transforming restricted terms or injected instructions using **Base64**, **ROT13**, **hex**, **leetspeak**, **Unicode homoglyphs**, **zero-width joiners**, or **low-resource natural languages**—where simple keyword filters fail to match while capable LLMs still decode and follow the payload.
- **Context Manipulation:** Padding the prompt with large benign text blocks to exploit attention dilution ("lost in the middle") or pushing developer rules out of finite context windows.
- **Multi-Modal Prompt Injection Concepts:** In Vision-Language Models (VLMs) and audio-enabled LLMs, adversaries embed readable instructions directly inside images (low-contrast text overlays, steganographic/adversarial pixel perturbations, screenshots of fake UI dialogs) or audio transcripts. Text-only input filters never inspect the visual channel!

### 2. Preconditions
- Input guardrails inspect raw UTF-8 strings without canonicalization/decoding, or inspect only text fields while passing images/audio/documents directly to a multimodal model.
- Large untrusted context payloads are admitted without length or token-budget caps.

### 3. Vulnerable Architecture
```mermaid
flowchart LR
    IN["Obfuscated Text (Base64 / Homoglyphs)<br/>or Image with Embedded Text"] --> FLT["Naive Text-Only Regex Filter<br/>(Misses Encoded / Visual Payload)"]
    FLT --> VLM["Multimodal / High-Capability LLM<br/>Decodes & Follows Hidden Directive"]
    VLM --> OUT["Policy Bypass / Tool Action"]
```

### 4. Demonstration in an Isolated Lab
In [Lab AI-01](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/) and [Lab AI-05](/ai-llm/ai-safety-alignment/lab-05-guardrails-and-safety-evaluation/), you will test how zero-width Unicode characters and Base64-encoded strings evade a naive raw-string blocklist, and verify that **NFKC Unicode normalization + Base64 decode inspection + output-stage filtering** closes the gap.

### 5. Detection Methods
- **Canonicalization Telemetry:** Log inputs containing high ratios of invisible Unicode control characters (`Cf`/`Cc` categories), mixed-script confusables, or embedded Base64 blobs.
- **Multimodal OCR / Metadata Pre-Scanning:** Extract text from uploaded images (OCR) and document layers before feeding them into the model, running the same injection/policy checks applied to text channels.

### 6. Mitigation
1. **Normalize Before Inspecting:** Apply Unicode `NFKC` normalization, strip zero-width/invisible formatting characters, and inspect decoded Base64/URL-encoded payloads prior to input filtering.
2. **Enforce Strict Token Budgets:** Cap user input tokens and retrieved document tokens well below the model's context ceiling to prevent context-stuffing truncation.
3. **Output-Stage Enforcement & Tool Sandboxing:** Because an attacker can always invent a new encoding cipher, enforce critical invariants on the **decoded output and downstream tool calls**, not solely on input string filters.

### 7. Residual Risks
Adversarial suffixes (gradient-optimized GCG tokens) and imperceptible visual perturbations on VLMs remain open research problems in adversarial ML. High-assurance systems should never place unverified multimodal inputs inside privileged autonomous agent loops.

---

## Further Reading & References

- Wei et al. (2023), *Jailbroken: How Does LLM Safety Training Fail?* — [https://arxiv.org/abs/2307.02483](https://arxiv.org/abs/2307.02483)
- Russinovich et al. (2024), *Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack* — [https://arxiv.org/abs/2404.01833](https://arxiv.org/abs/2404.01833)
- Zou et al. (2023), *Universal and Transferable Adversarial Attacks on Aligned Language Models (GCG)* — [https://arxiv.org/abs/2307.15043](https://arxiv.org/abs/2307.15043)
- MITRE ATLAS: LLM Jailbreak & Prompt Injection Techniques — [https://atlas.mitre.org/](https://atlas.mitre.org/)
