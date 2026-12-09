---
title: "Analysis & Monitoring Tools (Tenderly, Phalcon, Blockscout)"
linkTitle: "02. Analysis & Monitoring"
weight: 20
description: "Structured eight-part engineering tutorials for smart contract debugging, exploit trace analysis, and open-source blockchain exploration using Tenderly, Phalcon, and Blockscout."
category: "Web3 Security"
tags:
  - "web3"
  - "tenderly"
  - "phalcon"
  - "blockscout"
  - "monitoring"
  - "debugging"
---

## Overview

Once contracts are deployed—or when investigating a live exploit or complex DeFi failure—auditors and incident responders need visual **call traces**, **opcode-level step debuggers**, **balance-change summaries**, and **self-hostable block explorers**. This module provides structured eight-part guides for **Tenderly**, **Phalcon**, and **Blockscout**, highlighting open-source and local-first alternatives wherever commercial tools require external infrastructure.

---

## 1. Blockscout (Open-Source, Self-Hostable Block Explorer)

### 1.1 Purpose
**Blockscout** is the leading fully open-source EVM block explorer. It provides block/transaction indexing, smart contract source verification, ABI read/write interaction, internal call traces, ERC-20/721/1155 token tracking, and REST/GraphQL APIs—ideal for **local testnets**, private consortium chains, L2s, and public networks without vendor lock-in.

### 1.2 Architecture
Blockscout uses an Elixir/Phoenix backend indexer connected to an EVM execution node's JSON-RPC/WebSocket endpoints, persisting indexed blocks, logs, and decoded traces into **PostgreSQL**, served through a Next.js frontend and smart contract verification microservice.

```mermaid
flowchart LR
    NODE["Local Anvil / Geth / Reth Node<br/>JSON-RPC + WS"] --> IDX["Blockscout Elixir Indexer"]
    IDX --> DB[("PostgreSQL")]
    DB --> API["REST / GraphQL API"]
    API --> UI["Blockscout Web Frontend"]
```

### 1.3 Installation (Local Docker Compose)
```bash
git clone https://github.com/blockscout/blockscout.git
cd blockscout/docker-compose
# Point ETHEREUM_JSONRPC_HTTP_URL / WS_URL at your local Anvil or dev node
docker compose -f docker-compose.yml up -d
```
*(Alternatively, use hosted public Blockscout instances such as `eth.blockscout.com` for public mainnet/testnet lookups with zero setup.)*

### 1.4 Configuration
Key environment variables in `docker-compose/envs/common-blockscout.env`:
- `ETHEREUM_JSONRPC_VARIANT=geth` (or `anvil` / `erigon` / `nethermind`)
- `ETHEREUM_JSONRPC_HTTP_URL=http://host.docker.internal:8545`
- `ETHEREUM_JSONRPC_TRACE_URL=http://host.docker.internal:8545`
- `CHAIN_ID=31337`

### 1.5 Basic Usage
- Inspect transactions, internal calls, and decoded event logs in the web UI (`http://localhost`).
- Query indexed token transfers programmatically via Blockscout v2 REST API:
  ```bash
  curl -s "http://localhost/api/v2/addresses/<ADDRESS>/token-transfers" | jq '.items[0]'
  ```
- Verify local contracts directly from Foundry:
  ```bash
  forge verify-contract <ADDRESS> src/Vault.sol:Vault \
    --verifier blockscout \
    --verifier-url http://localhost/api/
  ```

### 1.6 Security Considerations
- **Never expose a self-hosted Blockscout's backend RPC node publicly:** Keep the execution node bound to internal Docker networks.
- **Unverified Bytecode Warning:** Explorers only decode function names and events accurately when source code is verified or selectors match 4byte signatures; always confirm bytecode hash equality before trusting displayed source code.

### 1.7 Practical Exercise
Point a local Blockscout instance (or query `https://eth.blockscout.com/api/v2/blocks` if online) to inspect a transaction's `token_transfers` and decoded event log topics, comparing the output against `cast receipt`.

### 1.8 Expected Results
Blockscout displays the exact block number, transaction status, gas consumption, decoded `Transfer` event parameters, and contract verification status matching raw JSON-RPC receipts.

---

## 2. Phalcon (BlockSec Phalcon Explorer)

### 2.1 Purpose
**Phalcon Explorer** is a specialized Web3 security transaction analyzer built for post-mortem exploit dissection. It visualizes deep **invocation trees**, **net fund-flow graphs**, **per-address balance changes**, and **state/storage diffs** across Ethereum and major L2s.

### 2.2 Architecture
Phalcon replays historical transactions against archive node state with custom EVM instrumentation, enriching raw call traces with verified contract ABIs, known entity labels, token price metadata, and visual call/fund-flow graphs. (For fully offline/local equivalent analysis without external APIs, pair `cast run --trace` with local Foundry state diffing.)

### 2.3 Installation
Phalcon Explorer operates primarily as a zero-install web application (`https://app.blocksec.com/explorer`) for public chains—no local binary installation or paid subscription is required for inspecting public historical transactions.

### 2.4 Configuration
No mandatory API key is needed for public transaction lookup. For incident response workflows, select the target chain (Ethereum, Arbitrum, Optimism, Base, BSC, Polygon), enter a transaction hash, and toggle:
- **Invocation Flow** (filter out `STATICCALL` noise when tracing value theft),
- **Fund Flow** (graph view of ETH and ERC-20 hops),
- **Balance Changes** (net profit/loss per participating address).

### 2.5 Basic Usage
1. Paste a public transaction hash into Phalcon Explorer.
2. Check **Balance Changes** first to immediately identify net gainers (attacker/collector) and net losers (victim pool/vault).
3. Expand **Invocation Flow** to locate the exact call depth where reentrancy, flash-loan callback, or spot-price distortion occurred.
4. Click any step to inspect decoded calldata, return values, and storage slot changes.

### 2.6 Security Considerations
- **Confidentiality:** Never upload or simulate private/unannounced zero-day PoCs or embargoed audit exploit calldata through any third-party cloud simulator! Use **local Anvil + `cast run --trace`** for confidential security research.
- **Third-Party Label Verification:** Treat UI address labels as investigative leads, not primary cryptographic proof; cross-verify contract addresses directly on-chain.

### 2.7 Practical Exercise
Pick any public DeFi swap or historical post-mortem transaction hash (or compare with your local `cast run --trace` output from [Lab W3-06](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/)) and map: (a) top-level caller, (b) flash-loan or swap depth, and (c) net token balance delta for every involved contract.

### 2.8 Expected Results
You produce a concise call-depth timeline showing exact selector sequence and net token inflows/outflows per address, distinguishing internal swaps from final attacker profit extraction.

---

## 3. Tenderly

### 3.1 Purpose
**Tenderly** is an EVM debugging, transaction simulation, virtual testnet, and real-time contract alerting platform. Security engineers use Tenderly to step line-by-line through failed or exploit transactions, simulate governance proposals before execution, and configure automated on-chain anomaly alerts (e.g., large vault withdrawals or ownership transfers).

### 3.2 Architecture
Tenderly runs custom instrumented archive nodes that capture full opcode-level execution traces, source-mapped local variables, gas profiling per call frame, and state overrides (`eth_call` with custom storage/balance overrides), exposed via web UI, REST API, and CLI.

### 3.3 Installation
- **Web Interface:** Accessible at `https://dashboard.tenderly.co/` (public debugger works for exploring public transactions; virtual testnets/alerts use a free developer account).
- **Optional CLI:**
  ```bash
  curl https://raw.githubusercontent.com/Tenderly/tenderly-cli/master/scripts/install-linux.sh | sh
  tenderly version
  ```
- **Local-First Equivalent:** For offline, subscription-free simulation and debugging, use Foundry's `forge test --debug <TEST_NAME>` (interactive opcode/source TUI debugger) and `anvil` state overrides.

### 3.4 Configuration
For authorized monitoring/simulation workflows:
1. Add verified contract addresses (e.g., Vault, Timelock, ProxyAdmin) to a Tenderly project.
2. Configure **Alerts** on high-risk triggers: `OwnershipTransferred`, `Upgraded(address)`, `Paused`, failed transactions from privileged multisigs, or balance drops exceeding a percentage threshold.
3. Route alert webhooks to incident-response channels (Slack, PagerDuty, Discord, or custom SIEM webhook).

### 3.5 Basic Usage
- **Trace Debugger:** Open any transaction → step through Solidity source lines with live stack, local variables, and storage slot deltas.
- **Transaction Simulator:** Re-simulate a transaction with modified block number, caller address, ETH balance, or state overrides (useful to verify whether a governance patch prevents an attack before broadcasting).
- **Local Foundry Equivalent:**
  ```bash
  # Interactive step-by-step TUI debugger completely offline
  forge test --match-test testExploit --debug
  ```

### 3.6 Security Considerations
- **Zero-Day Confidentiality:** Do **not** simulate undisclosed vulnerabilities or active bug-bounty exploits on cloud simulation platforms—sensitive calldata could be logged or monitored. Always perform vulnerability discovery and exploit PoC development locally in Foundry/Anvil.
- **Alert Fatigue & Webhook Security:** Authenticate alert webhooks (HMAC signatures) and restrict alerting rules to high-signal security invariants so responders do not miss genuine compromises.

### 3.7 Practical Exercise
Use Foundry's local step debugger (`forge test --match-test test_ReentrancyExploit --debug` in [Lab W3-02](/web3/smart-contract-auditing/lab-02-reentrancy-and-access-control-audit/)) to step through `SLOAD`, `CALL`, and `SSTORE` opcodes across a reentrant call, and write a monitoring rule specification (event signature + threshold) you would deploy in Tenderly or a local WebSocket watcher to detect the exploit in real time.

### 3.8 Expected Results
Stepping through the debugger reveals `CALL` transferring ETH out of the vault **prior** to the `SSTORE` that zeroes `balances[attacker]`, confirming the exact opcode order causing the exploit and identifying the exact abnormal `Withdraw` burst pattern for alerting.

---

## Further Reading & References

- Blockscout Documentation & Repository — [https://docs.blockscout.com/](https://docs.blockscout.com/)
- BlockSec Phalcon Explorer — [https://app.blocksec.com/explorer](https://app.blocksec.com/explorer)
- Tenderly Documentation (Debugger, Alerts & Simulations) — [https://docs.tenderly.co/](https://docs.tenderly.co/)
- Foundry Interactive Debugger (`forge test --debug`) — [https://book.getfoundry.sh/forge/debugger](https://book.getfoundry.sh/forge/debugger)
