+++
title = "Blockchain & Smart Contract Security"
linkTitle = "Blockchain"
weight = 70
chapter = false
description = "Blockchain security for CTF: Ethereum smart contracts, Web3 vulnerabilities, DeFi exploits, and cryptocurrency fundamentals."
+++

## A. Overview

Blockchain security in CTF focuses on **smart contract vulnerabilities**, **DeFi protocol exploits**, **cryptocurrency fundamentals**, and **Web3 application security**. Unlike traditional categories, blockchain challenges involve a transparent, immutable, adversarial environment where code *is* law — bugs cannot be patched once deployed (unless upgradeable), and financial incentives drive sophisticated attacks.

The primary platform is **Ethereum (EVM)** — Solidity, Vyper, Yul — but challenges also appear for **Solana (Rust/BPF)**, **Cosmos (Go/Rust)**, **Bitcoin Script**, and **Layer 2s** (Arbitrum, Optimism, zkSync). CTF challenges provide: contract source code, deployed address (testnet/mainnet fork), transaction data, or a vulnerable dApp frontend.

**Role in CTF:** Blockchain challenges test: vulnerability identification (reentrancy, access control, arithmetic, oracle manipulation), exploit construction (Foundry/Hardhat scripts, raw calldata), and post-exploitation (funds recovery, state manipulation). Categories: Smart Contract, DeFi, Cryptography (ECDSA, BLS, VRF), Consensus/MEV, Forensics (trace analysis).

**Real-world relevance:** DeFi hacks exceed $10B+ in losses (2020-2024). Major exploits: DAO (reentrancy), Poly Network (cross-chain), Nomad Bridge (merkle root), Euler Finance (read-only reentrancy), Curve (reentrancy + price manipulation). Skills translate directly to smart contract auditing, bug bounties (Immunefi, HackenProof), and protocol security engineering.

---

## B. Learning Objectives

By completing this category, learners will be able to:

1. **Understand EVM internals:** Opcodes, stack/memory/storage, gas, call context, `delegatecall`, `create2`, precompiles
2. **Read and audit Solidity/Vyper:** Identify vulnerability patterns, understand storage layout, inheritance, libraries, interfaces
3. **Exploit common vulnerability classes:** Reentrancy, Access Control, Integer Overflow/Underflow, Oracle Manipulation, MEV, Signature Replay, Upgradeability
4. **Use development frameworks:** Foundry (forge, cast, anvil, chisel), Hardhat, Brownie (legacy), Slither (static analysis), Echidna (fuzzing)
5. **Interact with contracts:** `cast call/send`, `forge script`, raw calldata construction, multicall, flash loans
6. **Analyze transactions:** Tenderly, Phalcon, BlockSec Phalcon, Etherscan trace, `cast run`/`debug`
7. **Understand DeFi primitives:** ERC20/721/1155, AMM (Uniswap V2/V3), Lending (Aave, Compound), Stablecoins, Oracles (Chainlink, TWAP), Flash Loans
8. **Write exploit scripts:** Foundry test contracts, TypeScript (Hardhat/viem), Python (web3.py/eth-ape)

---

## C. Core Concepts

### Beginner
- **Blockchain Basics:** Blocks, transactions, accounts (EOA vs Contract), nonce, gas, gas price, base fee, priority fee, EIP-1559
- **EVM Execution Model:** Stack (256-bit words), Memory (byte-array, volatile), Storage (persistent key-value, 32-byte slots), Calldata (read-only)
- **Solidity Fundamentals:** State variables, functions (visibility: public/external/internal/private), modifiers, events, errors, `fallback`/`receive`
- **Key Opcodes:** `CALL`, `DELEGATECALL`, `STATICCALL`, `CREATE`, `CREATE2`, `SLOAD`, `SSTORE`, `MLOAD`, `MSTORE`, `RETURN`, `REVERT`, `SELFDESTRUCT`
- **ABI Encoding:** Function selector (4 bytes), static/dynamic types, `abi.encode`, `abi.encodePacked`, `abi.decode`
- **Token Standards:** ERC20 (fungible), ERC721 (NFT), ERC777 (hooks), ERC1155 (multi-token), ERC4626 (vaults)
- **Development Setup:** Foundry (`forge init`, `forge build`, `forge test`, `cast`, `anvil`), Hardhat (`npx hardhat`), Node.js, `viem`/`ethers.js`

### Intermediate
- **Storage Layout:** Slot packing (multiple vars in one slot), inheritance order, `constant`/`immutable` (no slot), mapping/array slots (`keccak256(key . slot)`), proxy storage collisions
- **Call Types:** `call` (new context), `delegatecall` (caller's context — proxy pattern), `staticcall` (no state change), `create`/`create2` (deploy)
- **Reentrancy:** Single-function, Cross-function, Cross-contract, Read-only (view functions reading stale state), `transfer`/`send` (2300 gas) vs `call` (forward all gas)
- **Access Control:** `onlyOwner`, `onlyRole` (OpenZeppelin AccessControl), missing checks, `tx.origin` vs `msg.sender`, `delegatecall` to untrusted
- **Arithmetic:** Solidity 0.8+ built-in overflow checks, `unchecked` blocks, `SafeMath` (pre-0.8), precision loss (division before multiplication), rounding errors
- **Oracle/Price Manipulation:** Spot price vs TWAP, `getReserves()` manipulation, flash loan + swap + repay, Chainlink `latestRoundData` staleness
- **Signature Verification:** `ecrecover`, EIP-191 (personal sign), EIP-712 (structured data), replay protection (chainId, nonce, domain separator), `ERC20Permit`
- **Upgradeability:** Transparent Proxy (OpenZeppelin), UUPS, Beacon, Diamond (EIP-2535) — storage layout compatibility, initializer vs constructor, `initializer` modifier
- **ERC20 Pitfalls:** `transfer`/`transferFrom` return value (non-standard), `approve` race condition, fee-on-transfer, rebasing, `permit` (EIP-2612)

### Advanced
- **MEV & Front-running:** Priority gas auctions, sandwich attacks, generalized frontrunners, Flashbots bundles, `block.basefee` manipulation
- **Cross-Chain / Bridge Security:** Merkle proofs, light clients, validator sets, message passing (Wormhole, LayerZero, Axelar, CCIP)
- **Zero-Knowledge in Smart Contracts:** Groth16/Plonk verifiers (snarkjs), `pairing` precompile (0x08), recursive proofs, ZK-EVM concepts
- **EVM Internals Deep:** Gas cost calculation (EIP-2929, EIP-3529), access lists (EIP-2930), `COINBASE`/`DIFFICULTY`/`RANDOMNESS` (EIP-4399), `BLOBHASH`/`BLOBBASEFEE` (EIP-4844)
- **Formal Verification:** Certora, Halmos, Kontrol (Foundry + K framework), `forge test --fuzz` with invariants
- **Advanced DeFi:** Uniswap V3 concentrated liquidity (ticks, sqrtPriceX96), Aave V3 (eMode, isolation mode), EigenLayer (restaking), Intent-based architectures
- **Smart Contract Wallets:** ERC-4337 (Account Abstraction), EntryPoint, UserOperation, Paymaster, Bundler, signature aggregation (BLS)
- **Solana/Rust/BPF:** Account model (PDA, CPI, rent), Anchor framework, common bugs (missing signer, account confusion, arithmetic)

---

## D. Technical Topics

| Subtopic | Key Concepts |
|----------|--------------|
| **Reentrancy** | Checks-Effects-Interactions, `ReentrancyGuard`, `nonReentrant`, read-only reentrancy (view functions), cross-contract via `delegatecall` |
| **Access Control** | Missing `onlyOwner`, `tx.origin` phishing, `delegatecall` to attacker contract, function selector clashing (EIP-1967) |
| **Integer Arithmetic** | `unchecked` overflow, precision loss (`a/b*c` vs `a*c/b`), rounding in `mulDiv`, `SafeCast` misuse |
| **Oracle Manipulation** | Spot price (`reserve0/reserve1`), TWAP (`observations`), flash loan attack vector, Chainlink `stale` data, `minAnswer`/`maxAnswer` |
| **Signature Replay** | Missing nonce, missing chainId (EIP-155), missing domain separator (EIP-712), `PERMIT` signature reuse |
| **Delegatecall/Proxy** | Storage collision (proxy + impl same slot), `initialize` not called, `selfdestruct` in impl, UUPS `upgradeTo` access control |
| **Uniswap V2/V3** | `getAmountOut`, `swap`, `sync`, `skim`, V3: `tickBitmap`, `liquidity`, `sqrtPriceX96`, `swap` callback, `flash` |
| **Lending Protocols** | Collateral factor, liquidation threshold, `borrow`, `repay`, `liquidate`, price oracle dependency, flash loan integration |
| **Flash Loans** | Uncollateralized, atomic (borrow + repay in one tx), use cases: arbitrage, liquidation, oracle manipulation, governance voting |
| **ERC20/721/1155** | `transfer`/`transferFrom` hooks (ERC777/ERC1155), `safeTransferFrom`, `onERC721Received`, `approve` race, `permit` (EIP-2612) |
| **EIP-712 / Permit** | Domain separator, `nonces`, `DOMAIN_SEPARATOR()`, `permit` gasless approval, replay across chains |
| **Create2 / Salt** | Deterministic deployment, `CREATE2` opcode, `salt` collision, `initcode` hash, counterfactual deployment |
| **Selfdestruct** | `SELFDESTRUCT` (EIP-6780 restricted post-Shanghai), balance forcing, code removal, proxy impl destruction |
| **Gas Optimization** | `calldata` vs `memory`, `immutable`/`constant`, custom errors, `uint256` vs `uint128`, loop unrolling, `assembly` |
| **Fuzzing / Invariant Testing** | `forge test --fuzz`, `invariant` keyword, Echidna, Foundry cheatcodes (`vm.assume`, `vm.expectRevert`) |

---

## E. Methodology and Workflow

### 1. Environment Setup (Foundry — Recommended)
```bash
# Install Foundry
curl -L https://foundry.paradigm.xyz | bash
foundryup

# New project
forge init ctf-blockchain
cd ctf-blockchain

# Dependencies (OpenZeppelin, Solmate, etc.)
forge install OpenZeppelin/openzeppelin-contracts --no-commit
forge install solmate --no-commit

# Local testnet (Anvil)
anvil --fork-url https://eth-mainnet.g.alchemy.com/v2/<KEY> --fork-block-number 19000000
# In another terminal: cast rpc anvil_setBalance <attacker> 1000000000000000000000
```

### 2. Static Analysis
```bash
# Slither (static analysis)
slither ./src --detect reentrancy,unchecked-low-level-calls,tx-origin,shadowing-state
# Run on specific contract
slither ./src/Challenge.sol --print human-summary

# Solidity compiler warnings
forge build --verbosity 4

# Manual review checklist:
# - Reentrancy: external calls before state updates?
# - Access control: all sensitive functions protected?
# - Arithmetic: unchecked blocks, division precision?
# - Oracle: spot price used? TWAP window too short?
# - Signatures: nonce, chainId, domain separator?
# - Upgradeability: storage layout, initializer?
# - ERC20: return values checked? fee-on-transfer handled?
```

### 3. Exploit Development (Foundry Test)
```solidity
// test/Exploit.t.sol
pragma solidity ^0.8.20;

import "forge-std/Test.sol";
import "../src/Challenge.sol";

contract ExploitTest is Test {
    Challenge challenge;
    address attacker = makeAddr("attacker");
    
    function setUp() public {
        // Deploy or fork
        // Option A: Deploy fresh
        challenge = new Challenge();
        // Option B: Fork mainnet
        // vm.createFork("https://eth-mainnet.alchemy.com/v2/<KEY>");
        // challenge = Challenge(0xContractAddress);
    }
    
    function testExploit() public {
        vm.startPrank(attacker);
        // ... exploit steps ...
        vm.stopPrank();
        
        // Assert flag condition
        assertTrue(challenge.isSolved());
    }
}
```

```bash
# Run test with verbosity
forge test --match-test testExploit -vvvv
```

### 4. Transaction Analysis
```bash
# Cast debug trace
cast run <tx_hash> --rpc-url https://eth-mainnet.alchemy.com/v2/<KEY> --verbosity 4

# Cast call (simulate)
cast call 0xContractAddress "function()(bool)" --rpc-url <RPC> --trace

# Foundry cheatcodes in test:
# vm.expectRevert()
# vm.prank(attacker)
# vm.deal(attacker, 10 ether)
# vm.roll(block.number + 100)
# vm.warp(block.timestamp + 86400)
```

### 5. Flash Loan Exploit Template
```solidity
contract FlashLoanExploit {
    IFlashLoanProvider provider;
    ITarget target;
    
    function attack() external {
        // 1. Borrow flash loan
        provider.flashLoan(address(this), amount, "");
    }
    
    function onFlashLoan(address initiator, uint256 amount, uint256 fee, bytes calldata data) external {
        // 2. Manipulate oracle / swap / vote
        target.manipulate();
        
        // 3. Repay flash loan
        provider.repay(amount + fee);
    }
}
```

---

## F. Tools and Technologies

| Tool | Purpose | Category | Official Link |
|------|---------|----------|---------------|
| **Foundry (forge, cast, anvil, chisel)** | Smart contract dev: build, test, fuzz, deploy, debug, REPL | Framework | https://getfoundry.sh/ |
| **Hardhat / viem / ethers.js** | JS/TS framework, TypeScript types, plugins | Framework | https://hardhat.org/ / https://viem.sh/ |
| **Slither** | Static analysis (detect 100+ vulnerability types) | Static Analysis | https://github.com/crytic/slither |
| **Echidna** | Property-based fuzzing (Haskell, integrates with Foundry) | Fuzzing | https://github.com/crytic/echidna |
| **Foundry Fuzzing** | Built-in `forge test --fuzz`, invariant testing | Fuzzing | https://book.getfoundry.sh/forge/fuzz-testing |
| **Tenderly / Phalcon / BlockSec Phalcon** | Transaction debugger, simulator, attack replay | Debugging | https://tenderly.co/ / https://phalcon.blocksec.com/ |
| **Etherscan / Blockscout** | Block explorer, contract verification, token tracker | Explorer | https://etherscan.io/ / https://blockscout.com/ |
| **cast / anvil** | CLI: call, send, estimate, debug, local fork, impersonate | CLI | Part of Foundry |
| **OpenZeppelin Contracts** | Audited libraries: ERC20, AccessControl, ReentrancyGuard, Upgradeable | Library | https://github.com/OpenZeppelin/openzeppelin-contracts |
| **Solmate** | Gas-optimized EVM primitives (ERC20, ERC721, LibString, SafeTransferLib) | Library | https://github.com/transmissions11/solmate |
| **ERC20/721/1155/4626 References** | Standard interfaces (EIPs) | Standards | https://eips.ethereum.org/ |
| **Immunefi / HackenProof / Code4rena** | Bug bounty platforms (real-world practice) | Practice | https://immunefi.com/ / https://hackenproof.com/ / https://code4rena.com/ |
| **Damn Vulnerable DeFi** | CTF-style DeFi challenges (Foundry-based) | Practice | https://github.com/tinchoabbate/damn-vulnerable-defi |
| **Ethernaut** | Web3/Solidity wargame (OpenZeppelin) | Practice | https://ethernaut.openzeppelin.com/ |
| **Capture The Ether** | Classic Ethereum CTF (smart contract puzzles) | Practice | https://capturetheether.com/ |
| **Solidity Docs** | Language reference, security considerations | Reference | https://docs.soliditylang.org/ |
| **EVM Opcodes Reference** | Gas costs, stack effects, semantics | Reference | https://www.evm.codes/ |
| **Gas Golfing / Optimization** | `solady`, `solmate`, custom errors, assembly | Optimization | https://github.com/Vectorized/solady |

---

## G. Practical Learning Path

### Beginner Exercises
1. **Ethernaut (OpenZeppelin)** — Complete all 28 levels (Fallout, CoinFlip, Delegation, Force, Vault, King, Reentrancy, Elevator, Privacy, Gatekeeper, NaughtCoin, Preservation, Recovery, MagicNumber, AlienCodex, Denial, Shopkeeper, Dex, PuzzleWallet, Motorbike, DoubleEntryPoint, GoodSamaritan, GatekeeperThree, Switch, HigherOrder, Starter, NaiveReceiver, Truster)
2. **Capture The Ether** — All challenges (Lotteries, Math, Accounts, Miscellaneous)
3. **Damn Vulnerable DeFi** — Start with "Unstoppable", "NaiveReceiver", "Truster", "SideEntrance" (Foundry-based, excellent writeups)
4. **Solidity by Example** — https://solidity-by-example.org/ (learn syntax, patterns)
5. **Foundry Tutorial** — https://book.getfoundry.sh/ (forge, cast, anvil, cheatcodes)
6. **PicoCTF / CTFlearn Blockchain** — Beginner challenges

### Intermediate Exercises
1. **Damn Vulnerable DeFi** — Complete all: "TheRewarder", "Selfie", "Compromised", "Puppet", "FreeRider", "Backdoor", "Climber", "Ungovernable", "Incentive", "Safebox", "Mina", "Sequencer"
2. **Immunefi / HackenProof Practice** — Public audit reports, reproduced exploits (study writeups)
3. **Code4rena / Sherlock / Cantina Audits** — Read contest findings, understand root causes
4. **DeFi Exploit Reproduction:** 
   - DAO Hack (reentrancy)
   - bZx (oracle manipulation)
   - Harvest Finance (flash loan + oracle)
   - Cream Finance (flash loan + oracle)
   - Euler Finance (read-only reentrancy)
   - Curve (reentrancy + price manipulation)
   - Nomad Bridge (merkle root initialization)
   - Poly Network (cross-chain verification)
5. **Uniswap V2/V3 Math:** Implement `getAmountOut`, `swap`, `mint`, `burn`, `flash` in Foundry tests

### Advanced Exercises
1. **Advanced DeFi:** 
   - Uniswap V3 concentrated liquidity (ticks, sqrtPriceX96, liquidity math)
   - Aave V3 (eMode, isolation mode, flash loan, liquidation)
   - EigenLayer (restaking, AVS, slashing)
   - ERC-4337 Account Abstraction (EntryPoint, UserOperation, Paymaster, Bundler)
2. **Formal Verification:** 
   - Certora Prover (CVL specs)
   - Halmos (Foundry + Certora)
   - Kontrol (Foundry + K framework)
   - Invariant testing with `forge test --fuzz`
3. **Cross-Chain/Bridge:** 
   - Wormhole (VAA verification, guardian set)
   - LayerZero (endpoint, oracle, relayer, ULN)
   - CCIP (Chainlink Cross-Chain Interoperability Protocol)
4. **MEV/Frontrunning:** 
   - Flashbots bundle simulation
   - Generalized frontrunner detection
   - Sandwich attack construction
5. **Solana/Rust/Anchor:** 
   - `solana-program-library` (SPL Token, Associated Token Account)
   - Anchor framework (accounts, constraints, CPI)
   - Common bugs: missing signer, account confusion, arithmetic, PDA derivation

---

## H. Common Challenge Patterns

| Pattern | Recognition | Approach |
|---------|-------------|----------|
| **Reentrancy** | `call{value: ...}("")` before state update, `call` to `msg.sender` | Deploy attacker contract with `receive()`/`fallback()` that re-enters vulnerable function |
| **Read-Only Reentrancy** | View function reads state updated by external call (e.g., `balanceOf` during `transfer`) | Call view function from attacker contract during victim's external call |
| **Access Control Bypass** | `tx.origin == owner` (phishing), missing `onlyOwner`, `delegatecall` to attacker | Craft tx with `tx.origin` = attacker (via intermediate contract), or call via `delegatecall` |
| **Oracle Manipulation** | `price = reserve1 / reserve0` (spot), no TWAP, flash loanable | Flash loan → swap to skew reserves → trigger vulnerable action → repay |
| **Signature Replay** | `ecrecover(sig, hash) == signer`, no nonce, no chainId, no domain separator | Capture valid signature → replay on target chain/contract with same domain |
| **ERC20 Permit Replay** | `permit(owner, spender, value, deadline, v, r, s)` — nonce not checked per chain | Replay permit on another chain with same domain separator (if not chainId-bound) |
| **Delegatecall / Proxy** | `delegatecall(impl)`, storage layout mismatch, uninitialized `initialize()` | Deploy malicious impl → call `upgradeTo` → `delegatecall` to malicious impl with storage collision |
| **Create2 / Salt Collision** | `CREATE2` with predictable salt, `initcode` hash known | Precompute address → deploy attacker at same address via `CREATE2` (if salt controllable) |
| **Integer Precision Loss** | `amount = (balance * numerator) / denominator` — division first loses precision | Reorder: `amount = (balance * numerator) / denominator` → use `mulDiv` or `FullMath.mulDiv` |
| **Uniswap V3 Tick Manipulation** | `swap` callback, `sqrtPriceX96` moved to target tick | Flash loan → swap across ticks → manipulate position → repay |
| **Flash Loan Governance** | `propose`/`vote`/`execute` with flash loaned tokens | Flash loan governance token → vote → execute malicious proposal → repay |
| **MEV / Frontrunning** | Public mempool, profitable tx, high gas bid | Submit bundle via Flashbots with higher priority fee, or frontrun in anvil test |
| **ERC777/ERC1155 Hooks** | `tokensReceived`/`tokensToSend` hooks re-enter contract | Implement hook receiver → re-enter vulnerable function during transfer |

**Typical Mistakes:**
- Not testing on a fork (Anvil) before mainnet/testnet — gas costs, state differences
- Forgetting `vm.deal` / `vm.prank` in Foundry tests — wrong `msg.sender` / balance
- Ignoring `unchecked` blocks — overflow still possible if explicitly disabled
- Not checking ERC20 `transfer`/`transferFrom` return values (non-standard tokens)
- Assuming `block.timestamp` / `block.number` can't be manipulated (miner/validator control)
- Not using `ReentrancyGuard` on all external entry points
- Forgetting `chainId` in EIP-712 domain separator (cross-chain replay)
- Not handling fee-on-transfer / rebasing tokens in accounting
- Using `tx.origin` for authentication (phishing vector)

---

## I. Skills and Competencies

After completing this category, a learner should demonstrate:

- **EVM Mastery:** Read assembly, understand storage layout, gas, call context, precompiles
- **Solidity Auditing:** Identify 15+ vulnerability classes, write Slither detectors, review upgradeability
- **Exploit Development:** Write Foundry test exploits, construct raw calldata, execute flash loan attacks
- **DeFi Knowledge:** Understand AMM, lending, oracles, flash loans, governance, MEV, Account Abstraction
- **Tool Proficiency:** Foundry (forge/cast/anvil), Slither, Tenderly, Etherscan, viem/ethers.js
- **Transaction Analysis:** Debug traces, simulate attacks, replay historical exploits
- **Cross-Platform:** Ethereum (EVM), L2s, Solana (Rust/BPF), Cosmos (Go/Rust), Bitcoin Script basics

---

## J. Further Reading

### Standards (EIPs — Essential Reading)
- **ERC20** — https://eips.ethereum.org/EIPS/eip-20
- **ERC721** — https://eips.ethereum.org/EIPS/eip-721
- **ERC1155** — https://eips.ethereum.org/EIPS/eip-1155
- **ERC4626** — https://eips.ethereum.org/EIPS/eip-4626 (Tokenized Vaults)
- **EIP-1967** — https://eips.ethereum.org/EIPS/eip-1967 (Proxy Storage Slots)
- **EIP-1822** — https://eips.ethereum.org/EIPS/eip-1822 (UUPS)
- **EIP-2535** — https://eips.ethereum.org/EIPS/eip-2535 (Diamond Standard)
- **EIP-712** — https://eips.ethereum.org/EIPS/eip-712 (Structured Data Signing)
- **EIP-2612** — https://eips.ethereum.org/EIPS/eip-2612 (ERC20 Permit)
- **EIP-4337** — https://eips.ethereum.org/EIPS/eip-4337 (Account Abstraction)
- **EIP-4844** — https://eips.ethereum.org/EIPS/eip-4844 (Proto-Danksharding / Blobs)

### Essential Resources
- **Solidity Security Considerations** — https://docs.soliditylang.org/en/latest/security-considerations.html
- **OpenZeppelin Contracts** — https://github.com/OpenZeppelin/openzeppelin-contracts (study implementation)
- **Damn Vulnerable DeFi** — https://github.com/tinchoabbate/damn-vulnerable-defi (best practice platform)
- **Ethernaut** — https://ethernaut.openzeppelin.com/
- **Capture The Ether** — https://capturetheether.com/
- **Smart Contract Weakness Classification (SWC Registry)** — https://swcregistry.io/
- **DeFi Hack Database** — https://defihackdb.com/ (categorized exploit analysis)

### Books & Courses
- *Mastering Ethereum* — Andreas Antonopoulos & Gavin Wood (free: https://github.com/ethereumbook/ethereumbook)
- *Ethereum Smart Contract Security* — Various (ConsenSys, Trail of Bits)
- **Trail of Bits Publications** — https://github.com/trailofbits/publications (Slither, Echidna, Crytic, Manticore papers)
- **Samczsun's Blog** — https://samczsun.com/ (legendary exploit analyses: SushiSwap, Compound, etc.)

### Practice Platforms
- **Damn Vulnerable DeFi** — https://github.com/tinchoabbate/damn-vulnerable-defi
- **Ethernaut** — https://ethernaut.openzeppelin.com/
- **Capture The Ether** — https://capturetheether.com/
- **Immunefi** — https://immunefi.com/ (bug bounties, public reports)
- **Code4rena** — https://code4rena.com/ (audit contests)
- **Sherlock** — https://audits.sherlock.xyz/
- **CTFtime.org** — https://ctftime.org/ (search "blockchain" or "web3")

### Tool Documentation
- **Foundry Book** — https://book.getfoundry.sh/
- **Slither Detectors** — https://github.com/crytic/slither/wiki/Detector-Documentation
- **Echidna Tutorial** — https://github.com/crytic/echidna/blob/master/tutorial.md
- **Tenderly Fork/Simulate** — https://docs.tenderly.co/
- **viem Docs** — https://viem.sh/docs/