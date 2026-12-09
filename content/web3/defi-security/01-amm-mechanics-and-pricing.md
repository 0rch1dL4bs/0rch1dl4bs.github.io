---
title: "AMM Mechanics & Pricing Security"
linkTitle: "01. AMM Mechanics"
weight: 10
description: "Mathematical and security analysis of Automated Market Makers (AMMs): Constant Product formula (x * y = k), liquidity pools, LP share accounting, price impact, slippage, and impermanent loss."
category: "Web3 Security"
tags:
  - "web3"
  - "defi"
  - "amm"
  - "uniswap"
  - "liquidity-pools"
  - "slippage"
---

## Overview

Automated Market Makers (AMMs) replaced traditional off-chain order books with deterministic on-chain liquidity pools governed by invariant curves. Because AMMs act as both **execution venues** and (dangerously, when misused) **price sources** for lending, derivatives, and vault protocols, auditing DeFi requires fluency in AMM reserve math and edge-case failure modes.

---

## Learning Objectives

- Derive swap output, **price impact**, and **slippage** for a **Constant Product Market Maker (CPMM)**.
- Explain how **liquidity providers (LPs)** mint and burn pool shares, and identify first-depositor / donation attacks.
- Quantify **impermanent loss (IL)** and understand why arbitrage aligns AMM prices with external markets.
- Audit AMM integrations for missing slippage bounds, stale deadlines, fee-on-transfer accounting breaks, and spot-reserve misuse.

---

## Prerequisites

- Completion of [Study Area 02: Smart Contract Auditing](/web3/smart-contract-auditing/).
- Familiarity with ERC-20 `transferFrom` and fixed-point arithmetic.

---

## 1. Constant Product Market Maker ($x \cdot y = k$)

In a standard Uniswap V2-style CPMM holding reserves $x$ of Token A and $y$ of Token B, every trade must preserve (or increase, after fees) the invariant:

$$x \cdot y = k$$

When a trader supplies $\Delta x$ of Token A with a swap fee $f$ (e.g., $f = 0.003$, meaning $99.7\%$ or `997 / 1000` enters the curve), the output $\Delta y$ satisfies:

$$(x + \Delta x_{\text{eff}}) \cdot (y - \Delta y) = x \cdot y \implies \Delta y = \frac{y \cdot \Delta x_{\text{eff}}}{x + \Delta x_{\text{eff}}}$$

where $\Delta x_{\text{eff}} = \Delta x \cdot (1 - f)$.

```mermaid
flowchart LR
    TR["Trader"] -->|"1. Send Δx Token A (minus 0.3% fee)"| POOL["CPMM Pool<br/>Reserves: (x, y) · Invariant: x · y >= k"]
    POOL -->|"2. Transfer Δy Token B"| TR
    LP["Liquidity Provider"] <-->|"Deposit / Burn Proportional (x, y) ↔ LP Tokens"| POOL
```

### Marginal Spot Price vs. Execution Price

- **Instantaneous Spot Price** of Token A in terms of Token B before trade: $P_{\text{spot}} = \frac{y}{x}$.
- **Effective Execution Price** realized by the trader: $P_{\text{exec}} = \frac{\Delta y}{\Delta x}$.
- Because $P_{\text{exec}}$ drops strictly as $\Delta x / x$ grows, large trades relative to pool depth experience steep **price impact**.

---

## 2. Price Impact vs. Slippage

Auditors frequently see developers conflate **price impact** and **slippage**:

| Concept | Definition | Primary Cause | Security Mitigation |
| :--- | :--- | :--- | :--- |
| **Price Impact** | Deterministic price movement caused by your own trade size against current pool reserves | Low pool liquidity relative to $\Delta x$ | Route across deeper pools / split trades / enforce max impact |
| **Slippage** | Difference between expected execution price at signing time and actual execution price on-chain | Competing transactions or [MEV sandwich attacks](/web3/blockchain-forensics/03-mev-detection-and-mempool/) executing before your tx | Enforce strict user-calculated `amountOutMin > 0` AND short `deadline` timestamp |

> **High-Severity Audit Finding — Hardcoded `amountOutMin = 0` or `deadline = block.timestamp`:** Protocols that auto-compound rewards or liquidate collateral by swapping on an AMM with `amountOutMin = 0` allow MEV bots to sandwich the swap and steal nearly 100% of the swapped value risk-free. Similarly, setting `deadline = block.timestamp` inside the contract provides zero expiration protection because validators can hold the transaction indefinitely and include it at a favorable later block!

---

## 3. Liquidity Providers & Impermanent Loss

### LP Share Accounting
- **Initial Deposit:** Uniswap V2 mints $\text{shares} = \sqrt{x \cdot y} - \text{MINIMUM\_LIQUIDITY}$ and permanently locks `MINIMUM_LIQUIDITY` (1,000 wei) to `address(0)` (or `0x...dead`) specifically to prevent **first-depositor share inflation attacks** where an attacker mints 1 wei of LP shares and donates large reserves directly to skew share price and cause subsequent depositors to round down to 0 shares.
- **Subsequent Deposits:** $\text{shares} = \min\left(\frac{\Delta x \cdot S}{x}, \frac{\Delta y \cdot S}{y}\right)$, preserving proportional ownership.

### Impermanent Loss (IL)
When the external market price ratio shifts by a factor $r = \frac{P_{\text{new}}}{P_{\text{old}}}$, arbitrageurs trade against the AMM until pool reserves rebalance to match $P_{\text{new}}$. Relative to simply holding the initial token quantities off-pool ("HODL"), the LP's portfolio value ratio in a 50/50 CPMM is:

$$\text{IL}(r) = \frac{2\sqrt{r}}{1 + r} - 1$$

- At a $2\times$ price move ($r = 2$): $\text{IL} \approx -5.72\%$.
- At a $5\times$ price move ($r = 5$): $\text{IL} \approx -25.46\%$.
- LPs rely on accumulated swap fees (and liquidity incentives) to offset IL; concentrated liquidity AMMs (Uniswap V3) amplify both fee yield and IL/LVR (Loss-Versus-Rebalancing) risk.

---

## 4. AMM Integration Auditing Checklist

1. **Direct Reserve vs. `balanceOf` Desync:** AMMs track cached `reserve0`/`reserve1` separately from live `token.balanceOf(pool)` (reconciled via `sync()`/`skim()`). Never read `token.balanceOf(pool)` as a price or share metric—it can be manipulated via direct token transfers ("donation attack").
2. **Fee-on-Transfer & Rebasing Tokens:** If a pool assumes `amountIn == declaredAmount` rather than measuring `balanceAfter - balanceBefore`, fee-on-transfer tokens break reserve accounting and freeze swaps.
3. **Spot Reserves Used as Oracle:** A single flash loan can move $y/x$ by $10\times$–$100\times$ within one transaction. Never price collateral using `getReserves()`.
4. **LP Token Pricing:** Pricing LP tokens naively as `(reserve0 * price0 + reserve1 * price1) / totalSupply` is vulnerable to single-tx reserve skew; fair LP pricing uses the Alpha Homora geometric formula $2 \sqrt{\text{reserve}_0 \cdot \text{reserve}_1 \cdot P_0 \cdot P_1} / \text{totalSupply}$ with manipulation-resistant external prices $P_0, P_1$.

---

## Practical Example: Computing CPMM Price Impact

Suppose a pool holds `100 ETH` ($x = 100$) and `200,000 USDC` ($y = 200{,}000$), so $P_{\text{spot}} = 2{,}000\text{ USDC/ETH}$ and $k = 20{,}000{,}000$.

If an attacker sells `100 ETH` ($\Delta x = 100$, ignoring the 0.3% fee for simplicity):
- New ETH reserve: $x' = 200$.
- New USDC reserve: $y' = k / 200 = 100{,}000$.
- Output received: $\Delta y = 100{,}000\text{ USDC}$ ($P_{\text{exec}} = 1{,}000\text{ USDC/ETH}$, a **50% price impact**).
- Post-trade spot price: $P'_{\text{spot}} = 100{,}000 / 200 = 500\text{ USDC/ETH}$ — a **75% drop** in reported spot price inside a single swap!

---

## Hands-On Exercise

Observe this exact spot-price collapse in action and exploit a vulnerable lending protocol reading AMM spot reserves in [Lab W3-04: Flash Loan Spot Oracle Manipulation](/web3/defi-security/lab-04-flash-loan-spot-oracle-manipulation/).

---

## Further Reading & References

- Uniswap V2 Core Whitepaper — [https://uniswap.org/whitepaper.pdf](https://uniswap.org/whitepaper.pdf)
- Uniswap V3 Core Whitepaper — [https://uniswap.org/whitepaper-v3.pdf](https://uniswap.org/whitepaper-v3.pdf)
- OpenZeppelin ERC-4626 Inflation Attack Analysis — [https://docs.openzeppelin.com/contracts/5.x/erc4626](https://docs.openzeppelin.com/contracts/5.x/erc4626)
- Milionis et al. (2022), *Automated Market Making and Loss-Versus-Rebalancing* — [https://arxiv.org/abs/2208.06046](https://arxiv.org/abs/2208.06046)
