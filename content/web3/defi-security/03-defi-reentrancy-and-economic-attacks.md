---
title: "DeFi Reentrancy Variants & Economic Attacks"
linkTitle: "03. Reentrancy & Economic Attacks"
weight: 30
description: "Deep analysis of classic, cross-function, cross-contract, and read-only reentrancy in composable DeFi protocols, alongside liquidity, governance, incentive, and liquidation economic attacks."
category: "Web3 Security"
tags:
  - "web3"
  - "defi"
  - "reentrancy"
  - "read-only-reentrancy"
  - "governance"
  - "liquidations"
---

## Overview

Simple single-function ETH reentrancy is well-known and rarely survives basic audits today. In modern DeFi, reentrancy manifests across **multiple functions, multiple contracts, and read-only `view` functions** whose invariants break temporarily during mid-transaction callbacks. Beyond control-flow bugs, DeFi protocols also face **economic attacks**—exploiting mathematically valid contract behavior whose financial assumptions collapse under adversarial capital.

---

## Learning Objectives

- Distinguish **classic**, **cross-function**, **cross-contract**, and **read-only reentrancy** and select appropriate architectural defenses.
- Threat-model **liquidity manipulation**, **governance attacks**, **incentive/emissions exploits**, and **liquidation / bad-debt attacks**.
- Audit economic assumptions (collateral factors, liquidation bonuses, vote checkpoints, timelocks, reward distribution math).

---

## Prerequisites

- Completion of [02. Oracle Manipulation & Flash Loans](/web3/defi-security/02-oracle-manipulation-and-flash-loans/).

---

## 1. The Four Reentrancy Variants in DeFi

| Variant | State Transition Scope | Re-Entry Vector | Standard `nonReentrant` Sufficient? |
| :--- | :--- | :--- | :--- |
| **Classic (Single-Function)** | Same function updates state after external call | Re-enters identical `withdraw()` before `balances[user] = 0` | Yes (per-function or per-contract lock) |
| **Cross-Function** | Function A calls out before updating shared state read by Function B | Re-enters `transfer()` (no lock) while inside `withdraw()` | Only if **both** functions share the lock + CEI |
| **Cross-Contract** | Contract A updates its own state after calling out; Contract B reads Contract A's stale state to grant value | Re-enters Contract B while Contract A is mid-execution | No — local lock on A does not block calls into B |
| **Read-Only Reentrancy** | Contract A has `nonReentrant` on state-mutating functions, but exposes a `view` function (e.g., `getVirtualPrice()`) reading inconsistent mid-call state | Attacker invokes **Consumer Protocol B**, which calls A's `view` function during A's ETH/token callback | **No** — `view` functions cannot modify a storage lock! Requires CEI before external call or reading lock state explicitly |

### Read-Only Reentrancy Flow

```mermaid
sequenceDiagram
    participant Atk as Attacker Contract
    participant Pool as Liquidity Pool (nonReentrant)
    participant Lend as Lending Protocol (Consumer)

    Atk->>Pool: 1. removeLiquidity() (acquires Pool mutex)
    Pool->>Pool: 2. Burns LP supply first (totalSupply drops)
    Pool->>Atk: 3. Sends ETH payout (Pool ETH balance not yet reconciled or vice versa)
    Note over Pool: Pool invariant temporarily broken!<br/>getSharePrice() returns inflated value!
    Atk->>Lend: 4. Inside receive(), borrow() using Pool LP tokens as collateral
    Lend->>Pool: 5. STATICCALL getSharePrice() (view bypasses mutex!)
    Pool-->>Lend: 6. Returns inflated price
    Lend->>Atk: 7. Issues over-valued loan
    Atk-->>Pool: 8. Returns from receive(), Pool finishes & releases mutex
```

### Mitigation Techniques Across Protocols

1. **Strict Checks-Effects-Interactions (CEI):** Update **every** state variable (total supply, internal reserves, user balances, virtual price inputs) **before** sending ETH or calling untrusted token hooks. If state is already consistent when the callback runs, read-only reentrancy cannot observe stale values.
2. **Public Lock Inspection (`reentrancyGuardEntered()`):** For pools that must emit callbacks mid-operation (e.g., Curve-style ETH transfers), expose a view getter or lock-check function so downstream consumer protocols can revert if the upstream pool is currently locked.
3. **EIP-1153 Transient Locks:** Using `TSTORE`/`TLOAD` makes cross-function and lock-status checks significantly cheaper in gas on Cancun+ EVM chains.

---

## 2. DeFi Economic Attack Surfaces

An **economic attack** requires zero coding bugs in the traditional sense—every `require` passes, yet the attacker extracts protocol or user funds because economic parameters fail under adversarial conditions.

### A. Liquidity Manipulation
- **Just-In-Time (JIT) Liquidity:** On concentrated-liquidity AMMs (Uniswap V3), an MEV searcher observes a large pending swap, mints massive single-tick liquidity right before the swap, captures nearly all swap fees, and immediately burns liquidity right after—diluting passive LPs.
- **Thin-Market Manipulation:** Driving an asset's price on an illiquid DEX to trigger options expiry payouts, perpetual funding-rate spikes, or cross-margin liquidations.

### B. Governance Attacks
On-chain DAOs execute treasury transfers and protocol upgrades via token-weighted voting.
- **Flash-Loan Voting:** If voting power is read from live `balanceOf(voter)` rather than a prior-block checkpoint (`getPastVotes(voter, proposalSnapshot)`), an attacker borrows tokens, creates/votes/passes a malicious proposal in one block.
- **Low-Quorum / Borrowed-Market Capture:** Even with historical snapshots, an attacker can borrow governance tokens from lending markets (e.g., Aave/Compound) across multiple blocks to pass a proposal draining the treasury if the **quorum** is low and there is no **Timelock** (or veto/exit window) giving honest users time to withdraw.
- **Mitigations:** Historical vote snapshots (`ERC20Votes`), meaningful quorum thresholds, mandatory multi-day **TimelockController** delays, and guardian pause/veto safeguards.

### C. Incentive & Emissions Manipulation
- **Reward Rate Dilution / Sandwiching:** Staking immediately before a lump-sum reward drop and unstaking in the next block captures disproportionate yield unless rewards stream linearly over time (e.g., Synthetix `rewardPerTokenStored` accumulator).
- **Self-Wash-Trading Volume Mining:** Protocols that reward trading volume with tokens worth more than swap fees get farmed by circular wash trades until emissions are exhausted.

### D. Liquidation & Bad-Debt Attacks
Lending protocols rely on third-party liquidators to close undercollateralized positions before collateral value drops below debt value.
- **Unprofitable Dust Positions:** If a borrower opens hundreds of tiny debt positions where the liquidation bonus is smaller than L1 gas cost, liquidators ignore them, accumulating systemic **bad debt**. (Mitigation: minimum borrow size / debt floor.)
- **Liquidation Cascade & Collateral Spirals:** Accepting a volatile, thinly traded token as high-LTV collateral allows an attacker to borrow stablecoins, crash the collateral price, leave the lending pool holding worthless bad debt, and pocket the borrowed stablecoins. (Mitigation: conservative borrow/supply caps, isolated lending modes, dynamic LTVs.)

---

## Hands-On Exercise

Reproduce a full cross-protocol **Read-Only Reentrancy** exploit against a local ETH liquidity pool and downstream lending contract, then implement and verify both CEI and lock-state remediations in [Lab W3-05: Read-Only Reentrancy in DeFi Vaults](/web3/defi-security/lab-05-read-only-reentrancy-in-defi-vaults/).

---

## Further Reading & References

- ChainSecurity: Read-Only Reentrancy Technical Write-Up — [https://www.chainsecurity.com/blog/curve-lp-oracle-manipulation-post-mortem](https://www.chainsecurity.com/blog/curve-lp-oracle-manipulation-post-mortem)
- OpenZeppelin `ReentrancyGuard` & `ReentrancyGuardTransient` — [https://docs.openzeppelin.com/contracts/5.x/api/utils#ReentrancyGuard](https://docs.openzeppelin.com/contracts/5.x/api/utils#ReentrancyGuard)
- OpenZeppelin Governor & Timelock Security — [https://docs.openzeppelin.com/contracts/5.x/governance](https://docs.openzeppelin.com/contracts/5.x/governance)
- Gauntlet & DeFi Economic Risk Research — [https://www.gauntlet.xyz/research](https://www.gauntlet.xyz/research)
