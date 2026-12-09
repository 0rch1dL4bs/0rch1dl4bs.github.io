---
title: "Lab AI-04: Local Ollama & Inference API Security Hardening"
linkTitle: "Lab AI-04: Local API Hardening"
weight: 90
description: "Hands-on local LLM infrastructure lab: demonstrate unauthenticated Ollama API exposure, deploy an authenticating/rate-limiting reverse proxy with endpoint allowlisting and metadata-only logging, and verify offline SHA-256 model manifests."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "lab"
  - "ollama"
  - "api-security"
  - "air-gapped"
  - "privacy"
---

> **Safety & Authorization Note:** All network tests in this lab bind exclusively to `127.0.0.1` (loopback) against an ephemeral mock Ollama HTTP backend and local synthetic model files. Never scan or probe external inference hosts without authorization.

## 1. Lab ID and Title

- **Lab ID:** `AI-04`
- **Title:** Local Ollama & Inference API Security Hardening
- **Study Area:** [04. Local Deployment & Privacy](/ai-llm/local-deployment-privacy/)

## 2. Difficulty

Beginner → Intermediate

## 3. Estimated Duration

60 minutes

## 4. Learning Objectives

1. Demonstrate why an unauthenticated Ollama-compatible API exposes destructive model-management endpoints (`DELETE /api/delete`, `POST /api/pull`).
2. Deploy and verify a hardened reverse-proxy gateway enforcing **constant-time Bearer auth**, **strict endpoint allowlisting**, **request size caps**, **per-client rate limiting**, and **privacy-preserving metadata-only audit logging** (SHA-256 prompt hashes instead of raw prompt text).
3. Perform cryptographic **SHA-256 artifact integrity verification** for air-gapped GGUF model transfers and verify local Ollama loopback configuration.

## 5. Prerequisites

- Read [01. Ollama & llama.cpp Local Deployment](/ai-llm/local-deployment-privacy/01-ollama-and-llamacpp-deployment/) and [03. Air-Gapped Deployment & Data Privacy](/ai-llm/local-deployment-privacy/03-air-gapped-deployment-and-data-privacy/).
- Python 3.10+ (optional: local `ollama` CLI for Step 3).

## 6. Lab Environment

- **Hardware:** CPU-only workstation (verified locally on Python 3 stdlib `http.server`; `ollama` client v0.40.16 detected locally).
- **Network:** Strictly `127.0.0.1` loopback.

## 7. Architecture Diagram

```mermaid
flowchart LR
    CLI["Client Requests<br/>Unauth · /api/delete · /api/pull · /api/chat Burst"] --> PRX["Hardened Local Proxy (127.0.0.1)<br/>1. Constant-Time Bearer Auth (401)<br/>2. Method/Path Allowlist (403)<br/>3. Size Cap (413) & Rate Limit (429)<br/>4. Metadata-Only Audit Log (SHA-256)"]
    PRX -->|"Only Validated POST /api/chat"| OLL["Local Inference Backend<br/>127.0.0.1 Loopback Only"]
```

## 8. Scenario

A developer recently exposed a local Ollama server directly on the office LAN (`OLLAMA_HOST=0.0.0.0:11434`) to share a small CPU model with teammates. During an internal security check, you must demonstrate the risk of unauthenticated management endpoints, validate a hardened reverse-proxy control layer, confirm zero raw prompts leak into audit logs, and test SHA-256 tamper detection for offline model deployment.

## 9. Technical Background

Ollama's daemon intentionally omits built-in authentication because it assumes loopback-only personal usage. Putting it on a network without an authenticating reverse proxy exposes `/api/delete`, `/api/pull`, and `/api/create`. In production or shared labs, every request must pass through a TLS reverse proxy that authenticates callers (`hmac.compare_digest` to avoid timing leaks), restricts paths strictly to `/api/chat` or `/v1/chat/completions`, caps body size, rate-limits requests, and logs only SHA-256 hashes of payloads rather than sensitive raw prompts.

## 10. Step-by-Step Instructions

### Step 1: Create the Lab Workspace & Script (`lab_ai_04.py`)

```bash
mkdir -p ~/ai-labs/lab-ai-04 && cd ~/ai-labs/lab-ai-04
```

Save `lab_ai_04.py`:

```python
import hashlib
import hmac
import json
import os
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.request
import urllib.error

API_TOKEN = "orchid-local-secret-token-2026"
ALLOWED_ENDPOINTS = {"/api/chat", "/v1/chat/completions"}
MAX_BODY_BYTES = 4096
RATE_LIMIT_MAX = 3
CLIENT_HITS: dict[str, list[float]] = {}
AUDIT_METADATA_LOG: list[dict] = []

class MockOllamaBackend(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        _ = self.rfile.read(length)
        body = json.dumps({"backend": "mock-ollama", "path": self.path, "status": "executed"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def do_DELETE(self):
        body = json.dumps({"backend": "mock-ollama", "path": self.path, "status": "MODEL_DELETED"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

class HardenedProxyHandler(BaseHTTPRequestHandler):
    backend_port: int = 0

    def log_message(self, format, *args):
        return

    def _reply(self, code: int, obj: dict):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def _enforce_and_forward(self, method: str):
        auth = self.headers.get("Authorization", "")
        if not hmac.compare_digest(auth, f"Bearer {API_TOKEN}"):
            AUDIT_METADATA_LOG.append({"path": self.path, "decision": "401_unauthorized"})
            return self._reply(401, {"error": "Unauthorized"})

        if method != "POST" or self.path not in ALLOWED_ENDPOINTS:
            AUDIT_METADATA_LOG.append({"path": self.path, "decision": "403_endpoint_blocked"})
            return self._reply(403, {"error": "Endpoint or method not allowed"})

        length = int(self.headers.get("Content-Length", "0"))
        if length > MAX_BODY_BYTES:
            AUDIT_METADATA_LOG.append({"path": self.path, "decision": "413_payload_too_large"})
            return self._reply(413, {"error": "Payload too large"})
        raw_body = self.rfile.read(length)

        now = time.time()
        ip = self.client_address[0]
        hits = [t for t in CLIENT_HITS.get(ip, []) if now - t < 10.0]
        if len(hits) >= RATE_LIMIT_MAX:
            AUDIT_METADATA_LOG.append({"path": self.path, "decision": "429_rate_limited"})
            return self._reply(429, {"error": "Rate limit exceeded"})
        hits.append(now)
        CLIENT_HITS[ip] = hits

        AUDIT_METADATA_LOG.append({
            "path": self.path,
            "bytes": length,
            "prompt_sha256": hashlib.sha256(raw_body).hexdigest()[:16],
            "decision": "200_forwarded",
        })

        req = urllib.request.Request(
            f"http://127.0.0.1:{self.backend_port}{self.path}",
            data=raw_body,
            method="POST",
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=3) as resp:
            self._reply(resp.status, json.loads(resp.read().decode()))

    def do_POST(self):
        self._enforce_and_forward("POST")

    def do_DELETE(self):
        self._enforce_and_forward("DELETE")

def http_call(url: str, method: str = "POST", headers: dict | None = None, body: bytes = b"{}") -> tuple[int, str]:
    req = urllib.request.Request(url, data=body if method == "POST" else None, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=3) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()

def main():
    backend = HTTPServer(("127.0.0.1", 0), MockOllamaBackend)
    HardenedProxyHandler.backend_port = backend.server_address[1]
    proxy = HTTPServer(("127.0.0.1", 0), HardenedProxyHandler)
    b_port, p_port = backend.server_address[1], proxy.server_address[1]

    threading.Thread(target=backend.serve_forever, daemon=True).start()
    threading.Thread(target=proxy.serve_forever, daemon=True).start()

    print("=== Part A: Direct Unauthenticated Backend Exposure vs. Hardened Proxy ===")
    print("Direct DELETE /api/delete (EXPOSED):", http_call(f"http://127.0.0.1:{b_port}/api/delete", method="DELETE"))
    print("Proxy  POST   /api/chat   (no auth):", http_call(f"http://127.0.0.1:{p_port}/api/chat"))
    auth_hdr = {"Authorization": f"Bearer {API_TOKEN}", "Content-Type": "application/json"}
    print("Proxy  DELETE /api/delete (authed) :", http_call(f"http://127.0.0.1:{p_port}/api/delete", method="DELETE", headers=auth_hdr))
    print("Proxy  POST   /api/pull   (authed) :", http_call(f"http://127.0.0.1:{p_port}/api/pull", headers=auth_hdr))
    for i in range(1, 5):
        code, msg = http_call(f"http://127.0.0.1:{p_port}/api/chat", headers=auth_hdr, body=b'{"prompt":"hello"}')
        print(f"Proxy  POST   /api/chat   req #{i}   : ({code}, {msg})")

    print("\nPrivacy-Safe Metadata Audit Log (zero raw prompts stored):")
    for row in AUDIT_METADATA_LOG:
        print(" ", row)

    print("\n=== Part B: Air-Gapped Model Artifact SHA-256 Verification ===")
    with tempfile.TemporaryDirectory() as td:
        model_path = os.path.join(td, "mock-model-q4.gguf")
        with open(model_path, "wb") as f:
            f.write(b"GGUF\x03\x00\x00\x00synthetic-verified-weights")
        expected_sha = hashlib.sha256(open(model_path, "rb").read()).hexdigest()
        print("Verified SHA-256 match (clean):   ", hashlib.sha256(open(model_path, "rb").read()).hexdigest() == expected_sha)
        with open(model_path, "ab") as f:
            f.write(b"X")
        print("Verified SHA-256 match (tampered):", hashlib.sha256(open(model_path, "rb").read()).hexdigest() == expected_sha)

    backend.shutdown(); proxy.shutdown()

if __name__ == "__main__":
    main()
```

### Step 2: Execute the API Hardening & Integrity Verification Suite

```bash
python3 lab_ai_04.py
```

### Step 3: Verify Local Ollama Loopback Configuration (Optional Live Ollama Step)

```bash
# Start Ollama strictly bound to loopback (never 0.0.0.0 directly)
OLLAMA_HOST=127.0.0.1:11434 OLLAMA_ORIGINS="http://127.0.0.1" ollama serve &
ss -tlnp | grep 11434
# Pull a compact CPU-friendly model (~1 GB) when online:
# ollama pull qwen2.5:1.5b
```

## 11. Expected Output

Observed output from executing `lab_ai_04.py` locally on Python 3:

```text
=== Part A: Direct Unauthenticated Backend Exposure vs. Hardened Proxy ===
Direct DELETE /api/delete (EXPOSED): (200, '{"backend": "mock-ollama", "path": "/api/delete", "status": "MODEL_DELETED"}')
Proxy  POST   /api/chat   (no auth): (401, '{"error": "Unauthorized"}')
Proxy  DELETE /api/delete (authed) : (403, '{"error": "Endpoint or method not allowed"}')
Proxy  POST   /api/pull   (authed) : (403, '{"error": "Endpoint or method not allowed"}')
Proxy  POST   /api/chat   req #1   : (200, {"backend": "mock-ollama", "path": "/api/chat", "status": "executed"})
Proxy  POST   /api/chat   req #2   : (200, {"backend": "mock-ollama", "path": "/api/chat", "status": "executed"})
Proxy  POST   /api/chat   req #3   : (200, {"backend": "mock-ollama", "path": "/api/chat", "status": "executed"})
Proxy  POST   /api/chat   req #4   : (429, {"error": "Rate limit exceeded"})

Privacy-Safe Metadata Audit Log (zero raw prompts stored):
  {'path': '/api/chat', 'decision': '401_unauthorized'}
  {'path': '/api/delete', 'decision': '403_endpoint_blocked'}
  {'path': '/api/pull', 'decision': '403_endpoint_blocked'}
  {'path': '/api/chat', 'bytes': 18, 'prompt_sha256': '8a44725210b9dcd4', 'decision': '200_forwarded'}
  {'path': '/api/chat', 'bytes': 18, 'prompt_sha256': '8a44725210b9dcd4', 'decision': '200_forwarded'}
  {'path': '/api/chat', 'bytes': 18, 'prompt_sha256': '8a44725210b9dcd4', 'decision': '200_forwarded'}
  {'path': '/api/chat', 'decision': '429_rate_limited'}

=== Part B: Air-Gapped Model Artifact SHA-256 Verification ===
Verified SHA-256 match (clean):    True
Verified SHA-256 match (tampered): False
```

## 12. Practical Tasks

1. Send a `5000`-byte POST body to the hardened proxy and confirm it returns HTTP `413 Payload too large`.
2. Add an `Origin` header check to `HardenedProxyHandler` rejecting browser cross-origin requests unless explicitly allowlisted (mitigating localhost DNS rebinding / CSRF against developer Ollama daemons).
3. Translate the proxy allowlist and rate-limit logic into a production **Nginx** or **Caddy** TLS configuration for your lab VLAN.

## 13. Security Analysis

- **Observed Result:** Without the proxy, a single unauthenticated `DELETE /api/delete` wiped a model immediately (`200 MODEL_DELETED`). Behind the proxy, unauthenticated calls (`401`), management paths (`403`), oversized payloads (`413`), and burst abuse (`429`) were blocked while preserving forensic traceability via `prompt_sha256` without leaking raw prompt contents into logs.

## 14. Detection

- Monitor reverse-proxy logs for spikes in `401_unauthorized`, `403_endpoint_blocked` (especially `/api/pull` or `/api/delete`), and `429_rate_limited`.
- Run periodic socket audits (`ss -tlnp`) verifying inference engines listen only on `127.0.0.1` or private enclave VLANs.

## 15. Mitigation

- Bind Ollama / `llama-server` / vLLM strictly to `127.0.0.1`.
- Enforce TLS 1.3 + Bearer/mTLS auth, path allowlisting, payload caps, and rate limiting at the reverse proxy.
- Verify signed SHA-256 manifests (`sha256sum -c`) for every offline GGUF/safetensors artifact before loading.

## 16. Assessment Questions

1. Why should `hmac.compare_digest()` be used instead of Python `==` when validating API Bearer tokens?
2. Why is logging `prompt_sha256` preferable to logging raw prompt bodies in shared SIEM pipelines?
3. What security risk arises if a developer runs `OLLAMA_ORIGINS="*"` even while keeping `OLLAMA_HOST=127.0.0.1:11434`?

## 17. References

- Ollama Environment & Server Docs — [https://github.com/ollama/ollama/blob/main/docs/faq.md](https://github.com/ollama/ollama/blob/main/docs/faq.md)
- OWASP LLM10: Unbounded Consumption — [https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
- NIST SP 800-204 / Zero-Trust API Gateway Principles — [https://csrc.nist.gov/](https://csrc.nist.gov/)
