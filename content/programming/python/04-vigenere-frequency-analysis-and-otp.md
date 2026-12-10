---
title: "Vigenère Cipher, Frequency Analysis & One-Time Pad"
linkTitle: "04. Vigenère, Frequency Analysis & OTP"
weight: 40
description: "Polyalphabetic Vigenère encryption, ETAOIN letter-frequency scoring, Kasiski key-length discovery, and the mathematical secrecy (and key-reuse failure) of the One-Time Pad."
category: "Programming"
tags:
  - "python"
  - "vigenere"
  - "frequency-analysis"
  - "one-time-pad"
---

## The Polyalphabetic Vigenère Cipher

Simple substitution ciphers map every `E` to the same ciphertext letter, leaving letter-frequency fingerprints intact. The **Vigenère Cipher** defeats naive monoalphabetic frequency analysis by cycling through a repeating keyword—effectively applying $L$ distinct Caesar subkeys across positions $0, 1, \dots, L-1 \pmod L$.

```python
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def vigenere_transform(message: str, key: str, mode: str = "encrypt") -> str:
    """Encrypt or decrypt alphabetic characters using the Vigenère cipher."""
    key_clean = "".join(ch for ch in key.upper() if ch in LETTERS)
    if not key_clean:
        raise ValueError("key must contain at least one ASCII letter")

    out: list[str] = []
    key_idx = 0

    for ch in message:
        num = LETTERS.find(ch.upper())
        if num == -1:
            out.append(ch)
            continue

        shift = LETTERS.find(key_clean[key_idx % len(key_clean)])
        new_num = (num + shift) % 26 if mode == "encrypt" else (num - shift) % 26
        transformed = LETTERS[new_num]
        out.append(transformed if ch.isupper() else transformed.lower())
        key_idx += 1

    return "".join(out)
```

---

## English Frequency Analysis (`ETAOIN`)

In standard English prose, the most frequent letters are **`E, T, A, O, I, N`** and the least frequent are **`V, K, J, X, Q, Z`**. We can quantify how "English-like" any candidate decryption is using a frequency-match score (or Chi-squared statistic):

```python
from collections import Counter

ETAOIN = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
ENGLISH_FREQ = {
    "E": 12.70, "T": 9.06, "A": 8.17, "O": 7.51, "I": 6.97, "N": 6.75,
    "S": 6.33, "H": 6.09, "R": 5.99, "D": 4.25, "L": 4.03, "C": 2.78,
    "U": 2.76, "M": 2.41, "W": 2.36, "F": 2.23, "G": 2.02, "Y": 1.97,
    "P": 1.93, "B": 1.49, "V": 0.98, "K": 0.77, "J": 0.15, "X": 0.15,
    "Q": 0.10, "Z": 0.07,
}


def chi_squared_english_score(text: str) -> float:
    """Lower score = closer match to natural English letter distribution."""
    letters = [ch for ch in text.upper() if ch in LETTERS]
    n = len(letters)
    if n == 0:
        return float("inf")
    counts = Counter(letters)
    score = 0.0
    for ch, expected_pct in ENGLISH_FREQ.items():
        expected = n * (expected_pct / 100.0)
        observed = counts.get(ch, 0)
        score += ((observed - expected) ** 2) / expected
    return score
```

### Breaking Vigenère via Kasiski Examination + Subkey Frequency Analysis

1. **Estimate Key Length $L$ (Kasiski Examination / Index of Coincidence)**: Search for repeated 3–5 character sequences in the ciphertext; the greatest common factors of the distances between repeats reveal likely key lengths $L$.
2. **Split into $L$ Columns**: Extract every $L$-th letter (`ciphertext[i::L]` for $i = 0 \dots L-1$). Each column was encrypted with a **single Caesar shift**!
3. **Solve Each Column Independently**: Try all 26 shifts per column and pick the shift minimizing `chi_squared_english_score`.

```python
def crack_vigenere_for_length(ciphertext: str, key_len: int) -> tuple[str, str]:
    """Recover the most probable Vigenère key of length `key_len` via chi-squared scoring."""
    alpha_only = [ch for ch in ciphertext.upper() if ch in LETTERS]
    recovered_key: list[str] = []

    for col in range(key_len):
        slice_chars = "".join(alpha_only[col::key_len])
        best_shift = min(
            range(26),
            key=lambda s: chi_squared_english_score(
                vigenere_transform(slice_chars, LETTERS[s], mode="decrypt")
            ),
        )
        recovered_key.append(LETTERS[best_shift])

    key = "".join(recovered_key)
    return key, vigenere_transform(ciphertext, key, mode="decrypt")
```

---

## The One-Time Pad (OTP) & The Fatal Two-Time Pad Pitfall

A Vigenère (or XOR) cipher achieves **information-theoretic perfect secrecy** (unbreakable even with infinite compute) **if and only if** all four conditions hold:

1. Key length $\ge$ plaintext length.
2. Key is generated from a **cryptographically secure random source** (`secrets.token_bytes`, never `random`).
3. Key is kept completely secret and delivered out-of-band.
4. **Key is NEVER reused.**

> **Classic CTF & Real-World Attack (Two-Time Pad):** If the same XOR keystream $K$ encrypts two messages $C_1 = P_1 \oplus K$ and $C_2 = P_2 \oplus K$, an attacker computes $C_1 \oplus C_2 = P_1 \oplus P_2$ — completely canceling the key $K$ and exposing both plaintexts to crib-dragging! The exact same failure happens when **AES-GCM** or **ChaCha20** reuses a nonce.

```python
import secrets


def otp_xor(data: bytes, key: bytes) -> bytes:
    if len(key) < len(data):
        raise ValueError("One-time pad key must be at least as long as data")
    return bytes(b ^ k for b, k in zip(data, key))


if __name__ == "__main__":
    msg = b"ORCHIDLABS-OTP-DEMO"
    pad = secrets.token_bytes(len(msg))  # CSPRNG — never use random.randbytes for crypto!
    ct = otp_xor(msg, pad)
    assert otp_xor(ct, pad) == msg
```

---

## Practice Exercise

Encrypt a 300-character English paragraph with `vigenere_transform(..., key="ORCHID")`, then feed only the ciphertext and `key_len=6` into `crack_vigenere_for_length` to watch the frequency analyzer recover `"ORCHID"` automatically.

---

*Adapted for non-commercial educational use from "Cracking Codes with Python" (Chapters 18–21) by Al Sweigart under CC BY-NC-SA 3.0 US.*
