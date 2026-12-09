---
title: "Learning Materials & Lab Directory"
linkTitle: "07. Learning Materials"
weight: 70
description: "Consolidated Web3 security reference matrices, hands-on auditing and DeFi lab directory, local testnet deployment guides, and blockchain forensics investigation workflows."
category: "Web3 Security"
tags:
  - "web3"
  - "learning-materials"
  - "labs"
  - "playbooks"
  - "references"
---

## Overview

This section consolidates cross-cutting reference materials, practical lab indexes, and operational playbooks that span all six Web3 Security Study Areas. Rather than duplicating tutorial text across multiple pages, every resource here serves as an authoritative index or operational template linking directly back to the relevant Study Area guides and hands-on laboratories.

---

## Five Core Resource Tracks

| Resource Track | Where It Lives | Related Study Areas |
| :--- | :--- | :--- |
| **1. Smart Contract Vulnerability Taxonomy & Exploits** | [Vulnerability Taxonomy & Exploit Matrix](/web3/learning-materials/01-vulnerability-taxonomy-matrix/) | [02. Smart Contract Auditing](/web3/smart-contract-auditing/), [03. DeFi Security](/web3/defi-security/), [06. Cross-Chain & L2](/web3/cross-chain-l2-security/) |
| **2. Hands-On Auditing Labs with Vulnerable Contracts** | [Hands-On Lab Directory & Local Testnet Guide](/web3/learning-materials/02-hands-on-lab-directory/) (Labs W3-02, W3-03, W3-08) | [02. Smart Contract Auditing](/web3/smart-contract-auditing/), [06. Cross-Chain & L2](/web3/cross-chain-l2-security/) |
| **3. DeFi Attack Reproduction Exercises** | [Hands-On Lab Directory & Local Testnet Guide](/web3/learning-materials/02-hands-on-lab-directory/) (Labs W3-04, W3-05) | [03. DeFi Security](/web3/defi-security/) |
| **4. Blockchain Forensics Investigation Workflows** | [Blockchain Forensics Investigation Playbook](/web3/learning-materials/03-forensics-investigation-playbook/) & [Lab W3-06](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/) | [04. Blockchain Forensics](/web3/blockchain-forensics/) |
| **5. Local Testnet & Fork Deployment Guides** | [Hands-On Lab Directory & Local Testnet Guide](/web3/learning-materials/02-hands-on-lab-directory/) & [Lab W3-07](/web3/tooling-infrastructure/lab-07-anvil-forking-and-rpc-hardening/) | [05. Tooling & Infrastructure](/web3/tooling-infrastructure/), [01. Blockchain Fundamentals](/web3/blockchain-fundamentals/) |

---

## Practice Ratio & Methodology

OrchidLabs structures Web3 security mastery around a **70–80% hands-on practice ratio**:

1. **Read the Core Mechanism** in the corresponding Study Area tutorial.
2. **Build & Break Locally** by running the linked Foundry/Anvil laboratory and modifying exploit parameters.
3. **Patch & Verify Invariants** by writing failing-then-passing regression tests and invariant campaigns.
4. **Document Evidence** using the forensics playbook or an audit finding template (Root Cause → Impact → PoC → Recommended Mitigation).
