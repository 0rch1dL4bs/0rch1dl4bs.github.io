---
title: "Introduction to Ollama and Local LLMs"
linkTitle: "05. Introduction to Ollama"
weight: 50
description: "Beginner hands-on guide to Ollama: safe installation overview, basic CLI commands, localhost API check, and choosing small 1B-3B models for laptops."
level: "Basic"
tags:
  - ai
  - llm
  - ollama
  - local-llm
  - cli
  - basic
---

## Introduction

### What You Will Learn

- What **Ollama** is and why it is a popular beginner tool for running local LLMs.
- How to install Ollama safely from its official source (`https://ollama.com`).
- Essential Ollama CLI commands: `ollama pull`, `ollama run`, `ollama list`, and `ollama rm`.
- How to perform a basic **localhost API check** at `http://127.0.0.1:11434`.
- How to pick small, beginner-friendly **1B–3B parameter models** that run comfortably on laptops.

### Why It Matters

Running a small LLM directly in your terminal turns abstract AI concepts into something concrete and hands-on. You can experiment offline, observe memory usage firsthand, and see how a local service listens on `127.0.0.1`—reinforcing both AI and Linux/Networking fundamentals.

### Prerequisites

- Completed [04. Local and Cloud AI Concepts](/ai-llm/04-local-and-cloud-ai-concepts/).
- Basic comfort running commands in a terminal (see [Linux](/linux/) if you need a refresher).

## Fundamentals

**Ollama** is a free, lightweight local runtime that makes downloading and running open-weights LLMs as simple as running a single command in your terminal.

Normally, running an open-weights model from scratch requires installing specialized runtimes, manually downloading compressed weight files, and configuring memory settings. Ollama bundles those steps into one clean tool with two parts:

1. **The Ollama Background Service (Server):** Runs quietly on your local machine and listens by default only on your computer's loopback address (`http://127.0.0.1:11434`), meaning other devices on the internet cannot reach it by default.
2. **The Ollama Command-Line Interface (CLI):** The `ollama` command you type in your terminal to download models, start interactive chats, list installed models, or remove models you no longer need.

## Core Concepts

### How Ollama Works on Your Machine

```mermaid
flowchart LR
    CLI["Terminal CLI (ollama run)"] -->|"HTTP on Loopback (127.0.0.1:11434)"| SRV["Ollama Local Service"]
    SRV -->|"Loads Weights"| MOD["Local Model File (e.g., 1B-3B Quantized)"]
    MOD -->|"Generated Tokens"| SRV
    SRV -->|"Streaming Text Output"| CLI
```

### Safe Installation Overview

Always download Ollama strictly from its official website: **[https://ollama.com](https://ollama.com)**.

- **Windows & macOS:** Download the official graphical installer directly from `https://ollama.com/download` and follow the standard installation wizard.
- **Linux:** Visit `https://ollama.com/download/linux` to review the official installation instructions or download the official release archive. As a good cybersecurity habit, always inspect any installation script before running it rather than blindly piping remote scripts into a shell.

After installation, verify that the CLI is available:

```bash
ollama --version
```

### Core Ollama CLI Commands

| Command | Purpose | Example |
|---|---|---|
| `ollama pull <model>` | Download a model without starting a chat | `ollama pull llama3.2:1b` |
| `ollama run <model>` | Start an interactive chat (auto-pulls if not downloaded yet) | `ollama run llama3.2:1b` |
| `ollama list` | Show all downloaded models and their disk sizes | `ollama list` |
| `ollama rm <model>` | Delete a downloaded model to free disk space | `ollama rm llama3.2:1b` |
| `ollama ps` | Show which models are currently loaded in memory | `ollama ps` |

Inside an interactive `ollama run` session, type `/help` to view built-in chat commands and `/bye` to exit back to your normal terminal prompt.

### Choosing Beginner-Friendly Models for Laptops (1B–3B)

If you are using a typical laptop with 8 GB to 16 GB of RAM and no high-end GPU, start with **small 1B to 3B parameter models**. They download quickly (around 1 GB to 2.5 GB) and respond smoothly:

| Example Model Tag | Parameter Size | Approx. Download Size | Best Beginner Use |
|---|---|---|---|
| `llama3.2:1b` | ~1 Billion | ~1.3 GB | Very fast testing on modest 8 GB RAM laptops |
| `qwen2.5:1.5b` | ~1.5 Billion | ~1.0 GB | Lightweight explanations and quick command summaries |
| `llama3.2:3b` | ~3 Billion | ~2.0 GB | Good all-around balance of speed and clarity on 8–16 GB RAM |
| `gemma2:2b` | ~2 Billion | ~1.6 GB | Compact general-purpose text Q&A and note summaries |

Model names and availability evolve over time—always browse the current catalog at **[https://ollama.com/library](https://ollama.com/library)** to verify exact tags and sizes before pulling.

## Practical Examples

### Step 1: Download and List a Small Model

Pull a small 1B parameter model and verify it appears in your local library:

```bash
ollama pull llama3.2:1b
ollama list
```

Example output:

```text
NAME           ID              SIZE      MODIFIED
llama3.2:1b    baf6a787fdff    1.3 GB    Just now
```

### Step 2: Start a Simple Interactive Chat

Run the model in your terminal and ask a basic IT question:

```bash
ollama run llama3.2:1b
```

Inside the interactive prompt (`>>>`), try a clear, safe beginner question:

```text
>>> Explain the difference between HTTP and HTTPS in three short bullet points.
```

When finished, exit cleanly:

```text
>>> /bye
```

### Step 3: Basic Localhost API Health Check

Ollama exposes a local HTTP endpoint at `http://127.0.0.1:11434`. Checking it with `curl` is a safe way to verify that the local service is running—and a great way to practice basic localhost HTTP requests:

```bash
curl http://127.0.0.1:11434/
```

Expected response when Ollama is running:

```text
Ollama is running
```

You can also list locally installed models via the read-only tags endpoint:

```bash
curl http://127.0.0.1:11434/api/tags
```

> **Security Tip:** Keep Ollama bound to `127.0.0.1` (localhost) on your personal computer. Do not expose port `11434` to public networks or untrusted Wi-Fi without proper firewalling and authentication controls.

### Step 4: Clean Up Disk Space

When you want to remove a model you no longer need:

```bash
ollama rm llama3.2:1b
ollama list
```

## Knowledge Check

1. **What is the difference between `ollama pull` and `ollama run`?**
   <details><summary>Show Answer</summary>
   <code>ollama pull</code> downloads a model to your computer without starting a chat, whereas <code>ollama run</code> starts an interactive chat session (and downloads the model first if it is not already stored locally).
   </details>

2. **Why is `http://127.0.0.1:11434` safe for local testing on your own laptop?**
   <details><summary>Show Answer</summary>
   <code>127.0.0.1</code> is the loopback (localhost) address, meaning only software running on your own computer can connect to that port by default—not other machines on the internet.
   </details>

3. **Why should beginners with an 8 GB RAM laptop start with 1B–3B parameter models instead of 70B models?**
   <details><summary>Show Answer</summary>
   1B–3B quantized models only require roughly 1–2.5 GB of storage and modest RAM, allowing them to run smoothly on standard laptops. A 70B model requires far more memory than a standard laptop has.
   </details>

4. **Which command removes an unused local model to reclaim disk space?**
   <details><summary>Show Answer</summary>
   <code>ollama rm &lt;model-name&gt;</code> deletes the specified model from local storage.
   </details>

## Further Reading

- [Ollama — Official Website & Downloads](https://ollama.com/)
- [Ollama — Official Documentation](https://github.com/ollama/ollama/tree/main/docs)
- [Ollama — Official Model Library](https://ollama.com/library)
- **Next Module:** [06. Basic AI Applications in IT and Cybersecurity](/ai-llm/06-basic-ai-applications-in-it-and-cybersecurity/)
