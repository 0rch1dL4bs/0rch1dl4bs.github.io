---
title: "Lab W3-08: Cross-Chain Bridge Signature Replay & EIP-712 Hardening"
linkTitle: "Lab W3-08: Bridge Replay"
weight: 90
description: "Hands-on cross-chain security lab: exploit same-chain and cross-chain signature replay in a mock lock-and-mint bridge, then implement and test EIP-712 domain separation, nonce tracking, and low-s ECDSA hardening."
category: "Web3 Security"
tags:
  - "web3"
  - "lab"
  - "bridges"
  - "cross-chain"
  - "signature-replay"
  - "eip-712"
  - "foundry"
---

## 1. Lab ID and Title

- **Lab ID:** `W3-08`
- **Title:** Cross-Chain Bridge Signature Replay & EIP-712 Hardening
- **Study Area:** [06. Cross-Chain & L2 Security](/web3/cross-chain-l2-security/)

## 2. Difficulty

Intermediate → Advanced

## 3. Estimated Duration

60 minutes

## 4. Learning Objectives

1. Demonstrate **same-chain replay** and **cross-chain / cross-contract replay** against a vulnerable lock-and-mint bridge verifier.
2. Implement **EIP-712 typed structured data** binding `block.chainid`, `address(this)`, `srcChainId`, and `nonce`.
3. Verify that canonical **low-$s$ ECDSA** validation plus `processedClaims[digest]` tracking blocks same-chain replay, malleable twins, and cross-chain replay simultaneously.

## 5. Prerequisites

- Read [01. Bridge Security Architecture](/web3/cross-chain-l2-security/01-bridge-security-architecture/) and [03. Cross-Chain Interoperability](/web3/cross-chain-l2-security/03-cross-chain-interoperability/).
- Complete [Lab W3-01](/web3/blockchain-fundamentals/lab-01-ecdsa-merkle-and-rpc-inspection/).

## 6. Lab Environment

- **Toolchain:** Foundry (`forge` v1.10.1, Solc 0.8.x).
- **Network:** Isolated local EVM inside `forge test` using `vm.chainId(...)` to simulate multiple destination chains (Optimism `10` vs. Arbitrum `42161`).
- **Target Scope:** Educational `VulnerableBridge` and `SecureBridge` contracts.

## 7. Scenario

A multi-chain token bridge deploys identical verifier contracts across multiple L2 networks. Off-chain validators sign minting attestations `(recipient, amount)` after observing source-chain deposits. Because `VulnerableBridge` hashes only `abi.encodePacked(recipient, amount)` and never records consumed claims, any user holding a single valid validator signature can mint infinite wrapped tokens on the target chain AND replay the same signature across every other L2 deployment.

## 8. Technical Background

A secure cross-chain attestation must uniquely bind **five dimensions** inside an EIP-712 domain-separated digest:
1. **Destination Chain ID** (`block.chainid` dynamically evaluated in `domainSeparator()`),
2. **Verifying Bridge Address** (`address(this)`),
3. **Source Chain ID** (`srcChainId`),
4. **Unique Monotonic Nonce** (tracked in `processedClaims[digest]`),
5. **Canonical ECDSA Check** ($s \le n/2$, $v \in \{27, 28\}$, `recovered != address(0)`).

## 9. Step-by-Step Instructions

### Step 1: Initialize the Lab Workspace & Create `test/Lab08Bridge.t.sol`

Create an isolated Foundry project (`forge init` automatically creates `src/`, `test/`, `lib/forge-std/`, and `foundry.toml`):

```bash
mkdir -p ~/web3-labs/lab-w3-08 && cd ~/web3-labs/lab-w3-08
forge init --no-git --force .
```

Now create `~/web3-labs/lab-w3-08/test/Lab08Bridge.t.sol` inside the generated `test/` folder:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Test.sol";

contract VulnerableBridge {
    address public immutable validator;
    mapping(address => uint256) public wrappedBalance;

    constructor(address _validator) {
        validator = _validator;
    }

    function claim(
        address recipient,
        uint256 amount,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) external {
        bytes32 msgHash = keccak256(abi.encodePacked(recipient, amount));
        address recovered = ecrecover(msgHash, v, r, s);
        require(recovered == validator, "Invalid validator sig");
        wrappedBalance[recipient] += amount;
    }
}

contract SecureBridge {
    address public immutable validator;
    mapping(address => uint256) public wrappedBalance;
    mapping(bytes32 => bool) public processedClaims;

    uint256 internal constant SECP256K1_HALF_N =
        0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E7357A4501DDFE92F46681B20A0;

    bytes32 public constant EIP712_DOMAIN_TYPEHASH = keccak256(
        "EIP712Domain(string name,string version,uint256 chainId,address verifyingContract)"
    );
    bytes32 public constant CLAIM_TYPEHASH = keccak256(
        "BridgeClaim(uint256 srcChainId,address recipient,uint256 amount,uint256 nonce)"
    );

    constructor(address _validator) {
        require(_validator != address(0), "Zero validator");
        validator = _validator;
    }

    function domainSeparator() public view returns (bytes32) {
        return keccak256(
            abi.encode(
                EIP712_DOMAIN_TYPEHASH,
                keccak256("OrchidLabsBridge"),
                keccak256("1"),
                block.chainid,
                address(this)
            )
        );
    }

    function claimDigest(
        uint256 srcChainId,
        address recipient,
        uint256 amount,
        uint256 nonce
    ) public view returns (bytes32) {
        bytes32 structHash = keccak256(
            abi.encode(CLAIM_TYPEHASH, srcChainId, recipient, amount, nonce)
        );
        return keccak256(abi.encodePacked("\x19\x01", domainSeparator(), structHash));
    }

    function claim(
        uint256 srcChainId,
        address recipient,
        uint256 amount,
        uint256 nonce,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) external {
        require(uint256(s) <= SECP256K1_HALF_N, "Malleable high-s");
        require(v == 27 || v == 28, "Invalid v");

        bytes32 digest = claimDigest(srcChainId, recipient, amount, nonce);
        require(!processedClaims[digest], "Already claimed");

        address recovered = ecrecover(digest, v, r, s);
        require(recovered != address(0) && recovered == validator, "Invalid validator sig");

        processedClaims[digest] = true;
        wrappedBalance[recipient] += amount;
    }
}

contract Lab08BridgeTest is Test {
    uint256 constant VAL_PK = 0xB0B0;
    address validator;
    address user = address(0x2222);

    function setUp() public {
        validator = vm.addr(VAL_PK);
    }

    function test_VulnerableBridgeSameChainAndCrossChainReplay() public {
        VulnerableBridge bridgeChainA = new VulnerableBridge(validator);
        VulnerableBridge bridgeChainB = new VulnerableBridge(validator);

        bytes32 msgHash = keccak256(abi.encodePacked(user, uint256(100 ether)));
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(VAL_PK, msgHash);

        bridgeChainA.claim(user, 100 ether, v, r, s);
        bridgeChainA.claim(user, 100 ether, v, r, s);
        assertEq(bridgeChainA.wrappedBalance(user), 200 ether);

        bridgeChainB.claim(user, 100 ether, v, r, s);
        assertEq(bridgeChainB.wrappedBalance(user), 100 ether);
    }

    function test_SecureBridgeBlocksReplayCrossChainAndMalleability() public {
        vm.chainId(10);
        SecureBridge bridgeOp = new SecureBridge(validator);

        bytes32 digest = bridgeOp.claimDigest(1, user, 100 ether, 1);
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(VAL_PK, digest);

        bridgeOp.claim(1, user, 100 ether, 1, v, r, s);
        assertEq(bridgeOp.wrappedBalance(user), 100 ether);

        vm.expectRevert("Already claimed");
        bridgeOp.claim(1, user, 100 ether, 1, v, r, s);

        uint256 secp256k1N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141;
        bytes32 malS = bytes32(secp256k1N - uint256(s));
        uint8 flippedV = v == 27 ? 28 : 27;
        vm.expectRevert("Malleable high-s");
        bridgeOp.claim(1, user, 100 ether, 1, flippedV, r, malS);

        vm.chainId(42161);
        SecureBridge bridgeArb = new SecureBridge(validator);
        vm.expectRevert("Invalid validator sig");
        bridgeArb.claim(1, user, 100 ether, 1, v, r, s);
    }
}
```

### Step 2: Execute the Foundry Test Suite

```bash
forge test --match-path test/Lab08Bridge.t.sol -vv
```

## 10. Practical Tasks

1. Upgrade `SecureBridge` from a single `validator` to a **2-of-3 validator threshold quorum**, enforcing strictly ascending recovered signer addresses (`signer > lastSigner`) so duplicate signatures from one compromised validator cannot satisfy the quorum.
2. Write a Foundry test demonstrating that submitting the same validator's signature twice fails your threshold check.
3. Add a daily minting rate limit (`maxDailyMint`) circuit breaker to `SecureBridge` and test that exceeding it reverts.

## 11. Expected Output

Observed output from executing `Lab08Bridge.t.sol` locally with Foundry v1.10.1:

```text
Ran 2 tests for test/Lab08Bridge.t.sol:Lab08BridgeTest
[PASS] test_SecureBridgeBlocksReplayCrossChainAndMalleability() (gas: 1832011)
[PASS] test_VulnerableBridgeSameChainAndCrossChainReplay() (gas: 1023357)
Suite result: ok. 2 passed; 0 failed; 0 skipped
```

## 12. Analysis Questions

1. Why does `SecureBridge.domainSeparator()` compute `block.chainid` dynamically at call time instead of caching it only as an `immutable` in the constructor?
2. What happens if a bridge tracks `usedSignatures[keccak256(abi.encode(v, r, s))]` instead of `processedClaims[digest]` and forgets the low-$s$ check?
3. Why is single-validator verification unacceptable for a production bridge even after fixing replay and EIP-712?

## 13. Remediation

- Use **EIP-712** dynamic domain separators (`block.chainid` + `address(this)`) with `srcChainId` and monotonic nonces stored in `processedClaims[digest]`.
- Replace single-signer verification with a decentralized $t$-of-$n$ quorum (enforcing strictly increasing unique signers + OpenZeppelin `ECDSA.recover`), optimistic fraud proofs, or ZK light-client verification, complemented by per-window volume rate limits and emergency pause guardians.

## 14. References

- EIP-712 Typed Structured Data Signing — [https://eips.ethereum.org/EIPS/eip-712](https://eips.ethereum.org/EIPS/eip-712)
- OpenZeppelin `EIP712` & `ECDSA` — [https://docs.openzeppelin.com/contracts/5.x/api/utils#EIP712](https://docs.openzeppelin.com/contracts/5.x/api/utils#EIP712)
- L2BEAT Bridges Risk Analysis — [https://l2beat.com/bridges/summary](https://l2beat.com/bridges/summary)
