---
title: "Blockchain Forensics"
linkTitle: "04. Blockchain Forensics"
weight: 40
description: "On-chain transaction tracing, event log analysis, address clustering heuristics, mixer investigation limits, MEV/sandwich detection, and public commercial forensics methodologies."
category: "Web3 Security"
tags:
  - "web3"
  - "forensics"
  - "tracing"
  - "clustering"
  - "mev"
  - "incident-response"
---

## Overview

Public blockchains provide a permanent, cryptographically verifiable ledger of state transitions—but extracting actionable investigative conclusions requires disciplined methodology. Raw transaction hashes rarely tell the full story: complex exploits nest dozens of internal calls, proxy delegations, flash-loan callbacks, token swaps, cross-chain bridges, and privacy protocols.

This study area teaches a reproducible, evidence-grade blockchain forensics workflow built purely on **public on-chain data**, emphasizing transparent analytical heuristics and explicit **attribution confidence limits**.

---

## Learning Objectives

By completing Study Area 04, you will be able to:

1. Dissect Ethereum transaction anatomy, internal execution traces, ABI-decoded event logs, and ERC-20/ERC-721 transfer graphs.
2. Apply UTXO and account-model **address clustering heuristics** while documenting attribution limitations and confidence levels.
3. Analyze **mixer architectures** and privacy mechanisms, identifying on-chain investigative patterns without overstating attribution certainty.
4. Detect **Maximal Extractable Value (MEV)** patterns—front-running, back-running, and sandwich attacks—through mempool and block-ordering analysis.
5. Summarize publicly documented investigative methodologies used by commercial analytics platforms (**Chainalysis** and **TRM Labs**) without conflating open-source analysis with proprietary datasets.

---

## Prerequisites

- Completion of [Study Area 01: Blockchain Fundamentals](/web3/blockchain-fundamentals/) (transactions, RPC, mempool).
- Familiarity with ABI event topics (`keccak256` event signatures) and `cast` CLI commands.

---

## On-Chain Forensics Pipeline

```mermaid
flowchart LR
    T1["1. Seed Identification<br/>Tx Hash · Exploit Contract · Victim Address"]
    T2["2. Trace & Log Extraction<br/>Internal Calls · ERC-20 Transfers · Events"]
    T3["3. Graph & Cluster Analysis<br/>Funding Links · Peel Chains · Deposit Reuse"]
    T4["4. Obfuscation & MEV Check<br/>Mixers · Bridges · Sandwich / Front-Run"]
    T5["5. Evidence Report<br/>Timeline · Confidence Rating · Handoff"]

    T1 --> T2 --> T3 --> T4 --> T5
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Transaction Tracing & Event Log Analysis](/web3/blockchain-forensics/01-transaction-tracing-and-logs/) | Transaction structure, internal traces, topics/logs, token transfers, wallet interactions, and block explorers | Tutorial |
| **02** | [Address Clustering, Mixers & Forensics Methodologies](/web3/blockchain-forensics/02-address-clustering-and-mixers/) | Behavioral heuristics, graph analysis, mixer mechanics, confidence tiers, and public Chainalysis/TRM Labs frameworks | Tutorial |
| **03** | [MEV Detection & Mempool Analysis](/web3/blockchain-forensics/03-mev-detection-and-mempool/) | Front-running, back-running, sandwich attacks, mempool monitoring, and block-level MEV indicators | Tutorial |
| **Lab 06** | [Lab W3-06: On-Chain Exploit Tracing & MEV Detection](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/) | Reconstruct a multi-hop exploit trace and detect a simulated sandwich attack on local Anvil using `cast` | Hands-On Lab |

---

## Related Learning Material

- [Blockchain Forensics Investigation Playbook](/web3/learning-materials/03-forensics-investigation-playbook/) — Standardized SOP, evidence chain-of-custody checklist, and confidence-scoring template.

---

## Further Reading

- Ethereum JSON-RPC Specification — [https://ethereum.github.io/execution-apis/api-documentation/](https://ethereum.github.io/execution-apis/api-documentation/)
- Flashbots MEV Research & Documentation — [https://docs.flashbots.net/](https://docs.flashbots.net/)
- Chainalysis Crypto Crime & Public Methodology Briefs — [https://www.chainalysis.com/blog/](https://www.chainalysis.com/blog/)
- TRM Labs Insights & Public Research — [https://www.trmlabs.com/resources](https://www.trmlabs.com/resources)
