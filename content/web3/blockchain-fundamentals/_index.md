---
title: "Blockchain Fundamentals"
linkTitle: "01. Blockchain Fundamentals"
weight: 10
description: "Consensus mechanisms (PoW, PoS, PoA), blockchain cryptography (ECDSA, BLS, zk-SNARKs, Merkle trees), and P2P network/RPC security assumptions."
category: "Web3 Security"
tags:
  - "web3"
  - "blockchain"
  - "consensus"
  - "cryptography"
  - "p2p"
---

## Overview

Smart contract and DeFi vulnerabilities do not exist in isolation—they execute on top of a distributed state machine governed by consensus rules, cryptographic primitives, and peer-to-peer networking. A security researcher who does not understand block finality, reorg probabilities, signature malleability, Merkle inclusion proofs, or mempool propagation will miss critical protocol assumptions.

This study area establishes the architectural, cryptographic, and networking foundations required to reason rigorously about blockchain security models.

---

## Learning Objectives

By completing Study Area 01, you will be able to:

1. Compare the security assumptions, validator architectures, finality guarantees, and attack surfaces of **Proof of Work (PoW)**, **Proof of Stake (PoS)**, and **Proof of Authority (PoA)**.
2. Explain how **ECDSA**, **BLS signatures**, **zk-SNARKs**, cryptographic hashes, and **Merkle trees** enforce transaction integrity, state commitments, and succinct verification.
3. Analyze **peer-to-peer (P2P)** network roles (full nodes, light clients, validators), mempool transaction lifecycle, node discovery, and **JSON-RPC** communication surfaces.
4. Perform hands-on signature recovery, Merkle proof verification, and local Ethereum RPC inspection using Foundry's `cast` and `anvil`.

---

## Prerequisites

- Working familiarity with asymmetric cryptography (public/private keys, hashing) and TCP/IP networking.
- Basic command-line comfort (Linux shell, `curl`, `jq`).
- Local [Foundry (`cast`, `anvil`)](/web3/tooling-infrastructure/01-development-and-auditing-tools/) installed for Lab W3-01.

---

## Study Area Architecture

```mermaid
flowchart LR
    P2P["Network & P2P Layer<br/>Discovery · Gossip · Mempool · RPC"]
    CON["Consensus Layer<br/>PoW · PoS · PoA · Finality & Reorgs"]
    CRY["Cryptographic Layer<br/>ECDSA · BLS · zk-SNARKs · Merkle Trees"]
    EVM["Execution Layer<br/>State Transitions & Smart Contracts"]

    P2P --> CON
    CRY --> CON
    CON --> EVM
    CRY --> EVM
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Consensus Mechanisms](/web3/blockchain-fundamentals/01-consensus-mechanisms/) | PoW, PoS, PoA, validator duties, finality, reorgs, and consensus attack vectors | Tutorial |
| **02** | [Blockchain Cryptography](/web3/blockchain-fundamentals/02-blockchain-cryptography/) | Hash functions, ECDSA (`secp256k1`), BLS12-381 aggregation, zk-SNARKs, and Merkle proofs | Tutorial |
| **03** | [Network Topology & P2P Security](/web3/blockchain-fundamentals/03-network-topology-and-p2p/) | Full nodes, light clients, validators, mempool, Kademlia discovery, RPC, and network attacks | Tutorial |
| **Lab** | [Lab W3-01: ECDSA, Merkle Proofs & Local RPC Inspection](/web3/blockchain-fundamentals/lab-01-ecdsa-merkle-and-rpc-inspection/) | Hands-on cryptographic signing/recovery, Solidity Merkle verifier testing, and Anvil JSON-RPC analysis | Hands-On Lab |

---

## Further Reading

- Ethereum.org Developer Documentation — [https://ethereum.org/en/developers/docs/](https://ethereum.org/en/developers/docs/)
- Mastering Ethereum (Antonopoulos & Wood) — [https://github.com/ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
- Upgrading Ethereum (Ben Edgington — PoS & Consensus Spec) — [https://eth2book.info/](https://eth2book.info/)
