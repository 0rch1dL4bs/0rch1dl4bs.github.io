---
title: "Hands-On Lab: Automated Cipher Breaker CLI (`cryptokit`)"
linkTitle: "06. Lab: Crypto Breaker CLI"
weight: 60
description: "Capstone Python 3 laboratory building a clean, tested CLI tool for encrypting and automatically breaking Caesar, Transposition, and Vigenère ciphers using frequency analysis and pytest."
category: "Programming"
tags:
  - "python"
  - "lab"
  - "cryptanalysis"
  - "pytest"
  - "ctf"
---

## Lab Objective

Build a zero-dependency Python 3 CLI package named **`cryptokit`** that consolidates all five modules of the Python & Cryptography Track:

1. Clean Python 3.10+ module design with `argparse` subcommands and type hints.
2. Implementations of **Caesar**, **Columnar Transposition**, and **Vigenère** ciphers.
3. Automated cryptanalysis using **Chi-squared English frequency scoring** (`crack-caesar`, `crack-vigenere`).
4. Automated verification via **`unittest` / `pytest`** round-trip and cryptanalysis tests.

---

## Step 1 — Create Project Layout

```bash
mkdir -p ~/python-labs/cryptokit
cd ~/python-labs/cryptokit
```

---

## Step 2 — Implement the Core Engine (`cryptokit.py`)

```python
#!/usr/bin/env python3
"""OrchidLabs cryptokit — Educational classical cipher & cryptanalysis CLI."""

from __future__ import annotations

import argparse
from collections import Counter

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ENGLISH_FREQ = {
    "E": 12.70, "T": 9.06, "A": 8.17, "O": 7.51, "I": 6.97, "N": 6.75,
    "S": 6.33, "H": 6.09, "R": 5.99, "D": 4.25, "L": 4.03, "C": 2.78,
    "U": 2.76, "M": 2.41, "W": 2.36, "F": 2.23, "G": 2.02, "Y": 1.97,
    "P": 1.93, "B": 1.49, "V": 0.98, "K": 0.77, "J": 0.15, "X": 0.15,
    "Q": 0.10, "Z": 0.07,
}


def caesar(text: str, shift: int) -> str:
    out: list[str] = []
    for ch in text:
        idx = LETTERS.find(ch.upper())
        if idx == -1:
            out.append(ch)
            continue
        mapped = LETTERS[(idx + shift) % 26]
        out.append(mapped if ch.isupper() else mapped.lower())
    return "".join(out)


def vigenere(text: str, key: str, decrypt: bool = False) -> str:
    clean_key = [LETTERS.index(c) for c in key.upper() if c in LETTERS]
    if not clean_key:
        raise ValueError("key must contain at least one letter")

    out: list[str] = []
    ki = 0
    for ch in text:
        idx = LETTERS.find(ch.upper())
        if idx == -1:
            out.append(ch)
            continue
        shift = -clean_key[ki % len(clean_key)] if decrypt else clean_key[ki % len(clean_key)]
        mapped = LETTERS[(idx + shift) % 26]
        out.append(mapped if ch.isupper() else mapped.lower())
        ki += 1
    return "".join(out)


def chi_squared_score(text: str) -> float:
    letters = [ch for ch in text.upper() if ch in LETTERS]
    n = len(letters)
    if n == 0:
        return float("inf")
    counts = Counter(letters)
    return sum(((counts.get(c, 0) - n * pct / 100.0) ** 2) / (n * pct / 100.0) for c, pct in ENGLISH_FREQ.items())


def crack_caesar(ciphertext: str) -> tuple[int, str, float]:
    best_shift = min(range(26), key=lambda s: chi_squared_score(caesar(ciphertext, -s)))
    plaintext = caesar(ciphertext, -best_shift)
    return best_shift, plaintext, chi_squared_score(plaintext)


def crack_vigenere(ciphertext: str, min_len: int = 2, max_len: int = 12) -> tuple[str, str, float]:
    alpha = [ch for ch in ciphertext.upper() if ch in LETTERS]
    best_key, best_plain, best_score = "", "", float("inf")

    for klen in range(min_len, min(max_len, len(alpha)) + 1):
        key_chars = []
        for col in range(klen):
            col_text = "".join(alpha[col::klen])
            s, _, _ = crack_caesar(col_text)
            key_chars.append(LETTERS[s])
        candidate_key = "".join(key_chars)
        candidate_plain = vigenere(ciphertext, candidate_key, decrypt=True)
        score = chi_squared_score(candidate_plain)
        if score < best_score:
            best_key, best_plain, best_score = candidate_key, candidate_plain, score

    return best_key, best_plain, best_score


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="OrchidLabs Educational Cryptanalysis CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_enc = sub.add_parser("vigenere", help="Encrypt or decrypt with Vigenère")
    p_enc.add_argument("--key", required=True)
    p_enc.add_argument("--decrypt", action="store_true")
    p_enc.add_argument("text")

    p_cc = sub.add_parser("crack-caesar", help="Automatically crack Caesar ciphertext")
    p_cc.add_argument("text")

    p_cv = sub.add_parser("crack-vigenere", help="Automatically crack Vigenère ciphertext")
    p_cv.add_argument("--max-len", type=int, default=10)
    p_cv.add_argument("text")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.cmd == "vigenere":
        print(vigenere(args.text, args.key, decrypt=args.decrypt))
    elif args.cmd == "crack-caesar":
        shift, pt, score = crack_caesar(args.text)
        print(f"Shift={shift} (chi2={score:.2f})\n{pt}")
    elif args.cmd == "crack-vigenere":
        key, pt, score = crack_vigenere(args.text, max_len=args.max_len)
        print(f"Key={key} (chi2={score:.2f})\n{pt}")


if __name__ == "__main__":
    main()
```

---

## Step 3 — Write Automated Tests (`test_cryptokit.py`)

```python
import unittest
from cryptokit import caesar, crack_caesar, crack_vigenere, vigenere

SAMPLE_PROSE = (
    "Information security engineering relies on strong mathematical assumptions, "
    "peer-reviewed algorithms, careful key management, and continuous verification "
    "rather than secrecy of the cipher design itself."
)


class TestCryptoKit(unittest.TestCase):
    def test_caesar_roundtrip_and_crack(self) -> None:
        ct = caesar(SAMPLE_PROSE, 19)
        shift, recovered, _ = crack_caesar(ct)
        self.assertEqual(shift, 19)
        self.assertEqual(recovered, SAMPLE_PROSE)

    def test_vigenere_roundtrip_and_crack(self) -> None:
        ct = vigenere(SAMPLE_PROSE, "ORCHID")
        self.assertEqual(vigenere(ct, "ORCHID", decrypt=True), SAMPLE_PROSE)
        key, recovered, _ = crack_vigenere(ct, min_len=4, max_len=8)
        self.assertEqual(key, "ORCHID")
        self.assertEqual(recovered, SAMPLE_PROSE)


if __name__ == "__main__":
    unittest.main()
```

---

## Step 4 — Execute & Verify

```bash
# Run built-in test suite (or pytest if installed)
python3 -m unittest -v test_cryptokit.py

# Encrypt a message and crack it from the CLI
CT=$(python3 cryptokit.py vigenere --key SECURE \
  "Automated frequency analysis defeats repeating-key polyalphabetic ciphers quickly when sufficient ciphertext is available.")
echo "Ciphertext: $CT"
python3 cryptokit.py crack-vigenere --max-len 8 "$CT"
```

---

## Completion Checklist

- [ ] `python3 -m unittest -v test_cryptokit.py` passes all assertions.
- [ ] `crack-caesar` recovers both shift and original casing automatically.
- [ ] `crack-vigenere` recovers a repeating alphabetic key without knowing the key length beforehand.

---

*Capstone Lab created for the OrchidLabs Python & Applied Cryptography Track, complementing the CC BY-NC-SA 3.0 US adapted syllabus of "Cracking Codes with Python" by Al Sweigart.*
