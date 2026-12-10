---
title: "The Web3 Ecosystem"
linkTitle: "04. The Web3 Ecosystem"
weight: 40
description: "Explore the evolution from Web1 and Web2 to Web3, and understand dApps, Layer 1 vs. Layer 2 networks, block explorers, decentralized storage, and digital identity concepts."
level: "Basic"
tags:
  - web3
  - dapps
  - layer-2
  - block-explorer
  - basics
---

## Introduction

### What You Will Learn
- How the internet evolved across **Web1**, **Web2**, and **Web3**.
- What makes a **decentralized application (dApp)** different from a standard web app.
- The high-level difference between **Layer 1** blockchains and **Layer 2** scaling networks.
- How **block explorers**, **decentralized storage**, and **decentralized identity** fit into the ecosystem.

### Why It Matters
"Web3" is larger than any single cryptocurrency. It describes an ecosystem of networks, web interfaces, scaling layers, storage tools, and identity standards built around decentralized ledgers. Recognizing these pieces helps you understand how everyday Web3 websites connect to blockchains behind the scenes — and which parts are actually decentralized versus still running on regular web servers.

### Prerequisites
- [03. Smart Contract Concepts](/web3/03-smart-contract-concepts/)

---

## Fundamentals

To understand what "Web3" refers to, it helps to look at three broad phases of the World Wide Web:

- **Web1 (Read-Only, ~1990s–early 2000s):** Static informational websites hosted by universities, news outlets, and individuals. Visitors mostly read content without logging in or posting.
- **Web2 (Read-Write Platforms, ~mid-2000s–present):** Interactive social networks, cloud apps, and e-commerce platforms. Users create content and collaborate, while large platform companies control accounts, databases, and monetization.
- **Web3 (Read-Write-Own Concept):** An ecosystem attempting to combine interactive web apps with **decentralized networks**, where users authenticate with cryptographic wallets and hold digital assets or records on open ledgers rather than inside a single company's database.

In reality, Web3 does not replace Web2 overnight. Most Web3 tools still rely heavily on familiar internet technologies such as DNS, HTTPS, and standard web browsers.

---

## Core Concepts

### Web1 vs. Web2 vs. Web3 Comparison

| Dimension | Web1 | Web2 | Web3 |
|---|---|---|---|
| **Primary Mode** | Read | Read & Write | Read, Write & Verifiable Ownership |
| **User Accounts** | Rarely needed | Username/password per platform or SSO | Cryptographic wallet address |
| **Data & State Storage** | Static web servers | Centralized company cloud databases | Shared public ledgers + decentralized/hybrid storage |
| **Core Strength** | Open standards, simple publishing | Rich user experience, fast global scale | Open access, transparent rules, portable assets |
| **Key Trade-off** | Limited interactivity | Platform lock-in and centralized control | Steeper user responsibility and scalability limits |

### Decentralized Applications (dApps)

A **dApp** looks like a regular website in your browser, but its backend works differently from a traditional web app:

```mermaid
flowchart LR
    U["User Browser + Wallet"] --> FE["Web Frontend (HTML/JS)"]
    FE --> RPC["Blockchain Node / Gateway"]
    RPC --> SC["Smart Contracts on Blockchain"]
    FE -.-> ST["Decentralized Storage (e.g. IPFS)"]
```

- **Frontend:** A normal webpage you visit via HTTPS. Importantly, a dApp's website interface can still be hosted on centralized servers — meaning a compromised website can trick users even if the underlying blockchain is secure.
- **Backend logic:** Core asset transfers and state changes are handled by **smart contracts** on the blockchain instead of a private company database.

### Layer 1 vs. Layer 2 Networks

Popular base blockchains can become congested and expensive when millions of users submit transactions at once. To handle more activity without sacrificing core security, the ecosystem developed a two-tier model:

| Feature | Layer 1 (Base Blockchain) | Layer 2 (Scaling Network) |
|---|---|---|
| **Role** | Core settlement and security foundation | High-speed execution layer built on top of Layer 1 |
| **Transaction Speed** | Slower (prioritizes global decentralization) | Faster confirmations |
| **Typical Fees** | Higher during peak demand | Significantly lower per transaction |
| **How Security Works** | Secured directly by its own miners or validators | Batches many transactions and posts summaries/proofs back to Layer 1 |
| **Examples** | Bitcoin, Ethereum | Lightning Network (on Bitcoin); Rollup networks such as Arbitrum, Optimism, or Base (on Ethereum) |

Think of **Layer 1** as a high-security international clearing court and **Layer 2** as an express lane that bundles hundreds of everyday receipts together before anchoring the final summary back to Layer 1.

### Supporting Ecosystem Pillars

1. **Block Explorers:** Public, read-only search engines for blockchains (such as Etherscan for Ethereum or Mempool.space for Bitcoin). Anyone can paste a wallet address or transaction ID to inspect balances, fees, timestamps, and confirmation status — without needing an account or wallet connected.
2. **Decentralized Storage:** Storing large files (images, videos, documents) directly on a blockchain is extremely expensive. Instead, projects often store files on peer-to-peer content networks such as **IPFS (InterPlanetary File System)**, where files are addressed by their cryptographic hash rather than a single server's location, and store only the small reference link on-chain.
3. **Decentralized Identity & Naming:** Long hexadecimal wallet addresses like `0x71C7...89A2` are hard for humans to read. Naming services (such as ENS — Ethereum Name Service) map human-readable names like `alice.eth` to wallet addresses, similar to how DNS maps domain names to IP addresses. Broader **Decentralized Identifier (DID)** standards also explore letting users hold verifiable digital credentials (such as a university diploma) without relying on a single login provider.

---

## Practical Examples

### Walkthrough 1: Reading a Public Transaction on a Block Explorer (Read-Only)

Suppose someone sends you a transaction hash (TxID) to confirm a payment. You can check it safely in any browser using a trusted block explorer — **no wallet connection is ever required** just to look up public data:

```text
Transaction Hash : 0x4b9e...7f12
Status           : Confirmed (Finalized)
Block            : 21,451,008  (32 block confirmations)
Timestamp        : 2025-01-16 09:15:40 UTC
From             : 0x1a2b...9c0d
To               : 0x8f7e...3b2a
Value            : 0.25 ETH
Transaction Fee  : 0.00042 ETH
```

What to verify when checking a receipt:
- **Status:** Must say `Success` / `Confirmed`, not `Pending` or `Failed`.
- **Network:** Verify you are looking at the right blockchain (e.g., Ethereum Mainnet vs. a Layer 2 network vs. a test network with zero real value).
- **To Address & Value:** Confirm the destination address and exact amount match what was expected.

### Walkthrough 2: Spotting Centralized vs. Decentralized Pieces in a Web3 App

Before trusting any Web3 website, mentally split it into layers:
- **Domain & Website UI (`app.example.org`):** Uses standard Web2 DNS and web hosting (can be spoofed or hijacked like any other website).
- **Smart Contract Logic:** Lives on the public blockchain and follows transparent rules.
- **Wallet Signer:** Runs locally on your device and asks for your explicit approval before anything is sent to the network.

---

## Knowledge Check

1. **What is the core shift from Web2 to Web3?**

<details>
<summary>Show Answer</summary>

Web2 relies on centralized platforms that control user accounts, data, and digital assets inside private databases. Web3 introduces decentralized networks and wallet-based accounts so digital assets and core application rules can live on open, shared ledgers.

</details>

2. **Why were Layer 2 networks created on top of Layer 1 blockchains?**

<details>
<summary>Show Answer</summary>

Layer 1 blockchains can become slow and expensive under heavy traffic. Layer 2 networks process transactions faster and more cheaply by bundling activity and periodically anchoring summaries back to the security of Layer 1.

</details>

3. **Do you need to connect your cryptocurrency wallet to view a transaction on a block explorer?**

<details>
<summary>Show Answer</summary>

No. Block explorers are **read-only** public search tools. You never need to connect a wallet or sign anything just to inspect an address, block, or transaction status.

</details>

4. **Why do Web3 applications usually store large images or files on systems like IPFS instead of directly inside blockchain blocks?**

<details>
<summary>Show Answer</summary>

Every full node must replicate blockchain data, making on-chain storage very limited and costly. Storing large files on decentralized storage networks and saving only a small cryptographic reference on-chain keeps the blockchain efficient.

</details>

---

## Further Reading

- [Ethereum.org: Introduction to Web3](https://ethereum.org/en/web3/) — Beginner guide comparing Web2 and Web3 principles and limitations.
- [Ethereum.org: Layer 2 Scaling](https://ethereum.org/en/layer-2/) — Clear, non-technical overview of how Layer 2 networks complement Layer 1.
- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Background on blockchain architectures, nodes, and system integration.
- **Next Module:** [05. Wallets and Transactions](/web3/05-wallets-and-transactions/)
