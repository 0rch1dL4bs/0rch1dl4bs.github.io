---
title: "Modular Arithmetic, Affine & Simple Substitution"
linkTitle: "03. Modular Math, Affine & Substitution"
weight: 30
description: "Euclidean GCD, modular multiplicative inverses, implementing and cracking the Affine cipher, and breaking Simple Substitution ciphers via word-pattern cryptanalysis."
category: "Programming"
tags:
  - "python"
  - "modular-arithmetic"
  - "affine-cipher"
  - "substitution-cipher"
---

## Modular Arithmetic Primitives (`gcd` & `mod_inverse`)

Modern cryptography relies heavily on modular arithmetic. Two operations appear everywhere from the Affine cipher to RSA:

1. **Greatest Common Divisor (GCD)**: Two integers $a$ and $m$ are **coprime** if $\gcd(a, m) = 1$.
2. **Modular Multiplicative Inverse**: An integer $a^{-1}$ such that $(a \cdot a^{-1}) \equiv 1 \pmod m$ exists **if and only if** $\gcd(a, m) = 1$.

```python
import math


def euclidean_gcd(a: int, b: int) -> int:
    """Compute greatest common divisor via Euclid's algorithm."""
    while b != 0:
        a, b = b, a % b
    return abs(a)


def mod_inverse(a: int, m: int) -> int:
    """Compute modular inverse of a mod m (Python 3.8+ supports pow(a, -1, m))."""
    if math.gcd(a, m) != 1:
        raise ValueError(f"No modular inverse: gcd({a}, {m}) != 1")
    return pow(a, -1, m)
```

*(Note: Python 3.8+ includes the Extended Euclidean Algorithm natively via `pow(a, -1, m)`!)*

---

## The Affine Cipher

The Affine Cipher combines **multiplication** by key $A$ (must be coprime to symbol-set length $M$) and **addition** by key $B$:

$$E(x) = (A \cdot x + B) \bmod M, \qquad D(y) = A^{-1} \cdot (y - B) \bmod M$$

```python
import math

SYMBOLS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 !?."


def affine_encrypt(message: str, key_a: int, key_b: int) -> str:
    m = len(SYMBOLS)
    if key_a < 2 or math.gcd(key_a, m) != 1:
        raise ValueError(f"Weak or invalid key_a={key_a}: must be >= 2 and coprime to {m}")
    if not (0 <= key_b < m):
        raise ValueError(f"key_b must be in [0, {m - 1}]")

    out = []
    for ch in message:
        idx = SYMBOLS.find(ch)
        if idx == -1:
            out.append(ch)
        else:
            out.append(SYMBOLS[(idx * key_a + key_b) % m])
    return "".join(out)


def affine_decrypt(ciphertext: str, key_a: int, key_b: int) -> str:
    m = len(SYMBOLS)
    inv_a = pow(key_a, -1, m)
    out = []
    for ch in ciphertext:
        idx = SYMBOLS.find(ch)
        if idx == -1:
            out.append(ch)
        else:
            out.append(SYMBOLS[((idx - key_b) * inv_a) % m])
    return "".join(out)
```

### Why the Affine Cipher Is Still Easily Broken

Even with two keys $(A, B)$, the total keyspace is at most $\phi(M) \cdot M$. For $M = 66$, $\phi(66) = 20$, yielding only $20 \times 66 = \mathbf{1{,}320}$ possible keys—trivially brute-forced in Python in under 0.1 seconds!

---

## Simple Substitution Cipher & Word-Pattern Cryptanalysis

A **Simple Substitution Cipher** maps each of the 26 English letters to a unique permutation of the alphabet. That gives $26! \approx 4 \times 10^{26}$ keys—**completely immune to brute force**!

Yet it is **broken effortlessly** without brute force by exploiting **word patterns** (structural signatures of repeated letters):

```python
def word_pattern(word: str) -> str:
    """
    Convert a word to its canonical letter-repetition signature.
    Example: 'PUPPY' -> '0.1.0.0.2', 'MOMMY' -> '0.1.0.0.2'
    """
    next_num = 0
    mapping: dict[str, str] = {}
    pattern: list[str] = []

    for ch in word.upper():
        if ch not in mapping:
            mapping[ch] = str(next_num)
            next_num += 1
        pattern.append(mapping[ch])

    return ".".join(pattern)


if __name__ == "__main__":
    print("PUPPY  ->", word_pattern("PUPPY"))
    print("CIPHER ->", word_pattern("CIPHER"))
    print("ORCHID ->", word_pattern("ORCHID"))
```

### How Automated Substitution Breaking Works

1. Precompute a lookup table mapping every English dictionary word to its `word_pattern` (e.g., `0.1.2.2.3.4.5.6.3` uniquely matches only a handful of English words).
2. For each ciphertext word, find all dictionary words with the **exact same pattern** and record candidate letter mappings.
3. **Intersect** candidate letter mappings across every word in the ciphertext.
4. Iteratively eliminate solved letters from all other positions until the full 26-letter key collapses automatically!

---

## Practice Exercise

Compute the `word_pattern` of `"SECURITY"`, `"ASSESSMENT"`, and `"CRYPTOGRAPHY"`. Explain why longer words with repeated letters drastically narrow the candidate substitution mapping faster than 3-letter words.

---

*Adapted for non-commercial educational use from "Cracking Codes with Python" (Chapters 13–17) by Al Sweigart under CC BY-NC-SA 3.0 US.*
