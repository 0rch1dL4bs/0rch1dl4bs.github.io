---
title: "Tooling & Infrastructure"
linkTitle: "05. Tooling & Infrastructure"
weight: 50
description: "Local-first Web3 security engineering stack: Foundry, Hardhat, Brownie, Slither, Mythril, Tenderly, Phalcon, Blockscout, Anvil, JSON-RPC/WebSocket security, and private key management."
category: "Web3 Security"
tags:
  - "web3"
  - "foundry"
  - "hardhat"
  - "slither"
  - "anvil"
  - "rpc-security"
---

## Overview

A disciplined Web3 security engineer relies on reproducible, local-first tooling rather than ad-hoc scripts or opaque third-party services. Equally important, blockchain infrastructure itself—RPC endpoints, validator/archive nodes, WebSocket feeds, CI deployment keys, and multisig signers—constitutes a high-value attack surface that frequently causes critical compromises even when smart contracts are bug-free.

This study area provides structured, operational tutorials for core development, auditing, transaction-analysis, and node-infrastructure tools. Every tool guide follows a consistent eight-part engineering blueprint: **Purpose, Architecture, Installation, Configuration, Basic Usage, Security Considerations, Practical Exercise, and Expected Results**.

---

## Learning Objectives

By completing Study Area 05, you will be able to:

1. Configure and operate local-first auditing and testing toolchains using **Foundry**, **Hardhat**, **Brownie** (legacy maintenance context), **Slither**, and **Mythril**.
2. Inspect live and historical execution traces using **Tenderly**, **Phalcon**, and open-source **Blockscout** explorers.
3. Deploy and manipulate local Ethereum nodes with **Anvil**, interact over **JSON-RPC** and **WebSocket RPC**, and harden RPC endpoints against unauthorized access, method abuse, and DoS.
4. Apply defense-in-depth **private key management** practices (hardware signers, encrypted keystores, environment isolation, and multisig governance).

---

## Prerequisites

- Linux/macOS terminal familiarity, Git, Node.js (for Hardhat), and Python 3 (for Slither/Mythril/Web3.py).
- Basic understanding of HTTP/JSON APIs and WebSockets.

---

## Local-First Web3 Security Stack

```mermaid
flowchart TB
    DEV["Dev & Test Frameworks<br/>Foundry · Hardhat · Brownie"]
    ANA["Static & Symbolic Analysis<br/>Slither · Mythril · Echidna"]
    MON["Trace & Explorer Tools<br/>Blockscout · Phalcon · Tenderly"]
    INF["Local & Node Infrastructure<br/>Anvil · JSON-RPC / WS · Encrypted Keystores"]

    DEV --> INF
    ANA --> DEV
    MON --> INF
```

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Development & Auditing Tools](/web3/tooling-infrastructure/01-development-and-auditing-tools/) | Structured 8-part tutorials for Foundry, Hardhat, Brownie, Slither, and Mythril | Tutorial |
| **02** | [Analysis & Monitoring Platforms](/web3/tooling-infrastructure/02-analysis-and-monitoring-tools/) | Structured 8-part tutorials for Tenderly, Phalcon, and self-hosted/public Blockscout | Tutorial |
| **03** | [Blockchain Infrastructure, Anvil & RPC Security](/web3/tooling-infrastructure/03-rpc-nodes-anvil-and-key-security/) | Local nodes, Anvil, JSON-RPC/WS, authentication, rate limiting, node exposure, and key management | Tutorial |
| **Lab 07** | [Lab W3-07: Anvil State Manipulation & RPC Security Assessment](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) | Launch Anvil, test dangerous RPC namespaces, apply reverse-proxy hardening, and manage encrypted keystores | Hands-On Lab |

---

## Further Reading

- The Foundry Book — [https://book.getfoundry.sh/](https://book.getfoundry.sh/)
- Hardhat Documentation — [https://hardhat.org/docs](https://hardhat.org/docs)
- Blockscout Documentation — [https://docs.blockscout.com/](https://docs.blockscout.com/)
- Ethereum Execution APIs (JSON-RPC) — [https://ethereum.github.io/execution-apis/api-documentation/](https://ethereum.github.io/execution-apis/api-documentation/)
