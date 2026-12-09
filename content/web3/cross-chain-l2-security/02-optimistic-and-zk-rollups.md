---
title: "Optimistic & ZK Rollup Security (Optimism, Arbitrum, zkSync)"
linkTitle: "02. Optimistic & ZK Rollups"
weight: 20
description: "Layer 2 rollup security architecture: sequencers, fraud proofs, challenge periods, and withdrawals in Optimism & Arbitrum; validity proofs, on-chain verifiers, and data availability in zkSync."
category: "Web3 Security"
tags:
  - "web3"
  - "layer2"
  - "optimistic-rollups"
  - "zk-rollups"
  - "optimism"
  - "arbitrum"
  - "zksync"
---

## Overview

**Layer 2 (L2) rollups** execute transactions off Ethereum L1 for lower gas fees and higher throughput, while anchoring **state commitments** and **transaction data (Data Availability)** back to Ethereum L1 to inherit L1 settlement security. Auditing protocols deployed on L2—or auditing L2 bridges themselves—requires understanding how **Optimistic Rollups** and **ZK Rollups** actually prove state correctness and where residual trust assumptions remain.

---

## Learning Objectives

- Trace **Optimistic Rollup** execution, sequencing, **fraud proofs**, 7-day **challenge periods**, and L2→L1 withdrawal mechanics using **Optimism (OP Stack)** and **Arbitrum (Nitro)** as concrete examples.
- Trace **ZK Rollup** execution, **validity proofs**, L1 proof verification, and **data availability** trade-offs using **zkSync Era** as a concrete example.
- Identify L2-specific smart contract auditing pitfalls (sequencer downtime, opcode differences, `block.number`/`PUSH0`/account abstraction quirks, upgradeable admin keys).

---

## Prerequisites

- Completion of [01. Bridge Security Architecture](/web3/cross-chain-l2-security/01-bridge-security-architecture/) and [Blockchain Cryptography](/web3/blockchain-fundamentals/02-blockchain-cryptography/).

---

## 1. Optimistic Rollups (Optimism & Arbitrum)

An **Optimistic Rollup** posts compressed transaction batches (via EIP-4844 blobs or calldata) and proposed post-execution **state roots** to Ethereum L1, optimistically assuming state roots are valid unless challenged within a **challenge period** (typically **7 days**).

```mermaid
flowchart LR
    U["L2 Users"] -->|"Submit Tx"| SEQ["L2 Sequencer<br/>Soft Confirmation (<1s)"]
    SEQ -->|"Post Batches (Blobs/Calldata)<br/>+ State Root Claims"| L1["Ethereum L1 Rollup Contracts"]
    CH["Permissionless / Bonded Challengers"] -. "Dispute Invalid State Root<br/>(Interactive Fraud Proof within 7 Days)" .-> L1
    L1 -->|"Finalized After 7 Days"| WD["Canonical L2 -> L1 Withdrawal"]
```

### Core Components & Security Assumptions

1. **Sequencer:** Orders L2 transactions and provides rapid "soft confirmations." Most production rollups currently run a single centralized sequencer.
   - *What a malicious sequencer CAN do:* Censor transactions temporarily, reorder transactions for MEV, or halt soft confirmations (liveness failure).
   - *What a malicious sequencer CANNOT do (if fraud proofs + forced inclusion work):* Steal user funds or finalize an invalid state transition. Users can bypass a censoring sequencer via the **L1 Forced Inclusion / Delayed Inbox** contract directly on Ethereum L1.
2. **Fraud Proofs & Challenge Periods:**
   - **Optimism (OP Stack Fault Proof System):** Uses **Cannon** (a MIPS Fault Proof VM) and an interactive bisection **Fault Dispute Game** where proposer and challenger narrow a disputed state transition down to a single MIPS instruction executed on L1.
   - **Arbitrum (Nitro / BoLD):** Compiles the Geth execution engine to **WASM (WAVM)** and runs an interactive multi-round bisection challenge game down to one WASM step verified on L1. Arbitrum's **BoLD** (Bounded Liquidity Delay) protocol is designed to enable permissionless validation while bounding delay attacks.
3. **Withdrawal Mechanics:** Canonical L2→L1 withdrawals require waiting the full **7-day challenge window** (Optimism uses a two-step *prove* → wait 7 days → *finalize* workflow). "Fast bridges" skip the 7-day wait by having off-chain liquidity providers front L1 funds in exchange for a fee while bearing the 7-day settlement wait themselves.
4. **Key Security Assumptions:**
   - **1-of-N Honest Challenger Assumption:** At least one honest verifier node is watching L1, has bond capital, and is not censored by Ethereum L1 validators during the 7-day window.
   - **Security Council / Upgradeability Risk:** Many L2s retain an L1 upgrade multisig / Security Council capable of upgrading rollup contracts or pausing withdrawals—check L2BEAT Stage classification (Stage 0 / Stage 1 / Stage 2) to measure true decentralization.

---

## 2. ZK Rollups (zkSync Era)

A **ZK Rollup** executes transactions off-chain and submits a cryptographic **validity proof** (zk-SNARK or zk-STARK) to an **L1 Verifier Contract** proving mathematically that the state transition followed the rollup's EVM/VM rules.

```mermaid
flowchart LR
    U["L2 Users"] --> OP["zkSync Operator / Sequencer<br/>Executes Batch & Produces State Diffs"]
    OP --> PRO["Prover Network<br/>Generates Validity Proof (Boojum / SNARK)"]
    PRO --> L1["Ethereum L1 Diamond / Verifier Contract<br/>Verifies Proof + Publishes State Diffs (Blobs)"]
    L1 -->|"Finalized Upon Proof Verification (Minutes–Hours)"| WD["Canonical L2 -> L1 Withdrawal"]
```

### Core Components (Using zkSync Era as Example)

1. **Validity Proofs vs. Fraud Proofs:** Instead of waiting 7 days for someone to challenge bad state, the L1 Verifier rejects any batch lacking a mathematically valid proof. Canonical withdrawals can finalize as soon as the proof is verified on L1 (minutes to hours, plus any optional execution delay safeguard).
2. **Data Availability (DA) & State Diffs:**
   - **Rollup Mode (Ethereum L1 DA):** Unlike Optimistic Rollups (which post raw compressed transaction inputs), **zkSync Era** posts **state diffs** (net storage slot deltas) to Ethereum L1 (leveraging EIP-4844 blobs). Even if the operator disappears completely, anyone can reconstruct full L2 state from L1 data and exit funds.
   - **Validium / Volition Trade-Off:** If data is stored off-chain with an external Data Availability Committee (DAC) instead of L1, transaction fees drop further, **but** a colluding DAC can withhold data and freeze user funds (no independent state reconstruction).
3. **zkSync Era Architecture Differences for Auditors:**
   - Runs **EraVM** (register-based VM, compiled via `zksolc` rather than standard `solc` bytecode) with **native Account Abstraction** (`tx.origin` / contract wallets behave differently than L1).
   - Opcodes like `CREATE`/`CREATE2` hash bytecode hashes differently, `gasleft()` / gas stipends differ (`transfer()` / `send()` 2300-gas assumptions can break!), and `block.number` / `block.timestamp` semantics must be checked against EraVM docs.

---

## 3. Optimistic vs. ZK Rollups Security Comparison

| Dimension | Optimistic Rollups (Optimism / Arbitrum) | ZK Rollups (zkSync Era) |
| :--- | :--- | :--- |
| **State Integrity Mechanism** | Economic + Interactive Fraud Proofs | Mathematical Validity Proofs (SNARK/STARK) |
| **Canonical L2→L1 Finality** | ~7-day challenge window | Upon L1 proof verification (+ optional timelock) |
| **Primary Cryptographic Risk** | Fraud-proof VM / dispute game logic bugs | Under-constrained ZK circuits / prover soundness bugs |
| **EVM Equivalence** | Very high (Geth-derived OP-Geth / Nitro) | Varies (Type 1–4 zkEVM; EraVM has distinct `zksolc`/VM quirks) |
| **Data Availability Requirement** | Full compressed tx inputs on L1 (needed to replay fraud proofs) | State diffs (or full inputs) on L1 for censorship-resistant exits |

---

## 4. L2-Specific Smart Contract Auditing Checklist

When auditing a dApp or DeFi protocol deploying to Optimism, Arbitrum, or zkSync:
1. **Sequencer Uptime Check:** Always integrate the Chainlink **L2 Sequencer Uptime Feed** + post-recovery grace period on Optimism/Arbitrum so liquidators cannot instantly exploit stale positions the second the sequencer restarts.
2. **Never Assume L1 `block.number` Timing:** Arbitrum produces blocks dynamically (as fast as ~0.25s) and returns L1 block numbers vs L2 block numbers depending on context; always use `block.timestamp` (not `block.number`) for time windows and vesting schedules.
3. **Avoid Hardcoded Gas Stipends & `transfer()`:** L2 gas schedules (and EraVM execution) differ from Ethereum L1; use `.call{value: ...}("")` with CEI + `ReentrancyGuard`.
4. **Check `PUSH0` / EVM Target Version:** Verify the target L2 supports your Solidity compiler's default EVM version (e.g., `shanghai` / `cancun`) before deploying.

---

## Hands-On Exercise

1. Visit [L2BEAT Scaling Summary](https://l2beat.com/scaling/summary) and compare the **Stage** (0/1/2), **State Validation**, **Data Availability**, **Sequencer Failure**, and **Upgradeability** risk rows for **Optimism**, **Arbitrum One**, and **ZKsync Era**.
2. Audit a sample lending contract from Study Area 03 ([Lab W3-04](/web3/defi-security/lab-04-flash-loan-spot-oracle-manipulation/)) and list the exact three modifications required before deploying it safely onto Arbitrum One or Optimism.

---

## Further Reading & References

- L2BEAT Risk Framework & Rollup Stages — [https://l2beat.com/scaling/risk](https://l2beat.com/scaling/risk)
- Optimism Specifications (Fault Proof System) — [https://specs.optimism.io/](https://specs.optimism.io/)
- Arbitrum Nitro & BoLD Documentation — [https://docs.arbitrum.io/](https://docs.arbitrum.io/)
- ZKsync Era Architecture & Differences from Ethereum — [https://docs.zksync.io/zksync-protocol/differences/evm-instructions](https://docs.zksync.io/zksync-protocol/differences/evm-instructions)
- EIP-4844 (Shard Blob Transactions for Rollup DA) — [https://eips.ethereum.org/EIPS/eip-4844](https://eips.ethereum.org/EIPS/eip-4844)
