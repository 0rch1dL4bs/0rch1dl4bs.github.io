---
title: "Development & Auditing Tools (Foundry, Hardhat, Brownie, Slither, Mythril)"
linkTitle: "01. Dev & Auditing Tools"
weight: 10
description: "Structured eight-part engineering tutorials for core open-source Web3 development and auditing tools: Foundry, Hardhat, Brownie, Slither, and Mythril."
category: "Web3 Security"
tags:
  - "web3"
  - "foundry"
  - "hardhat"
  - "brownie"
  - "slither"
  - "mythril"
---

## Overview

Modern smart contract security engineering prioritizes **open-source, local-first toolchains** that run deterministically offline without exposing proprietary audit code or private keys to third-party SaaS endpoints. This guide provides structured, operational blueprints for five core frameworks and analyzers: **Foundry**, **Hardhat**, **Brownie** (legacy maintenance context), **Slither**, and **Mythril**.

Each tool follows the OrchidLabs eight-part standard: **Purpose, Architecture, Installation, Configuration, Basic Usage, Security Considerations, Practical Exercise, and Expected Results**.

---

## 1. Foundry (`forge`, `cast`, `anvil`, `chisel`)

### 1.1 Purpose
Foundry is the industry-standard Rust-based Ethereum development, testing, fuzzing, and exploit-reproduction suite. Tests and exploit scripts are written directly in **Solidity**, eliminating JavaScript/ABI translation friction during audits.

### 1.2 Architecture
Foundry comprises four modular Rust binaries backed by **revm** (an ultra-fast Rust EVM implementation):
- **`forge`:** Compiler orchestration (`solc` auto-management), unit/fuzz/invariant testing, deployment scripts, storage layout inspection.
- **`cast`:** Swiss-army CLI for JSON-RPC queries, ABI encoding/decoding, signature verification, and transaction replay (`cast run`).
- **`anvil`:** Local Ethereum node and mainnet-forking testbed (see [RPC Nodes & Anvil](/web3/tooling-infrastructure/03-rpc-nodes-anvil-and-key-security/)).
- **`chisel`:** Interactive Solidity REPL for quick opcode/math experiments.

### 1.3 Installation
```bash
curl -L https://foundry.paradigm.xyz | bash
foundryup
forge --version && cast --version && anvil --version
```

### 1.4 Configuration (`foundry.toml`)
```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc_version = "0.8.24"
optimizer = true
optimizer_runs = 200
ffi = false

[fuzz]
runs = 512

[invariant]
runs = 256
depth = 32
```

### 1.5 Basic Usage
```bash
forge init audit-sandbox --no-git
cd audit-sandbox
forge build --sizes
forge test -vvvv
forge inspect src/Counter.sol:Counter storage-layout --pretty
```

### 1.6 Security Considerations
- **Keep `ffi = false` by default:** Enabling Foreign Function Interface (`ffi = true`) allows Solidity tests in untrusted repositories to execute arbitrary shell commands on your host OS! Always inspect `foundry.toml` and `test/` before running `forge test` on an unknown repo.
- **Never put mainnet private keys in `.env` or shell history:** Use encrypted Foundry keystores (`cast wallet import`) or hardware wallets (`--ledger` / `--trezor`).

### 1.7 Practical Exercise
Initialize a local project with `forge init --no-git /tmp/foundry-check`, run `forge test -vv`, and inspect `Counter`'s storage layout with `forge inspect`.

### 1.8 Expected Results
`forge test` compiles via `solc` and executes `test_Increment()` and `testFuzz_SetNumber(uint256)` (256 fuzz runs), reporting `2 passed; 0 failed`. `forge inspect` reports `number` (`uint256`) at storage slot `0`, offset `0`.

---

## 2. Hardhat

### 2.1 Purpose
Hardhat is a TypeScript/JavaScript Ethereum development environment widely used for full-stack dApp integration testing, upgradeable proxy verification plugins (`@openzeppelin/hardhat-upgrades`), and legacy DeFi repositories.

### 2.2 Architecture
Hardhat runs on Node.js with a modular task/plugin architecture (`@nomicfoundation/hardhat-toolbox`), an embedded in-process EVM (**Hardhat Network** powered by EDR/Rust in modern versions), and TypeScript client libraries (**viem** or **ethers.js**).

### 2.3 Installation
```bash
mkdir hh-audit && cd hh-audit
npm init -y
npm install --save-dev hardhat @nomicfoundation/hardhat-toolbox
npx hardhat init
```

### 2.4 Configuration (`hardhat.config.ts`)
```ts
import { HardhatUserConfig } from "hardhat/config";
import "@nomicfoundation/hardhat-toolbox";

const config: HardhatUserConfig = {
  solidity: {
    version: "0.8.24",
    settings: { optimizer: { enabled: true, runs: 200 } },
  },
  networks: {
    hardhat: { chainId: 31337 },
  },
};
export default config;
```

### 2.5 Basic Usage
```bash
npx hardhat compile
npx hardhat test
npx hardhat node   # Starts local JSON-RPC node on 127.0.0.1:8545
```

### 2.6 Security Considerations
- **Supply-Chain / npm Dependency Risk:** Hardhat installs hundreds of npm packages. Audit `package.json` lifecycle scripts (`postinstall`) and run unknown audit targets inside containers/VMs with `--ignore-scripts` review.
- **Secret Hygiene:** Use `npx hardhat vars set` (encrypted configuration variables) rather than plaintext `.env` files committed accidentally to Git.

### 2.7 Practical Exercise
Scaffold a minimal Hardhat TypeScript project locally, compile the sample `Lock.sol` contract, and execute `npx hardhat test`.

### 2.8 Expected Results
Hardhat downloads the configured `solc` binary, compiles `contracts/Lock.sol` into `artifacts/`, and runs the Mocha/Chai test suite with passing deployment, unlock-time, and event assertions.

---

## 3. Brownie (Legacy Python Framework Context)

### 3.1 Purpose
Brownie is a Python-based smart contract framework historically used by major DeFi protocols (e.g., Yearn, Curve ecosystems). *Version/Maintenance Note:* Official Brownie development is largely in maintenance mode (with **Ape Framework** and **Foundry** replacing it for new projects), yet auditors still encounter Brownie repositories during legacy audits and Vyper reviews.

### 3.2 Architecture
Brownie wraps `py-solc-x` / `vyper`, **Web3.py**, **pytest**, and Ganache/Anvil local nodes to provide an interactive Python console for contract deployment and stateful testing.

### 3.3 Installation
```bash
# Use isolated virtual environment (Python 3.10/3.11 recommended for legacy compatibility)
python3 -m venv ~/.venvs/brownie
source ~/.venvs/brownie/bin/activate
pip install eth-brownie
```

### 3.4 Configuration (`brownie-config.yaml`)
```yaml
compiler:
  solc:
    version: 0.8.20
    optimizer:
      enabled: true
      runs: 200
networks:
  default: development
```

### 3.5 Basic Usage
```bash
brownie init
brownie compile
brownie test -v
brownie console   # Interactive Web3.py shell
```

### 3.6 Security Considerations
- **Pinned Legacy Dependencies:** Installing Brownie globally can break modern Python tools (`web3>=6`, `slither`). Always isolate Brownie in a dedicated virtualenv or Docker container.
- **Account Keystores:** Never reuse Brownie local test accounts (`accounts[0]`) on public networks; encrypted Brownie accounts (`brownie accounts new`) should still be limited to low-value dev/testnet keys.

### 3.7 Practical Exercise
In an isolated virtualenv (or when auditing an older Vyper repo), run `brownie compile` on a sample Vyper/Solidity contract and verify ABI generation in `build/contracts/`.

### 3.8 Expected Results
Brownie invokes the specified compiler, produces JSON artifacts containing ABI and bytecode under `build/contracts/`, and executes `pytest` tests against a local development chain.

---

## 4. Slither

### 4.1 Purpose
Slither (by Trail of Bits) is a fast Solidity/Vyper static analysis framework offering 90+ vulnerability detectors, architectural printers (call graphs, inheritance, storage summaries), and a Python API for writing custom protocol-specific detectors.

### 4.2 Architecture
Slither invokes `crytic-compile` to obtain ASTs from Foundry/Hardhat/Solc, translates Solidity into **SlithIR** (an SSA-based intermediate representation), builds Control Flow and Data Dependency graphs, and executes modular detector and printer passes.

### 4.3 Installation
```bash
python3 -m venv ~/.venvs/slither
source ~/.venvs/slither/bin/activate
pip install slither-analyzer solc-select
```

### 4.4 Configuration (`slither.config.json`)
```json
{
  "filter_paths": "(lib/|test/|script/|node_modules/)",
  "exclude_informational": true,
  "exclude_optimization": true,
  "exclude_low": false
}
```

### 4.5 Basic Usage
```bash
slither . --config-file slither.config.json
slither . --print human-summary
slither . --detect reentrancy-eth,arbitrary-send-eth,tx-origin
```

### 4.6 Security Considerations
- **Compilation Runs Framework Code:** Running Slither on a Foundry/Hardhat directory invokes the underlying build tool; inspect build configs (`foundry.toml`, `hardhat.config.js`) first.
- **False Positives & False Negatives:** Slither cannot prove business-logic safety and regularly flags guarded external calls. Always manually verify every finding (see [Static Analysis Workflow](/web3/smart-contract-auditing/03-static-analysis-workflow/)).

### 4.7 Practical Exercise
Run `slither . --print contract-summary` and `slither . --detect reentrancy-eth` against the vulnerable contract from [Lab W3-02](/web3/smart-contract-auditing/lab-02-reentrancy-and-access-control-audit/).

### 4.8 Expected Results
Slither outputs a table of functions, modifiers, and state variable reads/writes, and flags high-severity `reentrancy-eth` on the unpatched withdrawal path (and clears the finding after the CEI + `nonReentrant` fix).

---

## 5. Mythril

### 5.1 Purpose
Mythril (by Consensys Diligence) is a security analysis tool for EVM bytecode using **symbolic execution**, **SMT solving (Z3)**, and **taint analysis** to uncover reachable vulnerability states (integer bugs, unprotected `SELFDESTRUCT`, arbitrary ETH extraction, reentrancy, assertion violations).

### 5.2 Architecture
Mythril disassembles EVM bytecode into its **LASER** symbolic EVM engine, models symbolic transactions across multiple call depths, encodes path constraints into SMT formulas solved by Z3, and emits SWC-mapped findings with concrete witness inputs.

### 5.3 Installation
```bash
# Recommended: containerized execution to avoid Python/Z3 build conflicts
docker pull mythril/myth
# Or isolated virtualenv:
python3 -m venv ~/.venvs/mythril && ~/.venvs/mythril/bin/pip install mythril
```

### 5.4 Configuration
Pass Solidity remappings via JSON (`remappings.json`) and tune solver budgets (`--execution-timeout`, `--max-depth`, `-t` transaction count):
```json
{
  "remappings": ["forge-std/=lib/forge-std/src/"]
}
```

### 5.5 Basic Usage
```bash
# Analyze a local Solidity file (up to 2 transactions deep, 120s budget)
myth analyze src/VulnerableVault.sol -t 2 --max-depth 22 --execution-timeout 120

# Analyze raw deployed bytecode from a local Anvil RPC
myth analyze -a <CONTRACT_ADDRESS> --rpc http://127.0.0.1:8545 -t 2
```

### 5.6 Security Considerations
- **Resource Exhaustion (Path Explosion):** Deep multi-transaction symbolic analysis (`-t 4+`) can consume gigabytes of RAM and hours of CPU. Always set `--execution-timeout` and memory limits in Docker (`--memory=4g`).
- **Incomplete Soundness:** Timeouts mean unexplored paths—a clean Mythril report does **not** prove absence of vulnerabilities.

### 5.7 Practical Exercise
Run Mythril (via Docker or local venv) with `-t 2 --execution-timeout 90` against a single small vulnerable contract (such as an unprotected `withdrawAll()` using `tx.origin`) and inspect the SWC ID and concrete calldata witness generated by Z3.

### 5.8 Expected Results
Mythril reports the matching SWC issue (e.g., `SWC-115: Authorization through tx.origin` or `SWC-107: Reentrancy`) alongside an exact transaction sequence (`Caller`, `Calldata`, `Value`) that reaches the vulnerable state.

---

## Further Reading & References

- The Foundry Book — [https://book.getfoundry.sh/](https://book.getfoundry.sh/)
- Hardhat Documentation — [https://hardhat.org/docs](https://hardhat.org/docs)
- Slither Documentation & Wiki — [https://github.com/crytic/slither](https://github.com/crytic/slither)
- Mythril Documentation — [https://mythril-classic.readthedocs.io/](https://mythril-classic.readthedocs.io/)
- Ape Framework (Modern Python Successor to Brownie) — [https://docs.apeworx.io/](https://docs.apeworx.io/)
