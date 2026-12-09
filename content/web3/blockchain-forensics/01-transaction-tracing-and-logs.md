---
title: "Transaction Tracing & Event Log Analysis"
linkTitle: "01. Transaction Tracing"
weight: 10
description: "Anatomy of Ethereum transactions, internal call traces, ABI event logs, ERC-20/721 token transfers, wallet interactions, and reproducible block-explorer / CLI tracing workflows."
category: "Web3 Security"
tags:
  - "web3"
  - "forensics"
  - "transaction-tracing"
  - "event-logs"
  - "call-traces"
---

## Overview

Every on-chain investigation begins with a **seed artifact**: a victim address, an exploit transaction hash, or a malicious contract deployment. Because modern DeFi exploits hide fund movements inside nested contract-to-contract calls and synthetic token swaps, reading only the top-level transaction (`from`, `to`, `value`) misses nearly everything that matters.

This tutorial covers how to dissect raw transactions, internal execution traces, event logs, and token transfers using open block explorers and local CLI tools (`cast`).

---

## Learning Objectives

- Interpret every field of an **EIP-1559 / EIP-4844 Ethereum transaction** and its transaction receipt.
- Distinguish top-level transactions from **internal transactions (message calls)** and extract full call trees (`debug_traceTransaction` / `cast run`).
- Decode **EVM event logs** (`topics[0..3]` and `data`) to reconstruct ERC-20, ERC-721, and protocol-specific state changes.
- Trace multi-hop wallet and contract interactions systematically without losing evidentiary precision.

---

## Prerequisites

- Completion of [Study Area 01: Blockchain Fundamentals](/web3/blockchain-fundamentals/) and [EVM Internals](/web3/smart-contract-auditing/01-evm-solidity-and-vyper/).

---

## 1. Transaction Structure & Receipts

An Ethereum **transaction hash** (`txHash`) is the `keccak256` digest of the RLP-encoded signed transaction payload. Key forensic fields include:

| Field | Forensic Meaning |
| :--- | :--- |
| **`from` / `to`** | Signing EOA (`from`) and entry contract or recipient (`to`; `null` indicates contract creation) |
| **`nonce`** | Sequential counter for `from`—reveals exact chronological ordering of an actor's actions and gaps indicating cancelled/replaced transactions |
| **`value`** | Native ETH transferred in the **top-level** call only (does NOT show ERC-20 transfers or internal ETH transfers) |
| **`input` (Calldata)** | First 4 bytes = function selector; remaining bytes = ABI-encoded arguments (or creation bytecode if `to == null`) |
| **`maxFeePerGas` / `maxPriorityFeePerGas`** | Gas bidding behavior—abnormally high priority fees often flag exploit front-running, rescue bots, or MEV bundles |
| **`blockNumber` & `transactionIndex`** | Exact slot and intra-block position (`0` = top of block, critical for [MEV detection](/web3/blockchain-forensics/03-mev-detection-and-mempool/)) |
| **`status` (Receipt)** | `1` = succeeded; `0` = reverted (reverted transactions still pay gas and often reveal attacker failed dry-runs!) |

---

## 2. Internal Transactions (Execution Traces)

When an EOA invokes an exploit contract, that contract may execute dozens of `CALL`, `DELEGATECALL`, `STATICCALL`, and `CREATE` operations across flash-loan pools, DEX routers, and lending vaults. These **internal transactions** are **not** stored as separate entries on the blockchain; they are reconstructed by re-executing the transaction inside an archive node (`debug_traceTransaction` with `callTracer`, or `trace_transaction` on Erigon/Reth/OpenEthereum).

```mermaid
flowchart TD
    EOA["Attacker EOA (tx.origin)<br/>txHash: 0xabc..."]
    ATK["Exploit Contract<br/>0xExploit"]
    FL["Flash Loan Pool<br/>CALL flashLoan()"]
    DEX["AMM Pool<br/>CALL swap()"]
    VIC["Victim Vault<br/>CALL withdraw()"]
    SAFE["Attacker Collector Wallet<br/>Internal ETH / ERC-20 Payout"]

    EOA -->|"Top-Level Tx (value: 0 ETH)"| ATK
    ATK --> FL
    FL -->|"Callback"| ATK
    ATK --> DEX
    ATK --> VIC
    VIC -->|"Internal ETH Transfer"| ATK
    ATK -->|"ERC-20 transfer / ETH"| SAFE
```

### Forensic Blind Spot to Avoid
Block explorers' "Transactions" tab shows only top-level calls. Always inspect **all three views**:
1. **Top-Level Transactions** (EOA-initiated calls),
2. **Internal Transactions / Call Trace** (ETH value transfers and nested contract invocations),
3. **Event Logs / Token Transfers** (ERC-20, ERC-721, ERC-1155, and custom protocol events).

---

## 3. Event Logs & Token Transfers

Smart contracts emit **logs** (`LOG0`–`LOG4` opcodes) stored in the transaction receipt's `logs` array and indexed via Bloom filters:

- **`topics[0]`:** `keccak256` hash of the canonical event signature (unless `anonymous`). For example, standard ERC-20 and ERC-721 `Transfer(address,address,uint256)` always shares:
  ```text
  0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef
  ```
- **`topics[1..3]`:** Up to three `indexed` parameters (32-byte padded values; dynamic types like `string` are hashed). For ERC-20 `Transfer`, `topics[1]` = `from`, `topics[2]` = `to`.
- **`data`:** ABI-encoded non-indexed parameters (for ERC-20 `Transfer`, `uint256 value`).

### Caveat: Logs Are Contract-Controlled
Event logs reflect what the emitting contract **claimed** to emit. Malicious or non-standard tokens ("spoofed transfer events") can emit fake `Transfer` logs without actually moving balances, or move balances without emitting a `Transfer` event (e.g., rebasing tokens or direct storage updates). Always cross-check suspicious transfers against actual `balanceOf` state diffs!

---

## 4. Practical CLI Tracing with `cast`

```bash
# 1. Inspect top-level transaction details
cast tx <TX_HASH> --rpc-url http://127.0.0.1:8545

# 2. Inspect receipt status, gas used, and raw event logs
cast receipt <TX_HASH> --rpc-url http://127.0.0.1:8545

# 3. Replay and print the full nested internal call trace + decoded logs
cast run <TX_HASH> --rpc-url http://127.0.0.1:8545 --trace

# 4. Query all ERC-20 Transfer logs from a specific token contract over a block range
cast logs \
  --from-block 0 \
  --to-block latest \
  --address <TOKEN_ADDRESS> \
  "Transfer(address,address,uint256)" \
  --rpc-url http://127.0.0.1:8545

# 5. Decode unknown 4-byte calldata selector locally or against 4byte signature DB
cast 4byte-decode <CALLDATA_HEX>
```

---

## 5. Block Explorers & Trace Analyzers

| Tool | Best Forensic Use Case | Open Source / Local Option |
| :--- | :--- | :--- |
| **Blockscout** | Open-source block explorer for EOA history, verified source, logs, internal txs | Fully open-source & self-hostable |
| **Etherscan** | Mainnet/L2 labels, contract verification, CSV exports, token tracker | Public web UI / API |
| **Phalcon Explorer** | Interactive invocation flow + fund-flow graph + balance changes per address | Web UI (free public tx viewer) |
| **Tenderly Debugger** | Step-by-step opcode/source debugger, state diffs, gas profiler | Web UI / local CLI dev tools |
| **Foundry `cast run`** | Local, offline-capable call tracing directly against Anvil or authorized archive RPC | Fully open-source CLI |

See [Analysis & Monitoring Platforms](/web3/tooling-infrastructure/02-analysis-and-monitoring-tools/) for detailed operational tutorials on Blockscout, Phalcon, and Tenderly.

---

## Hands-On Exercise

Execute [Lab W3-06: On-Chain Exploit Tracing & MEV Detection](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/) to trace a multi-hop exploit transaction, decode ERC-20 `Transfer` logs, and reconstruct attacker fund dispersion on a local Anvil chain.

---

## Further Reading & References

- Ethereum Yellow Paper & Receipt/Log Specification — [https://ethereum.github.io/yellowpaper/paper.pdf](https://ethereum.github.io/yellowpaper/paper.pdf)
- Foundry `cast run` & `cast logs` Documentation — [https://book.getfoundry.sh/reference/cast/cast-run](https://book.getfoundry.sh/reference/cast/cast-run)
- EIP-20 Token Standard (`Transfer` / `Approval` Events) — [https://eips.ethereum.org/EIPS/eip-20](https://eips.ethereum.org/EIPS/eip-20)
- Blockscout Explorer Documentation — [https://docs.blockscout.com/](https://docs.blockscout.com/)
