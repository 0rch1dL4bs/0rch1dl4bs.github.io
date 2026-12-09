---
title: "Blockchain Forensics Investigation Playbook (SOP)"
linkTitle: "03. Forensics Playbook"
weight: 30
description: "Reproducible standard operating procedure (SOP) for public on-chain blockchain forensics investigations: evidence capture, trace reconstruction, graph analysis, confidence scoring, and reporting."
category: "Web3 Security"
tags:
  - "web3"
  - "forensics"
  - "playbook"
  - "incident-response"
  - "sop"
---

## Overview

This Standard Operating Procedure (SOP) provides a repeatable, evidence-driven workflow for investigating on-chain security incidents using **strictly public blockchain data** and open-source tools. It operationalizes the concepts from [Study Area 04: Blockchain Forensics](/web3/blockchain-forensics/) and pairs directly with [Lab W3-06](/web3/blockchain-forensics/lab-06-onchain-exploit-tracing-and-mev-detection/).

---

## Phase 1: Scope & Evidence Preservation

Before interpreting intent or attributing actors, preserve immutable raw artifacts:

1. **Record Exact Identifiers:**
   - Network & Chain ID (e.g., Ethereum Mainnet `1`, Arbitrum One `42161`, Optimism `10`).
   - Seed transaction hash(es), block number(s), UTC timestamps, and `transactionIndex`.
   - Victim contract address(es) and suspected attacker EOA / contract addresses.
2. **Capture Deterministic Raw Data:**
   ```bash
   # Export immutable JSON receipts and transactions for archival
   cast tx <TX_HASH> --json --rpc-url "$RPC_URL" > evidence_tx.json
   cast receipt <TX_HASH> --json --rpc-url "$RPC_URL" > evidence_receipt.json
   cast run <TX_HASH> --trace --rpc-url "$RPC_URL" > evidence_trace.txt
   ```
3. **Hash Evidence Files:** Record `sha256sum evidence_*` in your case log for reproducibility.

---

## Phase 2: Execution & Fund-Flow Reconstruction

1. **Inspect Balance Deltas First:** Identify net asset inflows and outflows across ETH and all ERC-20/ERC-721 tokens (cross-checking event logs against storage/balance diffs to avoid spoofed `Transfer` logs).
2. **Map Nested Calls:** From the call trace (`cast run --trace` or Phalcon/Blockscout), build a chronological execution timeline:
   - Flash loan initiation & repayment,
   - Price/oracle distortion or reentrant callback depth,
   - Drained asset conversion (DEX swaps, stablecoin swaps),
   - Collector / consolidation addresses.
3. **Check Preceding Failed Transactions:** Review the attacker EOA's lower nonces (`nonce - 1`, `nonce - 2`)—failed dry-runs or contract deployments often expose testing wallets and earlier gas funding sources.

---

## Phase 3: Upstream Funding & Downstream Hop Tracing

1. **Upstream Gas Source:** Trace the very first incoming ETH transfer to the exploit deployer EOA (nonce `0` funding). Record whether it originated from a known exchange withdrawal, bridge, mixer, or another EOA.
2. **Downstream Dispersal Table:** Track every hop explicitly:

| Hop | Block / UTC Time | Tx Hash (Short) | From | To | Asset & Amount | Mechanism / Notes |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | `...` | `0x...` | Victim Pool | Exploit Contract | `...` | Root exploit call |
| 1 | `...` | `0x...` | Exploit Contract | Collector EOA | `...` | Internal payout |
| 2 | `...` | `0x...` | Collector EOA | DEX / Bridge / Mixer | `...` | Swap or obfuscation boundary |

3. **MEV & Ordering Check:** Verify adjacent transactions (`txIndex - 1`, `txIndex + 1`) for sandwich attacks, generalized front-runners, or whitehat rescue interference.

---

## Phase 4: Clustering & Confidence Rating Rules

Never present a heuristic guess as established fact. Tag every entity link with an explicit confidence level:

- **HIGH (Direct / Cryptographic):** Same private key (`from`), contract creator/owner slot, or verified on-chain signature.
- **MEDIUM (Corroborated Behavioral):** $\ge 2$ independent heuristics agree (e.g., shared unique CEX deposit address + shared gas funder + matching custom bytecode).
- **LOW (Circumstantial Hypothesis):** Single weak signal (e.g., post-mixer timing correlation or approximate amount match). Explicitly state: *"Deterministic on-chain linkage ends at the privacy pool boundary."*

---

## Phase 5: Report Structure (Handoff Template)

1. **Executive Summary:** Date/time (UTC), affected protocol, estimated asset impact (in native token quantities, not only fluctuating USD), and current status of funds.
2. **Technical Root Cause:** Concise explanation of the exploited vulnerability with exact contract/function references.
3. **Verified On-Chain Timeline:** Chronological table of transaction hashes, blocks, and fund hops.
4. **Address Inventory & Confidence Matrix:** Categorized list of involved addresses (Attacker, Exploit Contract, Intermediaries, Bridges/Mixers, Exchange Touchpoints) with High/Medium/Low attribution justification.
5. **Actionable Next Steps:** Recommended protocol mitigations, monitoring alerts for dormant attacker wallets, and preserved evidence hashes for authorized incident response or law-enforcement handoff.

---

## References

- [01. Transaction Tracing & Event Log Analysis](/web3/blockchain-forensics/01-transaction-tracing-and-logs/)
- [02. Address Clustering, Mixers & Forensics Methodologies](/web3/blockchain-forensics/02-address-clustering-and-mixers/)
- [03. MEV Detection & Mempool Monitoring](/web3/blockchain-forensics/03-mev-detection-and-mempool/)
- Ethereum Execution JSON-RPC Docs — [https://ethereum.github.io/execution-apis/api-documentation/](https://ethereum.github.io/execution-apis/api-documentation/)
