---
title: "Wallets and Transactions"
linkTitle: "05. Wallets and Transactions"
weight: 50
description: "Understand public addresses, private keys, seed phrases, hot vs. cold wallets, custodial vs. self-custodial models, and how transactions are signed and broadcast."
level: "Basic"
tags:
  - web3
  - wallets
  - private-keys
  - seed-phrase
  - transactions
  - basics
---

## Introduction

### What You Will Learn
- The relationship between **public addresses**, **private keys**, and **seed phrases (12/24 words)**.
- The trade-offs between **hot wallets** and **cold / hardware wallets**.
- The difference between **custodial** and **self-custodial** wallets.
- Step-by-step what actually happens when you sign and broadcast a blockchain transaction.

### Why It Matters
A cryptocurrency wallet is the primary security boundary in Web3. Most user losses do not happen because a blockchain's mathematics failed — they happen because people misunderstand what a wallet holds, expose a seed phrase, or sign a transaction without understanding what it authorizes.

### Prerequisites
- [04. The Web3 Ecosystem](/web3/04-web3-ecosystem/)

---

## Fundamentals

Despite its name, a crypto **wallet** does **not** actually hold your coins inside your phone, browser, or USB device. Remember from Module 1 that your balances live on the public blockchain ledger.

Instead, a wallet is a **keychain and transaction signer**. It stores the cryptographic keys that prove you have authority to move funds recorded at your address on the blockchain.

Think of the three core wallet components like a transparent glass mailbox with a lock:
- **Public Address:** Your mailbox number. Anyone can see it and drop funds in, and you can share it safely to receive payments.
- **Private Key:** The unique physical key that unlocks that specific mailbox so funds can be sent out. It must **never** be shared.
- **Seed Phrase (Secret Recovery Phrase):** A human-readable list of **12 or 24 words** acting as the master backup that can mathematically regenerate all of your wallet's private keys and addresses if your device is lost or broken.

---

## Core Concepts

### Key Hierarchy: Seed Phrase to Public Address

```mermaid
flowchart LR
    SP["Seed Phrase (12 or 24 Words)"] --> PK["Private Key (Secret Signer)"]
    PK --> PUB["Public Key"]
    PUB --> ADDR["Public Address (Shareable)"]
```

Notice the **one-way** direction of the arrows:
- From your **seed phrase**, wallet software can deterministically derive your private keys and public addresses.
- From a **public address**, nobody can work backward to discover your private key or seed phrase.
- Because the seed phrase generates every key in the wallet, **anyone who obtains your 12 or 24 words has full control over every asset in that wallet** — even without your phone or password.

### Hot Wallets vs. Cold (Hardware) Wallets

| Feature | Hot Wallet (Software) | Cold / Hardware Wallet |
|---|---|---|
| **Internet Exposure** | Runs on an internet-connected device (browser extension, mobile app, desktop app) | Stores private keys inside a dedicated offline hardware device |
| **Convenience** | High — fast for frequent small interactions | Moderate — requires physically connecting and confirming on the device screen |
| **Malware Exposure** | Higher — malware on your PC or phone can target browser/app memory or clipboard | Much lower — private keys never leave the hardware chip, even when plugged into a computer |
| **Best Used For** | Small everyday spending balances | Long-term storage and higher-value holdings |

### Custodial vs. Self-Custodial Wallets

| Dimension | Custodial Wallet (e.g., Centralized Exchange) | Self-Custodial Wallet (Non-Custodial) |
|---|---|---|
| **Who Holds Private Keys** | The platform/company holds keys on your behalf | You hold your own private keys and seed phrase |
| **Login & Recovery** | Email, password, 2FA, and customer support recovery | Local unlock PIN/password + your offline seed phrase backup |
| **Key Risk** | Platform insolvency, frozen withdrawals, or account takeover | Losing your seed phrase or being tricked into exposing it |
| **Common Phrase** | "Convenience with third-party trust" | "Full control with full responsibility" |

### What Happens When You Sign and Broadcast a Transaction

Sending funds or interacting with an app follows a clear sequence. Crucially, your **private key is never sent over the internet** — only the mathematical **digital signature** created by it is broadcast.

```mermaid
sequenceDiagram
    participant U as User
    participant W as Wallet Software / Hardware
    participant N as Blockchain Network Nodes
    participant L as Public Ledger (Block)

    U->>W: Create transfer (Recipient, Amount, Fee)
    W->>U: Display details and ask for confirmation
    U->>W: Approve transaction
    W->>W: Sign transaction locally with Private Key
    W->>N: Broadcast signed transaction (Key stays private)
    N->>N: Verify signature and sender balance
    N->>L: Include valid transaction in next block
```

1. **Construction:** Your wallet prepares the transaction payload (destination address, amount, network fee, and sequence number called a **nonce**).
2. **Review & Signing:** You inspect the details and approve. Your wallet computes a cryptographic signature locally using your private key.
3. **Broadcasting:** The signed transaction is transmitted to a blockchain node and relayed across the peer-to-peer network into a waiting area (often called the **mempool**).
4. **Validation & Confirmation:** Nodes verify that the signature matches the sender's address and that the balance covers the amount plus fee. A miner or validator includes the transaction in a new block, updating the ledger permanently.

---

## Practical Examples

### Walkthrough 1: Inspecting a Wallet Signing Prompt Before Clicking "Confirm"

Before approving any transaction in a software or hardware wallet, pause and read every field shown on screen:

```text
WALLET CONFIRMATION PROMPT
-----------------------------------------
Network        : Ethereum Mainnet
Action         : Send ETH
From           : 0x1a2b...9c0d (Your Account)
To             : 0x8f7e...3b2a
Amount         : 0.15 ETH
Estimated Fee  : 0.0005 ETH
Total Cost     : 0.1505 ETH
-----------------------------------------
[ Reject ]                   [ Confirm ]
```

Safe verification habits during this step:
1. Confirm the **Network** matches what you expect (sending tokens on the wrong network can cause confusion or loss when sending to exchanges).
2. Check the **first 6 and last 6 characters** of the `To` address against your trusted source — never rely solely on glancing at the first 4 characters.
3. Verify the **Action** says `Send` if you intended a transfer, rather than an unexpected `Approve` or `SetApprovalForAll` permission request.

### Walkthrough 2: Choosing the Right Wallet Model by Scenario

| Scenario | Practical Choice | Reason |
|---|---|---|
| Testing a new app with a tiny amount ($10) | Separate hot wallet | Limits blast radius if the site turns out to be malicious |
| Holding long-term savings | Self-custodial hardware (cold) wallet | Keeps private keys isolated offline away from browser malware |
| Buying crypto for the first time via bank transfer | Regulated custodial exchange (temporarily) | Provides fiat on-ramp, though long-term users should understand custodial risk |

---

## Knowledge Check

1. **Where are your cryptocurrency coins actually stored?**

<details>
<summary>Show Answer</summary>

Your balances are recorded on the **public blockchain ledger**. Your wallet only stores the **private keys** (derived from your seed phrase) that authorize spending from your address.

</details>

2. **What is the difference between a public address, a private key, and a seed phrase?**

<details>
<summary>Show Answer</summary>

A **public address** is safe to share so others can send you funds. A **private key** cryptographically signs transactions for a specific address and must stay secret. A **seed phrase** (12 or 24 words) is the master backup that can regenerate all private keys in a wallet and must be protected offline with extreme care.

</details>

3. **When you broadcast a blockchain transaction, does your wallet send your private key across the network?**

<details>
<summary>Show Answer</summary>

No. Your wallet uses the private key locally to generate a **digital signature**, and broadcasts only the signed transaction. Network nodes verify the signature mathematically without ever seeing your private key.

</details>

4. **What is the main advantage of a hardware (cold) wallet compared to a browser-based hot wallet?**

<details>
<summary>Show Answer</summary>

A hardware wallet keeps private keys isolated inside a dedicated offline chip and requires physical confirmation on the device's own screen, greatly reducing the risk of key theft from computer malware.

</details>

---

## Further Reading

- [Ethereum.org: Ethereum Wallets](https://ethereum.org/en/wallets/) — Clear beginner comparison of wallet types and custody models.
- [Bitcoin.org: Choose Your Wallet (Security Concepts)](https://bitcoin.org/en/secure-your-wallet) — Foundational guidance on private keys, backups, and offline storage.
- [NISTIR 8202: Blockchain Technology Overview (Public-Key Cryptography & Wallets)](https://csrc.nist.gov/pubs/ir/8202/final) — Authoritative explanation of digital signatures and key management.
- **Next Module:** [06. Basic Blockchain Security](/web3/06-basic-blockchain-security/)
