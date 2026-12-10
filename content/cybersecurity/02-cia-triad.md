---
title: "02. The CIA Triad"
linkTitle: "02. The CIA Triad"
weight: 20
description: "Learn the three core security properties — Confidentiality, Integrity, and Availability — plus non-repudiation, with everyday examples and safe local Linux checks."
level: "Beginner"
tags:
  - cybersecurity
  - cia-triad
  - confidentiality
  - integrity
  - availability
  - beginner
---

## Introduction

### What You Will Learn

- What **Confidentiality**, **Integrity**, and **Availability** mean in plain language
- How real-world security incidents affect one or more parts of the CIA Triad
- What **non-repudiation** adds to accountability
- How to verify confidentiality and integrity on your own computer using file permissions and cryptographic hashes

### Why It Matters

Every security decision — from setting a screen lock to verifying a software download — exists to protect at least one property of the **CIA Triad**. Understanding these three pillars lets you explain *why* a safeguard matters and spot trade-offs when designing or using systems.

### Prerequisites

- [01. Cybersecurity Fundamentals](/cybersecurity/01-cybersecurity-fundamentals/)
- Optional: Basic Linux file navigation from [Linux Fundamentals](/linux/)

## Fundamentals

The **CIA Triad** is a foundational model describing the three core goals of information security:

- **Confidentiality**: Keeping information secret from unauthorized people or systems.
- **Integrity**: Ensuring information and systems remain accurate, complete, and unaltered by unauthorized parties.
- **Availability**: Ensuring authorized users can reliably access systems and data when they need them.

Security is rarely about maximizing one pillar at all costs. For example, locking a file inside an offline safe gives very high confidentiality, but poor availability if your team needs to collaborate on it every hour. Good security balances all three pillars based on how the asset is actually used.

## Core Concepts

### How the Three Pillars Fit Together

```mermaid
flowchart TD
    Center["Protected Information Asset"]
    C["Confidentiality (Prevent Unauthorized Viewing)"]
    I["Integrity (Prevent Unauthorized Changes)"]
    A["Availability (Ensure Reliable Access)"]

    Center --- C
    Center --- I
    Center --- A
```

### Detailed Comparison and Real-World Examples

| Pillar | Core Question | Everyday Protection | Example Failure |
| :--- | :--- | :--- | :--- |
| **Confidentiality** | Who is allowed to read this? | Passwords, file permissions, encryption (TLS, full-disk encryption) | An employee accidentally shares a private payroll spreadsheet publicly |
| **Integrity** | Has this been changed without permission? | Cryptographic hashes (`sha256sum`), digital signatures, version control, read-only permissions | A downloaded installer is tampered with in transit, or a bank transfer amount is altered |
| **Availability** | Can authorized users reach this when needed? | Regular backups, software updates, uninterruptible power supplies (UPS), network redundancy | Ransomware locks access to clinic records, or a hardware failure wipes an unbacked-up drive |

### Brief Note on Non-Repudiation

You will often hear a fourth supporting concept mentioned alongside the CIA Triad: **non-repudiation**.

**Non-repudiation** means that someone cannot credibly deny having performed an action — such as signing a digital document, approving a purchase, or making a change to a server. In practice, systems support non-repudiation through individual user accounts (no shared logins), tamper-resistant audit logs, and digital signatures.

### Balancing Trade-Offs

Different assets prioritize different pillars:

- **Personal medical records**: Highest emphasis on **Confidentiality** and **Integrity** (leaks harm privacy; wrong dosages harm patients), while still needing **Availability** during emergencies.
- **A public weather alert website**: Data is public, so **Confidentiality** is low, while **Integrity** (accurate warnings) and **Availability** (reachable during a storm) are critical.
- **Software download mirrors**: Public files need high **Integrity** (verified checksums) and **Availability**.

## Practical Examples

### Example 1: Protecting Confidentiality with File Permissions (Linux)

On Linux, file permissions control who can read, write, or execute a file. You can practice restricting a private note so only your own user account can read or edit it:

```bash
# Create a sample file in a temporary practice folder
mkdir -p ~/cia-practice
echo "Private study notes" > ~/cia-practice/secret-note.txt

# Restrict permissions so only the file owner can read and write (600)
chmod 600 ~/cia-practice/secret-note.txt

# Verify the resulting permissions (-rw-------)
ls -l ~/cia-practice/secret-note.txt
```

Here, `-rw-------` enforces **Confidentiality** against other local accounts on the same machine and helps protect **Integrity** by preventing others from modifying the file.

### Example 2: Verifying Integrity with Cryptographic Hashing (`sha256sum`)

A **cryptographic hash** (like SHA-256) creates a unique digital fingerprint of a file. Even a single changed character produces a completely different hash.

```bash
# Generate a SHA-256 hash of your file and save it as a reference
sha256sum ~/cia-practice/secret-note.txt > ~/cia-practice/secret-note.sha256

# Verify the file matches the recorded fingerprint
sha256sum -c ~/cia-practice/secret-note.sha256
```

Expected output:

```text
/home/youruser/cia-practice/secret-note.txt: OK
```

Now test what happens when the file changes by even one character:

```bash
# Append a single character to simulate an unexpected modification
echo "!" >> ~/cia-practice/secret-note.txt

# Re-run the integrity check
sha256sum -c ~/cia-practice/secret-note.sha256
```

Expected output:

```text
/home/youruser/cia-practice/secret-note.txt: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

When you finish practicing, clean up your temporary folder:

```bash
rm -rf ~/cia-practice
```

### Example 3: Supporting Availability at Home

Even without enterprise servers, you can check Availability on your own workstation in two minutes:
1. Confirm your critical files exist in more than one place (for example, your laptop *plus* an encrypted external drive or trusted cloud backup).
2. Test restoring one sample file from your backup to confirm it actually works when needed.

## Knowledge Check

1. A student's grade is secretly changed from a B to a D in a school database. Which CIA Triad pillar was primarily violated?
<details>
<summary>Show Answer</summary>
**Integrity** — the data was altered without authorization, making it inaccurate and untrustworthy.
</details>

2. A small business experiences a hard drive failure and has no recent backups, leaving invoices inaccessible for a week. Which pillar failed?
<details>
<summary>Show Answer</summary>
**Availability** — authorized users could not access the data when they needed it.
</details>

3. Why is `sha256sum` useful when downloading software installers from the internet?
<details>
<summary>Show Answer</summary>
Comparing the SHA-256 hash of your downloaded file against the publisher's official checksum verifies **Integrity** — confirming the file was not corrupted or tampered with during download.
</details>

4. What does non-repudiation mean in simple terms?
<details>
<summary>Show Answer</summary>
Non-repudiation provides reliable evidence of who performed an action (through unique accounts, audit logs, or digital signatures) so that person cannot credibly deny doing it later.
</details>

## Further Reading

- [NIST CSRC: Confidentiality](https://csrc.nist.gov/glossary/term/confidentiality) — Official definition and context from NIST.
- [NIST CSRC: Integrity](https://csrc.nist.gov/glossary/term/integrity) — Official definition covering data and system integrity.
- [NIST CSRC: Availability](https://csrc.nist.gov/glossary/term/availability) — Official definition of timely and reliable access.
- **Next Module**: [03. Threats, Vulnerabilities, and Risks](/cybersecurity/03-threats-vulnerabilities-and-risks/)
