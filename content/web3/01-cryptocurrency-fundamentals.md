---
title: "Cryptocurrency Fundamentals"
linkTitle: "01. Cryptocurrency Fundamentals"
weight: 10
description: "Learn what cryptocurrency is, how digital scarcity works, how decentralized ledgers compare to traditional banking, and the differences between coins, tokens, and stablecoins."
level: "Basic"
tags:
  - web3
  - cryptocurrency
  - digital-scarcity
  - stablecoins
  - basics
---

## Introduction

### What You Will Learn
- What a cryptocurrency is and why it does not exist as a physical file on your computer.
- How **digital scarcity** solves the "double-spending" problem without a central bank.
- Key differences between **decentralized ledgers** and **traditional banking systems**.
- The distinction between native **coins**, application **tokens**, and **stablecoins**.

### Why It Matters
Cryptocurrency is often the first part of Web3 that people encounter in the news, at work, or in cybersecurity discussions. Understanding what digital assets actually represent — entries on a shared ledger rather than secret files stored on a phone — prevents common misconceptions and sets the stage for learning about blockchains and wallet security.

### Prerequisites
None. Basic familiarity with everyday online banking or digital payments is all you need.

---

## Fundamentals

Most digital files — such as photos, PDFs, or songs — are trivial to copy. If you send someone a PDF by email, both of you now have identical copies of the file. That property is great for sharing information, but it breaks money: if digital money could be copied freely, anyone could spend the same unit twice (known as the **double-spending problem**).

Traditional online finance solves double-spending by relying on **trusted intermediaries** such as banks, card networks, and payment processors. When you transfer money from Bank A to Bank B, those institutions keep private account ledgers and update balances on your behalf.

**Cryptocurrency** takes a different approach. Instead of one bank maintaining a private ledger, a network of independent computers maintains a **shared, publicly verifiable ledger**. Cryptography (mathematical verification rules) controls who can authorize spending, while network rules enforce **digital scarcity** — ensuring that units cannot be counterfeited or spent twice.

---

## Core Concepts

### Traditional Banking vs. Decentralized Ledgers

```mermaid
flowchart LR
    subgraph Bank["Traditional Banking (Centralized)"]
        direction LR
        A1["Alice"] --> M["Bank / Payment Processor"]
        M --> B1["Bob"]
    end

    subgraph Crypto["Cryptocurrency Network (Decentralized)"]
        direction LR
        A2["Alice"] --> N1["Shared Network Ledger"]
        N1 --> B2["Bob"]
    end
```

| Characteristic | Traditional Banking | Decentralized Cryptocurrency Ledger |
|---|---|---|
| **Record Keeper** | Single bank or clearinghouse | Distributed network of independent nodes |
| **Access & Hours** | Account approval required; settlement delays on weekends/holidays | Open participation; operates 24/7 globally |
| **Transaction Reversibility** | Banks can reverse fraud, chargebacks, or errors | Confirmed transactions are generally irreversible |
| **Account Recovery** | Customer support can reset passwords or restore access | Self-custody users are solely responsible for their keys |
| **Transparency** | Private internal databases | Usually publicly inspectable transaction history |
| **Governance** | Regulated institutions and central banks | Protocol rules and community/validator consensus |

### Digital Scarcity

Digital scarcity means a digital asset has a strictly enforced supply or issuance rule verified by every participant on the network:

- **Fixed maximum supply:** For example, Bitcoin's protocol caps total issuance at 21 million BTC. No single company or government can unilaterally print extra Bitcoin.
- **Programmatic issuance:** Other networks, such as Ethereum, issue new units according to transparent protocol rules and may also permanently remove ("burn") a portion of transaction fees.

Every node checks incoming transactions against the ledger history. If someone attempts to spend funds they do not hold, the rest of the network automatically rejects the transaction.

### Coins vs. Tokens

Although people frequently use "coin" and "token" interchangeably in casual conversation, they have distinct technical meanings:

| Feature | Native Coin | Token |
|---|---|---|
| **Underlying Infrastructure** | Operates on its **own** independent blockchain | Built **on top of** an existing blockchain |
| **Primary Role** | Pays network transaction fees and secures the network | Represents app utility, digital assets, governance rights, or pegged value |
| **Examples** | Bitcoin (BTC) on Bitcoin; Ether (ETH) on Ethereum | USDC (stablecoin) or project tokens issued on Ethereum or Solana |
| **Creation Process** | Requires launching and maintaining a full blockchain network | Created using standard templates/smart contracts on a host blockchain |

### Stablecoins Overview

Most cryptocurrencies experience significant price volatility, making them difficult to use for everyday pricing or savings. **Stablecoins** are tokens designed to maintain a steady market value by tracking a reference asset — most commonly the US dollar (1 token ≈ $1.00).

Common stablecoin models include:

1. **Fiat-backed stablecoins:** Issued by a centralized company that holds cash or short-term government securities in reserve (for example, USDC or USDT). Users rely on the issuer's transparency and audits to verify reserves.
2. **Crypto-collateralized stablecoins:** Backed by excess reserves of other cryptocurrencies locked in on-chain software rules rather than a traditional bank account.
3. **Algorithmic designs:** Attempt to maintain a peg through automated supply adjustments rather than full external reserves. Historically, several algorithmic designs have lost their peg during market stress, demonstrating that "stablecoin" does not automatically mean risk-free.

---

## Practical Examples

### Walkthrough 1: Reading a Conceptual Ledger Transfer

Suppose Alice wants to send `0.5` units of a native coin to Bob. No "coin file" moves across the internet. Instead, the shared ledger updates balances through a signed instruction:

```text
LEDGER STATE BEFORE TRANSACTION:
  Address_Alice : 2.00 COIN
  Address_Bob   : 0.25 COIN

SIGNED TRANSFER INSTRUCTION:
  From          : Address_Alice
  To            : Address_Bob
  Amount        : 0.50 COIN
  Network Fee   : 0.01 COIN
  Signature     : Valid cryptographic proof from Alice's private key

LEDGER STATE AFTER CONFIRMATION:
  Address_Alice : 1.49 COIN   (2.00 - 0.50 - 0.01 fee)
  Address_Bob   : 0.75 COIN   (0.25 + 0.50)
```

Notice two essential details:
- Your balance is calculated from the ledger's recorded history, not stored as a file inside your wallet app.
- Every network participant verifying the ledger reaches the exact same final balances.

### Walkthrough 2: Classifying Digital Assets

When you see a digital asset mentioned online, ask three quick questions to classify it:

1. **Does it run on its own blockchain and pay network fees?** If yes, it is a **native coin** (e.g., BTC, ETH).
2. **Does it live on top of another blockchain like Ethereum?** If yes, it is a **token**.
3. **Is it designed to stay pegged to a fiat currency like USD or EUR?** If yes, it is a **stablecoin** (a specialized category of token) — and you should ask what reserves back that peg.

---

## Knowledge Check

1. **Why can't digital money simply work like sending a PDF attachment by email?**

<details>
<summary>Show Answer</summary>

Digital files like PDFs can be copied endlessly. If digital money could be copied the same way, a user could spend the exact same unit multiple times (the **double-spending problem**). Cryptocurrencies solve this by tracking ownership on a shared ledger verified by a network of computers.

</details>

2. **What is the main difference between a cryptocurrency coin and a token?**

<details>
<summary>Show Answer</summary>

A **coin** is native to its own independent blockchain and is typically used to pay network transaction fees (such as BTC on Bitcoin or ETH on Ethereum). A **token** is created on top of an existing blockchain to represent application-specific assets, utility, or pegged value (such as USDC on Ethereum).

</details>

3. **Why do fiat-backed stablecoins still involve trust even though they run on a blockchain?**

<details>
<summary>Show Answer</summary>

Although transfers happen on a blockchain, a centralized issuer manages the off-chain cash or treasury reserves backing the token. Users must trust that the issuer actually holds sufficient reserves and honors redemptions.

</details>

4. **If you lose your phone, are your cryptocurrencies "destroyed" along with the device?**

<details>
<summary>Show Answer</summary>

No. Cryptocurrency balances live on the shared blockchain ledger, not inside the phone itself. However, if you lose the **private keys or seed phrase** that authorize spending from your address (and have no backup), you permanently lose access to those funds.

</details>

---

## Further Reading

- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Authoritative, vendor-neutral introduction to blockchain and digital currency concepts from NIST.
- [Bitcoin: A Peer-to-Peer Electronic Cash System (Original Whitepaper)](https://bitcoin.org/bitcoin.pdf) — Satoshi Nakamoto's foundational paper introducing digital scarcity and peer-to-peer ledgers.
- [Ethereum.org: What is Ethereum?](https://ethereum.org/en/what-is-ethereum/) — Beginner-friendly overview of native coins, tokens, and decentralized networks.
- **Next Module:** [02. Blockchain Fundamentals](/web3/02-blockchain-fundamentals/)
