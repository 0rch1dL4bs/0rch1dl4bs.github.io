---
title: "Lab W3-01: ECDSA Verification, Merkle Proofs & Local RPC Inspection"
linkTitle: "Lab W3-01: Crypto & RPC"
weight: 90
description: "Hands-on Foundry and Anvil laboratory covering EIP-191 ECDSA signing, signature malleability hardening, double-hashed Merkle inclusion proofs, and local JSON-RPC inspection."
category: "Web3 Security"
tags:
  - "web3"
  - "lab"
  - "ecdsa"
  - "merkle-proof"
  - "rpc"
  - "foundry"
---

## 1. Lab ID and Title

- **Lab ID:** `W3-01`
- **Title:** ECDSA Verification, Merkle Proofs & Local RPC Inspection
- **Study Area:** [01. Blockchain Fundamentals](/web3/blockchain-fundamentals/)

## 2. Difficulty

Beginner → Intermediate

## 3. Estimated Duration

45–60 minutes

## 4. Learning Objectives

1. Sign and verify EIP-191 messages from the command line using `cast wallet`.
2. Demonstrate **ECDSA signature malleability** on raw `ecrecover` and enforce EIP-2 low-$s$ canonical validation in Solidity.
3. Implement and test a **double-hashed Merkle proof verifier** resistant to 64-byte internal-node second-preimage forgery.
4. Query local Ethereum node metadata (`web3_clientVersion`, `eth_chainId`, `eth_blockNumber`) over JSON-RPC.

## 5. Prerequisites

- Read [02. Blockchain Cryptography](/web3/blockchain-fundamentals/02-blockchain-cryptography/) and [03. Network Topology & P2P Security](/web3/blockchain-fundamentals/03-network-topology-and-p2p/).
- Local **Foundry** (`forge`, `cast`, `anvil`) and `curl` installed.

## 6. Lab Environment

- **Toolchain:** Foundry (`forge`, `cast`, `anvil` — verified locally with Foundry v1.10.1 / Solc 0.8.x).
- **Network:** 100% local offline execution (no mainnet RPC or API key required).
- **Target Scope:** Educational `CryptoVerifierLab` contract created locally.

## 7. Scenario

A Web3 team is launching an allowlist reward distributor that combines **off-chain ECDSA vouchers** with a **Merkle tree** snapshot of eligible addresses. Before launch, you are asked to build a local verification harness to test whether raw `ecrecover` accepts malleable signatures and confirm that Merkle leaf verification resists forgery.

## 8. Technical Background

- On `secp256k1`, every valid signature $(r, s, v)$ has a mathematically valid malleable twin $(r, n - s, v')$ where $n = \text{0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141}$. Enforcing $s \le n / 2$ rejects high-$s$ twins.
- Hashing raw 64-byte leaves directly (`keccak256(abi.encode(addr, amt))`) makes leaf nodes indistinguishable from 64-byte concatenated internal child pairs. Double-hashing leaves (`keccak256(bytes.concat(keccak256(abi.encode(...))))`) eliminates this ambiguity.

## 9. Step-by-Step Instructions

### Step 1: Initialize an Isolated Foundry Workspace

```bash
mkdir -p ~/web3-labs/lab-w3-01 && cd ~/web3-labs/lab-w3-01
forge init --no-git --force .
ls -la
```

`forge init` automatically scaffolds the project directories—including `src/`, `test/`, `script/`, `lib/forge-std/`, and `foundry.toml`:

```text
~/web3-labs/lab-w3-01/
├── foundry.toml
├── lib/forge-std/
├── script/Counter.s.sol
├── src/Counter.sol
└── test/
    └── Counter.t.sol   <-- Foundry creates the test/ directory automatically
```

### Step 2: Create `test/Lab01Crypto.t.sol` Inside the Generated `test/` Folder

Save the following Solidity contract and test suite as `~/web3-labs/lab-w3-01/test/Lab01Crypto.t.sol` (using your editor, e.g., `nano test/Lab01Crypto.t.sol` or VS Code):

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Test.sol";

contract CryptoVerifierLab {
    bytes32 public immutable merkleRoot;
    address public immutable trustedSigner;
    uint256 internal constant SECP256K1_HALF_N =
        0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E7357A4501DDFE92F46681B20A0;

    constructor(bytes32 _root, address _signer) {
        require(_signer != address(0), "Zero signer");
        merkleRoot = _root;
        trustedSigner = _signer;
    }

    function hashLeaf(address account, uint256 allocation) public pure returns (bytes32) {
        return keccak256(bytes.concat(keccak256(abi.encode(account, allocation))));
    }

    function verifyMerkle(
        address account,
        uint256 allocation,
        bytes32[] calldata proof
    ) external view returns (bool) {
        bytes32 computed = hashLeaf(account, allocation);
        for (uint256 i = 0; i < proof.length; i++) {
            bytes32 sibling = proof[i];
            computed = computed <= sibling
                ? keccak256(abi.encodePacked(computed, sibling))
                : keccak256(abi.encodePacked(sibling, computed));
        }
        return computed == merkleRoot;
    }

    function verifySignatureSafe(
        bytes32 digest,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) external view returns (bool) {
        require(uint256(s) <= SECP256K1_HALF_N, "Malleable high-s signature");
        require(v == 27 || v == 28, "Invalid v");
        address recovered = ecrecover(digest, v, r, s);
        require(recovered != address(0), "Invalid signature");
        return recovered == trustedSigner;
    }
}

contract Lab01CryptoTest is Test {
    uint256 constant SIGNER_PK = 0xA11CE;
    address signer;
    address alice = address(0x1001);
    address bob = address(0x1002);
    CryptoVerifierLab verifier;
    bytes32 leafAlice;
    bytes32 leafBob;

    function setUp() public {
        signer = vm.addr(SIGNER_PK);
        leafAlice = keccak256(bytes.concat(keccak256(abi.encode(alice, uint256(100 ether)))));
        leafBob = keccak256(bytes.concat(keccak256(abi.encode(bob, uint256(250 ether)))));
        bytes32 root = leafAlice <= leafBob
            ? keccak256(abi.encodePacked(leafAlice, leafBob))
            : keccak256(abi.encodePacked(leafBob, leafAlice));
        verifier = new CryptoVerifierLab(root, signer);
    }

    function test_MerkleProofVerification() public view {
        bytes32[] memory proof = new bytes32[](1);
        proof[0] = leafBob;
        assertTrue(verifier.verifyMerkle(alice, 100 ether, proof));
        assertFalse(verifier.verifyMerkle(alice, 999 ether, proof));
    }

    function test_ECDSAMalleabilityRejected() public {
        bytes32 digest = keccak256("OrchidLabs-Lab01");
        (uint8 v, bytes32 r, bytes32 s) = vm.sign(SIGNER_PK, digest);
        assertTrue(verifier.verifySignatureSafe(digest, v, r, s));

        uint256 secp256k1N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141;
        bytes32 malleableS = bytes32(secp256k1N - uint256(s));
        uint8 flippedV = v == 27 ? 28 : 27;

        assertEq(ecrecover(digest, flippedV, r, malleableS), signer);

        vm.expectRevert("Malleable high-s signature");
        verifier.verifySignatureSafe(digest, flippedV, r, malleableS);
    }
}
```

### Step 3: Run the Foundry Suite & Local RPC Inspection

```bash
forge test --match-path test/Lab01Crypto.t.sol -vv

# Start local Anvil node in a second terminal: anvil --host 127.0.0.1 --port 8545
curl -s -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"web3_clientVersion","params":[],"id":1}'

SIG=$(cast wallet sign "OrchidLabs Web3 Verification" \
  --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80)
cast wallet verify "OrchidLabs Web3 Verification" "$SIG" \
  --address 0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266
```

## 10. Practical Tasks

1. Add a 4-leaf Merkle tree (`alice`, `bob`, `carol`, `dave`) to `Lab01CryptoTest` and verify a 2-element proof for `carol`.
2. Add a negative test passing `r = 0, s = 0, v = 27` to `verifySignatureSafe` and confirm `Invalid signature` reverts (instead of silently returning `address(0)`).
3. Query `eth_chainId` and `eth_blockNumber` on local Anvil via `cast rpc`.

## 11. Expected Output

Observed output from executing `Lab01Crypto.t.sol` and `cast wallet verify` locally with Foundry v1.10.1:

```text
Ran 2 tests for test/Lab01Crypto.t.sol:Lab01CryptoTest
[PASS] test_ECDSAMalleabilityRejected() (gas: 30461)
[PASS] test_MerkleProofVerification() (gas: 24138)
Suite result: ok. 2 passed; 0 failed; 0 skipped

{"jsonrpc":"2.0","id":1,"result":"anvil/v1.10.1"}
Validation succeeded. Address 0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266 signed this message.
```

## 12. Analysis Questions

1. Why does raw `ecrecover(digest, flippedV, r, n - s)` return the legitimate `signer` address?
2. Under what condition does ECDSA signature malleability escalate into a critical fund-draining vulnerability?
3. Why does sorting pairs (`computed <= sibling`) simplify on-chain Merkle proof verification compared to passing directional left/right bit flags?

## 13. Remediation

- Replace raw `ecrecover` calls with **OpenZeppelin `ECDSA.recover`** (which enforces low-$s$, valid $v$, and non-zero recovery) paired with **EIP-712** typed structured domains and per-signer nonces.
- Always double-hash Merkle leaves or apply explicit domain separation prefixes, and use OpenZeppelin `MerkleProof.verifyCalldata`.

## 14. References

- EIP-2 (ECDSA Malleability) — [https://eips.ethereum.org/EIPS/eip-2](https://eips.ethereum.org/EIPS/eip-2)
- OpenZeppelin Cryptography Utilities — [https://docs.openzeppelin.com/contracts/5.x/api/utils#cryptography](https://docs.openzeppelin.com/contracts/5.x/api/utils#cryptography)
- Foundry `cast wallet` Reference — [https://book.getfoundry.sh/reference/cast/cast-wallet](https://book.getfoundry.sh/reference/cast/cast-wallet)
