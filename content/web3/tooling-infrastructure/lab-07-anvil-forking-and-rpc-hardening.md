---
title: "Lab W3-07: Local Anvil State Manipulation & RPC Security Hardening"
linkTitle: "Lab W3-07: Anvil & RPC Hardening"
weight: 90
description: "Hands-on infrastructure lab: operate local Anvil nodes, test snapshot/revert and state-override RPCs, audit exposed JSON-RPC methods, and configure Nginx method-allowlist hardening and encrypted keystores."
category: "Web3 Security"
tags:
  - "web3"
  - "lab"
  - "anvil"
  - "rpc-security"
  - "infrastructure"
  - "key-management"
---

## 1. Lab ID and Title

- **Lab ID:** `W3-07`
- **Title:** Local Anvil State Manipulation & RPC Security Hardening
- **Study Area:** [05. Tooling & Infrastructure](/web3/tooling-infrastructure/)

## 2. Difficulty

Beginner → Intermediate

## 3. Estimated Duration

45–60 minutes

## 4. Learning Objectives

1. Launch and manage a local **Anvil** node bound strictly to `127.0.0.1`.
2. Execute state-manipulation and chain-control RPC calls (`evm_snapshot`, `evm_revert`, `anvil_setBalance`, `evm_increaseTime`) to understand why administrative RPC namespaces must never be exposed publicly.
3. Design an **Nginx reverse-proxy RPC filter** enforcing TLS, Bearer authentication, rate limiting, and method allowlisting.
4. Create and inspect an encrypted EIP-2335 Foundry keystore (`cast wallet import`) instead of storing plaintext private keys.

## 5. Prerequisites

- Read [03. Blockchain Infrastructure, Anvil, RPC Security & Key Management](/web3/tooling-infrastructure/03-rpc-nodes-anvil-and-key-security/).
- Local Foundry (`anvil`, `cast`) and `curl`.

## 6. Lab Environment

- **Toolchain:** Foundry (`anvil`, `cast` v1.10.1), `curl`, Linux socket tools (`ss`).
- **Network:** Strictly localhost (`127.0.0.1:18545`). No external RPC or API key required.
- **Target Scope:** Local ephemeral Anvil instance.

## 7. Scenario

Your engineering team operates internal Ethereum RPC nodes for dApp backends and automated monitoring bots. Before deploying a staging node, you are tasked with demonstrating the impact of unauthenticated privileged RPC methods on a local Anvil sandbox and drafting the hardened reverse-proxy and key-management baseline.

## 8. Technical Background

- Ethereum JSON-RPC 2.0 dispatches every method over a single HTTP endpoint (`POST /`) using the `"method"` JSON key. Standard URL-path firewalls cannot distinguish safe `eth_blockNumber` calls from catastrophic `admin_addPeer`, `debug_traceBlockByNumber`, or `anvil_setBalance` calls—inspection of the JSON body or strict node-level `--http.api` namespace restriction is mandatory.

## 9. Step-by-Step Instructions

### Step 1: Launch Local Anvil Strictly on Loopback

```bash
anvil --host 127.0.0.1 --port 18545 --chain-id 31337
```

### Step 2: Verify Loopback Binding & Query Baseline RPC State

In a second terminal:

```bash
# Confirm Anvil is bound ONLY to 127.0.0.1 (not 0.0.0.0)
ss -tlnp | grep 18545

# Query client version, chain ID, and current block number
curl -s -X POST http://127.0.0.1:18545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"web3_clientVersion","params":[],"id":1}'
echo ""
cast chain-id --rpc-url http://127.0.0.1:18545
cast block-number --rpc-url http://127.0.0.1:18545
```

### Step 3: Exercise Privileged State-Control RPC Methods & Roll Back

```bash
# 1. Take a chain state snapshot
SNAP=$(cast rpc evm_snapshot --rpc-url http://127.0.0.1:18545 | tr -d '"')
echo "Snapshot ID: $SNAP"

# 2. Arbitrarily mint 100 ETH to an empty address via anvil_setBalance
cast rpc anvil_setBalance \
  0x1111111111111111111111111111111111111111 \
  0x56bc75e2d63100000 \
  --rpc-url http://127.0.0.1:18545

cast balance 0x1111111111111111111111111111111111111111 --ether --rpc-url http://127.0.0.1:18545

# 3. Revert snapshot and confirm clean state restoration
cast rpc evm_revert "$SNAP" --rpc-url http://127.0.0.1:18545
cast balance 0x1111111111111111111111111111111111111111 --ether --rpc-url http://127.0.0.1:18545
```

### Step 4: Create an Encrypted Keystore for Local Scripts

```bash
# Generate a fresh local-only test keypair and store it encrypted (never use default keys on live nets)
cast wallet new
# Optional: import an ephemeral dev key interactively with a passphrase
# cast wallet import orchid-lab-dev --interactive
# cast wallet list
```

## 10. Practical Tasks

1. Test `evm_increaseTime 3600` + `evm_mine` on local Anvil and verify via `cast block latest --field timestamp` that block time jumped forward by 3600 seconds.
2. Review the hardened Nginx configuration below and explain what happens if an unauthorized client sends `debug_traceTransaction` or omits the `Authorization` header.
3. Document an RPC exposure checklist for auditing a production Geth/Reth execution node (listening interface, `--http.api`, `--http.vhosts`, `--ws.origins`, `--rpc.gascap`, Engine API JWT file permissions `0600`).

## 11. Expected Output

Observed output from executing Steps 2–3 locally against Anvil v1.10.1:

```text
{"jsonrpc":"2.0","id":1,"result":"anvil/v1.10.1"}
31337
0
Snapshot: 0x0
100.000000000000000000
0.000000000000000000
```

## 12. Analysis Questions

1. Why is binding an execution node to `--http.addr 0.0.0.0 --http.vhosts "*"` dangerous even on a developer workstation connected to office or public Wi-Fi?
2. How does a JSON-RPC **batch amplification attack** bypass naive HTTP request-per-second rate limiting?
3. Why should the Ethereum Consensus-to-Execution **Engine API** (`127.0.0.1:8551`) never share the same reverse proxy or port as public JSON-RPC?

## 13. Remediation

### Node-Level Hardening (Geth Example)
```bash
geth \
  --http --http.addr 127.0.0.1 --http.port 8545 \
  --http.api eth,net,web3 \
  --http.vhosts "rpc.internal.example" \
  --rpc.gascap 25000000 \
  --rpc.txfeecap 1 \
  --authrpc.addr 127.0.0.1 --authrpc.port 8551 --authrpc.jwtsecret /etc/ethereum/jwt.hex
```

### Reverse-Proxy Rate Limiting & Auth Baseline (Nginx Conceptual Pattern)
```nginx
limit_req_zone $binary_remote_addr zone=rpc_limit:10m rate=10r/s;

server {
    listen 443 ssl;
    server_name rpc.internal.example;

    location / {
        # Enforce pre-shared Bearer token or mTLS in production
        if ($http_authorization != "Bearer REPLACE_WITH_HIGH_ENTROPY_SECRET") {
            return 401;
        }
        limit_req zone=rpc_limit burst=20 nodelay;
        client_max_body_size 128k; # Mitigates giant JSON-RPC batch payloads
        proxy_pass http://127.0.0.1:8545;
    }
}
```
*(In production, pair Nginx with an RPC proxy/gateway such as **eRPC** or **Envoy Lua/Wasm filter** to inspect JSON-RPC `"method"` fields and enforce strict method allowlists and `eth_getLogs` block-range caps.)*

## 14. References

- Foundry Anvil Reference — [https://book.getfoundry.sh/anvil/](https://book.getfoundry.sh/anvil/)
- Geth RPC Server Configuration — [https://geth.ethereum.org/docs/interacting-with-geth/rpc](https://geth.ethereum.org/docs/interacting-with-geth/rpc)
- Ethereum Engine API Authentication Spec — [https://github.com/ethereum/execution-apis/blob/main/src/engine/authentication.md](https://github.com/ethereum/execution-apis/blob/main/src/engine/authentication.md)
