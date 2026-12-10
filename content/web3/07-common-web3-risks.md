---
title: "Common Web3 Risks"
linkTitle: "07. Common Web3 Risks"
weight: 70
description: "High-level user awareness of common Web3 threats: phishing and fake support, malicious wallet approvals, scam tokens and rug pulls, exchange insolvency, smart contract bugs, and bridge risk."
level: "Basic"
tags:
  - web3
  - risk-awareness
  - phishing
  - scams
  - security
  - basics
---

## Introduction

### What You Will Learn
- How **phishing websites and fake tech support** target Web3 users.
- Why **malicious wallet approvals** can drain assets without stealing your seed phrase.
- What **rug pulls and scam tokens** look like from a user's perspective.
- Structural risks beyond scams: **exchange insolvency (custodial risk)**, **smart contract bugs**, and **cross-chain bridge risk**.

### Why It Matters
Because cryptocurrency transactions are fast, global, and irreversible, Web3 attracts heavy social engineering and financial fraud — alongside genuine software and operational risks. Knowing the major risk categories at a high level helps you pause, spot warning signs early, and protect yourself or advise colleagues safely.

### Prerequisites
- [06. Basic Blockchain Security](/web3/06-basic-blockchain-security/)

---

## Fundamentals

Web3 risks fall into two broad buckets:

1. **Social Engineering & Fraud (Human-Targeted Risks):** Attackers trick users into giving away secrets, signing harmful permissions, or buying worthless scam assets.
2. **Platform & Technology Risks (Systemic Risks):** Even without an obvious scammer messaging you, funds can be lost due to a bankrupt custodian, an unintentional software defect in a smart contract, or a failure in infrastructure connecting two blockchains.

Understanding both categories keeps you from assuming that "avoiding obvious scams" is the only risk to watch out for.

---

## Core Concepts

### Landscape of Common User-Facing Web3 Risks

```mermaid
flowchart TD
    R["Common Web3 User Risks"] --> H["Social Engineering & Fraud"]
    R --> S["Platform & Technical Risks"]

    H --> H1["Phishing Sites & Fake Support"]
    H --> H2["Malicious Wallet Approvals"]
    H --> H3["Rug Pulls & Scam Tokens"]

    S --> S1["Exchange Insolvency (Custodial Risk)"]
    S --> S2["Smart Contract Bugs"]
    S --> S3["Cross-Chain Bridge Risk"]
```

### Summary of Major Risk Categories

| Risk Category | What It Is (Plain Language) | Common Warning Signs | Primary User Defense |
|---|---|---|---|
| **Phishing Sites & Fake Support** | Look-alike websites, spoofed search ads, or fake Discord/Telegram/X "support agents" asking you to "validate" or "sync" your wallet | Unsolicited DMs, urgency ("account will be frozen"), requests for your seed phrase | Bookmark official sites; ignore unsolicited DMs; never share your seed phrase |
| **Malicious Wallet Approvals** | Scam sites ("wallet drainers") disguised as free airdrops or rewards that prompt you to sign a transfer or token approval | Promises of free unclaimed tokens; wallet prompts showing unfamiliar `Approve` or `Sign` requests | Never connect your main wallet to unverified reward sites; read every prompt carefully |
| **Rug Pulls & Scam Tokens** | Fraudulent projects hyped online whose creators suddenly abandon the project or pull out liquidity, leaving buyers with worthless tokens | Anonymous hype, guaranteed high returns, intense FOMO ("act in 10 minutes"), unsolicited tokens appearing in your wallet | Be skeptical of guaranteed returns; ignore random unknown tokens that appear in your wallet |
| **Exchange Insolvency (Custodial Risk)** | A centralized exchange or lending platform mismanages funds, gets hacked, or files for bankruptcy — freezing customer withdrawals | Platform offering unusually high yields, lack of transparent reserves, delayed withdrawals | Understand that custodial balances are IOUs; avoid leaving more on an exchange than you need for active use |
| **Smart Contract Bugs** | Unintentional programming errors in an on-chain application's rules that cause funds to become locked or lost | Unaudited or brand-new protocols promising outsized returns; complex unverified apps | Recognize that "on a blockchain" does not mean "bug-free"; never risk funds you cannot afford to lose |
| **Cross-Chain Bridge Risk** | Services that lock tokens on one blockchain and issue equivalents on another hold large pools of value and have complex multi-chain coordination, making them high-impact failure points | Moving large sums across obscure or brand-new bridges without understanding their security model | Stick to well-established official network paths when bridging, and minimize unnecessary cross-chain hops |

### Important Nuance: Unsolicited "Free" Tokens in Your Wallet

Because anyone can send tokens to any public address, scammers routinely send fake tokens or NFTs directly into thousands of wallets. Their description often includes a website link claiming you can "claim $500 reward" by visiting the site and connecting your wallet.

- Simply **seeing** an unknown token sitting in your wallet is harmless — it cannot harm you on its own.
- The danger starts only if you **visit the advertised link** or try to interact with/approve the scam token. The safest response is simply to **ignore and hide** unsolicited tokens.

---

## Practical Examples

### Walkthrough: Evaluating Three Everyday Web3 Risk Scenarios

Practice spotting the risk category and safe response in each scenario:

**Scenario A — Helpful "Support" DM**
> You ask a question in a public project chat about why a transaction is slow. Two minutes later, an account named `Official_Support_Desk` sends you a private message with a link to a "Wallet Synchronization Portal" and asks you to enter your 12-word phrase to clear the stuck transaction.

- **Risk Identified:** Fake support / seed-phrase phishing.
- **Safe Response:** Block and report the account immediately. Real support never initiates private DMs to ask for seed phrases, and no website needs your recovery phrase to check a public transaction.

**Scenario B — "Urgent Claim" Social Media Post**
> A viral post from a reply account claims your wallet is eligible for a limited-time token airdrop ending in 15 minutes. Clicking the link opens a page asking you to connect your wallet and click "Approve" on an unexpected token permission popup.

- **Risk Identified:** Malicious wallet approval (phishing / wallet drainer).
- **Safe Response:** Reject the prompt and close the tab. Artificial urgency paired with free-money offers is one of the strongest phishing indicators in Web3.

**Scenario C — High-Yield Custodial Platform**
> A centralized crypto app advertises a "guaranteed 18% annual return" if you deposit your stablecoins into their managed account, without clearly explaining how that yield is generated or audited.

- **Risk Identified:** Custodial insolvency / counterparty risk.
- **Safe Response:** Treat guaranteed high yields as a major warning sign. When you deposit funds into a custodial service, you take on the risk that the company may fail or freeze withdrawals.

---

## Knowledge Check

1. **Can a scammer steal tokens from your wallet even if they never see your 12-word seed phrase?**

<details>
<summary>Show Answer</summary>

Yes. If you are tricked into signing a **malicious token approval** or transfer prompt on a phishing site, the blockchain treats your signature as valid authorization to move those specific tokens.

</details>

2. **An unknown token suddenly appears in your wallet with a message saying "Visit claim-bonus.example to redeem $1,000." What should you do?**

<details>
<summary>Show Answer</summary>

**Ignore it completely** and do not visit the link or interact with the token. Public addresses can receive unsolicited spam tokens at any time, and they cannot harm your wallet unless you visit the phishing site or sign a transaction.

</details>

3. **What is "custodial risk" when using a centralized cryptocurrency exchange?**

<details>
<summary>Show Answer</summary>

Custodial risk is the possibility that the company holding private keys on your behalf becomes insolvent, suffers a security breach, or freezes withdrawals — leaving you unable to access your deposited balances.

</details>

4. **Why do smart contract bugs and cross-chain bridges still pose risks even if you never fall for a phishing scam?**

<details>
<summary>Show Answer</summary>

Smart contracts are written by humans and can contain defects that lock or expose funds, and cross-chain bridges coordinate complex asset transfers across separate networks while concentrating large pools of value. Both introduce technical risk independent of user phishing.

</details>

---

## Further Reading

- [Ethereum.org: Common Crypto Scams and How to Avoid Them](https://ethereum.org/en/security/#common-scams) — Clear breakdown of phishing, fake support, and approval traps.
- [CISA: Recognizing and Reporting Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing) — Core anti-phishing principles that apply directly to Web3 domains and social channels.
- [NISTIR 8202: Blockchain Technology Overview (Limitations & Misconceptions)](https://csrc.nist.gov/pubs/ir/8202/final) — Balanced look at operational and architectural risks in blockchain systems.
- **Next Module:** [08. Impact of Crypto and Blockchain](/web3/08-impact-of-crypto-and-blockchain/)
