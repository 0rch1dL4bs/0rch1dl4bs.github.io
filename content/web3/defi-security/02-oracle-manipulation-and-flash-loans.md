---
title: "Oracle Manipulation & Flash Loan Attack Patterns"
linkTitle: "02. Oracles & Flash Loans"
weight: 20
description: "DeFi price oracle architectures (spot, TWAP, decentralized feeds), oracle failure modes, atomic flash loan mechanics, price manipulation workflows, and composability risks."
category: "Web3 Security"
tags:
  - "web3"
  - "defi"
  - "oracles"
  - "twap"
  - "flash-loans"
  - "chainlink"
---

## Overview

Smart contracts cannot natively fetch off-chain market prices. They rely on **oracles**—either on-chain AMM readings or off-chain decentralized reporter networks—to value collateral, trigger liquidations, mint stablecoins, and settle derivatives. Simultaneously, **flash loans** grant any unprivileged caller temporary access to tens of millions of dollars in zero-collateral capital inside a single atomic transaction. When flash-loan liquidity meets a manipulable oracle or composable DeFi assumption, protocols can be drained in milliseconds.

---

## Learning Objectives

- Compare **spot AMM oracles**, **Time-Weighted Average Price (TWAP)** oracles, and **decentralized push/pull feeds (Chainlink, Pyth)**.
- Identify **oracle failure modes** beyond flash-loan manipulation: staleness, decimal mismatches, L2 sequencer downtime, and circuit-breaker price floors.
- Trace **atomic flash loan** execution flows (EIP-3156 / Aave / Uniswap flash swaps) and multi-protocol composability attack patterns.
- Implement defensive oracle validation checks in Solidity.

---

## Prerequisites

- Completion of [01. AMM Mechanics & Pricing Security](/web3/defi-security/01-amm-mechanics-and-pricing/).

---

## 1. Price Oracle Architectures & Failure Modes

### A. Spot Price Oracles (Unsafe)
Reading `reserve1 / reserve0` or `slot0.sqrtPriceX96` from an on-chain AMM reflects the instantaneous balance of a single liquidity pool. Any actor can distort that ratio arbitrarily within the same transaction using a flash loan and restore it before the transaction ends—paying only the swap fee.

### B. Time-Weighted Average Price (TWAP)
Uniswap V2 maintains cumulative price accumulators (`price0CumulativeLast`, `price1CumulativeLast`) updated once per block using the **end-of-previous-block** reserves. Computing:

$$\text{TWAP}_{[t_1, t_2]} = \frac{\text{priceCumulative}(t_2) - \text{priceCumulative}(t_1)}{t_2 - t_1}$$

prevents single-transaction flash loan manipulation because an attacker cannot move `priceCumulative` and profit inside the same block.

**TWAP Limitations & Risks:**
- **Multi-Block Manipulation (PoS):** On thin liquidity pools or short TWAP windows (e.g., 1–5 minutes), an adversary with capital—or consecutive slot-proposal control—can hold a skewed price across multiple blocks.
- **Lagged Pricing During Volatility:** Long TWAP windows (e.g., 60 minutes) lag genuine market crashes, allowing borrowers to dump rapidly devaluing collateral at stale high prices ("bad debt accrual").

### C. Decentralized Price Feeds (e.g., Chainlink)
Off-chain oracle networks aggregate volume-weighted prices across centralized and decentralized exchanges and post medianized updates on-chain when price deviates past a threshold (e.g., 0.5%) or a **heartbeat** interval expires.

**Critical Chainlink Auditing Checks:**
Always inspect every call to `latestRoundData()`:

```solidity
(
    uint80 roundId,
    int256 answer,
    ,
    uint256 updatedAt,
    uint80 answeredInRound
) = priceFeed.latestRoundData();

require(answer > 0, "Invalid negative/zero price");
require(updatedAt != 0 && block.timestamp - updatedAt <= MAX_STALENESS, "Stale oracle price");
require(answeredInRound >= roundId, "Incomplete round");
```

Additional failure modes auditors must check:
1. **Hardcoded `minAnswer` / `maxAnswer` Circuit Breakers:** Chainlink aggregators define circuit-breaker bounds. During extreme depegs (such as the May 2022 LUNA crash), a feed can freeze at `minAnswer` while real market price continues falling toward zero—allowing attackers to deposit near-worthless collateral and borrow real assets at the floor price.
2. **L2 Sequencer Uptime:** On Optimistic Rollups (Arbitrum, Optimism), if the L2 sequencer goes offline, oracle updates pause. Protocols must query the **L2 Sequencer Uptime Feed** and enforce a grace period after recovery before allowing liquidations or borrows.
3. **Decimal Scaling Mismatches:** USD feeds typically return **8 decimals**, while ETH-denominated feeds return **18 decimals** (and tokens like USDC have **6 decimals**). Hardcoding `1e18` causes $10^{10}\times$ valuation errors.

---

## 2. Flash Loan Architecture & Atomic Transactions

A **flash loan** lets a smart contract borrow an arbitrary amount of liquidity from a pool with **zero upfront collateral**, provided the borrower repays `principal + fee` before the single Ethereum transaction finishes. If the repayment check fails at the end of the call, the EVM **reverts the entire transaction**—including the initial loan disbursement—leaving the lender whole (aside from gas spent by the caller).

```mermaid
sequenceDiagram
    participant Attacker as Attacker Contract
    participant FL as Flash Loan Pool
    participant AMM as AMM Pool (Oracle Source)
    participant Lend as Vulnerable Lending Market

    Attacker->>FL: 1. flashLoan(amount)
    FL->>Attacker: 2. Transfer Tokens + onFlashLoan() callback
    Attacker->>AMM: 3. Swap huge TokenA -> TokenB (distort spot price)
    Attacker->>Lend: 4. Deposit TokenB as inflated collateral & borrow max TokenA
    Attacker->>AMM: 5. Swap back (optional recovery)
    Attacker->>FL: 6. Repay principal + fee
    FL->>FL: 7. Assert balanceAfter >= balanceBefore + fee
```

### Standard Flash Loan Interfaces
- **EIP-3156 (`IERC3156FlashLender` / `IERC3156FlashBorrower`):** Standardized `flashLoan()` + `onFlashLoan()` returning `keccak256("ERC3156FlashBorrower.onFlashLoan")`.
- **Aave V3:** `flashLoanSimple()` / `flashLoan()` invoking `executeOperation()`.
- **Uniswap V2 / V3 Flash Swaps:** `swap()` with non-empty `data` invoking `uniswapV2Call` / `uniswapV3FlashCallback`.

---

## 3. Protocol Composability Risks

Flash loans rarely constitute a vulnerability on their own; rather, they act as **capital democratizers** that expose latent protocol flaws:

1. **Spot Oracle Distortion:** Inflating collateral or depressing debt price via AMM swap → over-borrowing or unfair liquidation.
2. **Governance Snapshot Manipulation:** Borrowing governance tokens to pass a quorum or execute a proposal in a single block (mitigated by `ERC20Votes` historical block checkpoints and timelocks).
3. **Vault Share / Reward Rate Manipulation:** Entering a yield farm immediately before a reward distribution or skewing vault exchange rates inside one transaction.
4. **Callback Authorization Bugs:** Failing to verify `msg.sender == trustedFlashLender` and `initiator == address(this)` inside `onFlashLoan()` lets third parties invoke the victim's callback directly and drain approved tokens!

---

## Hands-On Exercise

Build and run a complete local flash-loan + AMM spot-price oracle exploit against a mock lending market, then verify that migrating to a multi-block TWAP oracle neutralizes the attack in [Lab W3-04: Flash Loan Spot Oracle Manipulation](/web3/defi-security/lab-04-flash-loan-spot-oracle-manipulation/).

---

## Further Reading & References

- EIP-3156: Flash Loans Standard — [https://eips.ethereum.org/EIPS/eip-3156](https://eips.ethereum.org/EIPS/eip-3156)
- Chainlink Data Feeds Documentation & L2 Sequencer Feeds — [https://docs.chain.link/data-feeds/l2-sequencer-feeds](https://docs.chain.link/data-feeds/l2-sequencer-feeds)
- Uniswap V2 Oracle (TWAP) Architecture — [https://docs.uniswap.org/contracts/v2/concepts/core-concepts/oracles](https://docs.uniswap.org/contracts/v2/concepts/core-concepts/oracles)
- Aave V3 Flash Loans Documentation — [https://aave.com/docs/developers/flash-loans](https://aave.com/docs/developers/flash-loans)
