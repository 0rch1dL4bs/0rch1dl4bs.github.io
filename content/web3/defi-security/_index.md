---
title: "DeFi Security"
linkTitle: "03. DeFi Security"
weight: 30
description: "AMM mechanics, oracle manipulation, flash loan attack patterns, cross-contract and read-only reentrancy, and DeFi economic attack surfaces."
category: "Web3 Security"
tags:
  - "web3"
  - "defi"
  - "amm"
  - "oracles"
  - "flash-loans"
  - "reentrancy"
---

## Overview

Decentralized Finance (DeFi) composes autonomous smart contracts—decentralized exchanges, lending markets, yield vaults, derivatives, and on-chain governance—into a shared, synchronous execution environment. Because any unprivileged actor can chain arbitrary protocol calls inside a single atomic transaction (often funded by uncollateralized flash loans), security defects frequently arise at **protocol boundaries and economic assumptions** rather than isolated syntax bugs.

This study area focuses on protocol-level mechanics, adversarial financial modeling, and reproducible local exploit engineering.

---

## Learning Objectives

By completing Study Area 03, you will be able to:

1. Derive pricing, slippage, price impact, liquidity provider share math, and impermanent loss in **Constant Product Automated Market Makers (CPMMs)**.
2. Distinguish **spot price oracles** from **TWAP** and decentralized feed architectures (e.g., Chainlink), and identify oracle manipulation and staleness failure modes.
3. Construct and mitigate **atomic flash loan** attack flows combining DEX swaps, collateralized lending, and protocol composability.
4. Differentiate **classic**, **cross-function**, **cross-contract**, and **read-only reentrancy** across composable DeFi integrations.
5. Threat-model **economic attacks** including governance capture, liquidity manipulation, incentive farming exploits, and liquidation cascades.

---

## Prerequisites

- Completion of [Study Area 02: Smart Contract Auditing](/web3/smart-contract-auditing/), including Foundry testing and ERC-20 token interaction patterns.
- Comfort with fixed-point arithmetic (`1e18` scaling) and basic algebra.

---

## DeFi Composability & Attack Surface Map

```mermaid
flowchart TD
    FL["Flash Loan Provider<br/>Zero-Collateral Atomic Liquidity"]
    AMM["Constant Product AMM<br/>Reserves x · y = k"]
    ORC["Price Oracle Layer<br/>Spot Pool vs TWAP vs Feed"]
    LEND["Lending / Vault Protocol<br/>Collateral · Borrow · Liquidate"]
    GOV["Governance / Incentives<br/>Voting Power · Rewards"]

    FL -->|"1. Borrow Capital"| AMM
    AMM -->|"2. Skew Reserves / Spot Price"| ORC
    ORC -->|"3. Inflated Valuation"| LEND
    LEND -->|"4. Over-Borrow / Drain"| FL
    FL -.->|"Snapshot / Voting Manipulation"| GOV
```

---

## Curriculum Modules & Labs

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [AMM Mechanics & Pricing Security](/web3/defi-security/01-amm-mechanics-and-pricing/) | Constant product formula, LP tokens, price impact, slippage, impermanent loss, and donation/rounding risks | Tutorial |
| **02** | [Oracle Manipulation & Flash Loans](/web3/defi-security/02-oracle-manipulation-and-flash-loans/) | Spot vs TWAP vs feed oracles, Chainlink failure modes, atomic flash loan patterns, and composability risks | Tutorial |
| **03** | [DeFi Reentrancy & Economic Attacks](/web3/defi-security/03-defi-reentrancy-and-economic-attacks/) | Classic, cross-function, cross-contract, read-only reentrancy plus governance, liquidity, incentive, and liquidation attacks | Tutorial |
| **Lab 04** | [Lab W3-04: Flash Loan Spot Oracle Manipulation](/web3/defi-security/lab-04-flash-loan-spot-oracle-manipulation/) | Exploit a mock lending market reading AMM spot reserves via flash loan, then remediate with TWAP | Hands-On Lab |
| **Lab 05** | [Lab W3-05: Read-Only Reentrancy in DeFi Vaults](/web3/defi-security/lab-05-read-only-reentrancy-in-defi-vaults/) | Exploit stale view-function share pricing during an ETH callback across a pool and consumer lending contract | Hands-On Lab |

---

## Further Reading

- Uniswap V2 Core Whitepaper — [https://uniswap.org/whitepaper.pdf](https://uniswap.org/whitepaper.pdf)
- Chainlink Data Feeds Risk Mitigation — [https://docs.chain.link/data-feeds/selecting-data-feeds](https://docs.chain.link/data-feeds/selecting-data-feeds)
- OpenZeppelin Security Blog & Advisories — [https://blog.openzeppelin.com/security-audits](https://blog.openzeppelin.com/security-audits)
- DeFiHackLabs (Educational PoC Repository) — [https://github.com/SunWeb3Sec/DeFiHackLabs](https://github.com/SunWeb3Sec/DeFiHackLabs)
