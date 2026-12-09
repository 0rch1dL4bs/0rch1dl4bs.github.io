---
title: "Blockchain Infrastructure, Anvil, RPC Security & Key Management"
linkTitle: "03. Anvil, RPC & Key Security"
weight: 30
description: "Local Ethereum nodes and Anvil (8-part tutorial), JSON-RPC and WebSocket RPC protocols, authentication, rate limiting, node exposure risks, RPC hardening, and private key management."
category: "Web3 Security"
tags:
  - "web3"
  - "anvil"
  - "rpc-security"
  - "json-rpc"
  - "websocket"
  - "key-management"
---

## Overview

Even formally verified smart contracts can be completely compromised through weak operational infrastructure: an internet-exposed JSON-RPC port with `debug`/`admin` enabled, an unauthenticated WebSocket relay vulnerable to DoS, or a deployer private key leaked via shell history or `.env` files. This guide covers **Anvil** as a local-first testbed alongside production-grade **RPC security** and **private key management**.

---

## 1. Anvil (Local Ethereum Node — 8-Part Tool Tutorial)

### 1.1 Purpose
**Anvil** (part of Foundry) is a high-speed local Ethereum node designed for offline smart contract testing, deterministic block/time control, state manipulation, and isolated local state forking without spending real funds or hitting rate-limited public testnets.

### 1.2 Architecture
Anvil runs an in-memory **revm** execution node exposing both **HTTP JSON-RPC** and **WebSocket RPC** on `127.0.0.1:8545`. It pre-funds 10 deterministic test accounts (derived from the well-known `test test ... junk` mnemonic) and exposes development cheat RPC methods (`anvil_*`, `evm_*`) for snapshots, time warping, impersonation, and storage overrides.

### 1.3 Installation
Installed automatically with Foundry (`foundryup`):
```bash
anvil --version
```

### 1.4 Configuration
Common secure local invocation flags:
```bash
# Bind strictly to localhost (never 0.0.0.0 unless inside an isolated firewall/lab VLAN)
anvil \
  --host 127.0.0.1 \
  --port 8545 \
  --chain-id 31337 \
  --accounts 10 \
  --balance 10000 \
  --steps-tracing
```
Optional isolated fork mode (requires an authorized archive RPC URL):
```bash
anvil --fork-url "$ARCHIVE_RPC_URL" --fork-block-number 19500000 --host 127.0.0.1
```

### 1.5 Basic Usage
```bash
# Advance block timestamp by 1 day and mine a block
cast rpc evm_increaseTime 86400 --rpc-url http://127.0.0.1:8545
cast rpc evm_mine --rpc-url http://127.0.0.1:8545

# Snapshot and revert local chain state between exploit runs
SNAP=$(cast rpc evm_snapshot --rpc-url http://127.0.0.1:8545 | tr -d '"')
# ... run test transactions ...
cast rpc evm_revert "$SNAP" --rpc-url http://127.0.0.1:8545

# Set ETH balance of a test address (100 ETH in hex wei)
cast rpc anvil_setBalance 0x1111111111111111111111111111111111111111 0x56bc75e2d63100000 \
  --rpc-url http://127.0.0.1:8545
```

### 1.6 Security Considerations
- **Well-Known Private Keys:** Anvil's default private keys are public globally and continuously swept by bots on every live EVM chain and public testnet. **Never** send real assets to an Anvil default address.
- **Arbitrary State Manipulation RPCs:** Never expose an Anvil instance on `0.0.0.0` of a shared host—any network peer can impersonate arbitrary accounts (`anvil_impersonateAccount`), overwrite storage (`anvil_setStorageAt`), or dump state.

### 1.7 Practical Exercise
Complete [Lab W3-07: Anvil State Manipulation & RPC Security Assessment](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) to run live snapshot/revert cycles, storage edits, and RPC method filtering tests.

### 1.8 Expected Results
`anvil` starts on `127.0.0.1:8545`, `evm_snapshot` / `evm_revert` restores prior balances cleanly, and `anvil_setBalance` updates account state immediately without external network connectivity.

---

## 2. JSON-RPC vs. WebSocket RPC Architecture

| Protocol | Transport & Behavior | Ideal Use Cases | Specific Security Risks |
| :--- | :--- | :--- | :--- |
| **JSON-RPC over HTTP(S)** | Stateless request/response (`POST /`) | `eth_call`, `eth_sendRawTransaction`, `eth_getTransactionReceipt`, backend indexers | Batch-request amplification (`[{"method":...} × 500]`), expensive `eth_getLogs` block-range DoS, missing TLS |
| **WebSocket RPC (`ws://` / `wss://`)** | Persistent full-duplex TCP connection (`eth_subscribe`) | Real-time `newHeads`, `logs`, and `newPendingTransactions` monitoring | Connection exhaustion, subscription memory leaks, Cross-Site WebSocket Hijacking (CSWSH) if `Origin` header is unchecked |
| **Unix Domain Socket (IPC)** | Local filesystem socket (`geth.ipc`) | Admin tasks (`admin_*`, `debug_*`) on the same Linux host | Safest transport—never network-reachable; protected by Linux file permissions (`0600`) |

---

## 3. RPC Security, Authentication, Rate Limiting & Node Exposure

```mermaid
flowchart LR
    EXT["Authorized Client / dApp"] -->|"TLS 1.3 + Bearer / mTLS"| RP["Reverse Proxy (Nginx / Envoy / Caddy)<br/>Method Allowlist · Rate Limit · Batch Cap"]
    RP -->|"127.0.0.1:8545 (eth,net,web3 only)"| EL["Execution Node (Geth / Reth / Nethermind)"]
    CL["Consensus Node"] <-->|"127.0.0.1:8551 (JWT Engine API)"| EL
    ADMIN["Local Operator via SSH"] -.->|"Unix IPC Socket (0600)"| EL
```

### Critical RPC Hardening Controls

1. **Bind Locally by Default:** Bind HTTP/WS RPC (`--http.addr 127.0.0.1`, `--ws.addr 127.0.0.1`) and Engine API (`127.0.0.1:8551` with 32-byte JWT secret) strictly to loopback. Never expose raw RPC ports directly to the public internet.
2. **Strict Namespace & Method Allowlisting:** Enable only required namespaces (`eth,net,web3`). Explicitly **disable** `admin`, `debug`, `personal`, `txpool`, and `miner` on any network-accessible interface. At the reverse proxy layer, block expensive or sensitive JSON-RPC methods (`debug_traceBlock*`, `eth_accounts`, `anvil_*`) and enforce a maximum `eth_getLogs` block span (e.g., $\le 2,000$ blocks).
3. **Authentication & Origin Validation:**
   - Require **mTLS** or high-entropy **Bearer tokens** over HTTPS/WSS for private infrastructure RPCs.
   - Configure `--http.vhosts` and `--ws.origins` explicitly—never use `*` in production (prevents DNS rebinding and browser-based CSWSH attacks against locally running developer nodes!).
4. **Rate Limiting & Batch Request Caps:** Limit both HTTP requests/second per IP/API key **and** JSON-RPC batch array length (e.g., max 20 calls per HTTP request) plus `eth_call` gas cap (`--rpc.gascap`) to defeat CPU/memory exhaustion attacks.
5. **Prevent Node Exposure Audits:** Periodically verify listening sockets (`ss -tulpn`) and firewall rules (`nftables` / `ufw`) so only P2P ports (`30303`, `9000`) are externally reachable on standalone nodes.

---

## 4. Private Key Management for Web3 Engineers

Key compromise is the single most common catastrophic failure mode in Web3 operations. Enforce tiered key hygiene:

| Key Tier | Recommended Storage | Prohibited Practices |
| :--- | :--- | :--- |
| **Local Dev / Testing (Anvil)** | Ephemeral default keys (`chainId: 31337` only) | Never import into wallets holding real funds; never fund on mainnet/testnets |
| **Testnet / CI Automation** | Encrypted keystore (`cast wallet import` / EIP-2335) or cloud KMS / HSM with strict spend caps | Plaintext private keys in `.env`, Git commits, shell history, or CI logs |
| **Protocol Deployer / Admin** | Hardware wallet (Ledger/Trezor) + immediate ownership transfer to **Multisig (Safe)** behind a **Timelock** | Single EOA retaining permanent `owner` or `UPGRADER_ROLE` on mainnet |
| **Treasury / Upgrade Authority** | Multi-party hardware multisig (e.g., 3-of-5 or 4-of-7 Safe across geographically separated signers) + transaction simulation before signing | Hot browser-extension wallets, blind signing without verifying calldata hashes |

### Encrypting Local Keys Safely with Foundry `cast`

```bash
# Import a development/testnet key into an encrypted EIP-2335 keystore (~/.foundry/keystores/)
cast wallet import dev-deployer --interactive

# Use the encrypted keystore in forge script without exposing the raw key in CLI args or env vars
forge script script/Deploy.s.sol --account dev-deployer --sender <ADDRESS> --rpc-url http://127.0.0.1:8545 --broadcast
```

---

## Hands-On Exercise

Proceed directly to [Lab W3-07: Anvil State Manipulation & RPC Security Assessment](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) to practice live Anvil RPC manipulation, method-level exposure testing, reverse-proxy allowlisting, and encrypted keystore management.

---

## Further Reading & References

- Foundry Book: Anvil Reference & Keystores — [https://book.getfoundry.sh/anvil/](https://book.getfoundry.sh/anvil/)
- Go-Ethereum (Geth) JSON-RPC Security & Engine API — [https://geth.ethereum.org/docs/interacting-with-geth/rpc](https://geth.ethereum.org/docs/interacting-with-geth/rpc)
- Ethereum Execution APIs Specification — [https://ethereum.github.io/execution-apis/api-documentation/](https://ethereum.github.io/execution-apis/api-documentation/)
- Safe (Gnosis Safe) Smart Account Security — [https://docs.safe.global/](https://docs.safe.global/)
