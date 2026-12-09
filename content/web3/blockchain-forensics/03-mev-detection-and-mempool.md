---
title: "MEV Detection & Mempool Monitoring"
linkTitle: "03. MEV & Mempool Detection"
weight: 30
description: "Maximal Extractable Value (MEV) taxonomy, front-running, back-running, sandwich attacks, mempool monitoring workflows, and deterministic on-chain MEV detection indicators."
category: "Web3 Security"
tags:
  - "web3"
  - "forensics"
  - "mev"
  - "sandwich-attack"
  - "front-running"
  - "mempool"
---

## Overview

**Maximal Extractable Value (MEV)**—originally termed *Miner Extractable Value*—measures the maximum value that block producers (validators/builders) and specialized actors (**searchers**) can extract from a block by **including, excluding, or reordering transactions**. Beyond routine DEX arbitrage and liquidations, adversarial MEV directly harms users via **sandwich attacks** and **generalized exploit front-running**.

---

## Learning Objectives

- Distinguish **front-running**, **back-running**, and **sandwich attacks** in transaction ordering.
- Explain how **Proposer-Builder Separation (PBS)** and bundle relays (e.g., MEV-Boost) alter mempool dynamics compared to pure public gas auctions.
- Monitor pending transactions locally via WebSocket RPC (`eth_subscribe` / `newPendingTransactions`) and detect MEV patterns post-hoc inside finalized blocks.
- Apply concrete, reproducible **on-chain MEV indicators** during incident investigations.

---

## Prerequisites

- Completion of [01. Transaction Tracing & Event Log Analysis](/web3/blockchain-forensics/01-transaction-tracing-and-logs/) and [AMM Mechanics](/web3/defi-security/01-amm-mechanics-and-pricing/).

---

## 1. Core MEV Patterns

| MEV Pattern | Ordering Relative to Target Tx | Mechanism | Harm Profile |
| :--- | :--- | :--- | :--- |
| **Front-Running** | Before target (`idx_attacker < idx_victim`) | Searcher copies or preempts a profitable pending tx (arbitrage, NFT mint, unprotected rescue, oracle update) with a higher priority fee or builder bribe | Directly steals victim's opportunity |
| **Back-Running** | Immediately after target (`idx_attacker = idx_victim + 1`) | Searcher lets a large swap or oracle update execute first, then immediately captures the resulting arbitrage or liquidation | Typically neutral/beneficial to price alignment (less harmful to swapper) |
| **Sandwich Attack** | **Both** before AND after (`idx_front < idx_victim < idx_back`) | 1. Front-run: Buy Token B before victim, pushing price up.<br/>2. Victim executes swap at worse price (up to victim's slippage limit).<br/>3. Back-run: Sell Token B back for guaranteed profit | Directly extracts value from the victim swapper |

### Sandwich Attack Anatomy Inside a Single Block

```mermaid
sequenceDiagram
    participant Pool as AMM Pool (ETH / USDC)
    participant Bot as MEV Searcher Bot
    participant Victim as Victim Swapper (5% Slippage)

    Note over Pool,Victim: Block #N — Ordered by Builder / Priority Fee
    Bot->>Pool: Tx #12 (Front-Run): Swap 50 ETH -> USDC (drives USDC price UP)
    Victim->>Pool: Tx #13 (Victim): Swap 10 ETH -> USDC (receives minimum allowed USDC)
    Bot->>Pool: Tx #14 (Back-Run): Swap USDC -> 50.45 ETH (captures +0.45 ETH spread)
    Bot->>Pool: Builder Tip: coinbase.transfer(0.35 ETH)
```

---

## 2. Mempool Monitoring Architecture

Historically, searchers competed in **Priority Gas Auctions (PGAs)** inside the public P2P mempool. Today on Ethereum PoS, most MEV flows through **MEV-Boost** (Proposer-Builder Separation):
1. Searchers watch the public mempool (over WebSocket RPC / dedicated full nodes) for unconfirmed swaps with loose slippage (`amountOutMin`) or mispriced liquidations.
2. Searchers construct atomic **bundles** (`[frontRunTx, victimTx, backRunTx]`) with a direct `block.coinbase` tip and submit them privately to **block builders**.
3. Builders assemble the most profitable block and bid via **relays** to the slot's validator proposer.

### Local Pending-Transaction Monitoring (Educational / Defensive)

Defenders (protocol monitoring teams and incident responders) monitor mempool activity via WebSocket subscriptions to detect incoming exploit attempts or abnormal governance/admin calls:

```bash
# Subscribe to pending transaction hashes on a local or authorized node using websocat / cast
# Example using Python (standard websockets or web3.py) against local Anvil WS endpoint:
# ws://127.0.0.1:8545  ->  {"jsonrpc":"2.0","id":1,"method":"eth_subscribe","params":["newPendingTransactions"]}
```

---

## 3. On-Chain MEV Detection Indicators

When analyzing a historical block to determine whether a user was sandwiched or front-run, check for these **five concrete indicators**:

1. **Adjacent Intra-Block Positioning:** Front-run tx at index $i$, victim tx at index $i+1$, back-run tx at index $i+2$ (occasionally separated by 1–2 unrelated txs in multi-meat sandwiches).
2. **Shared Pool & Opposite Swap Directions:** Tx $i$ and Tx $i+2$ interact with the **exact same AMM pool** (`log.address`), emit `Swap` events in **opposite directions** (A→B then B→A), and Tx $i+1$ swaps in the same direction as Tx $i$ (A→B).
3. **Same Operator / Contract Cluster:** Tx $i$ and Tx $i+2$ invoke the same MEV bot contract (`to`) or are signed by the same EOA (`from`) with sequential nonces (`n` and `n+1`).
4. **Zero-Priority / Direct Coinbase Bribe:** Modern MEV bundles frequently set `maxPriorityFeePerGas = 0` on the front-run/back-run transactions and instead transfer ETH internally directly to `block.coinbase` (the block builder/fee recipient) inside the back-run call trace.
5. **Victim Execution at Exact Slippage Floor:** Inspecting the victim's calldata `amountOutMin` vs. actual `Swap` output log reveals the victim received almost exactly `amountOutMin` (within 0.01%–0.1%)—a classic signature of optimal sandwich sizing.

---

## Defensive Mitigations for Protocols & Users

- **Tight User-Side Slippage & Short Deadlines:** Never submit swaps with `amountOutMin = 0` or multi-hour deadlines.
- **MEV-Protected RPCs / Batch Auctions:** Route sensitive swaps or rescue transactions through private orderflow RPCs (e.g., Flashbots Protect, MEV Blocker) or intent-based batch auction DEXs (CoW Swap) that neutralize intra-block ordering advantage.
- **Oracle & Liquidation Design:** Design protocol auctions (Dutch auctions, MEV-sharing hooks) so value flows back to users/protocol rather than external extractors.

---

## Hands-On Exercise

Simulate a local three-transaction sandwich sequence on Anvil (`--no-mining`) and write a deterministic inspection check verifying all five MEV indicators in [Lab W3-06: On-Chain Exploit Tracing & MEV Detection](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/).

---

## Further Reading & References

- Daian et al. (2019), *Flash Boys 2.0: Frontrunning, Transaction Reordering, and Consensus Instability in Decentralized Exchanges* — [https://arxiv.org/abs/1904.05234](https://arxiv.org/abs/1904.05234)
- Flashbots Documentation (MEV-Boost & Protect) — [https://docs.flashbots.net/](https://docs.flashbots.net/)
- Ethereum.org: Maximal Extractable Value (MEV) — [https://ethereum.org/en/developers/docs/mev/](https://ethereum.org/en/developers/docs/mev/)
- EigenPhi MEV Research & Taxonomy — [https://eigenphi.io/](https://eigenphi.io/)
