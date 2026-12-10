---
title: "Python & Applied Cryptography Track"
linkTitle: "Python & Cryptography"
weight: 20
chapter: false
description: "Hands-on Python 3 programming and cryptanalysis curriculum adapted from Cracking Codes with Python (CC BY-NC-SA 3.0 US): classical ciphers, automated cryptanalysis, frequency analysis, RSA from scratch, and modern cryptography."
category: "Programming"
tags:
  - "programming"
  - "python"
  - "cryptography"
  - "cryptanalysis"
  - "ctf"
---

Welcome to the **OrchidLabs Python & Applied Cryptography Track** — a practical Python 3 engineering track that teaches core programming concepts by implementing, testing, and breaking classical ciphers before building RSA public-key encryption from mathematical primitives and bridging into modern production cryptography.

This track serves both **software developers learning Python 3** and **cybersecurity / CTF practitioners** who need fluency in programmatic cryptanalysis, modular arithmetic, frequency analysis, and cryptographic hygiene.

> **Open-Source Attribution & License Notice (CC BY-NC-SA 3.0 US):**
> The curriculum structure and cryptographic progression in this track are adapted from ***Cracking Codes with Python*** by **Al Sweigart** (`https://inventwithpython.com/`), licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 3.0 United States License (CC BY-NC-SA 3.0 US)**. All code examples have been modernized for **Python 3.10+** with type hints, `pathlib`, `secrets`, `pytest`, and modern cryptographic security guidance. In accordance with **CC BY-NC-SA 3.0 US**, this adapted documentation is provided strictly for **non-commercial educational use** and retains attribution and ShareAlike licensing.

---

## Learning Architecture

```mermaid
flowchart TD
    M1["01. Python Basics & Classical Ciphers<br/>Strings · Loops · Reverse · Caesar · Brute-Force"]
    M2["02. Transposition, Files & Testing<br/>Columnar Grid · Fuzz Testing · File I/O · English Detection"]
    M3["03. Modular Math, Affine & Substitution<br/>GCD · Mod Inverse · Affine Attack · Word Patterns"]
    M4["04. Vigenere, Frequency Analysis & OTP<br/>Polyalphabetic · Kasiski · ETAOIN · One-Time Pad"]
    M5["05. Primes, RSA & Modern Crypto<br/>Sieve · Rabin-Miller · Toy RSA · AES-GCM & Ed25519"]
    M6["06. Capstone Hands-On Lab<br/>cryptokit CLI · Automated Breaker · pytest Verification"]

    M1 --> M2 --> M3 --> M4 --> M5 --> M6
```

---

## Modules in This Track (Chapters 1–24 Adapted)

| # | Module | Source Chapters & Core Topics | Level |
| :---: | :--- | :--- | :---: |
| **01** | [Python Basics, Reverse & Caesar Ciphers](/programming/python/01-python-basics-and-classical-ciphers/) | Ch. 1–6: Python 3 REPL, strings, loops, functions, Reverse cipher, Caesar cipher, automated brute-force breaking | Beginner |
| **02** | [Transposition Cipher, File I/O & Automated Testing](/programming/python/02-transposition-files-and-automated-tests/) | Ch. 7–12: Columnar transposition encrypt/decrypt, randomized self-testing, `pathlib` file I/O, English dictionary scoring & cracking | Beginner |
| **03** | [Modular Arithmetic, Affine & Simple Substitution](/programming/python/03-modular-math-affine-and-substitution/) | Ch. 13–17: Euclidean GCD, Extended Euclidean modular inverse, Affine cipher & attack, Simple Substitution & word-pattern cryptanalysis | Beginner → Intermediate |
| **04** | [Vigenère Cipher, Frequency Analysis & One-Time Pad](/programming/python/04-vigenere-frequency-analysis-and-otp/) | Ch. 18–21: Polyalphabetic Vigenère, ETAOIN frequency scoring, Kasiski examination, One-Time Pad & two-time pad failure | Intermediate |
| **05** | [Prime Generation, Public-Key RSA & Modern Cryptography](/programming/python/05-primes-and-public-key-rsa/) | Ch. 22–24: Sieve of Eratosthenes, Rabin-Miller primality test, educational RSA keygen/encrypt/decrypt, and production `cryptography` (AES-GCM, Ed25519) | Intermediate |
| **06** | [Hands-On Lab: Automated Cipher Breaker CLI (`cryptokit`)](/programming/python/06-hands-on-lab-crypto-cracker-cli/) | Capstone Lab: Build a runnable Python 3 CLI + `pytest` suite combining classical cryptanalysis with modern authenticated encryption | Intermediate |

---

## Prerequisites

- **Python 3.10+** installed (`python3 --version`).
- Basic command-line comfort (Linux/macOS terminal or PowerShell).
- Optional for Module 05–06 modern crypto demos: `pip install cryptography pytest`.

> **Golden Rule of Cryptography:** Classical ciphers and textbook RSA implemented in this track are **strictly educational** for understanding cryptanalysis and CTF challenges. Never roll your own cryptography for production systems—always use audited modern libraries (`AES-256-GCM`, `ChaCha20-Poly1305`, `Ed25519`, `Argon2id`).

---

*Adapted for non-commercial educational use from "Cracking Codes with Python" by Al Sweigart under CC BY-NC-SA 3.0 US.*
