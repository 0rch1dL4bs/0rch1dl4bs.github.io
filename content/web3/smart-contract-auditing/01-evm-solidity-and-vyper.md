---
title: "EVM Internals, Solidity & Vyper for Auditors"
linkTitle: "01. EVM, Solidity & Vyper"
weight: 10
description: "EVM execution model, stack/memory/storage/calldata layout, transaction lifecycle, contract deployment, ABI function selectors, and Solidity vs. Vyper auditing fundamentals."
category: "Web3 Security"
tags:
  - "web3"
  - "evm"
  - "solidity"
  - "vyper"
  - "abi"
  - "storage-layout"
---

## Overview

Effective smart contract auditing starts below high-level syntax. Many severe vulnerabilities—storage collisions in upgradeable proxies, `abi.encodePacked` hash collisions, calldata/selector clashing, hidden gas bombs, and compiler-version quirks—only make sense when you mentally execute the **Ethereum Virtual Machine (EVM)**.

This module covers the EVM runtime architecture alongside security-focused fundamentals of **Solidity** and **Vyper**.

---

## Learning Objectives

- Map how the EVM manages **stack**, **memory**, **calldata**, **persistent storage**, and **transient storage (EIP-1153)**.
- Trace the full **transaction lifecycle** and contract deployment (`CREATE` vs. `CREATE2`, creation code vs. runtime bytecode).
- Decode **ABI encoding** and 4-byte **function selectors**, spotting hash and selector collision risks.
- Compare **Solidity** and **Vyper** security models, language trade-offs, and version-specific behaviors.

---

## Prerequisites

- Completion of [Study Area 01: Blockchain Fundamentals](/web3/blockchain-fundamentals/).
- Familiarity with hexadecimal encoding and basic object-oriented programming.

---

## 1. EVM Execution Model & Data Locations

The EVM is a deterministic, quasi-Turing-complete **256-bit stack-based virtual machine** metered by **gas**. Every external call creates an execution frame with its own stack, memory, and program counter, while sharing persistent state across the world trie.

```mermaid
flowchart LR
    TX["Transaction Calldata<br/>Read-Only Input Bytes"]
    STK["EVM Stack<br/>1024 depth · 256-bit words"]
    MEM["Memory<br/>Volatile Byte Array (Per Call)"]
    TST["Transient Storage (EIP-1153)<br/>TLOAD/TSTORE (Per Tx)"]
    STO["Persistent Storage<br/>2^256 Slots × 32 Bytes (SLOAD/SSTORE)"]

    TX --> STK
    STK <--> MEM
    STK <--> TST
    STK <--> STO
```

| Location | Persistence | Addressing | Auditing Implications |
| :--- | :--- | :--- | :--- |
| **Stack** | Single call frame | LIFO (max 1024 items, 16 directly reachable) | "Stack too deep" errors often tempt developers into risky inline assembly or struct packing refactors |
| **Memory** | Single call frame (wiped on return) | Linear byte array, quadratic expansion gas cost | Unbounded memory allocation (e.g., giant dynamic arrays or huge return data copies via `returndatacopy`) causes **return-bomb OOG DoS** |
| **Calldata** | Single call frame (read-only) | Byte offset (`CALLDATALOAD`) | Cheaper than `memory` for `external` parameters; never trust raw `msg.data` length without bounds validation |
| **Storage** | Permanent on-chain state | Key-value mapping of 32-byte slots (`SLOAD`/`SSTORE`) | Expensive gas; variables <32 bytes pack into shared slots; mappings hash `keccak256(abi.encode(key, baseSlot))`; proxy layouts MUST align slot-for-slot |
| **Transient Storage** | Single transaction (EIP-1153, Cancun+) | Key-value 32-byte slots (`TLOAD`/`TSTORE`) | Cheap reentrancy locks; *audit pitfall:* persists across multiple calls to the same contract within one tx (e.g., multicall batches) if not cleared |

### Storage Layout Rules Auditors Must Memorize

1. **Value Types:** Packed tightly left-to-right (from low-order bytes) into 32-byte slots. `address` (20 bytes) + `bool` (1 byte) + `uint88` (11 bytes) share **one slot**.
2. **`constant` and `immutable`:** Do **not** occupy storage slots; they are embedded directly in bytecode.
3. **Dynamic Arrays (`T[]` at slot `p`):** Slot `p` stores `length`; elements live contiguously starting at `keccak256(abi.encode(p))`.
4. **Mappings (`mapping(K => V)` at slot `p`):** Slot `p` remains empty (`0`); value for key `k` lives at `keccak256(abi.encode(k, p))`.
5. **Private Does Not Mean Secret:** Marking a state variable `private` only restricts Solidity inheritance visibility. Anyone can read any storage slot off-chain using `eth_getStorageAt` (`cast storage <addr> <slot>`).

---

## 2. Transaction Lifecycle & Contract Deployment

When a transaction executes on Ethereum:

1. **Intrinsic Checks:** Nonce matches sender EOA, signature valid, `gasLimit >= 21,000 + calldata gas`, sender balance covers upfront max fee (`gasLimit * maxFeePerGas + value`).
2. **State Execution:** Base fee is burned (EIP-1559), priority fee goes to the block fee recipient, and EVM executes target bytecode (or creation code if `to == null`).
3. **Sub-Calls & Reverts:** A contract may invoke other contracts via:
   - `CALL` — executes target code in **target's** storage context (`msg.sender` changes).
   - `DELEGATECALL` — executes target code in **caller's** storage context (`msg.sender` and `msg.value` preserved).
   - `STATICCALL` — read-only call that reverts on any state modification (`SSTORE`, `LOG*`, `CREATE`, `SELFDESTRUCT`, value-bearing `CALL`).
4. **Contract Creation (`CREATE` vs. `CREATE2`):**
   - `CREATE` derives address from `keccak256(rlp([deployer, nonce]))[12:]`.
   - `CREATE2` (EIP-1014) derives deterministic address from `keccak256(0xff ++ deployer ++ salt ++ keccak256(initcode))[12:]`.
   - During deployment, the EVM executes **creation bytecode** (constructor logic), which returns the **runtime bytecode** stored on-chain. During constructor execution, `address(this).code.length == 0`—meaning naive `extcodesize == 0` "EOA-only" checks are trivially bypassed by attacking from a contract constructor!

---

## 3. ABI Encoding & Function Selectors

External calls encode the target function as a **4-byte selector** (`bytes4(keccak256("transfer(address,uint256)"))` = `0xa9059cbb`) followed by 32-byte ABI-encoded arguments.

### Auditing Pitfalls in ABI Handling

- **4-Byte Selector Collisions:** Because selectors are only 32 bits, brute-forcing a colliding function signature takes minutes on consumer hardware. In **Transparent Upgradeable Proxies**, if an implementation contract has a function whose 4-byte selector collides with a proxy admin function (e.g., `upgradeTo(address)`), routing behaves unexpectedly unless caller-based admin separation is strictly enforced.
- **`abi.encodePacked` Hash Collisions:** `abi.encodePacked("ab", "c")` and `abi.encodePacked("a", "bc")` produce identical bytes (`"abc"`). Whenever hashing multiple dynamic types (`string`, `bytes`, arrays) for signatures, Merkle leaves, or unique IDs, **always use `abi.encode`** (which includes length prefixes), never `abi.encodePacked`.

---

## 4. Solidity Fundamentals for Auditors

Key Solidity language mechanics and version-specific boundaries:

- **Arithmetic Behavior by Version:** Prior to **Solidity 0.8.0**, integer arithmetic silently wrapped on overflow/underflow (requiring `SafeMath`). From **0.8.0 onward**, overflow/underflow reverts by default **except** inside `unchecked { ... }` blocks and explicit type downcasts (`uint128(x)` silently truncates high bits even in 0.8.x!).
- **Visibility & Modifiers:** Always verify `external`/`public` vs `internal`/`private`. Remember that modifiers execute code before and after `_;`—a modifier running a check *after* `_;` or containing an external call can introduce reentrancy.
- **Inheritance Linearization (C3):** Multiple inheritance (`contract C is A, B`) resolves `super` right-to-left (`B` before `A`). Auditors must trace `override` chains and check for **variable shadowing** (compiler warning/error in newer versions, common bug in older codebases).
- **`receive()` vs. `fallback()`:** Plain ETH transfers with empty calldata trigger `receive()` (if defined) else `fallback()`. Non-empty unrecognized selectors trigger `fallback()`. Contracts can still receive ETH forcibly without executing either function via **coinbase rewards** or **pre-computed addresses / `SELFDESTRUCT`**.

---

## 5. Vyper Fundamentals for Auditors

**Vyper** is a Pythonic EVM language designed explicitly for auditability and minimal attack surface.

### Security Design Choices in Vyper

- **No Inheritance, No Modifiers, No Function Overloading, No Inline Assembly:** Eliminates inheritance linearization bugs and hidden modifier side effects; control flow is strictly linear and explicit.
- **Bounded Loops Only:** Every `for` loop requires a compile-time constant bound (`for i in range(10):`), preventing unbounded gas-limit DoS loops.
- **Built-In `@nonreentrant` Decorator:** Language-native reentrancy locking.
- **Explicit External Interfaces & Overflow Checks:** Safe arithmetic is enforced natively.

### Version-Specific Auditing Caution in Vyper

Language simplicity does **not** eliminate compiler risk. Notably, **Vyper versions 0.2.15, 0.2.16, and 0.3.0** contained a critical compiler bug in the `@nonreentrant` decorator where separate storage slots were mistakenly generated per lock key across functions, breaking cross-function reentrancy protection and contributing to major Curve pool exploits in July 2023. Always inspect the exact pragma and compiler version (`@version`) against known compiler advisories for both Solidity and Vyper!

---

## Practical Example: Inspecting Storage Slots & Function Selectors with `cast`

```bash
# Compute 4-byte function selector
cast sig "withdraw(uint256)"
# Output: 0x2e1a7d4d

# Encode full calldata for withdraw(1 ether)
cast calldata "withdraw(uint256)" 1000000000000000000

# Inspect exact storage layout of a Solidity contract compiled with Foundry
forge inspect src/Vault.sol:Vault storage-layout --pretty
```

---

## Hands-On Exercise

1. Run `forge inspect` on any local contract with mixed types (`address`, `bool`, `uint96`, `mapping(address => uint256)`) and observe how Solc packs variables into slot `0`, slot `1`, etc.
2. Compute the storage slot of `balances[0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266]` at base slot `1` using `cast index address 0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266 1`.
3. Put these storage layout mechanics into practice in [Lab W3-03: Proxy Storage Collision & Invariant Fuzzing](/web3/smart-contract-auditing/lab-03-delegatecall-storage-collision-and-invariant-fuzzing/).

---

## Further Reading & References

- Solidity Documentation: Layout of State Variables in Storage — [https://docs.soliditylang.org/en/latest/internals/layout_in_storage.html](https://docs.soliditylang.org/en/latest/internals/layout_in_storage.html)
- Solidity Contract ABI Specification — [https://docs.soliditylang.org/en/latest/abi-spec.html](https://docs.soliditylang.org/en/latest/abi-spec.html)
- Vyper Documentation & Security Advisories — [https://docs.vyperlang.org/](https://docs.vyperlang.org/)
- EVM Codes (Interactive Opcode & Gas Reference) — [https://www.evm.codes/](https://www.evm.codes/)
- EIP-1153 (Transient Storage Opcodes) — [https://eips.ethereum.org/EIPS/eip-1153](https://eips.ethereum.org/EIPS/eip-1153)
