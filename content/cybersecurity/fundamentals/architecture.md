---
title: "Security Architecture — Zero Trust & Defense in Depth"
linkTitle: "Security Architecture"
weight: 40
description: "Security architecture patterns: Zero Trust, Defense in Depth, Secure by Design, reference architectures for cloud, hybrid, and on-premises."
---

Security architecture translates risk decisions into **enforceable structural controls**. It defines *where* controls live, *how* they interact, and *what* assumptions they make.

---

## Core Principles

| Principle | Definition | Implementation |
|-----------|------------|----------------|
| **Defense in Depth** | Layered controls; no single point of failure | Perimeter → Network → Host → Application → Data |
| **Zero Trust** | Never trust, always verify | Identity-centric, micro-segmentation, least privilege |
| **Least Privilege** | Minimum access necessary | JIT access, RBAC/ABAC, service accounts scoped |
| **Assume Breach** | Design for compromise | Detection, containment, recovery built-in |
| **Secure by Design** | Security in requirements, not afterthought | Threat modeling in design, secure defaults, safe libraries |

---

## Reference Architecture: Zero Trust (NIST 800-207)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           POLICY DECISION POINT (PDP)                       │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐       │
│  │  Identity   │  │  Device     │  │  Context    │  │  Policy     │       │
│  │  Provider   │  │  Trust      │  │  Signals    │  │  Engine     │       │
│  │  (IdP)      │  │  (MDM/EDR)  │  │  (Geo,Time, │  │  (OPA/Cedar)│       │
│  └─────────────┘  └─────────────┘  │   Risk)     │  └─────────────┘       │
│                                     └─────────────┘                        │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    ▼               ▼               ▼
            ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
            │  POLICY     │ │  POLICY     │ │  POLICY     │
            │  ENFORCEMENT│ │  ENFORCEMENT│ │  ENFORCEMENT│
            │  POINT (PEP)│ │  POINT (PEP)│ │  POINT (PEP)│
            │             │ │             │ │             │
            │  Gateway    │ │  Service    │ │  Data       │
            │  (Ingress)  │ │  Mesh (mTLS)│ │  (Encryption)│
            └─────────────┘ └─────────────┘ └─────────────┘
                    │               │               │
                    ▼               ▼               ▼
            ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
            │  External   │ │  Workloads  │ │  Databases  │
            │  Users/Apps │ │  (K8s/VM)   │ │  (RDS/NoSQL)│
            └─────────────┘ └─────────────┘ └─────────────┘
```

### Zero Trust Components

| Component | Technology Options | Function |
|-----------|-------------------|----------|
| **Identity Provider** | Entra ID, Okta, Keycloak, Dex | AuthN, SSO, MFA, Conditional Access |
| **Device Trust** | Jamf, Intune, Fleet, Kolide | Posture assessment, compliance |
| **Policy Engine** | OPA, Cedar, AuthZEN | Fine-grained authorization decisions |
| **Gateway/PEP** | Cloudflare Access, Pomerium, oauth2-proxy, Ziti | Enforce policy at network edge |
| **Service Mesh** | Istio, Linkerd, Cilium, Consul Connect | mTLS, L7 policies, observability |
| **Data Protection** | Vault, SealedSecrets, AWS KMS, HashiCorp Transit | Encryption, tokenization, key management |

---

## Defense in Depth Layers

```
┌─────────────────────────────────────────────────────────────────┐
│  PERIMETER          │  WAF, DDoS, DNSSEC, CAA, BGP RPKI        │
├─────────────────────────────────────────────────────────────────┤
│  NETWORK            │  Segmentation, FW, IDS/IPS, NDR, ZTNA    │
├─────────────────────────────────────────────────────────────────┤
│  ENDPOINT           │  EDR, XDR, App Control, Disk Encrypt     │
├─────────────────────────────────────────────────────────────────┤
│  APPLICATION        │  SAST/DAST/IAST, WAF, RASP, SCA, SBOM    │
├─────────────────────────────────────────────────────────────────┤
│  DATA               │  Classification, DLP, Encryption, Token   │
├─────────────────────────────────────────────────────────────────┤
│  IDENTITY           │  MFA, PAM, JIT, CIEM, Entitlements       │
├─────────────────────────────────────────────────────────────────┤
│  OPERATIONS         │  SIEM, SOAR, IR, Hunt, Vuln Mgmt, Patch  │
└─────────────────────────────────────────────────────────────────┘
```

### Layer Mapping to MITRE ATT&CK

| Layer | Techniques Mitigated | Example Controls |
|-------|---------------------|------------------|
| **Perimeter** | T1190, T1566, T1583 | WAF, DMARC, DNS filtering, threat intel feeds |
| **Network** | T1021, T1040, T1599 | Micro-segmentation, NDR (Zeek/Suricata), TLS inspection |
| **Endpoint** | T1059, T1003, T1562 | EDR, AppLocker, WDAC, kernel callback monitoring |
| **Application** | T1190, T1068, T1505 | SAST in CI, RASP, WAF, dependency scanning |
| **Data** | T1005, T1041, T1567 | DLP, encryption at rest/in transit, tokenization |
| **Identity** | T1078, T1556, T1110 | MFA, PAM, CIEM, identity threat detection (ITDR) |
| **Operations** | All (detection) | SIEM, UEBA, SOAR, threat hunting, purple teaming |

---

## Cloud Security Architecture (AWS/Azure/GCP)

### AWS Well-Architected Security Pillar
```
┌────────────────────────────────────────────────────────────┐
│                    AWS ORGANIZATIONS                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │  Security   │  │  Log Archive│  │  Shared     │         │
│  │  Tooling    │  │  Account    │  │  Services   │         │
│  │  (GuardDuty,│  │  (CloudTrail,│  │  (Transit   │         │
│  │   Security   │  │   Config,   │  │   Gateway,  │         │
│  │   Hub)       │  │   S3)       │  │   RAM)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└────────────────────────────────────────────────────────────┘
         │               │               │
         ▼               ▼               ▼
┌────────────────────────────────────────────────────────────┐
│                      WORKLOAD ACCOUNTS                      │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐        │
│  │ Prod    │  │ Staging │  │ Dev     │  │ Mgmt    │        │
│  │ (SCPs)  │  │ (SCPs)  │  │ (SCPs)  │  │ (Bastion│        │
│  └─────────┘  └─────────┘  └─────────┘  └─────────┘        │
└────────────────────────────────────────────────────────────┘
```

### Key Controls by Layer

| Layer | AWS | Azure | GCP |
|-------|-----|-------|-----|
| **Identity** | IAM, IAM Identity Center, SCPs | Entra ID, RBAC, PIM | IAM, Identity-Aware Proxy |
| **Network** | VPC, TGW, Network Firewall, GWLB | VNet, Firewall, Private Link | VPC, Firewall, Private Service Connect |
| **Data** | S3 encryption, Macie, KMS, Lake Formation | Storage encryption, Purview, Key Vault | CMEK, DLP, Secret Manager |
| **Detection** | GuardDuty, Security Hub, Detective | Defender for Cloud, Sentinel | Security Command Center, Chronicle |
| **Response** | Systems Manager, EventBridge, Lambda | Automation, Logic Apps, Sentinel | Cloud Functions, Security Command Center |

---

## Secure SDLC Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CI/CD PIPELINE                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  CODE → [SAST] → [SCA] → [SECRETS] → [CONTAINER SCAN] → [POLICY] → DEPLOY  │
│   │        │         │           │                │           │             │
│   ▼        ▼         ▼           ▼                ▼           ▼             │
│  Semgrep  Dependabot  TruffleHog  Trivy/Grype     OPA/Gatekeeper  ArgoCD    │
│  CodeQL   Renovate    GitLeaks    Syft (SBOM)     Kyverno        Flux       │
│  SonarQube Snyk       detect-secrets Cosign sign   Admission      Kustomize  │
│                                                                             │
│  GATE CRITERIA:                                                             │
│  ✓ No CRITICAL/HIGH SAST findings                                           │
│  ✓ No known exploited CVEs (CISA KEV)                                       │
│  ✓ No secrets in code/history                                               │
│  ✓ Container: no CRITICAL vulns, signed, SBOM generated                     │
│  ✓ Policy: no privileged, runAsNonRoot, readOnlyRootFilesystem              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Gate Implementation (GitHub Actions)
```yaml
# .github/workflows/security-gates.yml
jobs:
  sast:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Semgrep
        uses: returntocorp/semgrep-action@v1
        with:
          config: >-
            p/ci
            p/owasp-top-ten
            p/secrets
            p/kubernetes
      - name: Run CodeQL
        uses: github/codeql-action/init@v2
        with:
          languages: javascript,python,go

  sca:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Dependency Review
        uses: actions/dependency-review-action@v3
        with:
          fail-on-severity: high

  container:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build & Scan
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: fs
          severity: CRITICAL,HIGH
          exit-code: 1
      - name: Generate SBOM
        run: syft packages dir:. -o spdx-json=sbom.spdx.json
      - name: Sign Image
        run: cosign sign --yes $IMAGE_URI
```

---

## Architecture Decision Records (ADRs)

### Template
```markdown
# ADR-0042: Adopt Zero Trust Network Access (ZTNA) over VPN

## Status
Accepted

## Context
- VPN provides broad network access; lateral movement risk
- Remote work permanent; need identity-based access
- Compliance requires least-privilege network access

## Decision
Replace VPN with Pomerium + Okta for all remote access.
Enforce device posture (Kolide) + MFA + geo-restrictions.

## Consequences
### Positive
- Eliminates network-level lateral movement
- Continuous authorization (not just at connect)
- Detailed audit logs per request

### Negative
- Migration effort (6 weeks)
- Legacy apps may need sidecar/proxy
- User training required

## Implementation
- Phase 1: New apps only (Pomerium sidecar)
- Phase 2: Legacy apps (Pomerium TCP proxy)
- Phase 3: VPN decommission
```

---

## Practical Lab: Design Secure Architecture

### Scenario
Design architecture for a **healthcare SaaS** processing PHI (HIPAA).

### Requirements
- Multi-tenant, Kubernetes (EKS/GKE)
- PHI encryption at rest + in transit
- Audit logging (7 years immutable)
- RTO 4hr, RPO 1hr
- Zero Trust for all access

### Architecture Deliverables

#### 1. Network Topology
```hcl
# Terraform: VPC with 3 tiers
module "vpc" {
  source = "terraform-aws-modules/vpc/aws"
  
  private_subnets = {
    data    = { az = "a", cidr = "10.0.10.0/24" }
    app     = { az = "a", cidr = "10.0.20.0/24" }
    mgmt    = { az = "a", cidr = "10.0.30.0/24" }
  }
  
  # No public subnets for workloads
  # NAT Gateway only for mgmt tier updates
}
```

#### 2. Zero Trust Access
```yaml
# Pomerium policy (policy.yaml)
policy:
  - name: "api-phis-access"
    from: "https://api.healthcare.example.com"
    to: "http://phis-service:8080"
    allow:
      and:
        - domain: "healthcare.example.com"
        - group: "clinicians"
        - device:
            trust_level: "high"
        - or:
            - cip: "10.0.0.0/8"  # Corporate
            - geo: "US"
```

#### 3. Data Protection
```hcl
# RDS with encryption + IAM auth
resource "aws_db_instance" "phis" {
  engine               = "postgres"
  storage_encrypted    = true
  kms_key_id           = aws_kms_key.phis.arn
  iam_database_authentication_enabled = true
  
  # Automated backups + cross-region copy
  backup_retention_period = 35
  copy_tags_to_snapshot   = true
}
```

#### 4. Immutable Audit Logging
```hcl
# CloudTrail + S3 Object Lock
resource "aws_s3_bucket" "audit" {
  bucket = "healthcare-audit-logs"
  object_lock_enabled = true
  versioning {
    enabled = true
  }
  lifecycle_rule {
    enabled = true
    noncurrent_version_expiration {
      days = 2555  # 7 years
    }
  }
}
```

#### 5. Detection Architecture
```yaml
# Falco rules for K8s runtime security
- rule: "PHI Database Access"
  desc: "Alert on unexpected database connections"
  condition: >
    evt.type=connect and fd.net=172.16.10.0/24 and
    not proc.name in (phis-api, phis-etl, phis-backup)
  output: "Unexpected DB connection from %proc.name by %user"
  priority: CRITICAL
  tags: [hipaa, pci, database]
```

### Validation Checklist
- [ ] No public IPs on workload subnets
- [ ] All data encrypted (verify `aws rds describe-db-instances --query 'DBInstances[*].StorageEncrypted'`)
- [ ] Pomerium enforces MFA + device trust (test from unmanaged device → deny)
- [ ] Audit logs immutable (attempt delete → AccessDenied)
- [ ] Falco alerts on unauthorized DB access (simulate `kubectl run -it --rm --image=postgres psql -h phis-db`)
- [ ] DR test: restore RDS to staging, verify RTO/RPO

---

## Next Steps

- **[Cryptography →](/cybersecurity/fundamentals/cryptography/)** — Technical primitives for architecture
- **[Red Team Tools →](/cybersecurity/red-team/tools/)** — Test architecture assumptions
- **[Blue Team Tools →](/cybersecurity/blue-team/tools/)** — Monitor architecture effectiveness
- **[Purple Team →](/cybersecurity/purple-team/)** — Validate architecture via emulation