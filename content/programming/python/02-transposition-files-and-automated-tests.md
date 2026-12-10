---
title: "Transposition Cipher, File I/O & Automated Testing"
linkTitle: "02. Transposition, Files & Testing"
weight: 20
description: "Implementing columnar transposition encryption and decryption, randomized property testing, safe file I/O with pathlib, programmatic English detection, and automated cryptanalysis."
category: "Programming"
tags:
  - "python"
  - "transposition-cipher"
  - "testing"
  - "file-io"
---

## Columnar Transposition Cipher

Unlike substitution ciphers (which replace characters), a **transposition cipher** keeps the exact same characters and **rearranges their positions** by writing plaintext across a grid of `key` columns and reading column-by-column.

```python
import math


def encrypt_transposition(key: int, message: str) -> str:
    """Encrypt message using a columnar transposition grid of `key` columns."""
    if key <= 0:
        raise ValueError("key must be positive")
    columns = [""] * key
    for col in range(key):
        idx = col
        while idx < len(message):
            columns[col] += message[idx]
            idx += key
    return "".join(columns)


def decrypt_transposition(key: int, ciphertext: str) -> str:
    """Decrypt columnar transposition ciphertext, accounting for shaded tail cells."""
    if key <= 0:
        raise ValueError("key must be positive")
    num_cols = math.ceil(len(ciphertext) / key)
    num_rows = key
    shaded_boxes = (num_cols * num_rows) - len(ciphertext)

    plaintext = [""] * num_cols
    col = 0
    row = 0

    for ch in ciphertext:
        plaintext[col] += ch
        col += 1
        if col == num_cols or (col == num_cols - 1 and row >= num_rows - shaded_boxes):
            col = 0
            row += 1

    return "".join(plaintext)
```

---

## Programming a Program to Test Your Program (Randomized Self-Testing)

Rather than manually verifying two or three strings, write an automated **round-trip property test** (`decrypt(k, encrypt(k, m)) == m`) across hundreds of randomized inputs and every valid key:

```python
import random
import string


def run_self_test(trials: int = 25) -> None:
    rng = random.Random(42)  # Deterministic seed for reproducible test runs
    alphabet = string.ascii_letters + string.digits + " .,!?"

    for trial in range(trials):
        msg = "".join(rng.choices(alphabet, k=rng.randint(10, 120)))
        for key in range(1, max(2, len(msg) // 2)):
            enc = encrypt_transposition(key, msg)
            dec = decrypt_transposition(key, enc)
            assert dec == msg, f"Mismatch on trial={trial}, key={key}"

    print(f"All {trials} randomized round-trip trials passed!")


if __name__ == "__main__":
    run_self_test()
```

---

## Safe File I/O with `pathlib`

Modern Python favors `pathlib.Path` with `with` context managers and explicit UTF-8 encoding:

```python
from pathlib import Path


def transform_file(input_path: Path, output_path: Path, key: int, mode: str) -> None:
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    content = input_path.read_text(encoding="utf-8")
    if mode == "encrypt":
        transformed = encrypt_transposition(key, content)
    elif mode == "decrypt":
        transformed = decrypt_transposition(key, content)
    else:
        raise ValueError("mode must be 'encrypt' or 'decrypt'")

    output_path.write_text(transformed, encoding="utf-8")
```

---

## Detecting English Programmatically & Cracking Transposition

When brute-forcing hundreds or thousands of candidate keys, a human cannot inspect every output. Instead, score each decryption automatically against a dictionary of common English words and alphabetic-character ratios:

```python
import re

COMMON_WORDS = {
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "it",
    "for", "not", "on", "with", "he", "as", "you", "do", "at", "this",
    "but", "his", "by", "from", "they", "we", "say", "her", "she", "or",
    "an", "will", "my", "one", "all", "would", "there", "their", "is",
    "common", "sense", "not", "so", "security", "secret", "message",
}


def english_word_ratio(text: str, dictionary: set[str] = COMMON_WORDS) -> float:
    words = re.findall(r"[a-z]+", text.lower())
    if not words:
        return 0.0
    matches = sum(1 for w in words if w in dictionary)
    return matches / len(words)


def crack_transposition(ciphertext: str, threshold: float = 0.25) -> list[tuple[int, float, str]]:
    """Test all candidate transposition keys and return high-scoring English matches."""
    hits: list[tuple[int, float, str]] = []
    for key in range(1, len(ciphertext)):
        candidate = decrypt_transposition(key, ciphertext)
        score = english_word_ratio(candidate)
        if score >= threshold:
            hits.append((key, score, candidate))
    return sorted(hits, key=lambda item: item[1], reverse=True)
```

---

## Practice Exercise

Encrypt a 3-sentence paragraph with `encrypt_transposition(key=9, ...)` and recover the original plaintext automatically using `crack_transposition` with `/usr/share/dict/words` (on Linux) loaded into `dictionary`.

---

*Adapted for non-commercial educational use from "Cracking Codes with Python" (Chapters 7–12) by Al Sweigart under CC BY-NC-SA 3.0 US.*
