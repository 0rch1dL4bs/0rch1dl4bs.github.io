---
title: "Web3 / Crypto"
weight: 70
chapter: false
icon: "link"
description: "Structured Web3, blockchain, and cryptocurrency security learning hub covering fundamentals, smart contract auditing, DeFi exploits, on-chain forensics, local-first tooling, and cross-chain L2 security."
---

Welcome to the **OrchidLabs Web3 Security Learning Hub** — a structured, laboratory-driven technical knowledge base for cybersecurity practitioners, protocol engineers, and aspiring smart contract auditors.

Unlike introductory crypto overviews, this curriculum treats blockchains as adversarial distributed systems where immutable code controls liquid capital. Roughly **70–80% of the learning workflow** is built around hands-on experimentation using local-first environments (**Foundry**, **Anvil**, **Cast**, **Slither**, **Echidna**, and local mock protocols).

> **Authorized Testing & Local-First Policy:** Every exploit reproduction, fuzz campaign, and forensics exercise in this hub runs against educational vulnerable contracts, local Anvil testnets, or isolated local forks. Never target live third-party protocols without explicit authorization or a defined bug bounty scope.

---

## Learning Architecture (Fundamental → Protocol & Cross-Chain Security)

```mermaid
flowchart TD
    S1["01. Blockchain Fundamentals<br/>Consensus · Cryptography · P2P & RPC"]
    S2["02. Smart Contract Auditing<br/>EVM · Vulnerabilities · Static Analysis · Fuzzing · FV"]
    S3["03. DeFi Security<br/>AMMs · Oracles · Flash Loans · Reentrancy · Economics"]
    S4["04. Blockchain Forensics<br/>Tx Tracing · Clustering · Mixers · MEV"]
    S5["05. Tooling & Infrastructure<br/>Foundry · Hardhat · Slither · Tenderly · Anvil & RPC"]
    S6["06. Cross-Chain & L2 Security<br/>Bridges · Optimistic Rollups · ZK Rollups · Messaging"]
    LM["07. Learning Materials & Lab Directory<br/>Vulnerability Matrix · Lab Index · Forensics SOP"]

    S1 --> S2
    S1 --> S5
    S2 --> S3
    S2 --> S4
    S5 --> S2
    S5 --> S3
    S5 --> S4
    S3 --> S6
    S4 --> S6
    S2 -.-> LM
    S3 -.-> LM
    S4 -.-> LM
    S6 -.-> LM
```

---

## Study Areas

| # | Study Area | Core Scope & Security Domains | Hands-On Lab | Level |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [Blockchain Fundamentals](/web3/blockchain-fundamentals/) | PoW/PoS/PoA consensus, finality & reorgs, ECDSA/BLS/zk-SNARKs, Merkle proofs, P2P topology, mempool, and RPC attack surfaces | [Lab W3-01: ECDSA, Merkle & RPC Inspection](/web3/blockchain-fundamentals/lab-01-ecdsa-merkle-and-rpc-inspection/) | Beginner → Intermediate |
| **02** | [Smart Contract Auditing](/web3/smart-contract-auditing/) | EVM execution & storage model, Solidity/Vyper security, 13-class vulnerability taxonomy, Slither/Mythril static analysis, Foundry/Echidna fuzzing, formal verification | [Lab W3-02: Reentrancy & Access Control](/web3/smart-contract-auditing/lab-02-reentrancy-and-access-control-audit/) · [Lab W3-03: Proxy Collision & Invariant Fuzzing](/web3/smart-contract-auditing/lab-03-delegatecall-storage-collision-and-invariant-fuzzing/) | Intermediate |
| **03** | [DeFi Security](/web3/defi-security/) | Constant-product AMMs, slippage & IL, spot vs TWAP oracles, atomic flash loans, multi-variant reentrancy, governance & liquidation attacks | [Lab W3-04: Flash Loan Spot Oracle Exploit](/web3/defi-security/lab-04-flash-loan-spot-oracle-manipulation/) · [Lab W3-05: Read-Only Reentrancy](/web3/defi-security/lab-05-read-only-reentrancy-in-defi-vaults/) | Intermediate → Advanced |
| **04** | [Blockchain Forensics](/web3/blockchain-forensics/) | Call-trace & event-log analysis, address clustering heuristics, mixer tracing limits, MEV/sandwich detection, Chainalysis & TRM public methodologies | [Lab W3-06: On-Chain Exploit Tracing & MEV](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/) | Intermediate |
| **05** | [Tooling & Infrastructure](/web3/tooling-infrastructure/) | Foundry, Hardhat, Brownie, Slither, Mythril, Tenderly, Phalcon, Blockscout, Anvil, JSON-RPC/WS hardening, and private key security | [Lab W3-07: Anvil State & RPC Hardening](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) | Beginner → Intermediate |
| **06** | [Cross-Chain & L2 Security](/web3/cross-chain-l2-security/) | Lock-and-mint / burn-and-release bridges, signature & replay bugs, Optimism/Arbitrum fraud proofs, zkSync validity proofs & DA, relayer trust models | [Lab W3-08: Bridge Signature Replay](/web3/cross-chain-l2-security/lab-08-bridge-signature-replay-and-verification/) | Intermediate → Advanced |

---

## Learning Materials & Cross-References

All cross-cutting reference matrices, lab indexes, local testnet deployment guides, and forensics playbooks are consolidated under [Learning Materials](/web3/learning-materials/) to prevent duplication:

- [Smart Contract Vulnerability Taxonomy Matrix](/web3/learning-materials/01-vulnerability-taxonomy-matrix/) — Quick-reference vulnerability index linking Study Areas 02, 03, and 06.
- [Hands-On Lab Directory & Local Testnet Guide](/web3/learning-materials/02-hands-on-lab-directory/) — Complete index of Labs W3-01 through W3-08 plus local Anvil and Foundry fork setup playbooks.
- [Blockchain Forensics Investigation Playbook](/web3/learning-materials/03-forensics-investigation-playbook/) — Reproducible evidence collection, trace documentation, and attribution confidence reporting SOP.
- For CTF-oriented competition workflows and wargame lists (Ethernaut, Damn Vulnerable DeFi, Capture The Ether), see [CTF: Blockchain & Smart Contract Security](/ctf/blockchain/).

---

## Recommended Practitioner Progression

1. **Foundation & Local Stack (Weeks 1–2):** Complete [Tooling & Infrastructure](/web3/tooling-infrastructure/) alongside [Blockchain Fundamentals](/web3/blockchain-fundamentals/) so you have a working Foundry/Anvil lab environment before inspecting smart contract bytecode and signatures.
2. **Core Auditing Discipline (Weeks 3–5):** Work through [Smart Contract Auditing](/web3/smart-contract-auditing/) and execute Labs W3-02 and W3-03 to build a repeatable manual review + static analysis + invariant fuzzing workflow.
3. **Protocol & Economic Threat Modeling (Weeks 6–8):** Progress into [DeFi Security](/web3/defi-security/) and reproduce flash-loan oracle manipulation (Lab W3-04) and read-only reentrancy (Lab W3-05) locally.
4. **Incident Investigation & Cross-Domain Security (Weeks 9–11):** Complete [Blockchain Forensics](/web3/blockchain-forensics/) (Lab W3-06) and [Cross-Chain & L2 Security](/web3/cross-chain-l2-security/) (Lab W3-08).

---

## Content Roadmap

| Phase | Scope | Status |
| :--- | :--- | :--- |
| **Phase 1 — Core Hub & All 6 Study Areas** | Landing hub, 6 study area overviews, 19 deep technical tutorials, 8 hands-on Foundry/Anvil labs, and 3 consolidated learning material guides | **Implemented** |
| **Phase 2 — Extended Static & Symbolic Labs** | Dedicated containerized Slither custom-detector lab, Echidna multi-contract property campaign lab, and Halmos symbolic verification walkthrough | Planned |
| **Phase 3 — Advanced Protocol & Non-EVM Tracks** | Uniswap V3 tick/liquidity math auditing, ERC-4337 Account Abstraction bundler/paymaster threat modeling, and Solana Anchor security fundamentals | Planned |

---

*OrchidLabs — Technical Knowledge Base. All materials are provided strictly for educational and authorized security testing purposes.*
