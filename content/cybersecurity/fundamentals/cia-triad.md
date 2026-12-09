---
title: "CIA Triad — Foundation of Information Security"
linkTitle: "CIA Triad"
weight: 10
description: "Deep dive into the CIA triad: definitions, real-world examples, controls, and how each principle maps to Red/Blue/Purple team activities."
---

The **CIA Triad** (Confidentiality, Integrity, Availability) is the universal model for evaluating and implementing security controls. Every security decision — from firewall rules to encryption choices — maps back to these three pillars.

---

## 1. Confidentiality

> **Definition**: Ensuring that information is accessible only to those authorized to have access.

### Key Concepts
| Concept | Description | Example Controls |
|---------|-------------|------------------|
| **Encryption** | Transform data to unreadable format without key | AES-256, TLS 1.3, LUKS, BitLocker |
| **Access Control** | Enforce *who* can read *what* | RBAC, ABAC, ACLs, Zero Trust |
| **Classification** | Label data sensitivity | Public, Internal, Confidential, Restricted |
| **Data Loss Prevention** | Monitor/block unauthorized exfil | DLP agents, CASB, network DLP |

### Real-World Scenarios
- **Data at rest**: Encrypt databases, backups, laptops (LUKS/Veracrypt)
- **Data in transit**: Enforce TLS 1.2+ everywhere, HSTS, certificate pinning
- **Data in use**: Confidential computing (AMD SEV, Intel SGX, AWS Nitro)

### Red Team Perspective
- **Target**: Steal sensitive data (PII, IP, credentials)
- **Techniques**: T1005 (Data from Local System), T1041 (Exfiltration Over C2), T1567 (Exfiltration Over Web Service)
- **Bypass**: Find misconfigured S3 buckets, weak encryption, exposed APIs

### Blue Team Perspective
- **Detect**: DLP alerts, unusual data transfers, unauthorized access attempts
- **Controls**: Encryption enforcement, data classification, access reviews, DLP policies
- **Monitor**: CloudTrail/GuardDuty, SIEM data exfiltration rules

---

## 2. Integrity

> **Definition**: Maintaining the accuracy, completeness, and trustworthiness of data over its entire lifecycle.

### Key Concepts
| Concept | Description | Example Controls |
|---------|-------------|------------------|
| **Hashing** | Verify data hasn't changed | SHA-256, BLAKE3, HMAC |
| **Digital Signatures** | Prove authenticity + integrity | RSA/ECDSA, code signing, Git commits |
| **Version Control** | Track changes, enable rollback | Git, SVN, immutable infrastructure |
| **Immutable Logs** | Tamper-evident audit trails | WORM storage, blockchain, syslog-ng + sign |

### Real-World Scenarios
- **Software supply chain**: Signed commits, SBOM, SLSA provenance, cosign/keyless signing
- **Configuration drift**: IaC (Terraform/Ansible) + drift detection (driftctl, tfsec)
- **Database integrity**: Constraints, triggers, audit logs, WAL shipping

### Red Team Perspective
- **Target**: Modify data, inject code, bypass controls
- **Techniques**: T1565 (Data Manipulation), T1036 (Masquerading), T1195 (Supply Chain Compromise)
- **Examples**: Web shell upload, database tampering, binary patching, Git history rewrite

### Blue Team Perspective
- **Detect**: File integrity monitoring (FIM), unsigned code execution, config drift
- **Controls**: FIM (AIDE, Tripwire, Wazuh), code signing enforcement, Git signed commits
- **Monitor**: Inotify/auditd alerts, SBOM verification, container image signing (cosign/notary)

---

## 3. Availability

> **Definition**: Ensuring timely and reliable access to information and systems by authorized users.

### Key Concepts
| Concept | Description | Example Controls |
|---------|-------------|------------------|
| **Redundancy** | Eliminate single points of failure | Multi-AZ, clustering, load balancers |
| **Resilience** | Graceful degradation under stress | Circuit breakers, bulkheads, retries |
| **Backup/Recovery** | Restore after disruption | 3-2-1 rule, RTO/RPO, immutable backups |
| **DDoS Protection** | Absorb volumetric attacks | WAF, CDN, rate limiting, scrubbing centers |

### Real-World Scenarios
- **Ransomware**: Offline/immutable backups, air-gapped recovery, tested restore drills
- **Cloud outages**: Multi-region active-active, chaos engineering (Gremlin, Chaos Mesh)
- **Capacity exhaustion**: Auto-scaling, quotas, resource limits (cgroups, K8s requests/limits)

### Red Team Perspective
- **Target**: Disrupt services, deny access, extort via downtime
- **Techniques**: T1498 (Network DoS), T1499 (Endpoint DoS), T1490 (Inhibit System Recovery)
- **Examples**: Ransomware, volumetric DDoS, resource exhaustion (fork bomb, log filling)

### Blue Team Perspective
- **Detect**: Availability anomalies, resource exhaustion, backup failures
- **Controls**: HA architecture, tested DR plans, immutable backups, DDoS mitigation
- **Monitor**: Uptime checks (Prometheus/Blackbox), backup job status, capacity alerts

---

## CIA Mapping to Team Activities

| Activity | Red Team (Attack) | Blue Team (Defend) | Purple Team (Collaborate) |
|----------|-------------------|---------------------|---------------------------|
| **Recon** | Find sensitive data locations | Data discovery/classification | Joint data mapping exercise |
| **Initial Access** | Phishing, exploit public apps | Email security, WAF, patching | Phishing simulation + detection tuning |
| **Lateral Movement** | Pass-the-hash, RDP, SSH keys | Network segmentation, PAM, MFA | Adversary emulation (Atomic Red Team) |
| **Data Exfil** | Encrypt, compress, exfil | DLP, egress filtering, UEBA | Simulated exfil + detection validation |
| **Persistence** | Scheduled tasks, services, WMI | AppLocker, SRUM, autoruns review | Persistence technique detection coverage |
| **Impact** | Ransomware, wiper, DoS | Immutable backups, DR testing | Tabletop exercise + recovery drill |

---

## Practical Lab: CIA in Action

### Scenario
A web application handles customer PII and payment data. Apply CIA controls.

### Lab Steps

#### 1. Confidentiality Implementation
```bash
# Encrypt database at rest (PostgreSQL + LUKS)
sudo cryptsetup luksFormat /dev/nvme0n1p2
sudo cryptsetup open /dev/nvme0n1p2 pgdata
sudo mkfs.ext4 /dev/mapper/pgdata
# Mount at /var/lib/postgresql

# Enforce TLS for all connections
# postgresql.conf:
ssl = on
ssl_cert_file = '/etc/ssl/certs/server.crt'
ssl_key_file = '/etc/ssl/private/server.key'
```

#### 2. Integrity Implementation
```bash
# Enable row-level security + audit triggers
CREATE POLICY pii_access ON customers
  USING (current_user = 'app_user' AND client_addr = '10.0.1.0/24');

# File integrity monitoring with AIDE
sudo apt install aide
sudo aideinit
sudo cp /var/lib/aide/aide.db.new /var/lib/aide/aide.db
# Daily cron: aide --check
```

#### 3. Availability Implementation
```bash
# PostgreSQL streaming replication (HA)
# Primary: postgresql.conf
wal_level = replica
max_wal_senders = 10
hot_standby = on

# Replica: recovery.signal + primary_conninfo
# Auto-failover: Patroni + etcd/Consul

# Backup: pgBackRest with S3 + immutability
# pgbackrest.conf:
[global]
repo1-type=s3
repo1-s3-bucket=pg-backups
repo1-s3-region=us-east-1
repo1-retention-full=30
```

### Validation Checklist
- [ ] Data encrypted at rest (verify `lsblk -f` shows crypto_LUKS)
- [ ] TLS enforced (test with `openssl s_client -connect db:5432 -starttls postgres`)
- [ ] FIM alerts on config change (modify `/etc/postgresql/16/main/postgresql.conf`, check aide)
- [ ] Replica promotes on primary failure (kill primary, verify Patroni failover)
- [ ] Backup restores successfully (quarterly restore test to staging)

---

## Summary Table

| Pillar | Core Question | Primary Controls | Red Team Goal | Blue Team Goal |
|--------|---------------|------------------|---------------|----------------|
| **Confidentiality** | Who can read? | Encryption, ACLs, DLP | Steal data | Prevent unauthorized access |
| **Integrity** | Can we trust it? | Hashing, signatures, FIM, Git | Modify/inject | Detect unauthorized changes |
| **Availability** | Is it up? | HA, backups, DDoS protection | Disrupt/destroy | Ensure continuity & recovery |

---

## Next Steps

- **[Threat Modeling →](/cybersecurity/fundamentals/threat-modeling/)** — Apply CIA to system design
- **[Risk Management →](/cybersecurity/fundamentals/risk-management/)** — Quantify CIA impact
- **[Red Team Tools →](/cybersecurity/red-team/tools/)** — Offensive tooling mapped to CIA
- **[Blue Team Tools →](/cybersecurity/blue-team/tools/)** — Defensive tooling mapped to CIA