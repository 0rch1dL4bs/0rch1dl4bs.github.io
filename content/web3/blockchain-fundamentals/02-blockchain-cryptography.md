---
title: "Blockchain Cryptography"
linkTitle: "02. Blockchain Cryptography"
weight: 20
description: "Cryptographic primitives in Web3 security: hash functions, public-key cryptography, ECDSA, BLS signature aggregation, zk-SNARKs, Merkle trees, and verification pitfalls."
category: "Web3 Security"
tags:
  - "web3"
  - "cryptography"
  - "ecdsa"
  - "bls"
  - "zk-snarks"
  - "merkle-trees"
---

## Overview

Blockchains replace centralized access-control databases with verifiable cryptographic commitments. Transaction authorization, state roots, validator consensus attestations, rollup validity proofs, and cross-chain bridge light clients all depend on strict cryptographic invariants. Subtle implementation mistakes—such as unchecked `ecrecover` return values, missing EIP-712 domain separation, malleable signatures, or unhashed Merkle leaves—routinely lead to critical exploits.

---

## Learning Objectives

- Understand security properties of blockchain **hash functions** (Keccak-256 vs SHA-256) and **Merkle / Patricia trees**.
- Audit **ECDSA (`secp256k1`)** signature verification in Solidity, including malleability, EIP-191/EIP-712, and zero-address failures.
- Explain **BLS12-381 signature aggregation** in Ethereum PoS and the rogue-key attack mitigation.
- Understand **zk-SNARK** architecture (arithmetization, prover/verifier, soundness, zero-knowledge) and common ZK circuit vulnerability classes.

---

## Prerequisites

- Basic discrete math / modular arithmetic concepts.
- Familiarity with asymmetric keypairs (signing vs verification).

---

## 1. Hash Functions & Public-Key Primitives

Cryptographic hash functions in blockchains require three core properties: **preimage resistance** (one-way), **second-preimage resistance**, and **collision resistance**.

- **SHA-256:** Used by Bitcoin (PoW headers, transaction IDs, Merkle trees) and available in the EVM via precompile `0x02`.
- **Keccak-256:** Used across Ethereum (address derivation, storage slot hashing, function selectors, event topics, `KECCAK256` opcode). *Version note:* Ethereum's `keccak256` uses the original Keccak padding (`0x01`), which differs from the finalized NIST **SHA3-256** padding (`0x06`). Mixing SHA3-256 libraries with Ethereum Keccak-256 produces mismatched digests.
- **Address Derivation (Ethereum):** Given a 256-bit private key $sk$, compute the uncompressed 64-byte `secp256k1` public key $pk = sk \cdot G$, compute `keccak256(pk)`, and take the last 20 bytes (`uint160`).

---

## 2. ECDSA (`secp256k1`) & Smart Contract Verification Pitfalls

Ethereum execution-layer accounts use the Elliptic Curve Digital Signature Algorithm (**ECDSA**) over the `secp256k1` curve (order $n \approx 2^{256}$). A signature consists of $(r, s, v)$, where $v \in \{27, 28\}$ (or recovery parity $y\text{-parity} \in \{0, 1\}$) allows the EVM precompile `ecrecover` (`0x01`) to recover the signer's public key and address directly from `(digest, v, r, s)`.

### Critical Auditing Pitfalls in ECDSA

1. **Signature Malleability (EIP-2):** Because elliptic curves are symmetric across the x-axis, if $(r, s, v)$ is a valid signature for digest $h$, then $(r, n - s, v')$ is also mathematically valid. Protocols that track used signatures by hashing `(r, s, v)` instead of tracking a monotonic `nonce` or rejecting high-$s$ values ($s > n/2$) allow **signature replay via malleability**.
   - *Mitigation:* Always use **OpenZeppelin `ECDSA.recover`** (which enforces $s \le \text{secp256k1n}/2$ and valid $v$) and bind replay protection to a per-signer `nonce` or digest hash.
2. **`ecrecover` Returns `address(0)` on Invalid Input:** The EVM `ecrecover` precompile does **not** revert on malformed signatures; it returns `address(0)`. If a contract compares `ecrecover(...) == owner` where `owner` is uninitialized (`address(0)`), any invalid signature passes authentication!
3. **Missing Domain Separation (EIP-191 / EIP-712):** Signing a raw hash without binding `chainId`, verifying contract address, and version allows cross-chain and cross-contract replay (explored hands-on in [Lab W3-08](/web3/cross-chain-l2-security/lab-08-bridge-signature-replay-and-verification/)).
4. **Nonce Reuse in ECDSA Signing:** If an off-chain signer signs two different messages with the same ephemeral ECDSA secret $k$, the private key $sk$ can be algebraically recovered in one step. Modern wallets mandate deterministic RFC 6979 nonces.

---

## 3. BLS Signatures (BLS12-381)

Ethereum's consensus layer (Beacon Chain) coordinates hundreds of thousands of validators every epoch. Verifying individual ECDSA signatures for every attestation would overwhelm bandwidth and CPU. Instead, Ethereum PoS uses **Boneh–Lynn–Shacham (BLS)** signatures over the pairing-friendly curve **BLS12-381**.

- **Signature Aggregation:** Multiple signatures $\sigma_1, \dots, \sigma_m$ from public keys $pk_1, \dots, pk_m$ over the same message $M$ can be summed into a single constant-size aggregate signature $\sigma_{\text{agg}} = \sum \sigma_i$ and verified against the aggregate public key $pk_{\text{agg}} = \sum pk_i$ using bilinear pairings $e(\cdot, \cdot)$:

$$e(G_1, \sigma_{\text{agg}}) = e(pk_{\text{agg}}, H(M))$$

- **Rogue-Key Attack & Mitigation:** Without extra verification, a malicious validator could register a crafted public key $pk_{\text{evil}} = pk_{\text{fake}} - pk_{\text{victim}}$, canceling out $pk_{\text{victim}}$ inside an aggregate key and forging a signature on behalf of both. Ethereum mitigates this by requiring a **Proof of Possession (PoP)** signature when a validator deposits its key.

---

## 4. Merkle Trees & Cryptographic Commitments

A **Merkle tree** commits an ordered dataset $L_0, \dots, L_{k-1}$ to a single 32-byte **Merkle root** while enabling $O(\log k)$ inclusion proofs.

```mermaid
flowchart BT
    L0["Leaf 0: H(H(addr0, amt0))"] --> N01["Node 01: H(sort(L0, L1))"]
    L1["Leaf 1: H(H(addr1, amt1))"] --> N01
    L2["Leaf 2: H(H(addr2, amt2))"] --> N23["Node 23: H(sort(L2, L3))"]
    L3["Leaf 3: H(H(addr3, amt3))"] --> N23
    N01 --> R["Merkle Root: H(sort(N01, N23))"]
    N23 --> R
```

- **Ethereum State Commitments:** Ethereum execution blocks commit to world state, transactions, and receipts using **Modified Merkle Patricia Tries (MPT)** (with Verkle trees researched for stateless clients).
- **Critical Smart Contract Merkle Pitfall (Second-Preimage Attack):** If an airdrop or allowlist contract hashes raw 64-byte leaf preimages directly (`keccak256(abi.encode(user, amount))`), an attacker can submit an **internal 64-byte node pair** `(leftChild, rightChild)` as a forged leaf!
  - *Mitigation:* Double-hash leaves (`keccak256(bytes.concat(keccak256(abi.encode(user, amount))))`) or apply explicit domain prefixes (`0x00` for leaves, `0x01` for internal nodes), as implemented by OpenZeppelin's Standard Merkle Tree library.

---

## 5. zk-SNARKs (Zero-Knowledge Succinct Non-Interactive Arguments of Knowledge)

A **zk-SNARK** allows a **Prover** to convince a **Verifier** (such as an Ethereum L1 smart contract) that a computation $f(x, w) = y$ was executed correctly for public inputs $x, y$ and private witness $w$, with a small proof size and fast verification time—without revealing $w$.

### Core Security Properties

1. **Completeness:** An honest prover with a valid witness always produces a proof accepted by the verifier.
2. **Knowledge Soundness:** A cheating prover cannot generate an accepting proof for a false statement without knowing a valid witness (except with negligible probability).
3. **Zero-Knowledge:** The proof reveals nothing about the private witness $w$ beyond the validity of the statement.

### Proving System Mechanics & Auditing Surfaces

- **Arithmetization:** High-level circuits (written in Circom, Noir, Halo2, or Cairo) are compiled into polynomial/arithmetic constraints (e.g., **R1CS** for Groth16, **PLONKish** gates for PLONK/Halo2).
- **Trusted Setup vs. Transparent:** Groth16 requires a circuit-specific trusted setup ceremony ("powers of tau" + phase 2). If the setup "toxic waste" trapdoor is leaked, an adversary can forge valid proofs for false statements—breaking **soundness** (not privacy). Universal setups (PLONK) or transparent systems (STARKs) reduce or eliminate per-circuit setup risk.
- **Top ZK Circuit Vulnerability — Under-Constrained Circuits:** In languages like Circom, witness generation (`<--`) is separated from constraint enforcement (`===`). Forgetting to constrain an intermediate signal lets a malicious prover supply an arbitrary bogus witness that still passes verification! Other frequent bugs include finite-field overflow/wrap-around, missing range checks, and verifier contract malleability (e.g., failing to reduce public inputs modulo the scalar field $r$).

---

## Practical Example: Testing ECDSA & `ecrecover` with Foundry `cast`

```bash
# 1. Inspect the deterministic address for Anvil default account #0
cast wallet address --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80

# 2. Sign an EIP-191 personal message using cast
cast wallet sign "OrchidLabs Web3 Verification" \
  --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80

# 3. Verify the signature against the expected signer
cast wallet verify "OrchidLabs Web3 Verification" <SIGNATURE_HEX> \
  --address 0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266
```

---

## Hands-On Exercise

Execute [Lab W3-01: ECDSA, Merkle Proofs & Local RPC Inspection](/web3/blockchain-fundamentals/lab-01-ecdsa-merkle-and-rpc-inspection/) to verify ECDSA signatures, test `ecrecover` malleability vs. OpenZeppelin-style low-$s$ checks, and verify double-hashed Merkle proofs in Solidity with Foundry.

---

## Further Reading & References

- EIP-2 (Homestead Hard-fork Changes — ECDSA Malleability) — [https://eips.ethereum.org/EIPS/eip-2](https://eips.ethereum.org/EIPS/eip-2)
- EIP-712 (Typed Structured Data Hashing and Signing) — [https://eips.ethereum.org/EIPS/eip-712](https://eips.ethereum.org/EIPS/eip-712)
- OpenZeppelin Cryptography Utilities (`ECDSA`, `MerkleProof`) — [https://docs.openzeppelin.com/contracts/5.x/api/utils#cryptography](https://docs.openzeppelin.com/contracts/5.x/api/utils#cryptography)
- Ethereum BLS Signatures & Consensus Spec — [https://eth2book.info/capella/part2/building_blocks/signatures/](https://eth2book.info/capella/part2/building_blocks/signatures/)
- 0xPARC ZK Bug Tracker — [https://github.com/0xPARC/zk-bug-tracker](https://github.com/0xPARC/zk-bug-tracker)
