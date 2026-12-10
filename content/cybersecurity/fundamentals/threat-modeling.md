---
title: "Threat Modeling — STRIDE, PASTA & Attack Trees"
linkTitle: "Threat Modeling"
weight: 20
description: "Threat modeling methodologies: STRIDE, PASTA, attack trees, and practical integration into SDLC for Red/Blue/Purple teams."
---

Threat modeling is a structured approach to identifying, quantifying, and addressing security risks **before** they become vulnerabilities. It bridges architecture, Red Team thinking, and Blue Team detection.

---

## Why Threat Model?

| Benefit | Red Team View | Blue Team View | Purple Team View |
|---------|---------------|----------------|------------------|
| **Shift Left** | Find attack paths early | Design detections early | Shared threat library |
| **Prioritize** | Focus on high-impact paths | Allocate detection budget | Joint risk register |
| **Communicate** | Explain impact to stakeholders | Justify control investment | Common language |

---

## Methodology Comparison

| Method | Origin | Steps | Best For | Output |
|--------|--------|-------|----------|--------|
| **STRIDE** | Microsoft | 6 threat categories | AppSec, developers | Threat list per component |
| **PASTA** | Verizon | 7 stages, risk-centric | Enterprise, architects | Risk-ranked attack trees |
| **Attack Trees** | Schneier | Root goal → sub-goals | Red Team, threat intel | Visual attack paths |
| **VAST** | ThreatModeler | Agile/scalable | DevOps, CI/CD | Automated models |
| **Trike** | Open source | Risk-based, formal | Audit, compliance | Requirement traceability |

---

## STRIDE — Microsoft's Classification

| Threat | Violates | Description | Example |
|--------|----------|-------------|---------|
| **S**poofing | Authentication | Pretending to be someone else | Stolen JWT, ARP poisoning |
| **T**ampering | Integrity | Unauthorized data modification | SQLi, parameter pollution |
| **R**epudiation | Non-repudiation | Denying an action occurred | Missing audit logs, log deletion |
| **I**nformation Disclosure | Confidentiality | Data exposed to unauthorized | Directory listing, error messages |
| **D**enial of Service | Availability | Service degradation | Resource exhaustion, amplification |
| **E**levation of Privilege | Authorization | Gain higher permissions | CVE-2021-4034 (PwnKit), token theft |

### STRIDE Application Template

**Component:** `API Gateway / User Service / Database` *(replace with the target component under review)*

| Threat | Scenario | Likelihood | Impact | Mitigation | Detection |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Spoofing** | Attacker uses stolen API key | High | High | mTLS, short-lived tokens, IP allowlist | WAF anomaly, auth failure spike |
| **Tampering** | Modify request payload in transit | Medium | High | Request signing, HMAC, TLS 1.3 | IDS signature, integrity check fail |
| **Repudiation** | Admin denies config change | Low | Medium | Immutable audit log, signed logs | SIEM alert on log gap |
| **Info Disclosure** | Debug endpoint leaks stack trace | Medium | Medium | Disable debug in prod, generic errors | DAST scan, error rate monitor |
| **DoS** | API flood exhausts worker pool | High | High | Rate limit, circuit breaker, auto-scale | Prometheus `http_requests_total` spike |
| **EoP** | Regular user accesses admin endpoint | Medium | Critical | RBAC, ABAC, zero trust | Failed authz spike, privilege use alert |

<details>
<summary>Copyable Raw Markdown Template</summary>

```markdown
## Component: [API Gateway / User Service / Database]

| Threat          | Scenario                             | Likelihood | Impact   | Mitigation                              | Detection                              |
| --------------- | ------------------------------------ | ---------- | -------- | --------------------------------------- | -------------------------------------- |
| Spoofing        | Attacker uses stolen API key         | High       | High     | mTLS, short-lived tokens, IP allowlist  | WAF anomaly, auth failure spike        |
| Tampering       | Modify request payload in transit    | Medium     | High     | Request signing, HMAC, TLS 1.3          | IDS signature, integrity check fail    |
| Repudiation     | Admin denies config change           | Low        | Medium   | Immutable audit log, signed logs        | SIEM alert on log gap                  |
| Info Disclosure | Debug endpoint leaks stack trace     | Medium     | Medium   | Disable debug in prod, generic errors   | DAST scan, error rate monitor          |
| DoS             | API flood exhausts worker pool       | High       | High     | Rate limit, circuit breaker, auto-scale | Prometheus: http_requests_total spike  |
| EoP             | Regular user accesses admin endpoint | Medium     | Critical | RBAC, ABAC, zero trust                  | Failed authz spike, privilege alert    |
```

</details>

---

## PASTA — Process for Attack Simulation and Threat Analysis

**7 Stages** (Risk-centric, attacker perspective):

```
Stage 1: Define Objectives          → Business context, compliance, assets
Stage 2: Technical Scope            → Architecture, data flows, trust boundaries
Stage 3: Application Decomposition  → Components, entry points, privileges
Stage 4: Threat Analysis            → STRIDE + ATT&CK mapping per component
Stage 5: Vulnerability Analysis     → Map threats to known vulns (CVE, CWE)
Stage 6: Attack Modeling            → Build attack trees, simulate paths
Stage 7: Risk & Impact Analysis     → Score (CVSS + business impact), prioritize
```

### PASTA Stage 4 Example: Threat Analysis with ATT&CK

| Component | STRIDE | ATT&CK Technique | Threat Scenario |
|-----------|--------|------------------|-----------------|
| Web App | Tampering | T1190 (Exploit Public-Facing App) | SQLi → RCE → DB access |
| API Gateway | Spoofing | T1606 (Forge Web Credentials) | JWT algorithm confusion |
| Database | Info Disclosure | T1213 (Data from Information Repositories) | Misconfigured backup bucket |
| CI/CD | EoP | T1195.001 (Compromise Software Dependencies) | Malicious npm package |

---

## Attack Trees — Visualizing Attack Paths

### Structure
```
Root Goal: Steal Customer PII
├── Path A: Direct Database Access
│   ├── Exploit SQLi in Web App (T1190)
│   ├── Escalate to DB Admin (T1068)
│   └── Exfiltrate via DNS (T1041)
├── Path B: Compromise Admin Workstation
│   ├── Phishing → Initial Access (T1566)
│   ├── Credential Dumping (T1003)
│   ├── Lateral Movement to DB (T1021)
│   └── Exfiltrate via HTTPS (T1041)
└── Path C: Supply Chain Attack
    ├── Inject malicious dependency (T1195.001)
    ├── Build pipeline executes payload (T1127)
    └── Access production DB via backdoor
```

### Quantitative Attack Trees
Assign **probability** and **cost** to each leaf node:
- **Path A**: P=0.15 × Cost=$50K → **Expected Loss = $7,500**
- **Path B**: P=0.35 × Cost=$120K → **Expected Loss = $42,000**
- **Path C**: P=0.05 × Cost=$500K → **Expected Loss = $25,000**

**Priority**: Path B (highest expected loss) → invest in phishing resistance + EDR

---

## Integration into SDLC

### For Developers (Shift Left)
```yaml
# .github/workflows/threat-model.yml
name: Threat Model Review
on:
  pull_request:
    paths:
      - '**/architecture/**'
      - '**/api/**'
      - '**/infra/**'
jobs:
  threat-model:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run OWASP Threat Dragon
        uses: owasp/threat-dragon-action@v1
        with:
          model-file: threat-model.json
      - name: Check for unmitigated HIGH threats
        run: |
          python scripts/check_threats.py --threshold HIGH
```

### For Red Team (Adversary Emulation)
```bash
# Generate Atomic Red Team tests from threat model
python scripts/stride_to_atomic.py \
  --model threat-model.json \
  --output atomic-tests/ \
  --tags T1190,T1068,T1003,T1021

# Execute emulation plan
atomic-red-team invoke -t T1190 -t T1068 -t T1003 -t T1021
```

### For Blue Team (Detection Engineering)
```yaml
# Detection coverage map from threat model
detection_coverage:
  T1190:  # Exploit Public-Facing App
    - rule: "WAF SQLi detection"
      status: "deployed"
      mitre_id: "T1190"
    - rule: "App error rate anomaly"
      status: "tuning"
  T1003:  # Credential Dumping
    - rule: "LSASS access via procdump"
      status: "deployed"
    - rule: "Suspicious rundll32 with comsvcs.dll"
      status: "deployed"
  T1021:  # Remote Services
    - rule: "Pass-the-Hash detection"
      status: "gap"
      action: "Enable Windows Event 4624 type 3 + NTLM"
```

---

## Practical Lab: Threat Model a Microservice

### Target Architecture
```
[Client] → [API Gateway] → [User Service] → [PostgreSQL]
                ↓
           [Auth Service] → [Redis Cache]
                ↓
           [Audit Log] → [SIEM]
```

### Lab Steps

#### 1. Draw Data Flow Diagram (DFD)
```mermaid
flowchart LR
    Client -->|HTTPS/TLS| Gateway
    Gateway -->|mTLS| UserSvc
    Gateway -->|mTLS| AuthSvc
    UserSvc -->|TLS| Postgres
    AuthSvc -->|TLS| Redis
    UserSvc -->|Syslog| AuditLog
    AuthSvc -->|Syslog| AuditLog
    AuditLog -->|HTTPS| SIEM
```

#### 2. Apply STRIDE per Component

| Trust Boundary | Component | S | T | R | I | D | E |
|----------------|-----------|---|---|---|---|---|---|
| Internet → DMZ | API Gateway | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| DMZ → App | User Service | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| DMZ → App | Auth Service | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| App → Data | PostgreSQL |   | ✓ | ✓ | ✓ |   | ✓ |
| App → Cache | Redis |   | ✓ | ✓ | ✓ |   |   |
| App → Logs | Audit Log |   |   | ✓ |   |   |   |

#### 3. Build Attack Tree for "Steal User PII"
```mermaid
graph TD
    Goal[Steal User PII] --> A[SQLi in User Service]
    Goal --> B[Compromise Auth Service]
    Goal --> C[Access PostgreSQL Directly]
    Goal --> D[Intercept Gateway Traffic]
    
    A --> A1[Bypass WAF]
    A --> A2[Extract via UNION]
    B --> B1[JWT Algorithm Confusion]
    B --> B2[Token Replay]
    C --> C1[Credential Theft]
    C --> C2[Network Pivot]
    D --> D1[MITM TLS]
    D --> D2[Log Leakage]
```

#### 4. Map Mitigations & Detections

| Leaf Node | Mitigation | Detection | Residual Risk |
|-----------|------------|-----------|---------------|
| A1: Bypass WAF | ModSecurity CRS 3.3 + custom rules | WAF block rate anomaly | Low |
| A2: UNION extract | Parameterized queries, ORM only | DB error rate + row count spike | Very Low |
| B1: JWT confusion | RS256 only, no `alg: none` | Auth service: invalid alg attempts | Low |
| C1: Credential theft | Vault dynamic creds, no static | Vault audit: unusual lease patterns | Medium |
| D1: MITM TLS | mTLS everywhere, cert pinning | Cert transparency logs, CT monitor | Very Low |

---

## Tooling for Threat Modeling

| Tool | Type | Best For | Integration |
|------|------|----------|-------------|
| **OWASP Threat Dragon** | Free, web/desktop | Visual DFD + STRIDE | GitHub, GitLab, JSON export |
| **Microsoft Threat Modeling Tool** | Free, Windows | STRIDE, SDL integration | Azure DevOps |
| **IriusRisk** | Commercial | Enterprise, compliance, CI/CD | Jira, GitHub, Jenkins |
| **ThreatModeler** | Commercial | VAST, automation, scaling | API, CI/CD, Confluence |
| **securiCAD** | Commercial | Simulation, attack paths | Cloud APIs, Kubernetes |
| **pytm** | Code-first (Python) | DevOps, as-code | GitHub Actions, GitLab CI |

---

## Purple Team Exercise: Threat Model Walkthrough

### Format (2 hours)
1. **30 min**: Red Team presents attack paths from threat model
2. **30 min**: Blue Team maps detections to each path
3. **30 min**: Joint gap analysis — "What can't we detect?"
4. **30 min**: Create action items — detection rules, config changes, new telemetry

### Output: Detection Coverage Matrix

| ATT&CK Technique | Threat Model Path | Current Detection | Gap | Action |
|------------------|-------------------|-------------------|-----|--------|
| T1190 | Path A | WAF + App logs | Tuning needed | Add ML-based anomaly |
| T1003 | Path B | EDR + Sysmon | Covered | — |
| T1021 | Path B | Network logs only | No host auth logs | Enable 4624/4625 + NTLM |
| T1041 | Path A/B | Proxy logs | No DNS exfil | Enable DNS query logging |

---

## Summary

| Methodology | When to Use | Team Alignment |
|-------------|-------------|----------------|
| **STRIDE** | Feature design, code review | Dev + Blue (detection mapping) |
| **PASTA** | Architecture review, compliance | Arch + Red (attack sim) + Blue (risk) |
| **Attack Trees** | Red Team planning, crown jewel analysis | Red (paths) + Purple (quantify) |
| **VAST** | Continuous, DevOps, microservices | Dev + Blue (auto-generated) |

**Next**: [Risk Management →](/cybersecurity/fundamentals/risk-management/) — Quantify and treat the threats you've modeled.