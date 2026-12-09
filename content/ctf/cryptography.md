+++
title = "Cryptography"
weight = 30
chapter = false
description = "Cryptography fundamentals for CTF: classical ciphers, symmetric/asymmetric encryption, hash functions, and implementation vulnerabilities."
+++


## A. Overview

Cryptography in CTF involves analyzing, breaking, or exploiting cryptographic constructions — not just using them. Challenges range from classical ciphers (historical, educational) to modern symmetric/asymmetric algorithms with implementation flaws, side-channels, or protocol weaknesses.

Unlike real-world cryptanalysis where the goal is often theoretical breaks, CTF crypto focuses on **practical exploitation of mistakes**: poor randomness, key reuse, padding oracles, mathematical weaknesses in parameters, and protocol logic errors.

**Role in CTF:** Crypto challenges provide ciphertext, source code, or a network service. The flag is typically the plaintext, the key, or a forged signature/message. Categories include classical, symmetric, asymmetric, hash-based, and protocol challenges.

**Real-world relevance:** Cryptographic implementation flaws cause major vulnerabilities (Heartbleed, ROCA, DUHK, padding oracles in TLS, JWT algorithm confusion). Understanding *why* constructions fail is essential for secure software engineering and penetration testing.

---

## B. Learning Objectives

By completing this category, learners will be able to:

1. **Identify** the cryptographic primitive or construction used in a challenge
2. **Apply** classical cryptanalysis techniques (frequency analysis, index of coincidence, known-plaintext)
3. **Exploit** symmetric encryption misuse: ECB mode, IV reuse, key reuse, padding oracles (CBC, GCM)
4. **Attack** RSA: small exponent, common modulus, Coppersmith, Wiener, Hastad, Bleichenbacher, fault attacks
5. **Exploit** ECC weaknesses: invalid curve, twist attacks, nonce reuse (ECDSA), small subgroup
6. **Recognize** hash function misuse: length extension, collision attacks, Merkle-Damgård weaknesses
7. **Implement** attacks in Python (sage, Crypto.Util, gmpy2, custom math)
8. **Distinguish** between algorithmic breaks (rare in CTF) and implementation/protocol flaws (common)

---

## C. Core Concepts

### Beginner
- **Classical Ciphers:** Caesar, Vigenère, Substitution, Transposition, Playfair, Hill, Enigma basics
- **Frequency Analysis:** Monoalphabetic vs polyalphabetic, Index of Coincidence, Kasiski examination
- **Encoding vs Encryption:** Base64, Hex, URL, ROT13, XOR — reversible without key
- **XOR Properties:** `a ⊕ b ⊕ b = a`, commutativity, keystream reuse (two-time pad)
- **Modular Arithmetic:** `mod`, inverse, CRT (Chinese Remainder Theorem), Fermat/Euler theorems
- **Symmetric Encryption Modes:** ECB, CBC, CTR, OFB, CFB, GCM — IV/nonce requirements
- **Block vs Stream Ciphers:** AES (block), ChaCha20 (stream), RC4 (broken stream)
- **Padding:** PKCS#7, ANSI X.923, ISO 10126, zero padding — padding oracle concept

### Intermediate
- **RSA Mathematics:** Key generation, `φ(n)`, `e`, `d`, encryption/decryption, signing/verification
- **RSA Attacks:** Small `e` (e=3, Hastad broadcast), Small `d` (Wiener, Boneh-Durfee), Common modulus, Related messages, Franklin-Reiter, Coppersmith (partial key exposure)
- **Padding Oracles:** PKCS#1 v1.5 (Bleichenbacher), OAEP, CBC padding oracle (Vaudenay)
- **Diffie-Hellman:** Key exchange, man-in-the-middle, small subgroup, invalid curve, Logjam
- **ECC Basics:** Curve equation, point addition, scalar multiplication, generator, order, cofactor
- **ECDSA:** Signing, verification, nonce reuse → private key recovery, biased nonces (lattice)
- **Hash Functions:** MD5, SHA-1, SHA-2, SHA-3, BLAKE2 — collision, preimage, second preimage resistance
- **Length Extension:** Merkle-Damgård construction (MD5, SHA-1, SHA-256) vulnerable; HMAC prevents
- **MACs:** HMAC, CMAC, GMAC, Poly1305 — keyed hash vs encryption-based MAC
- **Authenticated Encryption:** AES-GCM, ChaCha20-Poly1305 — nonce reuse catastrophic

### Advanced
- **Lattice-based Attacks:** LLL algorithm, Coppersmith method, small solutions to polynomial equations, hidden number problem (ECDSA nonce bias)
- **Side-Channel Concepts:** Timing attacks (string compare, modular exponentiation), power analysis, cache attacks (conceptual)
- **Fault Attacks:** RSA-CRT fault (Bellcore), AES differential fault analysis
- **Post-Quantum Awareness:** Kyber, Dilithium, SPHINCS+ — why classical breaks don't apply
- **Zero-Knowledge Proofs:** Schnorr, Sigma protocols, ZK-SNARKs/STARKs basics (rare in CTF)
- **Threshold Cryptography:** Shamir Secret Sharing, DKG, FROST (emerging in CTF)
- **Oblivious Transfer / MPC / FHE Concepts:** Rare, advanced CTF categories
- **Cryptographic Protocol Analysis:** TLS handshake flaws, Signal protocol, Noise framework

---

## D. Technical Topics

| Subtopic | Key Concepts |
|----------|--------------|
| **Classical Crypto** | Frequency analysis, Vigenère key length (Friedman/Kasiski), Hill cipher matrix inversion, XOR cryptanalysis (crib dragging) |
| **Stream Cipher Issues** | RC4 biases (FMS, Mantin-Shamir), ChaCha20 nonce reuse, keystream reuse (CTR/OFB mode), LFSR/berlekamp-massey |
| **Block Cipher Modes** | ECB pattern leakage, CBC bit-flipping, CBC padding oracle, CTR nonce reuse, GCM nonce reuse (forgery), OFB/CFB misuse |
| **RSA: Key Recovery** | Wiener (continued fractions), Boneh-Durfee (lattice), Coppersmith (partial p/q/d), ROCA (weak prime generation) |
| **RSA: Ciphertext Attacks** | Hastad broadcast (e=3, same message), Franklin-Reiter related messages, Common modulus, Bleichenbacher PKCS#1 v1.5 oracle |
| **RSA: Signature Forgery** | Bleichenbacher '06 (PKCS#1 v1.5 verification flaw), Cube root (e=3, no padding), Hash collision in signature |
| **ECC: Curve Attacks** | Invalid curve (twist), Small subgroup, Invalid point (point not on curve), Scalar multiplication side-channels |
| **ECDSA: Nonce Issues** | Nonce reuse → private key, Biased nonce (Lattice/LLL), Known MSB/LSB of nonce (HNP) |
| **Hash Collisions** | MD5/SHA-1 chosen-prefix collisions (HashClash), Length extension (hashpump), SHA-256/512 not vulnerable to length ext |
| **MAC/Tag Forgery** | CBC-MAC length extension, GCM tag forgery (nonce reuse), Poly1305 key recovery (nonce reuse) |
| **Symmetric Key Exchange** | Diffie-Hellman parameter injection, Small subgroup confinement, Logjam (precomputation) |
| **Padding Oracles** | CBC (byte-by-byte), PKCS#1 v1.5 (Bleichenbacher ~2^20 queries), OAEP (Manger's attack) |
| **Format/Encoding Issues** | JWT algorithm confusion (none, HS256→RS256), JWK injection, X.509 parsing, ASN.1 confusion |
| **Secret Sharing** | Shamir (Lagrange interpolation), threshold recovery, proactive secret sharing |

---

## E. Methodology and Workflow

### 1. Identification
- **Recognize format:** Base64, hex, PEM (-----BEGIN...), raw bytes, JSON (JWT/JWK), PCAP (TLS)
- **Identify algorithm:** Key length, block size, IV/nonce presence, structure (RSA: `n`, `e`; ECC: curve name, points)
- **Source code analysis:** Read provided Python/Go/C/Rust — look for `random`, `os.urandom`, hardcoded values, custom crypto

### 2. Information Gathering
- **Collect samples:** Multiple ciphertexts, signatures, public keys, nonces
- **Check for reuse:** Same IV/nonce, same key, same prime factors, same ephemeral secret
- **Mathematical properties:** Small exponents, smooth order, weak curves, predictable randomness

### 3. Attack Selection
| Scenario | Likely Attack |
|----------|---------------|
| Many ciphertexts, same key/IV | CTR/OFB keystream reuse, GCM nonce reuse |
| Padding error oracle | CBC padding oracle, Bleichenbacher |
| RSA `e=3`, multiple recipients | Hastad broadcast |
| RSA `d` small / partial leak | Wiener / Coppersmith |
| ECDSA two signatures, same `r` | Nonce reuse → private key |
| ECDSA biased nonces | Lattice (LLL) / Hidden Number Problem |
| Hash-based, known prefix | Length extension (MD5/SHA-1/SHA-256) |
| JWT, `alg: none` or HS256→RS256 | Algorithm confusion |
| Custom crypto, small parameters | Brute force, meet-in-the-middle, algebraic attack |

### 4. Implementation
- **SageMath** — Best for mathematical attacks (LLL, Coppersmith, finite fields, elliptic curves)
- **Python (PyCryptodome, cryptography, gmpy2, sageall)** — Scripting, automation, network interaction
- **RsaCtfTool** — Automated RSA attack suite
- **featherduster / CryptoHack tools** — Classical crypto automation

### 5. Verification
- Decrypt/forge locally first
- Test against provided service (if interactive)
- Submit flag format (usually `flag{...}` or `FLAG{...}`)

---

## F. Tools and Technologies

| Tool | Purpose | Category | Official Link |
|------|---------|----------|---------------|
| **SageMath** | Computer algebra system (LLL, Coppersmith, EC, finite fields) | Mathematical Attacks | https://www.sagemath.org/ |
| **Python + PyCryptodome** | Crypto primitives, scripting | Implementation | https://pycryptodome.readthedocs.io/ |
| **RsaCtfTool** | Automated RSA attacks (Wiener, Hastad, Coppersmith, etc.) | RSA Automation | https://github.com/RsaCtfTool/RsaCtfTool |
| **featherduster** | Classical cipher automation | Classical | https://github.com/nccgroup/featherduster |
| **hashpump** | Hash length extension attack | Hash Attacks | https://github.com/bwall/HashPump |
| **CryptoHack** | Learning platform with challenges | Practice | https://cryptohack.org/ |
| **ctf-crypto-challenges** | Repository of crypto CTF challenges | Practice | https://github.com/ctfs/ctf-crypto-challenges |
| **gmpy2** | Fast arbitrary precision arithmetic | Math Library | https://gmpy2.readthedocs.io/ |
| **openssl CLI** | Inspect keys, certs, encrypt/decrypt, sign/verify | Inspection | https://www.openssl.org/ |
| **JWT Tool** | JWT testing, algorithm confusion, key confusion | JWT/Token | https://github.com/ticarpi/jwt_tool |
| **xortool** | XOR cipher analysis (key length, known plaintext) | Classical | https://github.com/hellman/xortool |
| **Ciphey** | Automated decryption attempt (encoding + classical) | Automation | https://github.com/Ciphey/Ciphey |
| **CyberChef** | Web-based encoding/crypto/analysis | Visual Analysis | https://gchq.github.io/CyberChef/ |
| **Factordb** | Integer factorization database | Factorization | http://factordb.com/ |
| **Cryptool / CrypTool 2** | Educational crypto analysis (GUI) | Education | https://www.cryptool.org/ |

---

## G. Practical Learning Path

### Beginner Exercises
1. **CryptoHack** — Complete "General", "Encoding", "Classical", "XOR", "Symmetric", "Hashing" categories
2. **PicoCTF Cryptography** — All beginner/intermediate challenges
3. **OverTheWire: Krypton** — Level 0-6 (classical, stream, block modes)
4. **Cryptopals Set 1-2** — https://cryptopals.com/ (essential: AES-ECB detection, CBC bit-flipping, padding oracle)
5. **CTFlearn / Crypto CTFs** — Search "crypto" tag, easy difficulty

### Intermediate Exercises
1. **CryptoHack** — "RSA", "Diffie-Hellman", "Elliptic Curves", "Padding Oracles", "GCM", "MACs"
2. **Cryptopals Set 3-8** — RSA attacks, Diffie-Hellman, ECC, GCM nonce reuse, SHA-1 collisions
3. **RsaCtfTool Practice** — Run on collected RSA challenges (HackTheBox, CTFtime)
4. **HackTheBox Crypto** — Retired: "Encrypted", "Crypto", "RSAPadding", "ECDSA"
5. **CryptoCTF / ASIS CTF / Google CTF Crypto** — Past challenges with writeups

### Advanced Exercises
1. **CryptoHack Advanced** — "Lattices", "Side Channels", "Fault Attacks", "Threshold Crypto"
2. **Real-world Vulnerability Reproduction:**
   - CVE-2016-2107 (AES-NI GCM)
   - CVE-2017-8932 (OpenSSL RSA padding oracle)
   - CVE-2020-0601 (Windows CryptoAPI spoofing / CurveBall)
   - ROCA (CVE-2017-15361) — Infineon weak RSA keys
   - Logjam (CVE-2015-4000) — DH export grades
3. **Lattice Attacks Practice:** `sage` scripts for Coppersmith, HNP, small RSA private exponent
4. **Custom Protocol Analysis:** Analyze Noise, Signal, TLS 1.3 handshake for logic flaws
5. **Research:** Read IACR ePrint papers, reproduce attacks from recent CTF finals (DEFCON, PlaidCTF, Google CTF)

---

## H. Common Challenge Patterns

| Pattern | Recognition | Approach |
|---------|-------------|----------|
| **XOR with Known Plaintext** | Ciphertext ^ plaintext = keystream | Crib drag, known header (PNG, PDF, flag{), reuse across messages |
| **AES-ECB** | Identical plaintext blocks → identical ciphertext blocks | Detect repeated blocks, reorder blocks, build dictionary |
| **CBC Bit-Flipping** | Control IV or preceding ciphertext block | Flip bits in IV/C<sub>i-1</sub> to modify P<sub>i</sub> predictably |
| **CBC Padding Oracle** | Server returns distinct "padding error" vs "decrypt error" | Byte-by-byte decryption from last block to first (Vaudenay) |
| **RSA e=3, Same Message** | 3+ recipients, same `m`, different `n` | Hastad broadcast: CRT to reconstruct `m^3` over `n1*n2*n3`, integer cube root |
| **RSA Small Private Exponent** | `d < n^0.292` | Wiener attack (continued fractions), Boneh-Durfee (lattice) |
| **RSA Partial Key Leak** | Known MSB/LSB of `p`, `q`, or `d` | Coppersmith method (small roots of polynomial) |
| **ECDSA Nonce Reuse** | Two signatures with same `r` (same `k`) | `k = (s1 - s2)^-1 * (h1 - h2) mod n`, then `d = (s*k - h) * r^-1 mod n` |
| **ECDSA Biased Nonce** | Nonce `k` has known MSB/LSB (e.g., `k < 2^128`) | Hidden Number Problem → LLL lattice reduction |
| **GCM Nonce Reuse** | Same key+nonce used twice | Recover authentication key `H` → forge tags for any ciphertext |
| **Length Extension** | `hash(secret + message)` known, want `hash(secret + message + padding + extra)` | HashPump / manual: extend internal state with padding |
| **JWT alg=none** | Header `{"alg":"none"}` accepted | Remove signature, modify payload, send with empty signature |
| **JWT HS256→RS256** | Server uses public key as HS256 secret | Sign with public key (as symmetric key), server verifies with same public key |
| **Shamir Secret Sharing** | Given `t` shares, reconstruct secret | Lagrange interpolation at x=0, finite field arithmetic |

**Typical Mistakes:**
- Treating encoding (Base64, hex) as encryption
- Not checking for nonce/IV reuse across multiple samples
- Using textbook RSA (no padding) assumptions on real PKCS#1/OAEP
- Ignoring that `e=65537` is standard — small `e` attacks only work if `e=3, 5, 17`
- Forgetting that ECDSA nonce reuse is catastrophic (one reuse = key compromise)
- Not verifying curve parameters (custom curves may be anomalous/singular)
- Assuming hash functions are collision-resistant forever (MD5/SHA-1 broken)

---

## I. Skills and Competencies

After completing this category, a learner should demonstrate:

- **Algorithmic Recognition:** Identify crypto primitive from inputs/outputs/source
- **Mathematical Fluency:** Apply modular arithmetic, finite fields, lattices, elliptic curves
- **Tool Proficiency:** Use SageMath, RsaCtfTool, PyCryptodome, CyberChef effectively
- **Attack Implementation:** Write working exploit scripts for 10+ crypto vulnerability classes
- **Protocol Thinking:** Analyze key exchange, authentication, and encryption protocols for logic flaws
- **Secure Coding Awareness:** Recognize and avoid common crypto mistakes in own code

---

## J. Further Reading

### Standards & References
- **NIST FIPS 186-5** (DSA/ECDSA) — https://csrc.nist.gov/publications/detail/fips/186/5/final
- **NIST SP 800-38A/G** (Block cipher modes / GCM) — https://csrc.nist.gov/publications/detail/sp/800-38a/final
- **PKCS #1 v2.2** (RSA) — https://www.rfc-editor.org/rfc/rfc8017
- **RFC 7518/7519** (JWA/JWT) — https://datatracker.ietf.org/doc/html/rfc7518

### Essential Books
- *Cryptography Engineering* — Ferguson, Schneier, Kohno
- *Serious Cryptography* — Jean-Philippe Aumasson
- *Introduction to Modern Cryptography* — Katz & Lindell (3rd Ed.)
- *Applied Cryptography* — Bruce Schneier (reference, not for learning)

### Online Learning (Highly Recommended)
- **CryptoHack** — https://cryptohack.org/ (interactive, progressive, best for CTF)
- **Cryptopals** — https://cryptopals.com/ (classic, implementation-focused)
- **Coursera: Cryptography I/II** — Dan Boneh (Stanford) — theoretical foundation

### Attack References
- **Padding Oracle Attacks** — Vaudenay (EUROCRYPT 2002), Rizzo/Duong (POODLE)
- **Bleichenbacher RSA** — CRYPTO 1998, 2006 variants
- **Coppersmith/Lattice** — May "Using LLL for Cryptanalysis" (survey)
- **ECDSA Nonce Bias** — Nguyen/Shparlinski, Bleichenbacher (HNP)
- **GCM Nonce Reuse** — Joux (2006), Ferguson/Saarinen (2014)

### Practice Platforms
- **CryptoHack** — https://cryptohack.org/
- **Cryptopals** — https://cryptopals.com/
- **PicoCTF** — https://picoctf.org/
- **CTFtime.org** — https://ctftime.org/ (search "crypto")
- **HackTheBox Crypto** — Retired machines
- **CryptoCTF / ASIS CTF / Google CTF / SECCON** — Archives with writeups

### Tool Documentation
- **SageMath Crypto Tutorial** — https://doc.sagemath.org/html/en/thematic_tutorials/cryptography.html
- **RsaCtfTool Wiki** — https://github.com/RsaCtfTool/RsaCtfTool/wiki
- **PyCryptodome Docs** — https://pycryptodome.readthedocs.io/