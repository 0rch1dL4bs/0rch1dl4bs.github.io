---
title: "Blockchain Fundamentals"
linkTitle: "02. Blockchain Fundamentals"
weight: 20
description: "Understand how blocks, cryptographic hashes, distributed nodes, and Proof of Work vs. Proof of Stake consensus create tamper-evident, transparent ledgers."
level: "Basic"
tags:
  - web3
  - blockchain
  - hashing
  - consensus
  - basics
---

## Introduction

### What You Will Learn
- How a **block** groups transactions and how **cryptographic hashes** link blocks into a chain.
- What **distributed nodes** do to keep the ledger synchronized across the globe.
- The high-level differences between **Proof of Work (PoW)** and **Proof of Stake (PoS)** consensus.
- What **immutability** and **public transparency** mean in practice — and what they do *not* guarantee.

### Why It Matters
The word "blockchain" is widely used in technology and security discussions, often as a vague buzzword. Knowing the actual building blocks — hashes, linked records, independent nodes, and consensus rules — helps you evaluate claims objectively and understand why blockchain systems behave so differently from traditional databases.

### Prerequisites
- [01. Cryptocurrency Fundamentals](/web3/01-cryptocurrency-fundamentals/)

---

## Fundamentals

At its simplest, a **blockchain** is an append-only digital ledger organized into chronological batches called **blocks**. Instead of storing records in a single company's SQL database where an administrator can edit or delete past rows, a blockchain copies the ledger across thousands of independent computers called **nodes**.

Two core properties hold the system together:

1. **Tamper-evident chaining:** Each new block includes a unique mathematical fingerprint — a **cryptographic hash** — calculated from the previous block. Changing even one character in an older block alters its hash and breaks the link to every block that follows.
2. **Distributed agreement (Consensus):** Because no single administrator is in charge, the network uses a shared rulebook called a **consensus mechanism** to agree on which new block is valid and should be added next.

---

## Core Concepts

### Blocks and Cryptographic Hash Chaining

A **cryptographic hash function** takes any input data (a sentence, a file, or a block of transactions) and turns it into a fixed-length string of characters called a **hash** or **digest**.

Key properties of a cryptographic hash:
- **Deterministic:** The exact same input always produces the exact same hash.
- **Avalanche effect:** Changing a single digit or letter completely changes the output hash.
- **One-way:** You cannot reverse a hash back into the original data.

Because each block stores the **Previous Block Hash** inside its header, the blocks form an unbroken chain back to the very first block (the **Genesis Block**):

```mermaid
flowchart LR
    B1["Block 1 (Genesis) | Prev: 0000... | Hash: 8f3a..."] --> B2["Block 2 | Prev: 8f3a... | Hash: c41d..."]
    B2 --> B3["Block 3 | Prev: c41d... | Hash: 9b0e..."]
```

If an attacker alters a transaction in **Block 1**, Block 1's hash changes from `8f3a...` to something completely different. Now **Block 2** still points to `8f3a...`, immediately exposing the mismatch to every honest node on the network.

### Distributed Nodes

A **node** is simply a computer running the blockchain's software. Anyone with a standard computer and internet connection can run a node on public networks. Nodes perform three main jobs:

1. **Store a copy of the ledger** (full nodes keep the entire history or verified state).
2. **Validate rules** — rejecting transactions with invalid signatures or insufficient balances.
3. **Relay data** — gossiping valid transactions and newly created blocks to peer nodes around the world.

Because thousands of nodes hold independent copies, taking down one server or data center does not take down the network.

### Consensus Mechanisms: Proof of Work vs. Proof of Stake

When many participants want to propose the next block at the same time, how does the network pick one authoritative version of history without a central boss? That is the job of **consensus**. The two most widely used models are **Proof of Work (PoW)** and **Proof of Stake (PoS)**.

| Feature | Proof of Work (PoW) | Proof of Stake (PoS) |
|---|---|---|
| **Block Producers** | **Miners** using specialized hardware | **Validators** locking up (staking) native coins |
| **How Next Block Is Chosen** | First miner to solve a difficult cryptographic puzzle earns the right to propose a block | Protocol pseudo-randomly selects a validator weighted by staked coins |
| **Security Deterrent** | Attacking requires massive electricity and specialized hardware investment | Misbehaving validators can lose part of their staked coins ("slashing") |
| **Energy Consumption** | High (continuous computational work) | Very low (standard server hardware) |
| **Well-Known Example** | Bitcoin | Ethereum (since 2022) |

### Immutability and Public Transparency

- **Immutability (Tamper-Resistance):** Once a block is buried under several newer blocks, altering it would require rewriting every subsequent block faster than the rest of the global network combined. In practice, confirmed records on major networks are extremely difficult to alter.
- **Public Transparency (Pseudonymity, Not Anonymity):** Public blockchains like Bitcoin and Ethereum let **anyone** inspect every block, timestamp, amount, and wallet address. Although addresses do not display your legal name directly, they are **pseudonymous** — if an address is ever linked to your identity (for example, through a regulated exchange), your entire transaction history on that address becomes visible.
- **Garbage In, Garbage Out:** Immutability guarantees that recorded data has not been silently changed *after* being written. It does **not** automatically verify that off-chain information entered onto a blockchain was truthful in the first place.

---

## Practical Examples

### Walkthrough 1: How Tampering Breaks a Hash Chain

Imagine a simplified 3-block ledger where each block's hash depends on its transaction data and the previous hash:

```text
NORMAL CHAIN (VALID):
  Block #100 | Data: "Alice pays Bob 10"   | Prev: 4a19f0 | Hash: 7c22e1
  Block #101 | Data: "Bob pays Carol 4"    | Prev: 7c22e1 | Hash: 9d04b8
  Block #102 | Data: "Carol pays Dave 2"   | Prev: 9d04b8 | Hash: 1f88c3

TAMPERED CHAIN (INVALID):
  Block #100 | Data: "Alice pays Bob 1000" | Prev: 4a19f0 | Hash: e509a7  <-- Hash changed!
  Block #101 | Data: "Bob pays Carol 4"    | Prev: 7c22e1 | Hash: 9d04b8  <-- MISMATCH! Expects 7c22e1, saw e509a7
  Block #102 | Data: "Carol pays Dave 2"   | Prev: 9d04b8 | Hash: 1f88c3
```

Every node checking this modified copy sees that Block `#101`'s `Prev` field (`7c22e1`) no longer matches Block `#100`'s recalculated hash (`e509a7`), so the tampered chain is immediately rejected.

### Walkthrough 2: Reading a Public Block Summary

When you inspect any block on a public block explorer (read-only), you will typically see fields like these:

| Field | Example Value | What It Means |
|---|---|---|
| **Block Height** | `21,450,120` | Sequential position of this block in the chain |
| **Timestamp** | `2025-01-15 14:22:11 UTC` | When the block was proposed |
| **Block Hash** | `0x8a4f...92c1` | Unique fingerprint of this block |
| **Parent Hash** | `0x31bc...4e09` | Hash of Block `21,450,119` linking the chain |
| **Transactions** | `164 transactions` | Number of user actions bundled into this block |
| **Proposer / Miner** | `Validator 0x9522...` | Network participant that assembled the block |

---

## Knowledge Check

1. **What connects one block to the previous block in a blockchain?**

<details>
<summary>Show Answer</summary>

Each block contains the **cryptographic hash** of the previous block in its header. Because any edit to an earlier block changes its hash, tampering immediately breaks the link to subsequent blocks.

</details>

2. **What is the core difference between how Proof of Work and Proof of Stake select the next block producer?**

<details>
<summary>Show Answer</summary>

**Proof of Work (PoW)** uses computational puzzles solved by miners with specialized hardware. **Proof of Stake (PoS)** selects validators who lock up (stake) native cryptocurrency as economic collateral, using far less electricity.

</details>

3. **Are public blockchains like Bitcoin and Ethereum completely anonymous?**

<details>
<summary>Show Answer</summary>

No. They are **pseudonymous** and publicly transparent. Anyone can view every transaction and balance associated with an address, and if an address is tied to a real-world identity, its entire history can be traced.

</details>

4. **Does putting data on a blockchain automatically prove that the data is true in the real world?**

<details>
<summary>Show Answer</summary>

No. A blockchain makes recorded data tamper-evident *after* it is written, but it cannot independently guarantee that off-chain information entered into the ledger was accurate to begin with.

</details>

---

## Further Reading

- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Detailed foundational explanation of hashing, blocks, and consensus models.
- [Ethereum.org: Consensus Mechanisms](https://ethereum.org/en/developers/docs/consensus-mechanisms/) — Clear conceptual overview of Proof of Work and Proof of Stake.
- [Bitcoin.org: How Does Bitcoin Work?](https://bitcoin.org/en/how-it-works) — Introductory guide to blocks, mining, and public ledgers.
- **Next Module:** [03. Smart Contract Concepts](/web3/03-smart-contract-concepts/)
