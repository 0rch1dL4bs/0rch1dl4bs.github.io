---
title: "Prime Generation, Public-Key RSA & Modern Cryptography"
linkTitle: "05. Primes, RSA & Modern Crypto"
weight: 50
description: "Sieve of Eratosthenes, Miller-Rabin primality testing, educational RSA key generation and encryption from scratch, and bridging to modern production Python cryptography (AES-GCM, Ed25519)."
category: "Programming"
tags:
  - "python"
  - "rsa"
  - "primes"
  - "miller-rabin"
  - "aes-gcm"
---

## Finding Large Primes: Sieve of Eratosthenes & Miller-Rabin

Public-key cryptosystems like RSA depend on generating huge prime numbers (2048–4096 bits) whose product $n = p \cdot q$ is easy to compute but computationally infeasible to factor.

1. **Sieve of Eratosthenes**: Fast elimination of small prime factors up to a bound (great for filtering composite candidates early).
2. **Miller-Rabin Primality Test**: Probabilistic test that identifies 1024-bit primes in milliseconds with negligible error probability ($< 4^{-k}$ after $k$ rounds).

```python
import secrets


def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Return all prime numbers <= limit."""
    if limit < 2:
        return []
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    return [i for i, flag in enumerate(is_prime) if flag]


LOW_PRIMES = sieve_of_eratosthenes(1000)


def is_probable_prime(n: int, rounds: int = 16) -> bool:
    """Miller-Rabin primality test with small-prime pre-filtering."""
    if n < 2:
        return False
    for p in LOW_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False

    # Write n - 1 = 2^r * d with d odd
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def generate_prime(bits: int) -> int:
    """Generate a cryptographically random probable prime of `bits` bit length."""
    while True:
        # Force top bit (exact bit size) and bottom bit (odd)
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(candidate):
            return candidate
```

---

## Educational RSA From Scratch

RSA constructs a **public key** $(n, e)$ and **private key** $(n, d)$:

1. Generate two distinct large primes $p$ and $q$; compute modulus $n = p \cdot q$.
2. Compute Euler's totient $\phi(n) = (p - 1)(q - 1)$.
3. Choose public exponent $e = 65537$ (confirm $\gcd(e, \phi(n)) = 1$).
4. Compute private exponent $d = e^{-1} \bmod \phi(n)$.
5. **Encrypt**: $c = m^e \bmod n$. **Decrypt**: $m = c^d \bmod n$.

```python
import math


def generate_toy_rsa_keypair(bits: int = 512) -> tuple[tuple[int, int], tuple[int, int]]:
    """Educational textbook RSA keypair (NOT for production use)."""
    e = 65537
    while True:
        p = generate_prime(bits // 2)
        q = generate_prime(bits // 2)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) == 1:
            n = p * q
            d = pow(e, -1, phi)
            return (n, e), (n, d)


def rsa_demo() -> None:
    pub, priv = generate_toy_rsa_keypair(bits=512)
    n, e = pub
    _, d = priv

    message = b"OrchidLabs RSA Math Demo"
    m_int = int.from_bytes(message, "big")
    assert m_int < n, "Message integer must be smaller than modulus n"

    c_int = pow(m_int, e, n)
    recovered_int = pow(c_int, d, n)
    recovered = recovered_int.to_bytes((recovered_int.bit_length() + 7) // 8, "big")

    print("Recovered plaintext:", recovered.decode("utf-8"))


if __name__ == "__main__":
    rsa_demo()
```

> **Why Textbook RSA Is Insecure in Production:**
> Raw $c = m^e \bmod n$ without randomized padding (**OAEP** for encryption, **PSS** for signatures) is deterministic (identical plaintexts produce identical ciphertexts), malleable ($c_1 \cdot c_2 = (m_1 m_2)^e \bmod n$), and vulnerable to small-exponent ($e = 3$) cube-root attacks and Bleichenbacher oracle attacks—frequent targets in CTF crypto challenges!

---

## Bridging to Production Cryptography in Python

In real applications, **never implement your own ciphers**. Use the audited **`cryptography`** library (`pip install cryptography`) with **Authenticated Encryption (AEAD)** such as **AES-256-GCM**:

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# 256-bit symmetric key + unique 96-bit random nonce per encryption
key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

nonce = os.urandom(12)  # NEVER reuse a (key, nonce) pair!
aad = b"orchidlabs-v1-header"
plaintext = b"Sensitive telemetry payload"

ciphertext = aesgcm.encrypt(nonce, plaintext, aad)
recovered = aesgcm.decrypt(nonce, ciphertext, aad)
assert recovered == plaintext
```

| Use Case | Modern Recommended Algorithm | Avoid |
| :--- | :--- | :--- |
| Symmetric Encryption | `AES-256-GCM` or `ChaCha20-Poly1305` | AES-ECB, DES/3DES, RC4, custom XOR |
| Digital Signatures | `Ed25519` or `RSA-PSS` (≥ 2048-bit) | Textbook RSA, DSA, SHA-1 signatures |
| Password Hashing | `Argon2id` or `scrypt` / `bcrypt` | MD5, SHA-1, unsalted SHA-256 |
| Randomness | `secrets` / `os.urandom` | `random` module (Mersenne Twister is predictable!) |

---

## Practice Exercise

Use `generate_toy_rsa_keypair(bits=512)` to verify **multiplicative homomorphic malleability**: encrypt two integers $m_1 = 7$ and $m_2 = 11$, multiply their ciphertexts modulo $n$, decrypt the product, and confirm you obtain $77$. Explain why OAEP padding defeats this attack.

---

*Adapted for non-commercial educational use from "Cracking Codes with Python" (Chapters 22–24) by Al Sweigart under CC BY-NC-SA 3.0 US, extended with modern Python cryptography practices for OrchidLabs.*
