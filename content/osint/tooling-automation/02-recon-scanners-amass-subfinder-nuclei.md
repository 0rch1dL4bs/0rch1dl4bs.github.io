---
title: "Recon & Scanning CLI Tools: Amass, Subfinder & Nuclei"
linkTitle: "02. Amass, Subfinder & Nuclei"
weight: 20
description: "Complete 10-part Debian/Ubuntu/Kali installation, configuration, usage, output interpretation, limitations, and OPSEC guides for OWASP Amass (v5), ProjectDiscovery Subfinder (v2), and Nuclei (v3)."
category: "OSINT & CTI"
tags:
  - "osint"
  - "amass"
  - "subfinder"
  - "nuclei"
  - "reconnaissance"
  - "automation"
---

## Overview

Modern external attack-surface discovery relies on fast, composable Go CLI binaries that stream clean JSONL/text over standard input/output. Below are standardized **10-part guides** for **OWASP Amass** (verified locally: `v5.1.3`), **ProjectDiscovery Subfinder** (verified locally: `v2.17.0`), and **ProjectDiscovery Nuclei** (verified locally: `v3.11.1`).

> **Authorization Boundary:** `subfinder` and `amass enum -passive` perform **passive** collection against third-party data sources. **`nuclei` and `amass enum -active` send direct probes to target hosts and MUST ONLY be run against owned assets, isolated labs, or explicitly authorized targets.**

---

## 1. OWASP Amass

### 1.1 Purpose and Use Cases
**OWASP Amass** is an enterprise-grade attack-surface mapping and asset-discovery engine specializing in deep graph-based enumeration of domains, subdomains, ASNs, CIDR netblocks, WHOIS/RDAP pivots, and TLS certificate relationships.

### 1.2 Architecture / Operating Principles
Written in Go, Amass v4/v5 models discovered infrastructure inside an **Open Asset Model (OAM)** relationship graph (persisted in SQLite or PostgreSQL), correlating passive data sources, certificate logs, BGP/ASN tables, and optional authorized active DNS resolution.

### 1.3 Installation Requirements
- Debian/Ubuntu/Kali Linux (amd64/arm64), Go 1.22+ (for source install) or official GitHub release binary.

### 1.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Option A: Go install (latest release)
go install -v github.com/owasp-amass/amass/v5/cmd/amass@latest
export PATH="$HOME/go/bin:$PATH"
amass -version

# Option B: Kali / Debian package (note: apt versions may trail upstream v5)
# sudo apt update && sudo apt install -y amass
```

### 1.5 Basic Configuration
Amass v4/v5 uses YAML configuration (`~/.config/amass/config.yaml` and `datasources.yaml`) to define scope exclusions, rate limits, and third-party API keys (`chmod 600 ~/.config/amass/datasources.yaml`):
```yaml
# ~/.config/amass/config.yaml (minimal passive scope example)
scope:
  domains:
    - example.com
options:
  datasources: ./datasources.yaml
```

### 1.6 Practical Command Examples
```bash
# Passive-only subdomain & asset enumeration (zero direct packets to target)
amass enum -passive -d example.com -o amass_passive.txt

# Query ASN / netblock intelligence passively (example ASN lookup)
amass intel -asn 15133
```

### 1.7 Sample Output Interpretation
Amass v4/v5 outputs rich OAM relationship lines (e.g., `sub.example.com (FQDN) --> a_record --> 192.0.2.10 (IPAddress)`). Pipe or parse lines matching `(FQDN)` to extract clean hostnames while preserving the full relationship log for link analysis.

### 1.8 Limitations and Common Errors
- **v3 vs. v4/v5 CLI Breaking Changes:** Older tutorials cite deprecated v3 flags (`-json`, `-src`, `-ip`) removed or restructured in Amass v4/v5—always run `amass enum -h` for your installed version (`v5.1.3` on this workstation).
- High memory/CPU footprint on massive domains if active brute-forcing is enabled without a timeout (`-timeout`).

### 1.9 OPSEC and Operational Considerations
- Always include `-passive` unless written authorization explicitly permits active DNS brute-forcing and zone transfers.
- Store `datasources.yaml` API keys with `0600` permissions outside project Git repositories.

### 1.10 References
- OWASP Amass Official GitHub & User Guide — [https://github.com/owasp-amass/amass](https://github.com/owasp-amass/amass)

---

## 2. ProjectDiscovery Subfinder

### 2.1 Purpose and Use Cases
**Subfinder** is a high-speed, strictly **passive** subdomain discovery tool designed to query dozens of public passive sources (Certificate Transparency, passive DNS, archive/threat APIs) cleanly in seconds for pipeline automation.

### 2.2 Architecture / Operating Principles
Written in Go, Subfinder concurrently dispatches passive HTTP queries across configured provider plugins, deduplicates returned FQDNs in memory, and streams plain text or structured **JSONL** (`-oJ`) directly to stdout/files.

### 2.3 Installation Requirements
- Debian/Ubuntu/Kali Linux, Go 1.22+ or prebuilt static binary from ProjectDiscovery GitHub releases.

### 2.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Go install (verified locally: v2.17.0)
go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest
subfinder -version
```

### 2.5 Basic Configuration
Provider API keys live in `~/.config/subfinder/provider-config.yaml` (`chmod 600`):
```yaml
# ~/.config/subfinder/provider-config.yaml (populate only accounts you own)
shodan: []
virustotal: []
censys: []
securitytrails: []
```
Even with zero API keys, Subfinder queries free public passive sources (e.g., `crtsh`, `anubis`, `hackertarget`, `waybackarchive`).

### 2.6 Practical Command Examples
```bash
# Passive enumeration with JSONL output including source attribution
subfinder -d example.com -oJ -o subfinder_example.jsonl

# Quiet pipeline mode for multiple in-scope domains with rate limiting
subfinder -dL authorized_domains.txt -silent -rl 5 -o subs.txt
```

### 2.7 Sample Output Interpretation
With `-oJ`, each line is a clean JSON object:
```json
{"host":"www.example.com","input":"example.com","source":"crtsh"}
```
Checking the `"source"` field immediately reveals provenance for Admiralty grading and lets you identify noisy vs. high-value data sources.

### 2.8 Limitations and Common Errors
- Returns **historical passive subdomains**, many of which may no longer resolve (`NXDOMAIN`). Never report passive Subfinder output as "live exposed services" without verifying current resolution (or explicitly labeling them as historical passive records).
- Missing provider keys in `provider-config.yaml` limits coverage compared to authenticated API tiers.

### 2.9 OPSEC and Operational Considerations
- Subfinder is passive-only by design (does not contact the target domain directly), making it safe for Stage 1 OSINT collection. Still apply `-rl` (rate limit) so third-party OSINT APIs do not block your research IP.

### 2.10 References
- ProjectDiscovery Subfinder Documentation — [https://docs.projectdiscovery.io/tools/subfinder/overview](https://docs.projectdiscovery.io/tools/subfinder/overview)

---

## 3. ProjectDiscovery Nuclei

### 3.1 Purpose and Use Cases
**Nuclei** is an **active** YAML-template-based scanner used exclusively on **authorized targets** to fingerprint technologies, verify exposed dashboards/misconfigurations, detect dangling-CNAME subdomain takeovers, and validate known CVEs rapidly across an attack-surface inventory.

### 3.2 Architecture / Operating Principles
Written in Go, Nuclei loads declarative YAML **templates** (`http`, `dns`, `ssl`, `network`, `headless`) defining request patterns and response matchers/extractors, executing them concurrently with built-in rate limiting and JSONL reporting.

### 3.3 Installation Requirements
- Debian/Ubuntu/Kali Linux, Go 1.22+ or static release binary.

### 3.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Go install (verified locally: v3.11.1)
go install -v github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest
nuclei -version
# Sync official community templates locally
nuclei -update-templates
```

### 3.5 Basic Configuration
Configuration lives in `~/.config/nuclei/config.yaml`. For safe authorized assessments, always pin conservative concurrency (`c`), rate limits (`rl`), and template tag filters (`tags`/`severity`) rather than firing thousands of noisy templates blindly.

### 3.6 Practical Command Examples (Strictly Authorized Targets Only!)
```bash
# 1. Safe technology & TLS/DNS posture check on an owned/authorized local lab URL
nuclei -u http://127.0.0.1:8080 -tags tech,misconfig,exposure -severity info,low,medium -rl 10 -c 5 -jsonl -o nuclei_lab.jsonl

# 2. Validate specific authorized targets from file with strict scope & rate limit
nuclei -l authorized_live_urls.txt -tags ssl,dns,takeover -rl 15 -c 5 -jsonl -o nuclei_posture.jsonl
```

### 3.7 Sample Output Interpretation
Each JSONL line includes `template-id`, `info.severity`, `info.name`, `matched-at`, `matcher-name`, and `timestamp`. **Manually verify every `medium`/`high`/`critical` finding** (e.g., via `curl -i` on the authorized endpoint) to eliminate version-banner false positives before reporting!

### 3.8 Limitations and Common Errors
- **False Positives on Generic Matchers:** Passive version-header templates can flag backported Debian/Ubuntu security patches as vulnerable CVEs.
- Running `nuclei` without `-tags` or `-severity` fires thousands of intrusive exploit templates—potentially crashing fragile legacy services or tripping WAF IP bans.

### 3.9 OPSEC and Operational Considerations
- **100% Active Tool — Written Authorization Mandatory:** Never run Nuclei against unauthorized external systems.
- Always enforce `-rl` (requests/sec), `-c` (concurrency), custom identifying headers (`-H "X-Authorized-Audit: OrchidLabs"`) when required by client RoE, and avoid `dos`/`fuzz` templates unless explicitly approved.

### 3.10 References
- ProjectDiscovery Nuclei Official Docs — [https://docs.projectdiscovery.io/tools/nuclei/overview](https://docs.projectdiscovery.io/tools/nuclei/overview)
- Nuclei Templates Repository — [https://github.com/projectdiscovery/nuclei-templates](https://github.com/projectdiscovery/nuclei-templates)
