---
title: "Lab W3-03: Proxy Storage Collision & Foundry Invariant Fuzzing"
linkTitle: "Lab W3-03: Proxy & Invariants"
weight: 95
description: "Hands-on auditing lab: demonstrate delegatecall proxy storage collision, remediate with EIP-1967 unstructured storage slots, and run a 128,000-call Foundry stateful invariant campaign."
category: "Web3 Security"
tags:
  - "web3"
  - "lab"
  - "delegatecall"
  - "storage-collision"
  - "invariant-testing"
  - "foundry"
---

## 1. Lab ID and Title

- **Lab ID:** `W3-03`
- **Title:** Proxy Storage Collision & Foundry Invariant Fuzzing
- **Study Area:** [02. Smart Contract Auditing](/web3/smart-contract-auditing/)

## 2. Difficulty

Intermediate → Advanced

## 3. Estimated Duration

60–75 minutes

## 4. Learning Objectives

1. Prove how misaligned slot-0 storage variables in a `delegatecall` proxy allow unprivileged callers to overwrite the `implementation` address.
2. Remediate proxy storage collision using the **EIP-1967** pseudo-random implementation slot.
3. Build a bounded **Foundry Handler** contract with ghost accounting variables and execute a stateful **invariant fuzzing campaign** across hundreds of thousands of randomized call sequences.

## 5. Prerequisites

- Read [01. EVM Internals](/web3/smart-contract-auditing/01-evm-solidity-and-vyper/) and [04. Fuzz Testing & Formal Verification](/web3/smart-contract-auditing/04-fuzz-testing-and-formal-verification/).
- Working Foundry (`forge`) installation.

## 6. Lab Environment

- **Toolchain:** Foundry (`forge` v1.10.1, Solc 0.8.x).
- **Network:** Isolated local EVM inside `forge test`.
- **Target Scope:** Educational `NaiveProxy`, `SafeEIP1967Proxy`, and `AccountingVault` contracts.

## 7. Scenario

A protocol team built a custom minimal upgradeable proxy (`NaiveProxy`) to save deployment gas and paired it with a logic contract (`NaiveImplementation`) plus a new ETH accounting vault (`AccountingVault`). You must audit the proxy for storage layout safety and establish a stateful invariant campaign proving solvency across arbitrary sequences of deposits and withdrawals.

## 8. Technical Background

- `DELEGATECALL` executes the target implementation's bytecode against the **proxy's own storage slots**. If `NaiveProxy` stores `implementation` at **Slot 0** and `NaiveImplementation` stores `latestTimestamp` at **Slot 0**, any write to `latestTimestamp` directly overwrites `implementation`.
- **EIP-1967** eliminates collisions by storing proxy metadata at `bytes32(uint256(keccak256('eip1967.proxy.implementation')) - 1)` (`0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc`), where the `- 1` ensures the preimage is unknown.

## 9. Step-by-Step Instructions

### Step 1: Initialize the Lab Workspace & Create `test/Lab03ProxyAndInvariant.t.sol`

Create an isolated Foundry project (`forge init` automatically creates `src/`, `test/`, `lib/forge-std/`, and `foundry.toml`):

```bash
mkdir -p ~/web3-labs/lab-w3-03 && cd ~/web3-labs/lab-w3-03
forge init --no-git --force .
```

Now create `~/web3-labs/lab-w3-03/test/Lab03ProxyAndInvariant.t.sol` inside the generated `test/` folder:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Test.sol";

contract NaiveProxy {
    address public implementation; // Slot 0
    address public admin;          // Slot 1

    constructor(address _impl) {
        implementation = _impl;
        admin = msg.sender;
    }

    fallback() external payable {
        address impl = implementation;
        assembly {
            calldatacopy(0, 0, calldatasize())
            let result := delegatecall(gas(), impl, 0, calldatasize(), 0, 0)
            returndatacopy(0, 0, returndatasize())
            switch result
            case 0 { revert(0, returndatasize()) }
            default { return(0, returndatasize()) }
        }
    }
}

contract NaiveImplementation {
    uint256 public latestTimestamp; // Slot 0 -> Collides with proxy.implementation!
    address public owner;           // Slot 1 -> Collides with proxy.admin!

    function setTimestamp(uint256 ts) external {
        latestTimestamp = ts;
    }
}

contract SafeEIP1967Proxy {
    bytes32 internal constant IMPLEMENTATION_SLOT =
        0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc;

    constructor(address _impl) {
        assembly {
            sstore(IMPLEMENTATION_SLOT, _impl)
        }
    }

    function getImplementation() external view returns (address impl) {
        assembly {
            impl := sload(IMPLEMENTATION_SLOT)
        }
    }

    fallback() external payable {
        assembly {
            let impl := sload(IMPLEMENTATION_SLOT)
            calldatacopy(0, 0, calldatasize())
            let result := delegatecall(gas(), impl, 0, calldatasize(), 0, 0)
            returndatacopy(0, 0, returndatasize())
            switch result
            case 0 { revert(0, returndatasize()) }
            default { return(0, returndatasize()) }
        }
    }
}

contract AccountingVault {
    mapping(address => uint256) public balances;
    uint256 public totalAccounted;

    function deposit() external payable {
        balances[msg.sender] += msg.value;
        totalAccounted += msg.value;
    }

    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient balance");
        balances[msg.sender] -= amount;
        totalAccounted -= amount;
        (bool ok, ) = msg.sender.call{value: amount}("");
        require(ok, "Transfer failed");
    }
}

contract AccountingHandler is Test {
    AccountingVault public immutable vault;
    uint256 public ghostDeposited;
    uint256 public ghostWithdrawn;

    constructor(AccountingVault _vault) {
        vault = _vault;
    }

    function deposit(uint96 rawAmount) external {
        uint256 amount = bound(uint256(rawAmount), 1, 10 ether);
        vm.deal(address(this), amount);
        vault.deposit{value: amount}();
        ghostDeposited += amount;
    }

    function withdraw(uint96 rawAmount) external {
        uint256 current = vault.balances(address(this));
        if (current == 0) return;
        uint256 amount = bound(uint256(rawAmount), 1, current);
        vault.withdraw(amount);
        ghostWithdrawn += amount;
    }

    receive() external payable {}
}

contract Lab03ProxyAndInvariantTest is Test {
    AccountingVault vault;
    AccountingHandler handler;

    function setUp() public {
        vault = new AccountingVault();
        handler = new AccountingHandler(vault);
        targetContract(address(handler));
    }

    function test_NaiveProxyStorageCollision() public {
        NaiveImplementation impl = new NaiveImplementation();
        NaiveProxy proxy = new NaiveProxy(address(impl));
        assertEq(proxy.implementation(), address(impl));

        address newTarget = address(0xDEAD);
        NaiveImplementation(address(proxy)).setTimestamp(uint256(uint160(newTarget)));
        assertEq(proxy.implementation(), newTarget);
    }

    function test_SafeEIP1967ProxyPreventsCollision() public {
        NaiveImplementation impl = new NaiveImplementation();
        SafeEIP1967Proxy proxy = new SafeEIP1967Proxy(address(impl));

        NaiveImplementation(address(proxy)).setTimestamp(uint256(uint160(address(0xDEAD))));
        assertEq(proxy.getImplementation(), address(impl));
    }

    function invariant_VaultSolvencyAndAccounting() public view {
        uint256 netGhost = handler.ghostDeposited() - handler.ghostWithdrawn();
        assertEq(vault.totalAccounted(), netGhost);
        assertGe(address(vault).balance, vault.totalAccounted());
    }
}
```

### Step 2: Run the Storage Collision PoC & Invariant Campaign

```bash
forge test --match-path test/Lab03ProxyAndInvariant.t.sol -vv
```

## 10. Practical Tasks

1. Intentionally introduce a subtle bug in `AccountingVault.withdraw()` (e.g., omit `totalAccounted -= amount;`) and re-run `forge test` to observe Foundry automatically discovering and shrinking a counterexample sequence.
2. Extend `AccountingHandler` to simulate multiple distinct actors (`address[] actors`) using `vm.prank(actors[actorIdx])`.
3. Inspect storage layouts using `forge inspect test/Lab03ProxyAndInvariant.t.sol:NaiveProxy storage-layout --pretty`.

## 11. Expected Output

Observed output from executing `Lab03ProxyAndInvariant.t.sol` locally with Foundry v1.10.1:

```text
Ran 3 tests for test/Lab03ProxyAndInvariant.t.sol:Lab03ProxyAndInvariantTest
[PASS] invariant_VaultSolvencyAndAccounting() (runs: 256, calls: 128000, reverts: 0)

╭-------------------+----------+-------+---------+----------╮
| Contract          | Selector | Calls | Reverts | Discards |
+===========================================================+
| AccountingHandler | deposit  | 63984 | 0       | 0        |
|-------------------+----------+-------+---------+----------|
| AccountingHandler | withdraw | 64016 | 0       | 0        |
╰-------------------+----------+-------+---------+----------╯

[PASS] test_NaiveProxyStorageCollision() (gas: 453803)
[PASS] test_SafeEIP1967ProxyPreventsCollision() (gas: 421347)
Suite result: ok. 3 passed; 0 failed; 0 skipped
```

## 12. Analysis Questions

1. Why does `assertGe(address(vault).balance, vault.totalAccounted())` use `>=` instead of `==`?
2. Why does EIP-1967 subtract `1` from `keccak256("eip1967.proxy.implementation")`?
3. Why did the handler achieve `reverts: 0` across 128,000 calls, and why does minimizing reverts improve fuzzing effectiveness?

## 13. Remediation

- Never write custom ad-hoc proxies; use audited **OpenZeppelin `ERC1967Proxy` / `UUPSUpgradeable` / `TransparentUpgradeableProxy`**.
- Enforce storage layout diff checks (`forge inspect ... storage-layout` or `@openzeppelin/upgrades-core`) in CI before every upgrade.
- Maintain handler-based stateful invariant tests covering solvency, conservation of supply, and role persistence.

## 14. References

- EIP-1967 (Standard Proxy Storage Slots) — [https://eips.ethereum.org/EIPS/eip-1967](https://eips.ethereum.org/EIPS/eip-1967)
- ERC-7201 (Namespaced Storage Layout) — [https://eips.ethereum.org/EIPS/eip-7201](https://eips.ethereum.org/EIPS/eip-7201)
- Foundry Book: Invariant Testing — [https://book.getfoundry.sh/forge/invariant-testing](https://book.getfoundry.sh/forge/invariant-testing)
