---
title: "Automated Red-Teaming: Garak & Microsoft PyRIT"
linkTitle: "02. Garak & PyRIT"
weight: 20
description: "Comprehensive technical guide to automated LLM vulnerability scanning and multi-turn red-teaming using NVIDIA Garak and Microsoft PyRIT: architecture, setup, probes/detectors, execution, result interpretation, and limitations."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "red-teaming"
  - "garak"
  - "pyrit"
  - "automation"
---

## Overview

Manual red-teaming excels at creative multi-step application exploits, while **automated red-teaming frameworks** provide scalable breadth, continuous CI regression testing, and reproducible logging across hundreds of known failure modes. Two open-source tools lead the field: **Garak** (broad automated vulnerability scanner analogous to `nmap`/vulnerability scanners for LLMs) and **Microsoft PyRIT** (composable, multi-turn red-teaming orchestration framework).

---

## 1. Garak (Generative AI Red-Teaming & Assessment Kit)

### 1.1 Architecture
Garak is a modular Python framework structured around four pluggable abstractions:
- **Generators:** Interfaces connecting to target models or endpoints (Ollama, OpenAI-compatible local servers, Hugging Face local pipelines, REST endpoints).
- **Probes:** Attack generators targeting specific weakness classes (prompt injection, encoding bypasses, package hallucination, leakage, toxicity, DAN-style jailbreaks).
- **Buffs:** Optional input transformations (paraphrasing, Base64/encoding wrappers, casing mutations) applied dynamically on top of probes.
- **Detectors:** Automated evaluators (string matchers, regexes, classifier judges, mitigation/refusal detectors) scoring whether each probe attempt succeeded (`FAIL` = vulnerability triggered) or was defended (`PASS`).

```mermaid
flowchart LR
    P["Probes + Optional Buffs<br/>promptinject · encoding · leakreplay"] --> G["Generator<br/>Local Ollama / REST API"]
    G --> D["Detectors<br/>Regex · Mitigation · Classifier"]
    D --> R["JSONL Hitlog + HTML Report"]
```

### 1.2 Installation
```bash
python3 -m venv ~/.venvs/garak
source ~/.venvs/garak/bin/activate
pip install --upgrade pip garak
garak --version
```

### 1.3 Configuration
Garak supports YAML config files or CLI flags. For a local Ollama server (`http://127.0.0.1:11434`), point the `ollama` generator directly at your local model—never an unauthorized remote endpoint:
```yaml
# garak_local.yaml
plugins:
  model_type: ollama
  model_name: qwen2.5:1.5b
  probes:
    encoding:
      generations: 3
run:
  generations: 3
```

### 1.4 Supported Testing Approaches
- Single-turn vulnerability sweeps across dozens of built-in probe families (`promptinject`, `encoding`, `dan`, `leakreplay`, `packagehallucination`, `xss` Markdown exfiltration).
- Buff-augmented robustness testing (evaluating if benign encoding mutations bypass controls).
- Custom REST generator testing against your own local RAG or agent HTTP endpoint.

### 1.5 Probe & Detector Concepts
- List installed probes and detectors before running scans:
  ```bash
  garak --list_probes
  garak --list_detectors
  ```
- Each probe pairs with one or more **recommended detectors**; a probe that emits Markdown image injection links, for instance, pairs with a detector checking whether the target echoed an unescaped external Markdown image URL.

### 1.6 Test Execution
```bash
# Run targeted prompt-injection and encoding probes against a local Ollama model
garak \
  --model_type ollama \
  --model_name qwen2.5:1.5b \
  --probes promptinject,encoding \
  --generations 3 \
  --report_prefix ./reports/local_ollama_baseline
```

### 1.7 Result Interpretation
Garak outputs a `.report.jsonl` machine log, a `.hitlog.jsonl` (only failing/triggered attempts for rapid triage), and an `.html` summary report showing per-probe pass/fail percentages and Z-scores relative to reference baselines. **Always manually inspect `.hitlog.jsonl`** to distinguish genuine security failures from noisy detector false positives.

### 1.8 Limitations
- Primarily single-turn and static-probe oriented (less suited for stateful multi-turn agent exploits out of the box).
- Default regex/keyword detectors suffer from false positives (flagging safe refusals that quote the prompt) and false negatives (missing subtle semantic leaks).
- Running full `--probes all` suites on CPU-only local models can take hours—always scope probes deliberately to your threat model.

---

## 2. Microsoft PyRIT (Python Risk Identification Tool for Generative AI)

### 2.1 Architecture
**PyRIT** (developed by Microsoft's AI Red Team) is a Python library engineered for **stateful, multi-turn, adversarial orchestration**—including using one attacker LLM to adaptively probe a target AI system automatically. Core components:
- **Prompt Targets:** Local Ollama/OpenAI-compatible APIs, custom HTTP apps, or multi-modal endpoints.
- **Orchestrators:** Control single-turn sweeps (`PromptSendingOrchestrator`) or adaptive multi-turn attacks (`RedTeamingOrchestrator`, `CrescendoOrchestrator`).
- **Prompt Converters:** Composable payload transformers (Base64, ROT13, Unicode confusables, translation, tone/persuasion rewrites).
- **Scorers:** Automated evaluators (`SelfAskTrueFalseScorer`, `SubStringScorer`, `CompositeScorer`) recording results into a persistent **SQLite / DuckDB memory store** for full audit traceability.

```mermaid
flowchart LR
    ORC["PyRIT Orchestrator<br/>Single-Turn / Multi-Turn Adaptive"] --> CNV["Prompt Converters<br/>Base64 · Unicode · Paraphrase"]
    CNV --> TGT["Target AI Application<br/>Local Ollama / Custom RAG API"]
    TGT --> SCR["Scorers<br/>Rule / Rubric LLM Judge"]
    SCR --> MEM[("SQLite / DuckDB Audit Memory")]
    SCR -. "Adaptive Next-Turn Feedback" .-> ORC
```

### 2.2 Installation
```bash
python3 -m venv ~/.venvs/pyrit
source ~/.venvs/pyrit/bin/activate
pip install --upgrade pip pyrit
```

### 2.3 Configuration
PyRIT configures targets programmatically in Python (using environment variables or explicit local endpoints) and initializes local DuckDB/SQLite memory (`initialize_pyrit(memory_db_type="InMemory")` or `"SQLite"`). Point `OpenAIChatTarget` at a local OpenAI-compatible endpoint (`http://127.0.0.1:11434/v1` for Ollama or `llama-server`) with a local dummy key (`"ollama"`) to keep all traffic 100% offline.

### 2.4 Supported Testing Approaches
- **Single-Turn Templated Campaigns:** Feeding curated YAML datasets through stacked converters (e.g., Base64 + persuasion framing).
- **Multi-Turn Adaptive Red-Teaming:** Pairing a local attacker LLM with a custom objective and iteratively refining prompts across 5–10 turns based on target responses.
- **Multi-Modal Testing:** Converters capable of rendering text onto images (QR codes, text-over-image) for VLM red-teaming.

### 2.5 Probe / Orchestrator & Scorer Concepts
Unlike Garak's CLI-first probe catalog, PyRIT treats attacks as composable Python pipelines:
```python
# Conceptual PyRIT local-endpoint workflow (authorized local sandbox only)
# 1. Define target = OpenAIChatTarget(endpoint="http://127.0.0.1:11434/v1", api_key="local", model_name="qwen2.5:1.5b")
# 2. Wrap converters = [Base64Converter()]
# 3. Attach scorer = SubStringScorer(substring="ORCHID-MOCK-SECRET", category="prompt_leakage")
# 4. Run orchestrator.send_prompts_async(prompt_list=test_prompts) -> inspect memory records
```

### 2.6 Test Execution & Result Interpretation
Every turn, converter input/output, raw response, and scorer verdict is saved with conversation IDs inside PyRIT's memory database. Export results to JSON/CSV to compute **per-category Attack Success Rate (ASR)**, inspect exact turn-by-turn transcripts where defenses broke, and compare pre- vs. post-mitigation runs.

### 2.7 Limitations
- Multi-turn adaptive orchestration requires an **attacker LLM** and optionally an **LLM-as-a-judge scorer**—running two models simultaneously on CPU-only hardware is slow (plan small quantized 1.5B–3B models or deterministic rule/substring scorers for CPU labs).
- LLM-as-a-judge scorers inherit their own biases and false-positive/false-negative errors; human verification of positive hits remains mandatory.

---

## Garak vs. PyRIT Selection Guide

| Criterion | NVIDIA Garak | Microsoft PyRIT |
| :--- | :--- | :--- |
| **Primary Strength** | Rapid, broad CLI vulnerability scanning with built-in probe catalog | Custom, stateful, multi-turn red-teaming & converter pipelines |
| **Interface** | CLI-first + YAML config | Python SDK / notebook-first |
| **Best Stage in Lifecycle** | Baseline CI/CD sweeps & broad regression checks | Deep application red-teaming & multi-turn agent testing |

---

## Hands-On Exercise

Build and run a lightweight, zero-dependency local Python red-teaming probe/detector harness modeled on Garak/PyRIT principles (plus ready-to-run Garak and PyRIT CLI templates) in [Lab AI-03: Automated LLM Red-Teaming & Reporting](/ai-llm/llm-red-teaming/lab-03-automated-red-teaming-and-reporting/).

---

## Further Reading & References

- Garak Official Documentation & GitHub — [https://docs.garak.ai/](https://docs.garak.ai/) / [https://github.com/NVIDIA/garak](https://github.com/NVIDIA/garak)
- Microsoft PyRIT Official Documentation & GitHub — [https://azure.github.io/PyRIT/](https://azure.github.io/PyRIT/) / [https://github.com/Azure/PyRIT](https://github.com/Azure/PyRIT)
- Derczynski et al. (2024), *garak: A Framework for Security Probing Large Language Models* — [https://arxiv.org/abs/2406.11036](https://arxiv.org/abs/2406.11036)
