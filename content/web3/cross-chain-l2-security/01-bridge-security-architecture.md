---
title: "Cross-Chain Bridge Security Architecture"
linkTitle: "01. Bridge Security"
weight: 10
description: "Cross-chain bridge architectures (lock-and-mint, burn-and-release), validator and relayer roles, message verification models, replay attacks, signature verification failures, and trust assumptions."
category: "Web3 Security"
tags:
  - "web3"
  - "bridges"
  - "cross-chain"
  - "signature-replay"
  - "security-architecture"
---

## Overview

Cross-chain bridges are among the highest-value targets in Web3 because they concentrate billions of dollars of collateral inside a single escrow contract (or minting authority) governed by cross-domain verification logic. Unlike single-chain smart contracts, bridges must prove that an event occurred on **Chain A** (with sufficient finality) before unlocking or minting assets on **Chain B**.

---

## Learning Objectives

- Contrast **lock-and-mint**, **burn-and-release**, and **liquidity-network** bridge architectures.
- Classify bridge verification models (**externally verified**, **optimistically verified**, **natively / ZK-light-client verified**) by their trust assumptions.
- Diagnose recurring bridge vulnerability classes: **signature verification failures**, **cross-chain/same-chain replay attacks**, **initialization/root bugs**, and **finality/reorg mismatches**.

---

## Prerequisites

- Completion of [Blockchain Cryptography](/web3/blockchain-fundamentals/02-blockchain-cryptography/) and [Vulnerability Taxonomy](/web3/smart-contract-auditing/02-vulnerability-taxonomy/).

---

## 1. Asset Custody Models: Lock-and-Mint vs. Burn-and-Release

```mermaid
sequenceDiagram
    participant User
    participant Src as Source Chain Escrow Contract
    participant Ver as Validators / Relayers / Prover
    participant Dst as Destination Chain Bridge Contract

    Note over User,Dst: Outbound Transfer (Lock-and-Mint)
    User->>Src: 1. deposit(token, amount, dstChainId, recipient)
    Src->>Src: 2. Lock native tokens & emit Deposit(nonce, ...)
    Ver->>Ver: 3. Wait for source finality & attest / generate proof
    Ver->>Dst: 4. relayMessage(payload, proof / quorum signatures)
    Dst->>Dst: 5. Verify proof + mark nonce processed -> mint wrappedToken

    Note over User,Dst: Return Transfer (Burn-and-Release)
    User->>Dst: 6. burn(wrappedToken, amount, srcChainId, recipient)
    Ver->>Src: 7. Relay burn attestation / proof
    Src->>User: 8. Verify proof + mark nonce processed -> unlock native token
```

### Key Architectural Risk: Unbacked Wrapped Assets
In **lock-and-mint** bridges, the source-chain escrow vault is a massive honeypot. If an attacker exploits the destination-chain minting verifier to mint unbacked wrapped tokens—or drains the source-chain escrow vault directly—all wrapped tokens circulating in DeFi on the destination chain become instantly undercollateralized ("insolvent bridge debt").

In **burn-and-release** (and native canonical burn-and-mint such as Circle CCTP), supply is burned on the source chain rather than held in a single giant lockbox, reducing custody concentration—though the minting/verification logic remains equally critical.

---

## 2. Validators, Relayers, and Trust Assumptions

A bridge separates **verification** (who attests that the source event is authentic?) from **relaying** (who pays gas to deliver the payload to the destination chain?):

| Verification Model | Mechanism | Trust Assumption | Primary Failure Mode |
| :--- | :--- | :--- | :--- |
| **Externally Verified (Multisig / MPC / PoS Guardian Set)** | $t$-of-$n$ off-chain validators observe Chain A and sign attestations checked on Chain B | Honest majority / threshold ($t$) of external bridge validators | Private key compromise (e.g., Ronin 5/9 multisig compromise), rogue quorum collusion, signature verification bug |
| **Optimistically Verified** | Relayers submit state roots; watchers have a fraud window (e.g., 30 min–7 days) to slash invalid roots | At least 1 honest, online, well-funded watcher + un-censored destination chain | Watcher downtime, censorship during window, broken initialization (e.g., Nomad zero-root bug) |
| **Natively / Light-Client Verified (ZK or On-Chain Consensus Proof)** | Destination contract verifies Chain A consensus headers (sync committee / ZK proof of consensus) + Merkle state proof | Cryptographic soundness + Chain A consensus security (minimal extra trust) | Verifier smart contract bug, ZK circuit under-constraint, gas cost & chain-upgrade fragility |

---

## 3. High-Impact Bridge Vulnerability Classes

### A. Signature Verification Failures
Bridge verifier contracts checking validator quorums frequently suffer from subtle implementation errors:
1. **Duplicate Signer Counting:** Looping over submitted signatures and incrementing `validCount++` without enforcing strictly ascending signer addresses (`signer > lastSigner`) or a `seen` bitmap allows an attacker to submit **one compromised validator's signature $t$ times** to satisfy a $t$-of-$n$ quorum!
2. **Unchecked `ecrecover` Returning `address(0)`:** If `isValidator[address(0)]` is accidentally true (or uninitialized slots equal `address(0)`), garbage signatures pass verification.
3. **Signature Malleability (High-$s$):** Tracking consumed *signatures* instead of consumed *message hashes / nonces* lets an attacker flip $(r, s, v) \to (r, n - s, v')$ and execute the same payout twice.
4. **Missing Domain Separation:** Signing `(recipient, amount, nonce)` without `sourceChainId`, `destinationChainId`, and `verifyingContract` lets a valid message for Chain B be replayed on Chain C (or replayed back on Chain A).

### B. Replay Attacks
- **Same-Chain Replay:** Omitting `processedMessages[messageHash] = true` (or updating it *after* an external call) enables repeated minting from one proof.
- **Cross-Chain / Hard-Fork Replay:** Hardcoding `chainId` at deployment rather than reading dynamic `block.chainid` breaks replay protection after a chain fork.

### C. Source Finality & Reorg Mismatches
If validators sign attestations after only 1–2 confirmations on a chain experiencing a shallow reorg (or unfinalized Ethereum slots), the source deposit can disappear in a reorg while the destination bridge has already minted permanent wrapped tokens—creating an instant unbacked mint.

### D. Zero-Root / Default-Value Initialization Bugs
When mapping `bytes32 root => uint256 confirmAt` uses `0` as both "unset" and "immediately confirmed" (a classic pitfall made famous by the 2022 Nomad Bridge exploit where `confirmAt[0x00...00] = 1` marked any unproven message as valid), any unprivileged user can copy valid calldata, swap their own recipient address, and drain the bridge.

---

## Hands-On Exercise

Exploit a vulnerable mock lock-and-mint bridge suffering from **missing replay protection, missing chain-ID domain separation, and ECDSA signature malleability**, then implement and verify an EIP-712 + canonical low-$s$ remediation in [Lab W3-08: Bridge Signature Replay & Domain Separation](/web3/cross-chain-l2-security/lab-08-bridge-signature-replay-and-verification/).

---

## Further Reading & References

- L2BEAT Bridges Risk Framework — [https://l2beat.com/bridges/summary](https://l2beat.com/bridges/summary)
- Vitalik Buterin on Cross-Chain Bridge Security Limits — [https://old.reddit.com/r/ethereum/comments/rwojtk/ama_we_are_the_efs_research_team_pt_7_07_january/hrngyk8/](https://old.reddit.com/r/ethereum/comments/rwojtk/ama_we_are_the_efs_research_team_pt_7_07_january/hrngyk8/)
- OpenZeppelin `ECDSA` & `EIP712` Security Reference — [https://docs.openzeppelin.com/contracts/5.x/api/utils#EIP712](https://docs.openzeppelin.com/contracts/5.x/api/utils#EIP712)
- SWC-117 (Signature Malleability) & SWC-121 (Missing Protection Against Signature Replay) — [https://swcregistry.io/](https://swcregistry.io/)
