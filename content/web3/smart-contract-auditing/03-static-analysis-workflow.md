---
title: "Static Analysis Workflow for Smart Contracts"
linkTitle: "03. Static Analysis"
weight: 30
description: "Smart contract static analysis concepts and repeatable triage workflows using Slither, Mythril, and Foundry compiler diagnostics, including false-positive elimination and manual validation."
category: "Web3 Security"
tags:
  - "web3"
  - "static-analysis"
  - "slither"
  - "mythril"
  - "foundry"
  - "auditing"
---

## Overview

Static analysis inspects smart contract source code or compiled bytecode **without executing transactions on a live network**, identifying structural anti-patterns, tainted data flows, unreachable branches, and known bug classes in seconds. Used properly at the beginning of an audit, static analyzers eliminate mechanical blind spots and produce architectural maps (inheritance graphs, call graphs, human summaries) that accelerate deep manual review.

Static analysis **never replaces manual auditing**: it cannot infer novel protocol economics, business-logic invariants, or multi-protocol DeFi composability risks.

---

## Learning Objectives

- Explain how **AST parsing**, **Control Flow Graphs (CFG)**, **SSA/SlithIR**, and **symbolic execution** power static and hybrid analyzers.
- Install and run **Slither**, **Mythril**, and **Foundry** diagnostic checks on a Solidity codebase.
- Triage automated findings systematically, separate **true positives** from **false positives**, and confirm exploitability through manual validation and Foundry PoC tests.

---

## Prerequisites

- Completion of [02. Smart Contract Vulnerability Taxonomy](/web3/smart-contract-auditing/02-vulnerability-taxonomy/).
- Local Python 3 (`pip` / `pipx` / `venv`) and Foundry (`forge`) installation.

---

## 1. Static Analysis Concepts

| Analysis Technique | Primary Tool | How It Works | Strengths & Limitations |
| :--- | :--- | :--- | :--- |
| **AST + IR Dataflow (SlithIR / SSA)** | **Slither** | Compiles via `solc`, converts AST into Static Single Assignment intermediate representation (`SlithIR`), runs taint/control-flow detectors | Very fast (seconds); great for reentrancy patterns, shadowing, unchecked calls, printer diagrams; higher false-positive rate on complex invariants |
| **Symbolic Execution + SMT Solving** | **Mythril** | Explores EVM bytecode execution paths symbolically using Z3 SMT solver to find reachable states violating assertions or leaking ETH | Finds multi-transaction bytecode paths without source; slow on complex contracts ("path explosion"); requires timeout tuning |
| **Compiler Warnings & Layout Inspection** | **Foundry (`forge`)** | Uses `solc` diagnostics, storage-layout dumps, and ABI/method-identifier inspection | Zero extra setup; catches unused variables, shadowing, storage drift across upgrades |

---

## 2. Tool Installation (Local-First)

```bash
# Install Slither in an isolated virtual environment (recommended)
python3 -m venv ~/.venvs/web3-sec
source ~/.venvs/web3-sec/bin/activate
pip install --upgrade pip slither-analyzer solc-select

# Optional: manage multiple solc versions with solc-select
solc-select install 0.8.24 && solc-select use 0.8.24

# Install Mythril (separate venv recommended due to pinned dependencies)
python3 -m venv ~/.venvs/mythril
~/.venvs/mythril/bin/pip install mythril
# Or run Mythril reproducibly via container:
# docker pull mythril/myth
```

For Foundry installation and full tool configuration, see [Development & Auditing Tools](/web3/tooling-infrastructure/01-development-and-auditing-tools/).

---

## 3. Repeatable Static Analysis Workflow

```mermaid
flowchart LR
    A["1. Clean Build<br/>forge build --sizes"] --> B["2. Architecture Maps<br/>slither --print human-summary<br/>inheritance · call-graph"]
    B --> C["3. Detector Sweep<br/>Slither High/Med<br/>Mythril Targeted Run"]
    C --> D["4. Triage & Filter<br/>Exclude Tests/Libs<br/>Classify FP vs TP"]
    D --> E["5. Manual Proof<br/>Trace Reachability<br/>Write Foundry PoC"]
```

### Step A — Foundry Baseline & Compiler Diagnostics

```bash
# Verify clean compilation, bytecode sizes (EIP-170 24,576-byte limit), and compiler warnings
forge build --sizes

# Dump storage layout for upgradeability / proxy collision checks
forge inspect src/Vault.sol:Vault storage-layout --pretty

# Inspect public/external entrypoints (attack surface map)
forge inspect src/Vault.sol:Vault method-identifiers
```

### Step B — Slither Architectural Printers & Detectors

Always run Slither **printers** first to understand the codebase before reading detector noise:

```bash
# High-level contract overview (complexity, ERC conformance, critical features)
slither . --print human-summary

# Function-level visibility, modifiers, and state reads/writes matrix
slither . --print contract-summary

# Run security detectors excluding test/lib/script noise and save JSON report
slither . \
  --filter-paths "lib/|test/|script/" \
  --exclude-informational \
  --exclude-optimization \
  --json slither-report.json
```

### Step C — Targeted Mythril Symbolic Analysis

Run Mythril selectively on high-risk contracts (vaults, bridges, signature verifiers) with explicit transaction depth and execution timeouts to control path explosion:

```bash
# Analyze a specific contract up to 3 transactions deep with a 180-second timeout
myth analyze src/VulnerableVault.sol \
  --solc-json mythril-remappings.json \
  --max-depth 22 \
  -t 3 \
  --execution-timeout 180
```

---

## 4. Interpreting Findings & Eliminating False Positives

Automated tools report **potential indicators**, not confirmed vulnerabilities. Every finding must pass a four-step manual validation gate before entering an audit report:

| Slither / Mythril Finding | Common False Positive Cause | Manual Validation Check |
| :--- | :--- | :--- |
| **`reentrancy-eth` / `reentrancy-no-eth`** | External call targets a trusted, immutable contract (e.g., WETH or protocol-owned non-callback ERC-20) or function is protected by a custom modifier Slither didn't recognize | Trace whether the callee address is user-controllable or implements hooks (ERC-777/721/1155/ETH receiver) and whether state can be read/mutated mid-call |
| **`arbitrary-send-eth`** | Function is protected by a role check or `msg.sender` is restricted to a vetted governance timelock | Confirm who can invoke the path and whether caller-supplied recipients can drain other users' funds |
| **`timestamp` (weak PRNG / dependence)** | `block.timestamp` used for multi-day vesting, timelocks, or TWAP windows (safe against ~12s drift) | Flag only if a ~12–15 second manipulation grants financial advantage (e.g., sub-minute auctions or modulo randomness) |
| **`unchecked-transfer`** | Wrapper contract checks balance-before/balance-after or uses a known standard token | Verify exact token behavior on target chain (e.g., USDT, BNB, fee-on-transfer tokens) |
| **`divide-before-multiply`** | Precision loss is strictly bounded to 1 wei and favors the protocol rather than the caller | Calculate worst-case rounding delta with extreme inputs (`1 wei`, `type(uint128).max`) via Foundry fuzz test |

### Manual Validation Rule of Thumb

Never report an unverified tool warning verbatim. A validated finding always documents:
1. **Reachable Entrypoint:** Exact external/public path and required caller privileges.
2. **Preconditions:** Realistic on-chain state required to trigger the bug.
3. **Executable PoC:** A minimal Foundry test demonstrating concrete state corruption or value extraction.

---

## Hands-On Exercise

1. Run `forge inspect <Contract> storage-layout --pretty` and `forge inspect <Contract> method-identifiers` against the vulnerable vault contract in [Lab W3-02](/web3/smart-contract-auditing/lab-02-reentrancy-and-access-control-audit/).
2. If Slither is installed in your local environment, execute `slither . --filter-paths "lib/|test/"` on the Lab W3-02 project and compare Slither's detected findings (`reentrancy-eth`, `tx-origin` / access control) against your manual code audit.
3. Record one intentional false positive (if any) and document why it is non-exploitable.

---

## Further Reading & References

- Slither Detector Documentation — [https://github.com/crytic/slither/wiki/Detector-Documentation](https://github.com/crytic/slither/wiki/Detector-Documentation)
- Mythril Documentation (Consensys Diligence) — [https://mythril-classic.readthedocs.io/](https://mythril-classic.readthedocs.io/)
- Foundry `forge inspect` Reference — [https://book.getfoundry.sh/reference/forge/forge-inspect](https://book.getfoundry.sh/reference/forge/forge-inspect)
- Trail of Bits: How to Use Slither Effectively — [https://github.com/crytic/slither](https://github.com/crytic/slither)
