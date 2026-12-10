---
title: "Python Basics, Reverse & Caesar Ciphers"
linkTitle: "01. Python Basics & Caesar Cipher"
weight: 10
description: "Python 3 fundamentals (expressions, strings, indexing, loops, functions) applied to implementing and brute-forcing Reverse and Caesar ciphers."
category: "Programming"
tags:
  - "python"
  - "cryptography"
  - "caesar-cipher"
  - "brute-force"
---

## Codes vs. Ciphers & Kerckhoffs's Principle

- A **code** replaces whole words or phrases using a codebook (understandable for brevity/secrecy, inflexible).
- A **cipher** transforms individual characters or bits using a mathematical algorithm controlled by a secret **key**.
- **Kerckhoffs's Principle**: A cryptographic system must remain secure even if every detail of the algorithm is public—*only the key must remain secret*. Never rely on "security through obscurity."

---

## Python 3 Core Building Blocks

Open the interactive Python 3 REPL (`python3`) or save scripts as `.py` files:

```python
# Strings are immutable sequences supporting indexing and slicing
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print(alphabet[0], alphabet[-1], alphabet[0:5])  # A Z ABCDE

# Modulo (%) wraps indices cleanly around the alphabet length
shifted_idx = (25 + 3) % 26  # 2 -> 'C'
print(alphabet[shifted_idx])
```

---

## 1. The Reverse Cipher

The Reverse Cipher simply reverses a message—it has **no key** and offers zero cryptographic security, but demonstrates string slicing and loops cleanly:

```python
def reverse_cipher(message: str) -> str:
    """Reverse a string (educational demonstration only)."""
    return message[::-1]


if __name__ == "__main__":
    plaintext = "OrchidLabs Python Security Track"
    ciphertext = reverse_cipher(plaintext)
    print("Ciphertext:", ciphertext)
    print("Recovered :", reverse_cipher(ciphertext))
```

---

## 2. The Caesar Cipher (Modular Shift)

The Caesar Cipher shifts each character by a fixed integer key $k$ modulo the symbol set size $N$:

$$E_k(x) = (x + k) \bmod N, \qquad D_k(y) = (y - k) \bmod N$$

> **Why Double Encryption Fails:** Encrypting with key $k_1$ and again with key $k_2$ is mathematically identical to a single encryption with $(k_1 + k_2) \bmod N$—it adds **zero** security!

```python
SYMBOLS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 !?."


def caesar_transform(message: str, key: int, mode: str = "encrypt") -> str:
    """Encrypt or decrypt message using a Caesar shift over SYMBOLS."""
    if mode not in ("encrypt", "decrypt"):
        raise ValueError("mode must be 'encrypt' or 'decrypt'")

    shift = key if mode == "encrypt" else -key
    result: list[str] = []

    for ch in message:
        idx = SYMBOLS.find(ch)
        if idx == -1:
            result.append(ch)  # Preserve unknown characters
        else:
            new_idx = (idx + shift) % len(SYMBOLS)
            result.append(SYMBOLS[new_idx])

    return "".join(result)


if __name__ == "__main__":
    secret = caesar_transform("Meet at 09:00 UTC.", key=13, mode="encrypt")
    print("Encrypted:", secret)
    print("Decrypted:", caesar_transform(secret, key=13, mode="decrypt"))
```

---

## 3. Breaking the Caesar Cipher via Brute-Force

Because the keyspace is tiny (only $|SYMBOLS| = 66$ possible keys, or `26` for uppercase letters), a computer exhaustively tests every single key in less than a millisecond:

```python
def brute_force_caesar(ciphertext: str) -> list[tuple[int, str]]:
    """Return all possible Caesar decryptions paired with their candidate key."""
    return [
        (key, caesar_transform(ciphertext, key, mode="decrypt"))
        for key in range(len(SYMBOLS))
    ]


if __name__ == "__main__":
    sample = "guv6Jv6Jz!J6rp5r7Jzr66ntrM"
    for key, candidate in brute_force_caesar(sample):
        if "secret" in candidate.lower():
            print(f"[MATCH] Key #{key}: {candidate}")
```

---

## Practice Exercise

1. Extend `caesar_transform` to support ROT13 over standard ASCII letters (`A-Z`, `a-z`) while preserving case.
2. Decrypt `"Gur DHVPX oebja sbk whzcf bire gur ynml qbt."` programmatically without manually guessing the key.

---

*Adapted for non-commercial educational use from "Cracking Codes with Python" (Chapters 1–6) by Al Sweigart under CC BY-NC-SA 3.0 US.*
