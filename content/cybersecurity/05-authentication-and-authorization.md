---
title: "05. Authentication and Authorization"
linkTitle: "05. Authentication and Authorization"
weight: 50
description: "Master the AAA framework, authentication factors, password managers, MFA and FIDO2 passkeys, Role-Based Access Control (RBAC), and hashing vs. encryption."
level: "Beginner"
tags:
  - cybersecurity
  - authentication
  - authorization
  - mfa
  - rbac
  - beginner
---

## Introduction

### What You Will Learn

- The difference between **Identification**, **Authentication**, **Authorization**, and **Accounting (AAA)**
- The three classic **authentication factors** and why **Multi-Factor Authentication (MFA)** and **FIDO2/passkeys** matter
- Practical password hygiene using passphrases and password managers
- How **Role-Based Access Control (RBAC)** organizes permissions cleanly
- The conceptual difference between **hashing** and **encryption** for beginners

### Why It Matters

Stolen or weak credentials are one of the most common causes of account takeovers. Understanding how systems verify who you are and decide what you can do helps you lock down personal accounts and design safer access rules at work.

### Prerequisites

- [02. The CIA Triad](/cybersecurity/02-cia-triad/)
- [04. Basic Security Controls](/cybersecurity/04-basic-security-controls/)

## Fundamentals

When you log into a website, email inbox, or Linux computer, four distinct steps happen behind the scenes — often summarized as **Identification + AAA**:

```mermaid
flowchart LR
    I["1. Identification (Claim Who You Are: Username)"] --> A1["2. Authentication (Prove Who You Are: Password + MFA)"]
    A1 --> A2["3. Authorization (Check What You May Do: Permissions / Role)"]
    A2 --> A3["4. Accounting (Record What You Did: Audit Logs)"]
```

| Stage | Core Question | Everyday Example |
| :--- | :--- | :--- |
| **Identification** | Who do you claim to be? | Typing `alex@example.com` or presenting a library card number |
| **Authentication** | Can you prove that claim? | Entering your password plus approving an authenticator app code or FIDO2 security key |
| **Authorization** | What are you permitted to access? | Being allowed to read a shared report, but not delete the server |
| **Accounting** | What actions were taken and when? | A login log showing `alex` signed in at 09:15 UTC and downloaded a file |

A common beginner mistake is mixing up **Authentication** (proving identity) and **Authorization** (granting permissions). Think of airport security: showing your passport proves who you are (**Authentication**); your boarding pass determines which gate and seat you may enter (**Authorization**).

## Core Concepts

### Authentication Factors and MFA

Authentication relies on one or more of three primary **factors**:

| Factor Category | Plain Meaning | Examples |
| :--- | :--- | :--- |
| **Something you know** (Knowledge) | Secret information in your memory | Password, passphrase, PIN |
| **Something you have** (Possession) | A physical or cryptographic item you control | Hardware security key (FIDO2/WebAuthn), smartphone authenticator app (TOTP), smart card |
| **Something you are** (Inherence) | A biological characteristic | Fingerprint, facial recognition |

**Multi-Factor Authentication (MFA)** requires **at least two different categories** (for example, a password *plus* an authenticator app). Asking for a password *plus* a PIN is **not** true MFA because both are "something you know."

#### MFA Strength Spectrum

- **SMS text codes**: Better than no MFA, but vulnerable to SIM-swapping and phishing.
- **Authenticator apps (TOTP)**: Much stronger — codes are generated locally on your device every 30 seconds.
- **FIDO2 / WebAuthn (Security Keys & Passkeys)**: Strongest everyday option for beginners and organizations. Because FIDO2 cryptographically binds your login to the exact legitimate website domain, it is **phishing-resistant** — a fake lookalike website cannot trick the key into authenticating.

### Password Hygiene and Password Managers

Humans are terrible at inventing and remembering dozens of unique random passwords. Modern guidance from NIST (SP 800-63B) emphasizes **length and uniqueness** over confusing complexity rules:

1. **Never reuse passwords across sites**: If one website suffers a data breach, attackers test those leaked credentials on email and banking sites.
2. **Use long passphrases or generated passwords**: Aim for at least 12–16+ characters (for example, a random 4-word passphrase for your master password, and unique 16+ character generated passwords for every website).
3. **Use a reputable password manager**: You memorize one strong master passphrase (protected with MFA), and the manager securely stores unique passwords for every account.
4. **Skip unnecessary periodic rotation**: Changing a strong, unique password every 30 days often pushes people toward weak patterns (`Spring2026!`). Instead, change a password immediately if you suspect a compromise or breach.

### Role-Based Access Control (RBAC)

Managing permissions one user at a time quickly becomes messy as a team grows. **Role-Based Access Control (RBAC)** assigns permissions to **roles** (job functions) instead of individuals, then places users into those roles:

```mermaid
flowchart LR
    U1["User: Maya"] --> R1["Role: Support Analyst"]
    U2["User: Sam"] --> R1
    U3["User: Priya"] --> R2["Role: System Admin"]
    R1 --> P1["Read Tickets & View Logs"]
    R2 --> P2["Manage Updates & System Config"]
```

When Maya changes jobs or leaves the company, updating or removing her role cleanly updates all her permissions in one place — supporting the **Principle of Least Privilege**.

### Hashing vs. Encryption (Beginner Concept)

Beginners often ask: *"Are passwords encrypted or hashed?"* Knowing the difference is essential:

| Property | Encryption | Hashing |
| :--- | :--- | :--- |
| **Direction** | **Two-way** (reversible with the right key) | **One-way** (cannot be reversed back to the original input) |
| **Purpose** | Keep data confidential while allowing authorized decryption later | Verify integrity or verify a password without storing the plaintext password |
| **Beginner Example** | Full-disk encryption, HTTPS/TLS web traffic, password manager vaults | Comparing a file's `sha256sum`, verifying a user's login password on a server |

Well-designed websites **hash** your password (using slow, salted password-hashing algorithms such as Argon2id or bcrypt) rather than storing it in plaintext or reversible encryption. When you log in, the site hashes what you typed and checks if the result matches the stored hash.

## Practical Examples

### Example 1: Personal Account Hardening Audit

Review your three most important accounts (usually: **primary email**, **password manager**, and **primary bank**) against this checklist:

- [ ] Unique password not reused on any other website
- [ ] Password length is at least 14–16 characters
- [ ] MFA is enabled (prefer FIDO2 passkey/security key or TOTP authenticator app over SMS)
- [ ] Recovery codes are saved safely offline (not just in the same email account!)

### Example 2: Seeing One-Way Hashing Locally (Linux)

You can observe how a cryptographic hash works safely in your terminal (remembering that real password storage uses specialized salted algorithms like Argon2id, while `sha256sum` illustrates the basic one-way fingerprint concept):

```bash
# Same input always produces the exact same hash
printf "orchid-demo-passphrase" | sha256sum

# Changing just one letter produces a completely different hash
printf "Orchid-demo-passphrase" | sha256sum
```

Notice that you cannot reconstruct `"orchid-demo-passphrase"` just by staring at the hexadecimal output, and even changing lowercase `o` to uppercase `O` transforms the entire hash.

## Knowledge Check

1. A user successfully signs into a company portal with their username, password, and authenticator code, but receives an "Access Denied" error when clicking the Payroll page. Which step succeeded and which step blocked them?
<details>
<summary>Show Answer</summary>
**Authentication** succeeded (the system verified who the user is), and **Authorization** blocked them (the user's role does not have permission to view Payroll).
</details>

2. Why are FIDO2 passkeys and hardware security keys considered more resistant to phishing than SMS codes?
<details>
<summary>Show Answer</summary>
FIDO2 cryptographically verifies the exact website domain before completing authentication. Even if a user is tricked into visiting a lookalike phishing site, the key will not produce a valid response for the fake domain.
</details>

3. What is the key difference between encryption and hashing?
<details>
<summary>Show Answer</summary>
**Encryption** is reversible (two-way) with the correct key so authorized parties can read the original data, whereas **hashing** is one-way and used to verify integrity or match passwords without storing the original value.
</details>

4. Why do organizations prefer Role-Based Access Control (RBAC) over assigning permissions individually to every employee?
<details>
<summary>Show Answer</summary>
RBAC groups permissions by job function, making onboarding, role changes, auditing, and enforcing Least Privilege far simpler and less error-prone.
</details>

## Further Reading

- [NIST SP 800-63B: Digital Identity Guidelines (Authentication)](https://pages.nist.gov/800-63-3/sp800-63b.html) — Authoritative modern guidance on passwords, MFA, and authentication strength.
- [CISA: More Than a Password (MFA Guidance)](https://www.cisa.gov/MFA) — Beginner-friendly overview of enabling MFA and choosing phishing-resistant options.
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) — Defensive reference on secure authentication concepts.
- **Next Module**: [06. Endpoint Security Fundamentals](/cybersecurity/06-endpoint-security-fundamentals/)
