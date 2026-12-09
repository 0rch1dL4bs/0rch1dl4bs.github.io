---
title: "RAG Architecture & AI Agent Frameworks"
linkTitle: "03. RAG & AI Agents"
weight: 30
description: "End-to-end Retrieval-Augmented Generation (RAG) architecture, embeddings, vector databases, RAG poisoning, and AI agent frameworks (tool calling, planning, memory, multi-agent security boundaries)."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "rag"
  - "vector-database"
  - "ai-agents"
  - "tool-calling"
  - "least-privilege"
---

## Overview

Stand-alone LLMs have static knowledge cutoffs and cannot interact with live systems. Organizations bridge this gap using two architectural patterns: **Retrieval-Augmented Generation (RAG)** (grounding answers in dynamic private knowledge bases) and **AI Agents** (giving LLMs iterative planning loops, persistent memory, and external tool/function execution). Both patterns dramatically expand the security attack surface because **untrusted external content now drives automated reasoning and privileged tool invocations**.

---

## Learning Objectives

- Trace the complete **RAG lifecycle**: document ingestion, chunking, embeddings, vector databases, semantic retrieval, context construction, and prompt assembly.
- Identify **RAG-specific security vulnerabilities**: document poisoning, indirect prompt injection, missing document-level access controls (ACLs), and embedding inversion.
- Analyze **AI Agent architectures**: tool/function calling, planning/execution loops, short- and long-term memory, and multi-agent orchestration.
- Enforce **agent security boundaries**: least-privilege tool permissions, strict sandboxing, deterministic argument validation, and human-in-the-loop (HITL) approvals.

---

## Prerequisites

- Completion of [01. Transformer Architecture](/ai-llm/ai-llm-fundamentals/01-transformer-architecture-and-attention/) and [02. Tokenization & Fine-Tuning](/ai-llm/ai-llm-fundamentals/02-tokenization-and-fine-tuning/).

---

## 1. Retrieval-Augmented Generation (RAG) Architecture

```mermaid
flowchart LR
    subgraph Ingestion["Offline Ingestion Pipeline"]
        DOCS["Source Docs<br/>PDF · Wiki · Email · Tickets"] --> CHK["Chunker<br/>Fixed / Semantic Splits"]
        CHK --> EMB1["Embedding Model<br/>Dense Vectors"]
        EMB1 --> VDB[("Vector Database<br/>Vectors + Metadata + ACLs")]
    end

    subgraph Query["Online Query Pipeline"]
        Q["User Query"] --> EMB2["Query Embedding"]
        EMB2 --> RET["Top-K Similarity Search<br/>+ Mandatory ACL Filter"]
        VDB --> RET
        RET --> ASM["Prompt Assembly<br/>System + Delimited Context + Query"]
        ASM --> LLM["LLM Synthesis"]
    end
```

### Core RAG Pipeline Stages
1. **Document Ingestion:** Parsing PDFs, HTML, Markdown, wikis, and emails. *Security pitfall:* hidden HTML comments (`<!-- ... -->`), white-on-white PDF text, or metadata fields are stripped visually for humans yet ingested verbatim into chunks!
2. **Chunking:** Splitting long documents into overlapping windows (e.g., 512 tokens with 64-token overlap) so chunks fit embedding models and LLM context limits.
3. **Embeddings & Vector Databases:** An encoder model maps each chunk into a dense vector $\mathbf{v} \in \mathbb{R}^d$ stored in a vector index (FAISS, Qdrant, pgvector, Milvus, Chroma) queried via **cosine similarity** or dot product.
4. **Retrieval & Context Assembly:** Top-$k$ chunks are retrieved and interpolated into a prompt template alongside the developer's system prompt and the user's question.

### Top RAG Security Risks

| Vulnerability | Mechanism | Mitigation |
| :--- | :--- | :--- |
| **Document Poisoning & Indirect Prompt Injection** | Attacker plants adversarial instructions inside a publicly editable wiki, support ticket, resume, or scraped webpage that gets retrieved into top-$k$ context | Tag and delimit retrieved chunks explicitly as untrusted data; sanitize hidden markup at ingestion; enforce downstream tool-call authorization independent of LLM text |
| **Broken Access Control (Cross-Tenant Leakage)** | Vector DB indexes HR/finance/executive documents alongside public docs without storing or filtering by user RBAC/ACL metadata | Enforce **pre-retrieval metadata filtering** (`WHERE tenant_id = user.tenant AND role IN chunk.allowed_roles`) before vectors ever reach the LLM prompt |
| **Corpus Poisoning (Retrieval Hijacking)** | Crafted chunks stuffed with high-similarity keywords consistently outrank authoritative documents for target queries | Document provenance signing, ingestion review gates, hybrid BM25 + dense reranking, anomaly monitoring |

---

## 2. AI Agent Frameworks & Security Boundaries

An **AI Agent** wraps an LLM inside an iterative **Observe → Plan → Act (Tool Call) → Reflect** control loop (such as ReAct or Plan-and-Execute architectures):

```mermaid
flowchart TB
    GOAL["User Goal / Trigger"] --> PLAN["Agent Planner (LLM)<br/>Decomposes Steps & Selects Tool"]
    MEM[("Memory Store<br/>Short-Term Scratchpad<br/>Long-Term Vector Memory")] <--> PLAN
    PLAN -->|"Structured Tool Request<br/>{tool, args}"| BROKER["Deterministic Policy Broker<br/>Allowlist · Schema · RBAC · HITL Gate"]
    BROKER -->|"Authorized Execution"| SANDBOX["Isolated Tool Sandbox<br/>Read-Only API / Ephemeral Container"]
    SANDBOX -->|"Untrusted Tool Output"| PLAN
```

### Key Agent Components
- **Tool / Function Calling:** The model outputs structured JSON specifying a tool name and arguments (e.g., `{"name": "query_kb", "arguments": {"query": "refund policy"}}`), which the host orchestrator parses and executes.
- **Memory Systems:** Short-term context window scratchpads plus long-term persistent memory stored in vector/SQL databases. *Security risk:* **Memory Poisoning**—a single indirect prompt injection can write persistent malicious instructions into long-term memory that fire in future sessions!
- **Multi-Agent Systems:** Specialized agents (e.g., *Researcher*, *Coder*, *Reviewer*, *Executor*) exchange messages. Without strict per-agent capability scoping, compromising one low-privilege browsing agent lets it inject instructions into a high-privilege code-execution agent ("confused deputy chain").

### Non-Negotiable Agent Security Boundaries (OWASP LLM06: Excessive Agency)

1. **Least-Privilege Tool Permissions:** Never grant an LLM agent a superuser database credential, unrestricted shell access, or wildcard write API key. Scope tokens to minimum read-only permissions by default.
2. **Tool Isolation & Sandboxing:** Execute any code-generation or browsing tools inside ephemeral, network-segmented containers/microVMs (no host mounts, no cloud metadata `169.254.169.254` access, non-root UID, strict CPU/memory/time quotas).
3. **Deterministic Policy Broker (Never Trust LLM Self-Policing):** Validate every tool call **outside the LLM** against strict JSON schemas, argument allowlists, and the authenticated user's own RBAC permissions (preventing confused-deputy privilege escalation).
4. **Human-in-the-Loop (HITL) Confirmation:** Mandate explicit out-of-band human approval for irreversible or high-impact actions (sending external emails, transferring funds, modifying infrastructure, deleting records).

---

## Hands-On Exercise

Build and inspect a local Python cosine-similarity RAG retriever and observe how untrusted chunks enter assembled prompt contexts in [Lab AI-01: BPE Tokenization & RAG Boundary Analysis](/ai-llm/ai-llm-fundamentals/lab-01-bpe-tokenization-and-rag-boundary-analysis/), then exploit and patch a full local RAG + tool-calling agent in [Lab AI-02](/ai-llm/prompt-injection-attacks/lab-02-prompt-injection-and-rag-exfiltration/).

---

## Further Reading & References

- Lewis et al. (2020), *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks* — [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
- Yao et al. (2022), *ReAct: Synergizing Reasoning and Acting in Language Models* — [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)
- OWASP Top 10 for LLM Applications (LLM06 Excessive Agency, LLM08 Vector & Embedding Weaknesses) — [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)
- Zou et al. (2024), *PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation* — [https://arxiv.org/abs/2402.07867](https://arxiv.org/abs/2402.07867)
