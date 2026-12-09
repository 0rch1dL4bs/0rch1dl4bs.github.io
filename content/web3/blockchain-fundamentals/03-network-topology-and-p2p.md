---
title: "Network Topology, Mempool & P2P Security"
linkTitle: "03. Network Topology & P2P"
weight: 30
description: "Ethereum P2P architecture, full nodes, light clients, validators, mempool propagation, Kademlia discovery, JSON-RPC communication, and network-layer attack surfaces."
category: "Web3 Security"
tags:
  - "web3"
  - "p2p"
  - "mempool"
  - "rpc"
  - "eclipse-attack"
  - "networking"
---

## Overview

A blockchain's consensus guarantees rely directly on a healthy, well-connected peer-to-peer (P2P) overlay network. If an adversary can isolate a node from honest peers, saturate its transaction pool, hijack BGP routes, or abuse an exposed JSON-RPC interface, the victim can be misled about canonical state or drained of funds without ever breaking a cryptographic primitive.

---

## Learning Objectives

- Differentiate **full nodes**, **archive nodes**, **light clients**, and **validator nodes** by trust assumptions and storage/verification scope.
- Trace how transactions propagate from wallets through **JSON-RPC** into the **public mempool** (or private orderflow relays) and finally into blocks.
- Explain **node discovery** (`discv4`/`discv5` Kademlia DHT) and P2P gossip protocols (`devp2p` / `libp2p`).
- Identify and mitigate **network-level attack surfaces**: Eclipse attacks, Sybil flooding, BGP hijacking, mempool DoS, and unauthenticated RPC exposure.

---

## Prerequisites

- TCP/UDP networking fundamentals (NAT, ports, TLS, routing) — see [Networking Fundamentals](/networking/01-fundamentals/).
- Completion of [01. Consensus Mechanisms](/web3/blockchain-fundamentals/01-consensus-mechanisms/).

---

## Peer-to-Peer Topology & Node Roles

```mermaid
flowchart LR
    WAL["Wallet / dApp Client"]
    RPC["RPC Gateway / Reverse Proxy<br/>TLS · Auth · Rate Limit"]
    FN["Full Execution + Consensus Node<br/>Validates All Blocks & State"]
    LC["Light Client<br/>Headers + Sync Committee + Proofs"]
    VAL["Validator Node<br/>Private Keys · Sentry Peers"]
    P2P(("P2P Gossip Mesh<br/>devp2p (EL) & libp2p (CL)"))

    WAL -->|"JSON-RPC / WSS"| RPC
    RPC --> FN
    FN <--> P2P
    LC <-->|"Light Client Protocol / Proofs"| FN
    VAL <-->|"Sentry / Peering"| P2P
```

### Node Types & Verification Scope

| Node Type | What It Stores | What It Verifies | Security / Trust Trade-Off |
| :--- | :--- | :--- | :--- |
| **Full Node (Snap/Pruned)** | Recent state trie + block headers/bodies | Independently verifies all consensus rules and EVM state transitions | Highest trust minimization for practical hardware |
| **Archive Node** | Every historical state trie from genesis | Full verification + arbitrary historical `eth_call` / `debug_traceTransaction` | Essential for forensics & mainnet forks; high disk footprint |
| **Light Client (e.g., Helios)** | Block headers + sync committee keys | Verifies execution state on demand via Merkle proofs (`eth_getProof`) against signed beacon headers | Trust-minimized on mobile/browser, depends on honest sync committee majority |
| **Validator Node** | Full EL + CL + BLS validator keys | Proposes blocks & signs attestations | High-value operational target; requires isolation behind firewall/sentry architecture |

---

## Node Discovery & P2P Protocols

Ethereum uses two distinct networking stacks:

1. **Execution Layer (`devp2p` / RLPx):** Nodes locate peers via a UDP-based **Kademlia DHT** (`discv4`, default UDP/TCP `30303`) starting from hardcoded **bootnodes**, then establish encrypted TCP sessions via **RLPx** to exchange block headers, bodies, and pooled transactions (`eth/68`).
2. **Consensus Layer (`libp2p` + `discv5`):** Beacon nodes discover peers using **Ethereum Node Records (ENRs)** over `discv5` (default UDP/TCP `9000`) and disseminate blocks and attestations over topic-scoped **GossipSub** meshes.

---

## Mempool Mechanics & Transaction Lifecycle

When a user broadcasts a transaction via `eth_sendRawTransaction`:

1. **Ingress Validation:** The receiving node checks signature validity, sender nonce, balance sufficiency for `gasLimit * maxFeePerGas + value`, and chain ID (EIP-155).
2. **Local TxPool Admission:** Valid transactions enter the node's local mempool (split into executable *pending* and future-nonce *queued* pools).
3. **P2P Gossip Propagation:** The node announces transaction hashes (`NewPooledTransactionHashes`) to peers, which fetch missing bodies. Because Ethereum's public mempool is unencrypted and permissionless, **every pending transaction is publicly visible** to searchers and adversaries prior to inclusion—driving [MEV, front-running, and sandwich attacks](/web3/blockchain-forensics/03-mev-detection-and-mempool/).
4. **Private Orderflow Alternatives:** Users increasingly route sensitive swaps or rescue transactions through private RPC endpoints (e.g., Flashbots Protect) directly to block builders to avoid public mempool leakage, trading public gossip decentralization for pre-inclusion privacy.

---

## RPC Communication Architecture

Nodes expose state and submission interfaces via **JSON-RPC 2.0** over HTTP(S), WebSockets (WSS), or local Unix IPC sockets:

- **Safe Read/Submit Namespaces:** `eth_*`, `net_*`, `web3_*` (still require rate limiting against expensive `eth_call` / `eth_getLogs` queries).
- **Sensitive Administrative Namespaces:** `admin_*`, `debug_*`, `txpool_*`, `engine_*`, and (on local dev nodes like Anvil) `anvil_*` / `hardhat_*`. Exposing `admin_` or unlocked signing endpoints to the internet has historically resulted in immediate wallet drains and node takeovers.
- See [RPC Nodes, Anvil & Key Security](/web3/tooling-infrastructure/03-rpc-nodes-anvil-and-key-security/) for concrete hardening configurations.

---

## Network-Level Attack Surfaces

### 1. Eclipse Attacks
An attacker monopolizes all incoming and outgoing peer slots of a target node, isolating it from the honest network. Once eclipsed, the victim can be fed a stale or fabricated fork, enabling zero-confirmation double-spends, delayed liquidation/oracle reactions, or withheld fraud proofs on Optimistic Rollups.
- **Mitigations:** Diverse outbound peering across `/16` IP subnets, persistent trusted peers, IP/ENR bucketing in Kademlia routing tables, and multi-provider monitoring.

### 2. Sybil Flooding & Mempool Exhaustion (DoS)
An adversary spins up thousands of cheap peer identities or floods the mempool with low-fee, non-executable, or high-validation-cost transactions to evict legitimate transactions or crash nodes via OOM.
- **Mitigations:** Strict mempool size caps, minimum base-fee / replacement bump thresholds (e.g., 10% priority-fee bump for EIP-1559 replacement), peer scoring (GossipSub score penalties), and per-account pending transaction limits.

### 3. BGP Hijacking & Infrastructure Centralization
Because a substantial fraction of public RPC endpoints and validator nodes run inside a handful of cloud ASNs, BGP route hijacks or regional cloud outages can partition peers or intercept unencrypted traffic.
- **Mitigations:** RPKI/ROA-validated ISPs, multi-region/multi-provider peering, encrypted transports (RLPx / libp2p Noise / TLS 1.3), and redundant validator sentry nodes.

### 4. RPC Spoofing & Malicious Endpoints
A compromised or malicious RPC provider can return falsified `eth_call` results (tricking a dApp UI into showing fake balances or malicious approval targets), censor specific transactions, or log IP-to-address correlations.
- **Mitigations:** Run a local node or trust-minimized light client (Helios) that verifies Merkle proofs (`eth_getProof`) against consensus headers; never trust RPC-provided transaction calldata without verifying details on a hardware wallet screen.

---

## Practical Example: Inspecting Mempool & Peer Info on Local Anvil

```bash
# Check client version, chain ID, and peer count via raw JSON-RPC
curl -s -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"web3_clientVersion","params":[],"id":1}'

# Inspect pending txpool status using cast
cast rpc txpool_status --rpc-url http://127.0.0.1:8545
```

---

## Hands-On Exercise

1. Start `anvil --no-mining` (disables automining so submitted transactions sit in the mempool).
2. Submit a transaction from default account 0 to account 1 with `cast send --async`.
3. Query `cast rpc txpool_content --rpc-url http://127.0.0.1:8545` to observe the pending transaction before block inclusion, then force-mine a block with `cast rpc evm_mine`.
4. Continue to [Lab W3-01](/web3/blockchain-fundamentals/lab-01-ecdsa-merkle-and-rpc-inspection/) and [Lab W3-07](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) for structured RPC inspection and hardening labs.

---

## Further Reading & References

- Ethereum devp2p Specifications — [https://github.com/ethereum/devp2p](https://github.com/ethereum/devp2p)
- Ethereum Consensus P2P Networking Spec — [https://github.com/ethereum/consensus-specs/blob/dev/specs/phase0/p2p-interface.md](https://github.com/ethereum/consensus-specs/blob/dev/specs/phase0/p2p-interface.md)
- Marcus, Y., Heilman, E., & Goldberg, S. (2018), *Low-Resource Eclipse Attacks on Ethereum's Peer-to-Peer Network* — [https://eprint.iacr.org/2018/236](https://eprint.iacr.org/2018/236)
- Ethereum Execution APIs (JSON-RPC) — [https://ethereum.github.io/execution-apis/api-documentation/](https://ethereum.github.io/execution-apis/api-documentation/)
