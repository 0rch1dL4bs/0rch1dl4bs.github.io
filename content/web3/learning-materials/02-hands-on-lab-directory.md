---
title: "Hands-On Lab Directory & Local Testnet Deployment Guide"
linkTitle: "02. Lab Directory & Testnets"
weight: 20
description: "Complete index of all eight OrchidLabs Web3 hands-on laboratories (W3-01 to W3-08) plus a local-first Anvil testnet and Foundry fork deployment playbook."
category: "Web3 Security"
tags:
  - "web3"
  - "labs"
  - "anvil"
  - "foundry"
  - "local-testnet"
  - "forking"
---

## Overview

Hands-on experimentation accounts for **70–80%** of the OrchidLabs Web3 Security curriculum. This directory indexes every laboratory across all six Study Areas and provides a single, reusable **local testnet and fork deployment guide** so you can spin up isolated Foundry and Anvil sandboxes cleanly without external subscriptions or third-party risk.

---

## 1. Master Hands-On Lab Directory

| Lab ID | Lab Title | Study Area | Difficulty | Duration | Primary Tools |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **W3-01** | [ECDSA Verification, Merkle Proofs & Local RPC Inspection](/web3/blockchain-fundamentals/lab-01-ecdsa-merkle-and-rpc-inspection/) | 01. Blockchain Fundamentals | Beginner → Interm. | 45–60 min | `forge`, `cast`, `anvil` |
| **W3-02** | [Auditing Reentrancy & Access Control in an ETH Vault](/web3/smart-contract-auditing/lab-02-reentrancy-and-access-control-audit/) | 02. Smart Contract Auditing | Intermediate | 60 min | `forge`, optional `slither` |
| **W3-03** | [Proxy Storage Collision & Foundry Invariant Fuzzing](/web3/smart-contract-auditing/lab-03-delegatecall-storage-collision-and-invariant-fuzzing/) | 02. Smart Contract Auditing | Interm. → Advanced | 60–75 min | `forge` (invariant fuzzer) |
| **W3-04** | [Flash Loan Spot Oracle Manipulation & TWAP Remediation](/web3/defi-security/lab-04-flash-loan-spot-oracle-manipulation/) | 03. DeFi Security | Interm. → Advanced | 60–75 min | `forge` (mock AMM/Lender) |
| **W3-05** | [Read-Only Reentrancy Across Composable DeFi Protocols](/web3/defi-security/lab-05-read-only-reentrancy-in-defi-vaults/) | 03. DeFi Security | Advanced | 60 min | `forge` |
| **W3-06** | [On-Chain Exploit Tracing & Sandwich MEV Detection](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/) | 04. Blockchain Forensics | Intermediate | 60 min | `forge`, `cast`, `anvil` |
| **W3-07** | [Local Anvil State Manipulation & RPC Security Hardening](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) | 05. Tooling & Infrastructure | Beginner → Interm. | 45–60 min | `anvil`, `cast`, `curl`, Nginx |
| **W3-08** | [Cross-Chain Bridge Signature Replay & EIP-712 Hardening](/web3/cross-chain-l2-security/lab-08-bridge-signature-replay-and-verification/) | 06. Cross-Chain & L2 Security | Interm. → Advanced | 60 min | `forge` (`vm.chainId`) |

---

## 2. Reusable Local Testnet Deployment Playbook (100% Offline)

Use this standard blueprint to initialize a clean local Foundry + Anvil workspace for any OrchidLabs lab or custom auditing engagement:

### Step A: Scaffold & Pin Compiler Settings
```bash
mkdir -p ~/web3-labs/sandbox && cd ~/web3-labs/sandbox
forge init --no-git --force .
```

Edit `foundry.toml` to keep `ffi = false` (safety default) and explicit compiler settings:
```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
optimizer = true
optimizer_runs = 200
ffi = false

[fuzz]
runs = 512

[invariant]
runs = 256
depth = 32
```

### Step B: Start Local Anvil Node & Deploy via `forge script`
```bash
# Terminal 1: Start deterministic localhost-only node
anvil --host 127.0.0.1 --port 8545 --chain-id 31337 --block-time 1

# Terminal 2: Deploy a contract locally using Anvil default test key #0 (LOCAL ONLY!)
forge create src/Counter.sol:Counter \
  --rpc-url http://127.0.0.1:8545 \
  --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80 \
  --broadcast
```

---

## 3. Isolated Local Forking Guide (Optional Historical Reproduction)

When reproducing public historical post-mortems or testing integrations against authorized public contracts, **always fork locally at a pinned historical block number** so zero real transactions touch live networks:

```bash
# Option A: Standalone local Anvil fork pinned to a specific block
anvil \
  --host 127.0.0.1 \
  --port 8545 \
  --fork-url "$ARCHIVE_RPC_URL" \
  --fork-block-number 19000000

# Option B: Direct Foundry test fork (pinned for deterministic caching)
forge test --fork-url "$ARCHIVE_RPC_URL" --fork-block-number 19000000 -vvvv
```

### Fork Safety & Hygiene Rules
1. **Pin `--fork-block-number`:** Prevents non-deterministic state drift and lets Foundry cache fetched RPC state locally in `~/.foundry/cache/rpc/`.
2. **Never Broadcast Real Transactions During Research:** Keep `forge test` local; never pass `--broadcast` against a mainnet RPC during exploit analysis.
3. **Never Paste Sensitive Audit Code into Public APIs:** Use local mock tokens/pools whenever auditing private codebases.

---

## 4. Additional Practice Platforms

Once you finish Labs W3-01 through W3-08, expand your skills with community wargames referenced in [CTF: Blockchain & Smart Contract Security](/ctf/blockchain/):
- **Ethernaut (OpenZeppelin)** — [https://ethernaut.openzeppelin.com/](https://ethernaut.openzeppelin.com/)
- **Damn Vulnerable DeFi (Foundry Edition)** — [https://www.damnvulnerabledefi.xyz/](https://www.damnvulnerabledefi.xyz/)
- **Capture The Ether** — [https://capturetheether.com/](https://capturetheether.com/)
