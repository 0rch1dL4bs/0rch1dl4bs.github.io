---
title: "Basic Blockchain Security"
linkTitle: "06. Basic Blockchain Security"
weight: 60
description: "Practical beginner security habits for Web3: protecting seed phrases, verifying addresses and URLs, hardware wallet hygiene, managing token approvals, and handling irreversibility."
level: "Basic"
tags:
  - web3
  - security
  - seed-phrase
  - token-approvals
  - hardware-wallet
  - basics
---

## Introduction

### What You Will Learn
- How to store and protect **seed phrases and private keys** safely offline.
- Practical habits for **verifying recipient addresses and website URLs**.
- Essential **hardware wallet hygiene** from purchase through everyday use.
- What **token approvals** are and how to keep them under control.
- Why **transaction irreversibility** changes how you must think about security.

### Why It Matters
In traditional online banking, banks monitor suspicious activity, reverse unauthorized charges, and reset forgotten passwords. On public blockchains, there is no "undo" button and no customer support desk that can recover stolen keys. Good personal security habits are your strongest defense.

### Prerequisites
- [05. Wallets and Transactions](/web3/05-wallets-and-transactions/)

---

## Fundamentals

Every security practice in Web3 builds on one foundational reality: **confirmed blockchain transactions are irreversible**.

Because no central authority owns the ledger, nobody can freeze a confirmed transfer, cancel a mistyped destination address, or reverse a signature you mistakenly approved. That means security in Web3 is **preventative** rather than reactive — you verify *before* you sign, rather than relying on recovery *after* something goes wrong.

---

## Core Concepts

### 1. Protecting Seed Phrases and Private Keys

Your 12- or 24-word seed phrase is the master key to everything in your wallet.

| Do This (Safe) | Never Do This (Unsafe) |
|---|---|
| Write the words neatly on paper or stamp them onto fire-resistant metal | Save the words in cloud notes, Google Drive, email drafts, or password-unencrypted text files |
| Store backups in secure, private physical locations | Take a screenshot or photograph of your seed phrase |
| Only enter your seed phrase during genuine local recovery on a trusted device | Enter your seed phrase into any website, web form, pop-up, or "support" chat |
| Verify your backup words carefully when creating the wallet | Share your seed phrase with anyone — legitimate support will **never** ask for it |

### 2. Verifying Addresses and URLs

Two of the easiest mistakes to make in Web3 are visiting a look-alike website or sending funds to the wrong address.

- **Bookmark official URLs:** Attackers frequently buy search-engine ads or register look-alike domains (typosquatting, such as replacing `l` with `1` or `.org` with `.io`). Bookmark verified sites instead of clicking sponsored search results or social media replies.
- **Verify full addresses, not just the first few characters:** Clipboard-hijacking malware can silently swap a copied address when you paste it, and "address poisoning" scams send tiny decoy transactions from addresses that mimic the first and last few characters of someone you previously paid. Always double-check multiple segments of the pasted address — and **never copy a recipient's address blindly from your recent transaction history** without checking it against the original source.
- **Send a small test transaction first:** When transferring a meaningful amount to a new address for the first time, send a small test amount, confirm it arrives safely, and only then send the remainder.

### 3. Hardware Wallet Hygiene

A hardware wallet only protects you if you follow basic physical and operational hygiene:

1. **Buy only from the official manufacturer** (or verified authorized retailers) — never buy a second-hand hardware wallet.
2. **Generate a fresh seed phrase on the device itself.** If a brand-new box arrives with a pre-printed card already listing 12 or 24 words, it has been tampered with — do not use it.
3. **Keep firmware updated** only through the manufacturer's official companion app.
4. **Read the hardware device's own screen** before pressing the physical confirm buttons. Even if your computer monitor is compromised by malware, the hardware wallet screen displays the real destination and amount being signed.

### 4. Understanding Token Approvals

When you use a token-based web app (for example, swapping one token for another), the app cannot move your tokens automatically. First, it asks you to sign a **token approval** — a permission granting a specific smart contract the right to spend up to a chosen amount of that token from your address.

```mermaid
flowchart TD
    U["Your Wallet Holds 500 USDC"] --> A["You Sign a Token Approval"]
    A --> L["Limited Approval: 50 USDC only (Lower Risk)"]
    A --> U2["Unlimited Approval: Infinite USDC (Higher Risk)"]
    L --> S1["Contract can move at most 50 USDC"]
    U2 --> S2["If contract is malicious or later compromised, entire balance is exposed"]
```

Safe token-approval practices:
- **Prefer exact/limited amounts** over "Unlimited" approvals whenever your wallet lets you set a custom spending cap.
- **Periodically review and revoke old approvals** you no longer need using reputable, read-only allowance checkers (revoking an approval simply sends a small on-chain transaction setting the allowance back to `0`).
- **Separate wallets by role:** Keep a dedicated "vault" wallet for long-term storage that **never** connects to unfamiliar websites, and a separate low-balance hot wallet for everyday testing or apps.

---

## Practical Examples

### Walkthrough: Pre-Transaction Security Checklist

Run through this five-step checklist every time you prepare an on-chain action:

```text
[ ] 1. URL CHECK       : Did I open this site from my own bookmark (not an ad or DM link)?
[ ] 2. WALLET CHOICE   : Am I using the right wallet (everyday hot wallet vs. long-term vault)?
[ ] 3. ADDRESS CHECK   : Did I verify the pasted destination address directly against the trusted source?
[ ] 4. ACTION CHECK    : Does the wallet prompt match my intent (Send vs. Approve vs. Sign Message)?
[ ] 5. TEST TRANSFER   : For a first-time large transfer, did I verify a small test transfer first?
```

### Walkthrough: Recognizing an Unexpected Approval Request

Suppose you visit a site claiming to let you view an event ticket, and your wallet suddenly pops up:

```text
REQUEST: Approve spending cap for USDC
Spender : 0x99de...41a0 (Unverified Contract)
Amount  : UNLIMITED
```

**Red flag:** Simply *viewing* content or *receiving* an item never requires granting spending permission over your existing tokens. The safe action is to click **Reject** immediately and close the site.

---

## Knowledge Check

1. **Why should you never store a photo or cloud note of your 12- or 24-word seed phrase?**

<details>
<summary>Show Answer</summary>

Cloud accounts, photo backups, and internet-connected devices can be compromised by phishing, credential stuffing, or malware. Anyone who accesses that image or note can reconstruct your wallet remotely and drain every asset without needing your phone or password.

</details>

2. **Why is it dangerous to copy a recipient's wallet address directly from your recent transaction history?**

<details>
<summary>Show Answer</summary>

In "address poisoning" scams, attackers send tiny decoy transactions from look-alike addresses that match the first and last few characters of your legitimate contacts, hoping you accidentally copy and paste the attacker's address next time.

</details>

3. **What is a "token approval," and why are unlimited approvals riskier than limited ones?**

<details>
<summary>Show Answer</summary>

A **token approval** grants a smart contract permission to spend a specific token from your wallet. An **unlimited** approval leaves your entire balance of that token exposed if the approved contract is malicious or develops a bug later, whereas a limited approval caps potential loss to only the approved amount.

</details>

4. **If you buy a hardware wallet and find a card inside the box with 24 words already printed on it, what should you do?**

<details>
<summary>Show Answer</summary>

**Do not use it.** A legitimate hardware wallet always generates a brand-new, random seed phrase directly on the device screen during setup. Pre-printed words mean someone else already knows the recovery phrase and will steal any funds sent to it.

</details>

---

## Further Reading

- [Ethereum.org: Security and Scam Prevention](https://ethereum.org/en/security/) — Beginner-friendly guide to wallet hygiene, seed phrases, and safe signing.
- [Bitcoin.org: Secure Your Wallet](https://bitcoin.org/en/secure-your-wallet) — Practical fundamentals on backups, offline storage, and physical security.
- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Background on key protection and cryptographic trust assumptions.
- **Next Module:** [07. Common Web3 Risks](/web3/07-common-web3-risks/)
