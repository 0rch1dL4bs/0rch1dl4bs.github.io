---
title: "Large Language Models (LLMs)"
linkTitle: "03. Large Language Models"
weight: 30
description: "Plain-language guide to Large Language Models: tokens, context windows, prompts, parameters, next-token prediction, and why LLMs sound confident even when mistaken."
level: "Basic"
tags:
  - ai
  - llm
  - tokens
  - prompts
  - basic
---

## Introduction

### What You Will Learn

- What a **Large Language Model (LLM)** is and what "large" refers to.
- Plain-language meanings of **tokens**, **context windows**, **prompts**, and **parameters**.
- How **next-token prediction** turns statistical text patterns into fluent answers.
- Why an LLM can sound completely confident even when its answer is wrong.

### Why It Matters

Most people first encounter AI through an LLM chat interface. Understanding how LLMs actually process text removes the mystery, helps you write clearer prompts, and prevents you from treating fluent-sounding output as guaranteed fact.

### Prerequisites

- Completed [02. Machine Learning Overview](/ai-llm/02-machine-learning-overview/).

## Fundamentals

A **Large Language Model (LLM)** is a deep learning model trained on massive collections of text—such as books, web pages, documentation, and source code—to recognize statistical patterns in human and programming languages.

Despite how conversational they feel, LLMs do **not** read a question, look up facts in a verified encyclopedia, and "think" like a human. Instead, at their core, they perform **next-token prediction**: given the text so far, they calculate which small piece of text (**token**) is most likely to come next, append it, and repeat that step until the response is complete.

Because the model has absorbed billions of examples of grammar, explanations, and code structure, predicting one likely token after another produces remarkably coherent paragraphs, summaries, and scripts.

## Core Concepts

### How Next-Token Prediction Works

```mermaid
flowchart LR
    P["User Prompt"] --> TK["Split into Tokens"]
    TK --> LLM["LLM Model (Billions of Parameters)"]
    LLM --> NX["Predict Most Likely Next Token"]
    NX --> APP["Append Token to Output"]
    APP -->|"Repeat until finished"| LLM
    APP -->|"Stop token reached"| OUT["Final Text Response"]
```

For example, if you type `"The default HTTPS port is"`, the model's training data contains countless technical documents where `"443"` follows that phrase. So `"443"` receives a very high probability as the next token.

### Five Essential LLM Terms in Plain Language

| Term | Plain-Language Meaning | Everyday Analogy |
|---|---|---|
| **Prompt** | The instructions, question, or context you send to the LLM | The question or task brief you hand to a colleague |
| **Token** | A small chunk of text—often a whole short word, part of a longer word, or punctuation (roughly 3–4 English characters on average) | Individual puzzle pieces or syllables used to build sentences |
| **Context Window** | The maximum number of tokens the model can "see" at once (including your prompt, conversation history, and its reply) | The size of a desk: once the desk is full, older papers slide off |
| **Parameters** | The billions of numerical weights learned during training (e.g., `3B` = 3 billion parameters, `70B` = 70 billion) | The model's internal capacity for storing learned language patterns |
| **Temperature** | A setting that controls how predictable vs. creative token selection is (lower = more consistent; higher = more varied) | Turning a dial between "stick to the safest answer" and "try more varied phrasing" |

### Understanding Model Sizes (Parameters)

You will often see model names with numbers like `1B`, `3B`, `8B`, or `70B`. The `B` stands for **billion parameters**:

- **Smaller models (1B–8B):** Fast, lightweight, and able to run locally on modern laptops or desktops. Great for simple summaries, rephrasing, and quick syntax help.
- **Larger models (30B–100B+):** Require powerful servers or cloud GPUs, but generally handle nuanced instructions, longer documents, and complex explanations more accurately.

More parameters do not guarantee perfection—even the largest models still predict probable text rather than verifying truth.

### Why LLMs Sound Confident Even When Mistaken

A common surprise for beginners is watching an LLM state a completely invented command flag, fake book title, or wrong IP subnet answer in a calm, authoritative tone. This happens for two simple reasons:

1. **Fluency is what they were trained for:** LLMs optimize for text that *looks and reads like* a plausible, helpful answer from their training data.
2. **No built-in truth checker:** Unless connected to an external verified tool or database, the model does not "know" whether a specific command flag actually exists in your version of Linux—it simply predicts tokens that commonly appear in similar documentation.

This phenomenon is widely called a **hallucination** (or confabulation), and you will examine practical ways to handle it in [Module 07](/ai-llm/07-ai-limitations-privacy-and-security-awareness/).

## Practical Examples

### Seeing How Text Splits into Tokens

While exact tokenization varies by model, common short words are usually 1 token, while longer or technical words split into multiple pieces:

```text
Example sentence:
"Check systemd logs with journalctl."

Approximate token breakdown:
["Check"] [" system"] ["d"] [" logs"] [" with"] [" journal"] ["ctl"] ["."]
Total: ~8 tokens
```

Because **both** your input prompt and the model's output count toward the **context window**, pasting a 50,000-line log file into a small model will exceed its context window—causing earlier lines to be truncated or ignored.

### Writing a Clear Beginner Prompt

Because LLMs predict what logically follows your prompt, clear context dramatically improves output quality. Compare a vague prompt with a structured prompt:

| Prompt Quality | Example Prompt | Why It Works Better (or Worse) |
|---|---|---|
| Vague | `"Explain DNS."` | Too broad; the answer might be overly advanced or skip what you need |
| Clear & Structured | `"Explain how DNS resolves a domain name to an IP address in 5 simple steps for a networking beginner. Avoid advanced RFC jargon."` | Specifies the topic, format (5 steps), audience level (beginner), and tone |

### Context Window Awareness Checklist

When a long chat starts losing track of earlier instructions:

1. **Start a fresh chat** when switching to a new topic so unrelated text does not crowd the context window.
2. **Paste only the relevant excerpt** (for example, 20 lines around an error) instead of an entire log file.
3. **Restate key constraints** (like operating system version) if a conversation grows very long.

## Knowledge Check

1. **What is a "token" in the context of a Large Language Model?**
   <details><summary>Show Answer</summary>
   A token is a small chunk of text—such as a short word, a piece of a longer word, or punctuation—that an LLM uses to read input and generate output one piece at a time.
   </details>

2. **What happens if a conversation exceeds an LLM's context window?**
   <details><summary>Show Answer</summary>
   The model can no longer see the oldest tokens that fall outside the context window, so it may forget earlier instructions, files, or details from the start of the conversation.
   </details>

3. **What does "3B" mean in the name of an open-weights model?**
   <details><summary>Show Answer</summary>
   It means the model has approximately <strong>3 billion parameters</strong> (internal numerical weights learned during training).
   </details>

4. **Why can an LLM give an incorrect technical answer while sounding completely confident?**
   <details><summary>Show Answer</summary>
   Because LLMs generate responses by predicting the most probable next tokens that look like fluent, authoritative text—not by checking facts against a verified live system.
   </details>

## Further Reading

- [IBM — What Are Large Language Models (LLMs)?](https://www.ibm.com/think/topics/large-language-models)
- [Google — Introduction to Generative AI](https://developers.google.com/machine-learning/resources/intro-genai)
- [NIST — AI Risk Management Framework: Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- **Next Module:** [04. Local and Cloud AI Concepts](/ai-llm/04-local-and-cloud-ai-concepts/)
