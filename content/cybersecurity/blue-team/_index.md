---
title: "Blue Team — Defensive Security Operations"
linkTitle: "Blue Team"
weight: 30
description: "Blue Team methodologies, detection engineering, threat hunting, incident response, and security operations. Covers SOC processes, MITRE ATT&CK defense, and continuous improvement."
---

Blue Teaming is **continuous defensive operations** — monitoring, detecting, investigating, and responding to threats in real time. Unlike Red Team (adversary simulation), Blue Team owns the **production defense** and measures success by **detection coverage, response time, and risk reduction**.

---

## Blue Team vs SOC vs Detection Engineering

| Role | Focus | Metrics |
|------|-------|---------|
| **SOC Analyst (L1/L2/L3)** | Triage, investigation, escalation | MTTA, MTTR, alert volume, false positive rate |
| **Detection Engineer** | Rule development, tuning, coverage | Detection coverage (ATT&CK), rule quality, tuning velocity |
| **Threat Hunter** | Proactive search, hypothesis-driven | Hypotheses tested, findings, new detections created |
| **Incident Responder** | Containment, eradication, recovery | Incident severity, dwell time, recovery time |
| **Security Architect** | Defense design, tool selection | Coverage gaps, risk reduction, cost efficiency |

---

## Core Methodologies

### MITRE ATT&CK Defense (ATT&CK for Defense)
```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    ATT&CK-BASED DEFENSE WORKFLOW                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  1. MAP CONTROLS TO ATT&CK                                                  │
│     ┌───────────────────────────────────────────────────────────────────┐   │
│     │ Technique           │ Control Type    │ Tool/Config    │ Coverage │   │
│     ├─────────────────────┼─────────────────┼────────────────┼──────────┤   │
│     │ T1059.001 PowerShell│ Detect          │ Sysmon+Sigma   │ ✅       │   │
│     │ T1003.001 LSASS     │ Detect+Prevent  │ EDR+PPL+CredG  │ ⚠️       │   │
│     │ T1558.003 Kerberoast│ Detect          │ AD Audit+Sigma │ ✅       │   │
│     │ T1021.004 PassHash  │ Prevent         │ CredG+Restrict │ ✅       │   │
│     │ T1071.001 Web Proto │ Detect          │ Zeek+Suricata  │ ⚠️       │   │
│     └─────────────────────┴─────────────────┴────────────────┴──────────┘   │
│                                                                             │
│  2. PRIORITIZE GAPS (Risk = Likelihood × Impact × Coverage_Gap)             │
│                                                                             │
│  3. BUILD DETECTIONS → TEST (Red/Purple) → DEPLOY → TUNE → MEASURE          │
│                                                                             │
│  4. CONTINUOUS: Threat Intel → New Techniques → Update Coverage             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### NIST CSF / 800-53 / 800-61 Alignment
| NIST CSF Function | Blue Team Activities |
|-------------------|---------------------|
| **Identify** | Asset inventory, risk assessment, supply chain |
| **Protect** | Hardening, identity, awareness, data security |
| **Detect** | Monitoring, hunting, anomalies, continuous |
| **Respond** | IR plan, communications, analysis, mitigation |
| **Recover** | Recovery planning, improvements, communications |

---

## Security Operations Center (SOC) Model

### Tiered Analysis
```
┌────────────────────────────────────────────────────────────────────┐
│                        SOC TIER MODEL                              │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  TIER 1 - TRIAGE (24/7)                                            │
│  ├─ Alert ingestion, enrichment, initial classification            │
│  ├─ False positive suppression, known-good allowlisting            │
│  ├─ Escalation to Tier 2 with context package                      │
│  ├─ Metrics: MTTA < 15 min, FP rate < 5%                           │
│  └─ Tools: SIEM, SOAR, TIP, basic queries                          │
│                                                                    │
│  TIER 2 - INVESTIGATION                                            │
│  ├─ Deep dive: timeline, scope, root cause                         │
│  ├─ Pivot across data sources (endpoint, network, cloud, identity) │
│  ├─ Containment recommendations, evidence preservation             │
│  ├─ Metrics: MTTR < 4 hrs, investigation quality                   │
│  └─ Tools: EDR, NDR, Velociraptor, threat intel, forensics         │
│                                                                    │
│  TIER 3 - THREAT HUNTING / ADVANCED IR                             │
│  ├─ Hypothesis-driven hunting, novel detection development         │
│  ├─ Complex incidents: APT, ransomware, supply chain               │
│  ├─ Malware analysis, memory forensics, attribution                │
│  ├─ Metrics: Hypotheses tested, new detections, dwell time         │
│  └─ Tools: Volatility, IDA/Ghidra, custom tooling, MITRE           │
│                                                                    │
│  TIER 4 - DETECTION ENGINEERING / ARCHITECTURE (Embedded)          │
│  ├─ Rule lifecycle: develop → test → deploy → tune → retire        │
│  ├─ Coverage mapping, detection as code, CI/CD                     │
│  ├─ Tool integration, data onboarding, parser development          │
│  └─ Tools: Sigma, Git, CI/CD, SIEM APIs, detection testing         │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

### Shift-Left: Detection as Code
```yaml
# Detection Engineering Pipeline
# .github/workflows/detection-ci.yml

name: Detection CI
on:
  push:
    paths: ['detections/**/*.yml', 'detections/**/*.yaml']

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install Sigma CLI
        run: pip install sigma-cli[all]
      
      - name: Validate Sigma Syntax
        run: |
          find detections -name "*.yml" -o -name "*.yaml" | xargs -I{} sigma validate {}
      
      - name: Convert to Target SIEM (Splunk/Elastic/Sentinel)
        run: |
          sigma convert -t splunk -f detections/ -o builds/splunk/
          sigma convert -t elastic -f detections/ -o builds/elastic/
          sigma convert -t sentinel -f detections/ -o builds/sentinel/
      
      - name: Unit Tests (with test logs)
        run: |
          sigma test -t splunk -f detections/ --test-logs tests/logs/
      
      - name: Deploy to Staging SIEM (API)
        if: github.ref == 'refs/heads/main'
        run: |
          python deploy_detections.py --env staging --source builds/splunk/
```

---

## Detection Engineering Lifecycle

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      DETECTION ENGINEERING LIFECYCLE                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  IDEATE          DEVELOP          TEST           DEPLOY         MEASURE     │
│  ┌─────────┐    ┌─────────┐      ┌─────────┐     ┌─────────┐   ┌────────┐   │
│  │Threat   │    │Write    │      │Unit     │     │CI/CD    │   │Coverage│   │
│  │Intel    │    │Sigma    │      │Test     │     │Pipeline │   │Map     │   │
│  │Red Team │    │Rule     │      │Logs     │     │→ Staging│   │Gaps    │   │
│  │Hunt     │    │+ Tests  │      │Purple   │     │→ Prod   │   │FP Rate │   │
│  └────┬────┘    └────┬────┘      └────┬────┘     └────┬────┘   └───┬────┘   │
│       │              │                │               │            │        │
│       └──────────────┴────────────────┴───────────────┘            │        │
│                          │                                         │        │
│                          ▼                                         ▼        │
│                   ┌─────────────┐                         ┌────────────┐    │
│                   │  RETIRE     │◀────────────────────────│  TUNE      │    │
│                   │  (Obsolete, │    Feedback Loop        │  (FP       │    │
│                   │   Replaced) │                         │  Reduction)│    │
│                   └─────────────┘                         └────────────┘    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Rule Quality Checklist
- [ ] **MITRE ATT&CK mapped** (technique + sub-technique)
- [ ] **Unit tests** (positive + negative cases)
- [ ] **False positive analysis** (known benign scenarios documented)
- [ ] **Data source requirements** (what logs, fields, retention)
- [ ] **Severity justified** (risk scoring: likelihood × impact)
- [ ] **Enrichment hints** (what context to add: TI, geo, user, asset)
- [ ] **Response playbook linked** (SOAR playbook or runbook reference)
- [ ] **Owner assigned** (detection engineer responsible)

---

## Threat Hunting Program

### Hunting Maturity Model (HMM)
| Level | Description | Activities |
|-------|-------------|------------|
| **HMM0** | No hunting | Reactive only |
| **HMM1** | Ad-hoc | Analyst-driven, manual queries |
| **HMM2** | Structured | Scheduled hunts, documented hypotheses |
| **HMM3** | Automated | Notebooks, scheduled, alerting on hunt results |
| **HMM4** | Integrated | Hunt → Detection → Response loop, continuous |

### Hunt Hypothesis Template
```markdown
# HUNT-2024-015: Suspected WMI Lateral Movement

## Hypothesis
Adversary is using WMI (Win32_Process.Create) for lateral movement, evading SMB-based detection.

## ATT&CK Mapping
- **Technique**: T1047 - Windows Management Instrumentation
- **Sub-technique**: T1047.001 - WMI Remote
- **Tactic**: Lateral Movement, Execution

## Data Sources Required
- Sysmon Event ID 1 (Process Create) - WmiPrvSE.exe spawning unusual children
- Sysmon Event ID 19/20 (WMI Event Filter/Consumer binding)
- Windows Security 4688 (Process Create) with ParentProcessName
- Zeek/NDR - DCOM/RPC traffic on port 135, dynamic ports

## Query (KQL)
```kql
DeviceProcessEvents
| where InitiatingProcessFileName =~ "WmiPrvSE.exe"
| where FileName !in~ ("WmiPrvSE.exe", "wbemcomn.dll", "wmiutils.dll") // Known good
| where Timestamp > ago(24h)
| summarize Count = count(), Commands = make_set(ProcessCommandLine) by DeviceName, InitiatingProcessFileName, FileName, AccountName
| where Count > 5
```

## Expected Benign Activity
- SCCM/MECM: `ccmexec.exe` → `WmiPrvSE.exe` → inventory scripts
- Monitoring agents: Datadog, Elastic, CrowdStrike sensors
- Backup agents: Veeam, CommVault

## Enrichment
- MITRE ATT&CK tags
- Threat intel on observed commands
- Asset criticality (CMDB)
- User risk score (Identity Protection)

## Success Criteria
- [ ] Identify 0 true positives (validate current state)
- [ ] Document 3 false positive patterns for allowlist
- [ ] Create detection rule if pattern confirmed
- [ ] Update hunt schedule: weekly

## Results
*To be filled after execution*
```

---

## Incident Response (NIST 800-61)

### IR Phases
```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         INCIDENT RESPONSE LIFECYCLE                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  PREPARATION                    DETECTION & ANALYSIS                        │
│  ┌─────────────────────────┐   ┌─────────────────────────────────────┐      │
│  │ IR Plan, Playbooks      │   │ Alert → Triage → Validate → Scope   │      │
│  │ Team, Roles, Comms      │   │ Evidence preservation               │      │
│  │ Tools, Access, Logging  │   │ Timeline, IOC extraction            │      │
│  │ Training, Tabletops     │   │ Threat intel enrichment             │      │
│  └─────────────────────────┘   └───────────────┬─────────────────────┘      │
│                                                │                            │
│                                                ▼                            │
│  CONTAINMENT, ERADICATION, RECOVERY           POST-INCIDENT                 │
│  ┌─────────────────────────┐   ┌─────────────────────────────────────┐      │
│  │ Short-term: Isolate     │   │ Root cause analysis                 │      │
│  │ Long-term: Remediate    │   │ Lessons learned                     │      │
│  │ Evidence preservation   │   │ Detection/rule updates              │      │
│  │ System restoration      │   │ Playbook updates                    │      │
│  │ Verification            │   │ Metrics: MTTR, dwell, impact        │      │
│  └─────────────────────────┘   └─────────────────────────────────────┘      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Playbook Example: Ransomware
```yaml
# SOAR Playbook: Ransomware Response
trigger: "EDR alert: Ransomware behavior detected"
steps:
  1. AUTO: Isolate host (EDR network quarantine)
  2. AUTO: Snapshot disk (forensics)
  3. AUTO: Collect memory dump (Velociraptor)
  4. AUTO: Pull recent process tree (EDR API)
  5. MANUAL (Tier 2): Identify variant (ransom note, extension, YARA)
  6. MANUAL: Check backups (immutable, offline, test restore)
  7. AUTO: Block IOCs (firewall, proxy, DNS sinkhole)
  8. AUTO: Reset compromised credentials (AD, VPN, cloud)
  9. MANUAL: Restore from clean backup → verify integrity
  10. MANUAL: Post-incident review (72 hrs)
notification:
  - Slack: #ir-ransomware
  - Email: CISO, Legal, PR (if customer data)
  - Ticket: Jira IR-XXXX
```

---

## Metrics That Matter

| Metric | Target | Why |
|--------|--------|-----|
| **Mean Time to Acknowledge (MTTA)** | < 15 min (Tier 1) | Speed of initial response |
| **Mean Time to Respond (MTTR)** | < 4 hrs (Tier 2) | Containment speed |
| **Mean Time to Detect (MTTD)** | < 24 hrs | Detection coverage |
| **Dwell Time** | < 1 hr (critical) | Adversary time in environment |
| **Detection Coverage (ATT&CK)** | > 80% (sub-techniques) | Visibility gaps |
| **False Positive Rate** | < 5% of alerts | Analyst efficiency |
| **Alert Volume per Analyst** | < 50/day (Tier 1) | Sustainable workload |
| **Hunt Hypotheses/Quarter** | > 20 | Proactive posture |
| **Detection Deployment Velocity** | < 24 hrs (critical) | Time from intel to detection |

---

## Sub-Sections

| Section | Description |
|---------|-------------|
| **[Tools & Platforms →](/cybersecurity/blue-team/tools/)** | SIEM, EDR, NDR, TIP, Vuln Mgmt, SOAR, DFIR tooling |
| **[Detection Engineering →](/cybersecurity/blue-team/detection-engineering/)** | Sigma, CI/CD, testing, coverage mapping, tuning |
| **[Threat Hunting →](/cybersecurity/blue-team/threat-hunting/)** | Hypothesis-driven hunting, PEAK framework, notebooks |
| **[Incident Response →](/cybersecurity/blue-team/incident-response/)** | NIST 800-61, playbooks, forensics, communications |
| **[SOC Operations →](/cybersecurity/blue-team/soc-operations/)** | Tiered model, shift schedules, metrics, automation |

---

## Getting Started

### Prerequisites
- Networking, OS internals (Windows/Linux)
- Scripting: KQL, SPL, Python, PowerShell
- MITRE ATT&CK fluency
- Log formats: Sysmon, Windows Events, Zeek, CloudTrail

### Learning Path
1. **Fundamentals**: Networking, Windows/Linux, MITRE ATT&CK
2. **SIEM**: Splunk/Elastic/Sentinel fundamentals + query language
3. **Detection**: Sigma rules, ATT&CK mapping, unit testing
4. **Hunting**: Hypothesis development, notebooks (Jupyter/Polars)
5. **IR**: NIST 800-61, tabletop exercises, forensics basics
6. **Certifications**: GCIA, GCFA, GNFA, GCFR, SCYBER, Blue Team Level 1

### Recommended Labs
| Lab | Focus | Cost |
|-----|-------|------|
| **Splunk/Elastic/Sentinel Free Tiers** | SIEM practice | Free |
| **Microsoft Defender for Endpoint Evaluation** | EDR | Free (90 days) |
| **LimaCharlie Free Tier** | EDR + Replay | Free (1M events/mo) |
| **Velociraptor + Hayabusa** | DFIR/Hunting | Free |
| **TryHackMe: SOC Level 1/2** | SOC workflows | Subscription |
| **Blue Team Labs Online (BTLO)** | Detection, hunting, IR | Subscription |
| **RangeForce** | Guided blue team exercises | Subscription |

---

## Ethics & Legal

- Operate within **authorized scope only**
- Follow **data handling policies** (PII, GDPR, etc.)
- Preserve **chain of custody** for evidence
- Document **all actions** for audit/legal
- Coordinate with **legal/compliance** before containment

---

## Next Steps

- **[Blue Team Tools →](/cybersecurity/blue-team/tools/)** — Hands-on tooling reference
- **[Red Team Tools →](/cybersecurity/red-team/tools/)** — Understand the offense
- **[Purple Team →](/cybersecurity/purple-team/)** — Collaborative validation
- **[Fundamentals →](/cybersecurity/fundamentals/)** — Underlying theory