---
title: "Cryptography Basics — Symmetric, Asymmetric & PKI"
linkTitle: "Cryptography Basics"
weight: 50
description: "Applied cryptography for practitioners: algorithms, key management, TLS, certificates, and common pitfalls. Maps to Red/Blue team activities."
---

Cryptography provides the **technical enforcement** of Confidentiality, Integrity, and Authenticity. This guide covers what practitioners need to know — not mathematical proofs, but correct usage, common failures, and team-specific perspectives.

---

## Quick Reference: Algorithm Selection (2024)

| Purpose | Recommended | Avoid | Key Size / Parameters |
|---------|-------------|-------|----------------------|
| **Symmetric Encryption** | AES-256-GCM, ChaCha20-Poly1305 | AES-CBC, AES-ECB, 3DES, RC4 | 256-bit key, 96-bit nonce |
| **Key Derivation** | Argon2id, scrypt, PBKDF2 | MD5, SHA-1, bcrypt (for KDF) | Argon2id: t=3, m=64MB, p=4 |
| **Asymmetric Encryption** | RSA-OAEP (3072+), ECIES (P-256) | RSA-PKCS#1 v1.5, ElGamal | RSA ≥3072, ECC P-256/P-384 |
| **Digital Signatures** | Ed25519, ECDSA (P-256), RSA-PSS | RSA-PKCS#1 v1.5, DSA | Ed25519 preferred |
| **Key Agreement** | X25519, ECDH (P-256) | DH (RFC 3526 groups < 2048) | X25519 preferred |
| **Hashing** | SHA-256, SHA-384, BLAKE3, SHA-3 | MD5, SHA-1, RIPEMD | SHA-256 minimum |
| **MAC** | HMAC-SHA256, KMAC, Poly1305 | HMAC-MD5, HMAC-SHA1 | Key ≥ hash output |

---

## Symmetric Cryptography

### AES-GCM (Galois/Counter Mode) — **Default Choice**
```python
# Python: cryptography library (correct usage)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = os.urandom(32)  # 256-bit
aesgcm = AESGCM(key)

nonce = os.urandom(12)  # 96-bit, NEVER REUSE WITH SAME KEY
plaintext = b"Sensitive data"
associated_data = b"context:user:123"  # Authenticated but not encrypted

ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data)
# ciphertext = ciphertext + tag (16 bytes appended)

# Decrypt
decrypted = aesgcm.decrypt(nonce, ciphertext, associated_data)
```

**Critical Rules:**
- **Nonce reuse = catastrophic failure** (key recovery possible)
- Use **96-bit nonces** (standard, allows counter mode)
- **Always use associated data** for context binding

### ChaCha20-Poly1305 — **Alternative (Non-AES)**
- Preferred on mobile/embedded (no AES-NI)
- Used in TLS 1.3, WireGuard, SSH
- Same nonce rules apply

---

## Asymmetric Cryptography

### Key Generation & Storage
```bash
# Ed25519 (signing) - preferred
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519 -C "user@host"

# X25519 (key agreement) - for WireGuard, TLS
# Generate via libsodium or age

# RSA (legacy/compat) - 3072 minimum
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa

# Hardware keys (YubiKey, Nitrokey, TPM)
# pkcs11-tool --module /usr/lib/x86_64-linux-gnu/opensc-pkcs11.so -k -t EC:P-256
```

### Hybrid Encryption (Envelope Encryption)
```python
# Encrypt large data: symmetric data key + asymmetric key wrap
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

# Recipient's public key (RSA-OAEP or ECIES)
public_key = serialization.load_pem_public_key(pem_data)

# Generate random data encryption key (DEK)
dek = os.urandom(32)

# Encrypt data with DEK (AES-GCM)
nonce = os.urandom(12)
aesgcm = AESGCM(dek)
ciphertext = aesgcm.encrypt(nonce, large_plaintext, b"context")

# Wrap DEK with recipient's public key
wrapped_dek = public_key.encrypt(
    dek,
    padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
)

# Transmit: wrapped_dek + nonce + ciphertext
# Recipient unwraps DEK with private key, then decrypts data
```

---

## Public Key Infrastructure (PKI)

### Certificate Types & Uses

| Certificate | Use Case | Key Usage Extension |
|-------------|----------|---------------------|
| **TLS Server** | HTTPS, gRPC, LDAPS | `digitalSignature`, `keyEncipherment`, `serverAuth` |
| **TLS Client** | mTLS, API auth | `digitalSignature`, `keyEncipherment`, `clientAuth` |
| **Code Signing** | Binaries, containers, scripts | `digitalSignature`, `codeSigning` |
| **Document Signing** | PDF, email (S/MIME) | `digitalSignature`, `nonRepudiation`, `emailProtection` |
| **Root CA** | Trust anchor | `keyCertSign`, `cRLSign`, `basicConstraints:CA:TRUE` |
| **Intermediate CA** | Issuing certificates | `keyCertSign`, `cRLSign`, `basicConstraints:CA:TRUE,pathlen:0` |

### Certificate Lifecycle

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   GENERATE  │────▶│   ISSUE     │────▶│  DEPLOY     │────▶│  MONITOR    │
│  CSR + Key  │     │  CA signs   │     │  Install    │     │  Expiry,    │
│  (HSM/TPM)  │     │  (policy)   │     │  (automated)│     │  Revocation │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
       ▲                                                                │
       │                         ┌─────────────┐                        │
       └─────────────────────────│  RENEW/REVOKE │◀─────────────────────┘
                                 │  (auto/OCSP) │
                                 └─────────────┘
```

### Automation: ACME (Let's Encrypt, Smallstep, Vault PKI)
```bash
# Cert-manager (Kubernetes) - automatic TLS
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.13.0/cert-manager.yaml

# ClusterIssuer for Let's Encrypt
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: security@example.com
    privateKeySecretRef:
      name: letsencrypt-prod-key
    solvers:
      - http01:
          ingress:
            class: nginx

# Certificate resource
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: app-tls
  namespace: production
spec:
  secretName: app-tls-secret
  issuerRef:
    name: letsencrypt-prod
    kind: ClusterIssuer
  dnsNames:
    - app.example.com
  duration: 2160h  # 90 days
  renewBefore: 360h  # 15 days
```

### Private PKI (Smallstep, Vault, CFSSL)
```bash
# Smallstep CA - modern, ACME-compatible
step ca init --name "OrchidLabs Root CA" --dns "ca.orchidlabs.internal" --address ":443"

# Provision certificates
step ca certificate "app.orchidlabs.internal" app.crt app.key \
  --profile leaf \
  --san "app.orchidlabs.internal" \
  --san "app.service.consul" \
  --not-after 8760h  # 1 year

# mTLS for service mesh (Istio + cert-manager + Smallstep)
```

---

## TLS 1.3 — The Only Version to Use

### Cipher Suites (TLS 1.3)
| Cipher Suite | Key Exchange | Auth | Encryption | Status |
|--------------|--------------|------|------------|--------|
| `TLS_AES_256_GCM_SHA384` | (EC)DHE | RSA/ECDSA | AES-256-GCM | **Mandatory** |
| `TLS_CHACHA20_POLY1305_SHA256` | (EC)DHE | RSA/ECDSA | ChaCha20-Poly1305 | **Mandatory** |
| `TLS_AES_128_GCM_SHA256` | (EC)DHE | RSA/ECDSA | AES-128-GCM | Allowed |

### TLS Configuration (Modern)
```nginx
# Nginx - Mozilla SSL Configuration Generator (Modern)
ssl_protocols TLSv1.3 TLSv1.2;
ssl_ciphers TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256;
ssl_prefer_server_ciphers off;

# OCSP Stapling
ssl_stapling on;
ssl_stapling_verify on;
ssl_trusted_certificate /etc/ssl/certs/ca-chain.pem;

# HSTS
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;

# Certificate Transparency monitoring
# Add Expect-CT header (optional, CT now mandatory)
```

### mTLS (Mutual TLS)
```yaml
# Istio PeerAuthentication (STRICT mTLS)
apiVersion: security.istio.io/v1beta1
kind: PeerAuthentication
metadata:
  name: default
  namespace: production
spec:
  mtls:
    mode: STRICT

# DestinationRule for client certs
apiVersion: networking.istio.io/v1beta1
kind: DestinationRule
metadata:
  name: mtls-client
spec:
  host: "*.production.svc.cluster.local"
  trafficPolicy:
    tls:
      mode: ISTIO_MUTUAL
```

---

## Common Pitfalls (Red Team Favorites)

| Pitfall | Impact | Detection | Fix |
|---------|--------|-----------|-----|
| **Static IV/Nonce** | Key recovery, plaintext recovery | Code review, ciphertext analysis | Random per-message nonce |
| **ECB Mode** | Pattern preservation | Ciphertext visual analysis | Use GCM/CBC with random IV |
| **Weak KDF (MD5/SHA1)** | Brute-force passwords | Hash format detection | Argon2id/scrypt/PBKDF2-HMAC-SHA256 |
| **Certificate validation disabled** | MITM | Network traffic analysis | Enforce cert validation everywhere |
| **Private keys in code/repo** | Full compromise | Git history scanning (trufflehog) | HSM/TPM/Vault, never in source |
| **RSA-PKCS#1 v1.5** | Bleichenbacher oracle | Padding oracle tests | RSA-OAEP or ECIES |
| **No certificate pinning** | Rogue CA compromise | Mobile app analysis | Pin public key hash (HPKP deprecated, use pinning lib) |
| **Long-lived certificates** | Extended exposure window | Cert expiry monitoring | Short-lived (90d), auto-renewal |
| **Same key for enc + sig** | Cross-protocol attacks | Key usage review | Separate keys per purpose |

---

## Red Team Perspective: Crypto Attacks

| Attack | Target | Tool | Detection |
|--------|--------|------|-----------|
| **TLS Downgrade** | TLS 1.2/1.1/1.0 | `mitmproxy`, `sslstrip` | TLS version monitoring, HSTS |
| **Certificate Impersonation** | Rogue CA, misissued cert | `certbot` (abuse), CT logs | CT monitoring (CertSpotter, crt.sh) |
| **Padding Oracle** | RSA-PKCS#1 v1.5, CBC | `padbuster`, custom | Error message analysis, timing |
| **Nonce Reuse** | AES-GCM, ChaCha20 | Ciphertext collection | Code review, entropy analysis |
| **Weak DH Groups** | Logjam, weak key exchange | `weakdh` scanner | Enforce FFDHE ≥2048 or ECDHE |
| **Key Extraction** | Memory, HSM bypass | `mimikatz`, `volatility` | EDR, memory protection |

---

## Blue Team Perspective: Crypto Monitoring

```promql
# TLS version distribution
rate(tls_handshake_total{version=~"TLSv1.0|TLSv1.1"}[5m]) > 0

# Certificate expiry (cert-exporter)
cert_exporter_cert_not_after_timestamp - time() < 86400 * 30  # 30 days

# Weak cipher negotiation
rate(tls_handshake_total{cipher=~".*CBC.*|.*RC4.*|.*3DES.*"}[5m]) > 0

# mTLS failures
rate(istio_requests_total{response_code=~"401|403",tls_mtls="true"}[5m]) > 10

# Certificate transparency alerts (external)
# Monitor crt.sh, CertSpotter, Facebook CT for unauthorized certs
```

---

## Practical Lab: Crypto Hygiene Audit

### 1. Scan Codebase for Crypto Issues
```bash
# Semgrep rules for crypto
semgrep --config=p/cryptography --config=p/secrets .

# Custom rules: detect hardcoded keys, weak algorithms
semgrep --config=rules/crypto.yaml .
```

### 2. TLS Configuration Audit
```bash
# testssl.sh - comprehensive TLS test
./testssl.sh --fast --openssl /usr/bin/openssl https://api.example.com

# Check specific host
nmap --script ssl-enum-ciphers,ssl-cert,ssl-dh-params -p 443 api.example.com
```

### 3. Certificate Inventory
```bash
# cert-exporter + Prometheus + Grafana
# Or one-off:
find /etc -name "*.crt" -o -name "*.pem" | xargs -I{} openssl x509 -in {} -noout -subject -dates -issuer
```

### 4. Key Management Review
```bash
# SSH keys
ssh-keygen -l -f ~/.ssh/authorized_keys

# Check for weak keys
ssh-vulnkey -a ~/.ssh/id_rsa

# Age keys (modern alternative)
age-keygen -y age.key
```

### 5. Secrets Scan (Git History)
```bash
# TruffleHog
trufflehog git file://. --since-commit HEAD~100

# GitLeaks
gitleaks detect --source . --verbose
```

---

## Summary: Crypto Checklist for Teams

| Area | Red Team Tests | Blue Team Monitors | Purple Team Validates |
|------|----------------|-------------------|----------------------|
| **TLS** | Downgrade, weak ciphers, cert validation | Version dist, expiry, CT logs | Joint TLS config review |
| **Keys** | Extraction, reuse, weak generation | Rotation, HSM usage, access | Key ceremony exercise |
| **Certificates** | Rogue CA, misissuance, expiry | Inventory, expiry, revocation | PKI tabletop |
| **Encryption** | Nonce reuse, ECB, weak KDF | Algorithm inventory, config | Crypto agility test |
| **Signatures** | Algorithm confusion, key substitution | Verification failures, key usage | Supply chain signing |

---

## Next Steps

- **[Red Team Tools →](/cybersecurity/red-team/tools/)** — Offensive tooling that targets crypto
- **[Blue Team Tools →](/cybersecurity/blue-team/tools/)** — Defensive tooling for crypto monitoring
- **[Purple Team →](/cybersecurity/purple-team/)** — Crypto-focused emulation exercises
- **[Security Distros →](/cybersecurity/distros/)** — Platforms with crypto tooling pre-installed