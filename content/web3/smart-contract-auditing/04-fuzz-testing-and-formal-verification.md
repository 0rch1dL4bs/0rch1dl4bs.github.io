---
title: "Fuzz Testing & Formal Verification"
linkTitle: "04. Fuzzing & Formal Verification"
weight: 40
description: "Smart contract dynamic testing and mathematical assurance: unit testing, property-based fuzzing, stateful invariant campaigns (Foundry & Echidna), symbolic execution, and formal verification."
category: "Web3 Security"
tags:
  - "web3"
  - "fuzzing"
  - "invariant-testing"
  - "echidna"
  - "foundry"
  - "formal-verification"
---

## Overview

Manual audits and static analyzers excel at identifying known bug patterns, but complex DeFi protocols often fail only after an unexpected sequence of 4–6 state transitions with extreme numeric inputs (e.g., `deposit(1 wei)` → direct token donation → `withdraw` → `liquidate`). **Fuzz testing** and **formal verification** systematically search massive input and state spaces to prove—or break—protocol invariants.

---

## Learning Objectives

- Progress systematically from **unit tests** to **stateless property fuzzing** and **stateful invariant campaigns**.
- Write and configure invariant fuzz suites in **Foundry** (with bounded handler contracts) and **Echidna**.
- Reproduce failing call sequences, shrink counterexamples, and convert them into permanent **regression tests**.
- Define **preconditions**, **postconditions**, and **invariants** for **formal verification** and symbolic execution, understanding their mathematical guarantees and practical limits.

---

## Prerequisites

- Completion of [03. Static Analysis Workflow](/web3/smart-contract-auditing/03-static-analysis-workflow/).
- Working Foundry (`forge`) installation.

---

## 1. The Verification Pyramid

```mermaid
flowchart BT
    U["Unit Tests<br/>Known Happy & Edge Paths"]
    SF["Stateless Fuzzing<br/>Randomized Arguments per Function"]
    INV["Stateful Invariant Fuzzing (Foundry / Echidna)<br/>Randomized Multi-Call Sequences"]
    FV["Symbolic Execution & Formal Verification<br/>Mathematical Proof Over All Inputs (Halmos / Certora / SMTChecker)"]

    U --> SF --> INV --> FV
```

| Technique | Coverage Model | Effort | Best Used For |
| :--- | :--- | :--- | :--- |
| **Unit Testing** | Single developer-chosen inputs | Low | Verifying expected behavior, revert reasons, regression PoCs |
| **Stateless Property Fuzzing** | Hundreds/thousands of random arguments to one function | Low–Med | Arithmetic rounding, bounds checks, encoding/decoding round-trips |
| **Stateful Invariant Testing** | Random sequences of arbitrary calls across contracts (`deposit`, `borrow`, `warp`, `swap`) | Medium | Protocol solvency (`totalAssets >= sum(userBalances)`), accounting conservation, access-control persistence |
| **Formal Verification** | Mathematical proof across the **entire** input domain via SMT solvers | High | High-TVL core math libraries, vault share pricing, bridge verification kernels, access-control state machines |

---

## 2. Foundry Fuzzing & Handler-Based Invariant Testing

Foundry (`forge test`) includes native stateless fuzzing (any test function accepting parameters) and stateful invariant testing (functions prefixed with `invariant_`).

### Why Handler Contracts Matter

Pointing an invariant fuzzer directly at a complex protocol ("open testing") often results in 99% reverted calls because random addresses lack token balances, approvals, or valid states. Auditors therefore write a **Handler contract** that wraps protocol calls with bounded inputs (`bound(amount, 1, maxBal)`), tracks **ghost variables** (independent accounting mirrors like `ghost_totalDeposited`), and advances time (`vm.warp`).

```solidity
// Example Invariant Property Skeleton (Foundry)
contract VaultInvariantTest is Test {
    Vault vault;
    VaultHandler handler;

    function setUp() public {
        vault = new Vault();
        handler = new VaultHandler(vault);
        targetContract(address(handler));
    }

    // Must hold after EVERY random sequence of handler calls
    function invariant_solvency() public view {
        assertGe(
            address(vault).balance,
            handler.ghost_totalDeposited() - handler.ghost_totalWithdrawn(),
            "Vault insolvent: ETH balance below accounted user deposits"
        );
    }
}
```

### Configuring Fuzz Campaigns (`foundry.toml`)

```toml
[fuzz]
runs = 1000

[invariant]
runs = 256
depth = 32
fail_on_revert = false
```

### Reproducing Failures & Regression Testing

When Foundry discovers a counterexample, it prints the exact **shrunk call sequence** and **seed** (`--fuzz-seed <SEED>`). Always:
1. Re-run with `forge test --match-test invariant_solvency --fuzz-seed <SEED> -vvvv` to inspect the full trace.
2. Copy the minimal failing call sequence into a deterministic **unit regression test** (`test_Regression_...`) so CI permanently guards against reintroducing the flaw.

---

## 3. Property-Based Fuzzing with Echidna

**Echidna** (by Trail of Bits) is a coverage-guided smart contract fuzzer written in Haskell that excels at long-running multi-transaction campaigns and corpus persistence.

- **Property Modes:**
  - `property` mode: Boolean functions prefixed with `echidna_` must always return `true`.
  - `assertion` mode: Any `assert(...)` failure inside target contracts triggers a counterexample.
- **Minimal `echidna.yaml` Configuration:**

```yaml
testMode: assertion
testLimit: 50000
seqLen: 100
corpusDir: "echidna-corpus"
sender: ["0x10000", "0x20000", "0x30000"]
```

```bash
# Run Echidna against a Foundry project (using crytic-compile)
echidna . --contract VaultEchidnaTest --config echidna.yaml
```

Echidna automatically persists interesting call sequences in `echidna-corpus/`, allowing auditors to resume campaigns across sessions and combine fuzzing with Slither-extracted constants.

---

## 4. Formal Verification & Symbolic Execution

While fuzzing explores concrete samples and can only prove the **presence** of bugs (never their absence), **formal verification** translates bytecode/source and formal specifications into logical formulas solved by SMT solvers (Z3, CVC5, Bitwuzla) to prove properties hold for **every possible input**.

### Core Specification Primitives

1. **Preconditions (`require` / `assume`):** Valid starting states before a function executes (e.g., `totalSupply > 0 && amount <= balances[sender]`).
2. **Postconditions (`assert` / `ensure`):** Guaranteed state relationships immediately after execution (e.g., `balances'[sender] == balances[sender] - amount`).
3. **Global Invariants:** Predicates that hold after deployment and are preserved inductively across every reachable state transition (e.g., `sum(balances) == totalSupply`).

### Practical EVM Formal Verification Tools

- **Halmos (a16z crypto):** Symbolic testing tool for Foundry projects—runs standard `check_*` Foundry tests symbolically without learning a separate DSL.
- **Solidity SMTChecker:** Built directly into `solc` (`pragma experimental SMTChecker;` or compiler CLI flags) for proving assertions and arithmetic invariants on small contracts.
- **Certora Prover:** Industry-standard formal verifier using the **Certora Verification Language (CVL)** to prove complex protocol invariants and parametric rules across all functions.

### Limitations of Formal Verification

Auditors must remain clear-eyed about what formal verification **cannot** guarantee:
1. **Specification Gaps ("Garbage In, Garbage Out"):** A mathematically proven invariant still leaves the protocol vulnerable if the auditor forgot to specify a critical economic property or over-constrained preconditions (`vacuous truth`).
2. **State/Path Explosion & Loops:** Non-linear arithmetic (e.g., `x * y / z` across multiple loops) and cryptographic hashes (`keccak256`) often require abstractions/summaries or cause solver timeouts.
3. **External Protocol Dependencies:** Mocking external AMMs or oracles can hide real-world composability bugs (such as fee-on-transfer tokens or read-only reentrancy).

---

## Hands-On Exercise

Build and run a real stateful Foundry invariant fuzzing campaign that automatically breaks a subtle accounting invariant and then verifies the patched contract in [Lab W3-03: Proxy Storage Collision & Invariant Fuzzing](/web3/smart-contract-auditing/lab-03-delegatecall-storage-collision-and-invariant-fuzzing/).

---

## Further Reading & References

- Foundry Book: Fuzz & Invariant Testing — [https://book.getfoundry.sh/forge/invariant-testing](https://book.getfoundry.sh/forge/invariant-testing)
- Trail of Bits: Echidna Repository & Tutorial — [https://github.com/crytic/echidna](https://github.com/crytic/echidna)
- Halmos Symbolic Testing Tool — [https://github.com/a16z/halmos](https://github.com/a16z/halmos)
- Solidity SMTChecker Documentation — [https://docs.soliditylang.org/en/latest/smtchecker.html](https://docs.soliditylang.org/en/latest/smtchecker.html)
- Certora Documentation — [https://docs.certora.com/](https://docs.certora.com/)
