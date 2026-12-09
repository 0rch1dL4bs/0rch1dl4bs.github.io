---
title: "Smart Contract Auditing"
linkTitle: "02. Smart Contract Auditing"
weight: 20
description: "EVM internals, Solidity and Vyper security, a 13-class vulnerability taxonomy, static analysis (Slither, Mythril, Foundry), fuzzing (Echidna, Foundry), and formal verification."
category: "Web3 Security"
tags:
  - "web3"
  - "auditing"
  - "solidity"
  - "vyper"
  - "fuzzing"
  - "static-analysis"
---

## Overview

Smart contract auditing is the systematic adversarial review of immutable on-chain code to identify logic flaws, state-machine violations, cryptographic mistakes, and economic edge cases prior to deployment. Because deployed bytecode executes in an adversarial, permissionless environment, effective auditors combine **deep EVM mental models**, **manual line-by-line review**, **automated static analysis**, **stateful invariant fuzzing**, and **formal verification**.

This study area builds a complete, repeatable smart contract auditing methodology from first principles.

---

## Learning Objectives

By completing Study Area 02, you will be able to:

1. Trace EVM execution across stack, memory, calldata, and 32-byte storage slots, including ABI encoding, function selectors, and contract creation semantics in **Solidity** and **Vyper**.
2. Diagnose and remediate 13 foundational smart contract vulnerability classes, from reentrancy and access control to delegatecall storage collisions and proxy initialization bugs.
3. Integrate **Slither**, **Mythril**, and **Foundry** compiler/linting diagnostics into a structured static analysis workflow while triaging false positives manually.
4. Design unit tests, stateless fuzz tests, and stateful invariant campaigns in **Foundry** and **Echidna**, and articulate the role and limits of **formal verification**.

---

## Prerequisites

- Completion of [Study Area 01: Blockchain Fundamentals](/web3/blockchain-fundamentals/) or equivalent understanding of transactions, accounts, and cryptographic signatures.
- Basic programming experience (TypeScript, Python, Rust, C/C++, or Solidity).
- Working local Foundry installation (`forge`, `anvil`, `cast`).

---

## Repeatable Auditing Workflow

```mermaid
flowchart LR
    S1["1. Scope & Threat Model<br/>Architecture · Trust Boundaries · Invariants"]
    S2["2. Automated Triage<br/>Slither · Mythril · Compiler Warnings"]
    S3["3. Manual Code Review<br/>Storage · Access · Call Graphs · Math"]
    S4["4. Dynamic Verification<br/>Foundry Fuzz · Invariants · Echidna"]
    S5["5. PoC & Remediation<br/>Exploit Test · Patch · Regression Suite"]

    S1 --> S2 --> S3 --> S4 --> S5
```

---

## Curriculum Modules & Labs

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [EVM Internals, Solidity & Vyper Security](/web3/smart-contract-auditing/01-evm-solidity-and-vyper/) | EVM execution model, storage vs memory, tx lifecycle, deployment, ABI/selectors, Solidity & Vyper auditing fundamentals | Tutorial |
| **02** | [Smart Contract Vulnerability Taxonomy](/web3/smart-contract-auditing/02-vulnerability-taxonomy/) | Detailed mechanics, vulnerable code, and mitigations for 13 major vulnerability classes | Tutorial |
| **03** | [Static Analysis Workflow](/web3/smart-contract-auditing/03-static-analysis-workflow/) | Slither, Mythril, and Foundry analysis pipelines, triage methodology, and false-positive elimination | Tutorial |
| **04** | [Fuzz Testing & Formal Verification](/web3/smart-contract-auditing/04-fuzz-testing-and-formal-verification/) | Unit, property, and invariant testing (Foundry & Echidna) plus symbolic execution and formal specifications | Tutorial |
| **Lab 02** | [Lab W3-02: Reentrancy & Access Control Audit](/web3/smart-contract-auditing/lab-02-reentrancy-and-access-control-audit/) | Audit a vulnerable ETH vault, build Foundry exploit PoCs, and verify CEI + role-guard patches | Hands-On Lab |
| **Lab 03** | [Lab W3-03: Proxy Storage Collision & Invariant Fuzzing](/web3/smart-contract-auditing/lab-03-delegatecall-storage-collision-and-invariant-fuzzing/) | Exploit a `delegatecall` proxy storage collision and write a Foundry stateful invariant campaign | Hands-On Lab |

---

## Further Reading

- Solidity Security Considerations — [https://docs.soliditylang.org/en/latest/security-considerations.html](https://docs.soliditylang.org/en/latest/security-considerations.html)
- OWASP Smart Contract Security Top 10 & Verification Standard — [https://scs.owasp.org/](https://scs.owasp.org/)
- Consensys Smart Contract Security Best Practices — [https://consensysdiligence.github.io/smart-contract-best-practices/](https://consensysdiligence.github.io/smart-contract-best-practices/)
- Trail of Bits Building Secure Contracts — [https://github.com/crytic/building-secure-contracts](https://github.com/crytic/building-secure-contracts)
