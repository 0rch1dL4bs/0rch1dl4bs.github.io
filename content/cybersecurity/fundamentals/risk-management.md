---
title: "Risk Management — Assessment, Treatment & Frameworks"
linkTitle: "Risk Management"
weight: 30
description: "Cybersecurity risk management: identification, analysis, evaluation, treatment, and monitoring. Frameworks: NIST RMF, ISO 27005, FAIR."
---

Risk management is the **discipline of making informed security decisions** under uncertainty. It transforms technical findings (vulnerabilities, threats) into business decisions (accept, mitigate, transfer, avoid).

---

## Risk Equation

```
Risk = Likelihood × Impact
```

| Factor | Definition | Measurement |
|--------|------------|-------------|
| **Likelihood** | Probability threat exploits vulnerability | Qualitative (Low/Med/High) or Quantitative (0-1, annualized %) |
| **Impact** | Consequence if risk materializes | CIA loss, financial, regulatory, reputational |
| **Risk** | Combined exposure | Risk matrix, FAIR distribution, risk register |

---

## Risk Management Lifecycle (NIST SP 800-37 RMF)

```
┌─────────────────────────────────────────────────────────────────┐
│                    CONTINUOUS MONITORING                        │
└─────────────────────────────────────────────────────────────────┘
                              ↑
    ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐
    │ PREPARE │→ │CATEGORIZE│→ │ SELECT │→ │IMPLEMENT│→ │ ASSESS │
    └─────────┘  └─────────┘  └─────────┘  └─────────┘  └─────────┘
       │           │           │           │           │
       ▼           ▼           ▼           ▼           ▼
   Org context  System     Control    Deploy      Test/verify
   Risk frame   impact     baseline   controls    effectiveness
                level      (NIST 800-53)           (STIG, scan)
                              │
                              ▼
                       ┌─────────┐
                       │AUTHORIZE│ → Risk acceptance by AO
                       └─────────┘
```

---

## Frameworks Comparison

| Framework | Approach | Quantification | Best For |
|-----------|----------|----------------|----------|
| **NIST RMF** | Process-oriented | Qualitative + semi-quant | US Gov, contractors, enterprise |
| **ISO 27005** | Asset-based | Qualitative | ISO 27001 ISMS, international |
| **FAIR** | Quantitative | Monte Carlo, distributions | Board reporting, cyber insurance |
| **OCTAVE** | Operational | Qualitative | Self-directed, org culture focus |
| **COSO ERM** | Enterprise | Mixed | Integrated GRC, SOX compliance |

### FAIR (Factor Analysis of Information Risk) — Quantitative Standard

```
Loss Event Frequency (LEF)          Probable Loss Magnitude (PLM)
├── Threat Event Frequency (TEF)    ├── Primary Loss
│   ├── Contact Frequency           │   ├── Productivity
│   ├── Action Probability          │   ├── Response
│   └── Vulnerability               │   ├── Replacement
│       ├── Threat Capability       │   ├── Competitive Advantage
│       ├── Resistance Strength     │   ├── Fines/Judgments
│       └── Difficulty              │   └── Reputation
└── Secondary Loss
    ├── Stakeholder Reaction
    └── Secondary Risk
```

**Output**: Loss Exceedance Curve — "There's a 10% chance of losing >$2M/year"

---

## Risk Assessment Process

### 1. Asset Identification
```bash
# Automated asset discovery
# Cloud: AWS Config, Azure Resource Graph, GCP Asset Inventory
# On-prem: Nmap, Masscan, runZero, Lansweeper
# Containers: Trivy, Grype, Syft (SBOM)
# Code: GitHub Dependabot, GitLab SAST, Semgrep
```

### 2. Threat Identification
| Source | Examples |
|--------|----------|
| **MITRE ATT&CK** | TTPs relevant to your environment |
| **Threat Intel** | Industry ISAC, vendor reports, CISA KEV |
| **Internal** | Incident history, red team findings, pen test reports |
| **Adversary Profiles** | APT28, FIN7, Lazarus, ransomware groups |

### 3. Vulnerability Identification
```bash
# Vulnerability scanning pipeline
# Infrastructure
nessus -q -T html -x results.nessus target-network
openvas -T html -x results.html target-network

# Containers
trivy image --severity HIGH,CRITICAL myapp:latest
grype myapp:latest -o json

# Code/Dependencies
semgrep --config=auto --json=semgrep.json .
dependabot alerts (GitHub/GitLab)
```

### 4. Risk Analysis (Qualitative Matrix)

| Likelihood \ Impact | Negligible (1) | Minor (2) | Moderate (3) | Major (4) | Severe (5) |
|---------------------|----------------|-----------|--------------|-----------|------------|
| **Rare (1)** | Low | Low | Low | Medium | Medium |
| **Unlikely (2)** | Low | Low | Medium | Medium | High |
| **Possible (3)** | Low | Medium | Medium | High | High |
| **Likely (4)** | Low | Medium | High | High | Critical |
| **Almost Certain (5)** | Medium | Medium | High | Critical | Critical |

### 5. Risk Treatment Options

| Strategy | When | Example |
|----------|------|---------|
| **Mitigate** | Cost < Risk | Patch, config hardening, WAF, MFA |
| **Transfer** | Residual risk high | Cyber insurance, managed SOC, cloud shared responsibility |
| **Accept** | Cost > Risk, low impact | Legacy system EOL, documented exception |
| **Avoid** | Risk unacceptable | Decommission service, don't process PCI data |

### 6. Risk Register Template

| ID | Asset | Threat | Vuln | Likelihood | Impact | Risk | Treatment | Owner | Status | Review Date |
|----|-------|--------|------|------------|--------|------|-----------|-------|--------|-------------|
| R-001 | Customer DB | SQLi (T1190) | CWE-89 | Likely (4) | Severe (5) | **Critical** | Mitigate: WAF + param queries + code review | AppSec Lead | In Progress | 2024-03-15 |
| R-002 | Admin SSH | Brute force (T1110) | Weak passwords | Possible (3) | Major (4) | **High** | Mitigate: Key-only, fail2ban, PAM | Infra Lead | Done | 2024-06-01 |
| R-003 | Legacy FTP | Data theft | Plaintext, anon | Likely (4) | Moderate (3) | **High** | Avoid: Decommission, migrate to SFTP | Infra Lead | Accepted (temp) | 2024-01-31 |

---

## Red/Blue/Purple Risk Perspectives

| Activity | Red Team Input | Blue Team Input | Purple Team Synthesis |
|----------|----------------|-----------------|----------------------|
| **Likelihood** | Exploitability, weaponization, campaign frequency | Detection coverage, control effectiveness | Adjusted likelihood = Base × (1 - Detection_Efficacy) |
| **Impact** | Data value, access level, pivot potential | Blast radius, containment time, recovery cost | Business impact + technical impact |
| **Treatment** | "This bypasses your WAF" | "We see this in logs but no alert" | "Add detection rule X, tune WAF rule Y" |
| **Validation** | Re-test after fix | Verify alert fires | Joint tabletop + emulation |

---

## Practical Lab: Risk Assessment Workshop

### Scenario
E-commerce platform with:
- Public web app (React + Node.js API)
- PostgreSQL (customer PII, orders)
- Redis (sessions, cart)
- AWS EKS + RDS + ElastiCache
- CI/CD: GitHub Actions → ArgoCD

### Step 1: Asset Inventory (Automated)
```bash
# Cloud assets
aws resourcegroupstaggingapi get-resources --tag-filters Key=Environment,Values=prod > assets.json

# Container images
kubectl get images -A -o json | jq -r '.items[].image' | sort -u

# Dependencies
cd api && npm audit --json > npm-audit.json
cd frontend && npm audit --json > fe-audit.json
```

### Step 2: Threat Modeling (STRIDE on API)
| Component | Spoofing | Tampering | Repudiation | Info Disc | DoS | EoP |
|-----------|----------|-----------|-------------|-----------|-----|-----|
| `/api/orders` | JWT theft | Param injection | No audit log | Debug endpoint | No rate limit | IDOR |
| `/api/users` | Session fixation | Mass assignment | Log sanitization | PII in logs | Large payload | Admin bypass |

### Step 3: Vulnerability Mapping
```bash
# SAST
semgrep --config=p/owasp-top-ten --config=p/secrets --json=semgrep.json api/

# DAST (staging)
docker run -t owasp/zap2docker-stable zap-api-scan.py -t https://staging.api.example.com/openapi.json

# Container
trivy fs --severity HIGH,CRITICAL --format json api/ > trivy-api.json
```

### Step 4: Risk Scoring (FAIR-lite)

| Risk | TEF (annual) | Vuln % | LEF | Primary Loss | Secondary Loss | Risk ($/yr) |
|------|--------------|--------|-----|--------------|----------------|-------------|
| SQLi on /orders | 10,000 scans | 5% (WAF bypass) | 500 | $50K (response) | $200K (reputation) | $125K |
| JWT alg confusion | 1,000 attempts | 10% (old lib) | 100 | $10K | $50K | $6K |
| IDOR on /users | 500 auth users | 20% (broken authz) | 100 | $5K | $20K | $2.5K |
| No rate limit | 100 attackers | 80% (trivial) | 80 | $20K (downtime) | $100K (SLA breach) | $96K |

### Step 5: Treatment Plan

| Risk | Treatment | Controls | Cost | Residual Risk | Owner | Due |
|------|-----------|----------|------|---------------|-------|-----|
| SQLi | Mitigate | WAF managed rules + param queries + SAST gate | $15K/yr | Low | AppSec | Sprint 3 |
| JWT | Mitigate | Upgrade lib, enforce RS256, key rotation | $5K | Very Low | Backend | Sprint 2 |
| IDOR | Mitigate | ABAC middleware, integration tests | $8K | Low | Backend | Sprint 3 |
| Rate limit | Mitigate | API Gateway quota + Redis sliding window | $3K | Low | Platform | Sprint 1 |

### Step 6: Continuous Monitoring
```promql
# Risk indicators in Prometheus/Grafana
# SQLi attempts
rate(waf_blocked_total{rule=~"sql.*"}[5m]) > 10

# Auth anomalies
increase(auth_failures_total[1h]) > 100

# Rate limit hits
rate(api_gateway_429_total[5m]) > 50

# Container vulns
trivy_critical_vulns > 0
```

---

## Risk Communication to Leadership

### Executive Risk Dashboard
```
┌─────────────────────────────────────────────────────────────┐
│                    CYBER RISK POSTURE                       │
├─────────────────────────────────────────────────────────────┤
│  Critical:  2  │  High:  5  │  Medium: 12  │  Low:  8       │
├─────────────────────────────────────────────────────────────┤
│  Top 3 Risks by Expected Annual Loss:                       │
│  1. Ransomware via RDP        → $420K/yr  (Mitigating)      │
│  2. SQLi on Payment API       → $125K/yr  (In Progress)     │
│  3. Supply Chain (npm)        → $89K/yr   (Accepted)        │
├─────────────────────────────────────────────────────────────┤
│  Risk Appetite: Medium  │  Insurance: $5M  │  Coverage: 85%  │
└─────────────────────────────────────────────────────────────┘
```

---

## Next Steps

- **[Security Architecture →](/cybersecurity/fundamentals/architecture/)** — Design controls that reduce risk
- **[Cryptography →](/cybersecurity/fundamentals/cryptography/)** — Technical controls for CIA
- **[Red Team Tools →](/cybersecurity/red-team/tools/)** — Validate risk via emulation
- **[Blue Team Tools →](/cybersecurity/blue-team/tools/)** — Monitor and detect risk materialization