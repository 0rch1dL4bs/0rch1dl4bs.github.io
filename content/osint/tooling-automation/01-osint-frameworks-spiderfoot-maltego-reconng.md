---
title: "OSINT Frameworks: SpiderFoot, Maltego, Recon-ng & theHarvester"
linkTitle: "01. SpiderFoot, Maltego, Recon-ng & theHarvester"
weight: 10
description: "Complete 10-part Debian/Ubuntu/Kali installation, configuration, command usage, output interpretation, limitations, and OPSEC guides for SpiderFoot, Maltego, Recon-ng, and theHarvester."
category: "OSINT & CTI"
tags:
  - "osint"
  - "spiderfoot"
  - "maltego"
  - "recon-ng"
  - "theharvester"
  - "tooling"
---

## Overview

Modular OSINT frameworks orchestrate dozens of public data sources behind a single interface—accelerating initial footprinting, entity pivoting, and graph visualization. Below are structured **10-part operational guides** for **SpiderFoot**, **Maltego**, **Recon-ng**, and **theHarvester**, tailored for Debian, Ubuntu, and Kali Linux without unnecessary container complexity.

---

## 1. SpiderFoot

### 1.1 Purpose and Use Cases
SpiderFoot is an open-source OSINT automation engine with 200+ modular collectors for passive attack-surface discovery, threat-intel IOC enrichment, breach/paste monitoring, DNS/ASN mapping, and correlation reporting.

### 1.2 Architecture / Operating Principles
Written in Python, SpiderFoot uses an **event-driven pub/sub pipeline**: a seed target (domain, IP, ASN, email, username) emits events consumed by subscribed modules, which produce child events persisted in a local **SQLite** database and displayed via a localhost Web UI or CLI.

### 1.3 Installation Requirements
- Debian/Ubuntu/Kali Linux, Python 3.9+, `python3-venv`, `git`.

### 1.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Kali Linux package option:
# sudo apt update && sudo apt install -y spiderfoot

# Debian / Ubuntu isolated virtualenv installation (recommended):
git clone https://github.com/smicallef/spiderfoot.git ~/tools/spiderfoot
cd ~/tools/spiderfoot
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt
```

### 1.5 Basic Configuration
Start the Web UI bound **strictly to localhost** (`127.0.0.1:5001`), open Settings, and configure optional free-tier API keys (e.g., Shodan, VirusTotal, AbuseIPDB) via the local UI or `~/.spiderfoot/spiderfoot.db` (keep file permissions `0600`).

### 1.6 Practical Command Examples
```bash
# Launch localhost-only Web UI (never bind 0.0.0.0 without authentication!)
python3 sf.py -l 127.0.0.1:5001

# Headless CLI passive-only scan against an authorized domain (export CSV)
python3 sf.py -s example.com -u passive -o csv > spiderfoot_passive.csv
```

### 1.7 Sample Output Interpretation
SpiderFoot emits rows containing `Scan Name, Updated, Type, Module, Source, F/P, Data`. Inspect `Type` (e.g., `INTERNET_NAME`, `IP_ADDRESS`, `BGP_AS_MEMBER`) and `Module` to verify provenance, and manually flag false positives (`F/P = 1`) before reporting.

### 1.8 Limitations and Common Errors
- Selecting `"All"` use-case blindly triggers active port/web modules and overwhelms rate limits—always start with `-u passive` or explicit module lists (`-m`).
- Upstream community API changes occasionally break individual modules until updated.

### 1.9 OPSEC and Operational Considerations
- Never bind `-l 0.0.0.0:5001` on shared networks (SpiderFoot's default Web UI has no built-in auth unless configured via `passwd`).
- Use `-u passive` strictly unless written authorization exists for active probes.

### 1.10 References
- SpiderFoot Official GitHub & Documentation — [https://github.com/smicallef/spiderfoot](https://github.com/smicallef/spiderfoot)

---

## 2. Maltego (Community Edition)

### 2.1 Purpose and Use Cases
Maltego is a visual **link-analysis and entity-pivoting workbench** widely used in CTI investigations, infrastructure clustering, and executive graph reporting to map relationships across domains, IPs, ASNs, certificates, emails, and threat feeds.

### 2.2 Architecture / Operating Principles
Maltego runs a Java desktop client operating on typed **Entities** connected by **Transforms** (queries executed via local Python scripts or remote Transform Hub servers) to iteratively expand a visual node-edge graph.

### 2.3 Installation Requirements
- Debian/Ubuntu/Kali desktop environment (64-bit), OpenJDK 17+ (bundled in modern `.deb` releases), 4 GB+ RAM, free Maltego Community Edition (CE) registration for standard hub transforms.

### 2.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Kali Linux:
# sudo apt update && sudo apt install -y maltego

# Debian / Ubuntu: download official .deb from https://www.maltego.com/downloads/
sudo apt install ./Maltego.v*.deb
```

### 2.5 Basic Configuration
1. Launch `maltego` and activate Community Edition (or configure **Local Transforms** written in Python for 100% offline/private pivoting).
2. Install only needed Transform Hub items (e.g., Standard Transforms, Shodan, VirusTotal, MISP, Wayback Machine) and store API keys locally inside Maltego's encrypted transform settings.

### 2.6 Practical Usage Example (Graph Workflow)
1. Create a new graph (`Ctrl+N`) and drag a `Domain` entity (`helios-logistics.example`) onto the canvas.
2. Right-click → Run Transform: `To DNS Name - NS` and `To IP Address (DNS)`.
3. Right-click discovered IP → Run Transform: `To AS Number` and `To Netblock`.
4. Export graph snapshot (`File → Export Graph`) and underlying entity table (`CSV`) for reproducible documentation.

### 2.7 Sample Output Interpretation
Node color/shape encodes entity type; edge labels record which transform produced each link. **Inspect edge provenance carefully**: Maltego graphs can grow visually persuasive even when linked through shared CDN/registrar nodes—verify every pivot independently!

### 2.8 Limitations and Common Errors
- Maltego CE caps returned entities per transform run (e.g., 12 entities) and restricts commercial/enterprise automation; use CLI pipelines (`subfinder`/`amass`/Python) for bulk collection and import curated subsets into Maltego for visual analysis.

### 2.9 OPSEC and Operational Considerations
- **Cloud Transform Leakage:** Standard/Hub transforms route your target indicators through **Maltego/third-party Transform Servers**! For confidential incident investigations (`TLP:RED` / `TLP:AMBER+STRICT`), use **Local Python Transforms** running strictly on your own workstation instead of cloud hub servers.

### 2.10 References
- Maltego Official Documentation — [https://docs.maltego.com/](https://docs.maltego.com/)

---

## 3. Recon-ng

### 3.1 Purpose and Use Cases
Recon-ng is a modular Python web-reconnaissance framework featuring a Metasploit-like interactive console, persistent **workspace SQLite databases**, and a Marketplace of OSINT modules for structured domain, host, contact, and credential-exposure (HIBP) correlation.

### 3.2 Architecture / Operating Principles
Recon-ng organizes investigations into isolated **workspaces**, storing normalized records across relational tables (`domains`, `hosts`, `contacts`, `ports`, `profiles`) so each module's output automatically feeds downstream enrichment modules.

### 3.3 Installation Requirements
- Debian/Ubuntu/Kali Linux, Python 3.9+, `python3-venv`, `git`.

### 3.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Kali Linux:
# sudo apt update && sudo apt install -y recon-ng

# Debian / Ubuntu virtualenv:
git clone https://github.com/lanmaster53/recon-ng.git ~/tools/recon-ng
cd ~/tools/recon-ng
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip && pip install -r REQUIREMENTS
```

### 3.5 Basic Configuration
Recon-ng v5 ships **with zero modules installed by default**; install only audited Marketplace modules you need and register API keys via `keys add`:
```text
./recon-ng
[recon-ng][default] > workspaces create lab_helios
[recon-ng][lab_helios] > marketplace refresh
[recon-ng][lab_helios] > marketplace install recon/domains-hosts/hackertarget
[recon-ng][lab_helios] > marketplace install reporting/csv
[recon-ng][lab_helios] > keys add shodan_api <YOUR_API_KEY>
```

### 3.6 Practical Command Examples
```text
[recon-ng][lab_helios] > db insert domains
domain (TEXT): example.com
[recon-ng][lab_helios] > modules load recon/domains-hosts/hackertarget
[recon-ng][lab_helios] > run
[recon-ng][lab_helios] > show hosts
[recon-ng][lab_helios] > modules load reporting/csv
[recon-ng][lab_helios] > options set FILENAME /tmp/lab_hosts.csv
[recon-ng][lab_helios] > run
```

### 3.7 Sample Output Interpretation
`show hosts` displays structured columns (`host | ip_address | region | country | latitude | longitude | module`). Check the `module` column to trace which source supplied each host and verify whether IPs belong to shared CDNs.

### 3.8 Limitations and Common Errors
- Many Marketplace modules rely on third-party web scrapers or APIs that break when upstream sites change; inspect `marketplace info <module>` before running.
- Forgetting `workspaces create` mixes indicators across separate client cases inside the `default` workspace!

### 3.9 OPSEC and Operational Considerations
- Always inspect module source (`options list` / module docs) to verify whether it sends direct packets to the target vs. passive third-party queries.
- Protect `~/.recon-ng/keys.db` (`chmod 600`) and delete client workspaces when retention periods expire.

### 3.10 References
- Recon-ng Official Repository & Wiki — [https://github.com/lanmaster53/recon-ng/wiki](https://github.com/lanmaster53/recon-ng/wiki)

---

## 4. theHarvester

### 4.1 Purpose and Use Cases
**theHarvester** is a fast, lightweight command-line OSINT collector designed for early-stage domain footprinting—gathering subdomains, hostnames, IPs, URLs, and publicly exposed organizational email addresses from search engines, CT logs, and passive threat APIs.

### 4.2 Architecture / Operating Principles
A Python CLI utility that queries a user-selected list of passive public data engines (`-b crtsh,certspotter,duckduckgo,hackertarget,otx,rapiddns,urlscan`, etc.) asynchronously, deduplicates results, and exports structured JSON/XML/HTML reports.

### 4.3 Installation Requirements
- Debian/Ubuntu/Kali Linux, Python 3.10+, `python3-venv` (or `pipx`).

### 4.4 Installation Instructions (Debian/Ubuntu/Kali)
```bash
# Kali Linux:
# sudo apt update && sudo apt install -y theharvester

# Debian / Ubuntu isolated install:
git clone https://github.com/laramies/theHarvester.git ~/tools/theHarvester
cd ~/tools/theHarvester
python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt
```

### 4.5 Basic Configuration
Optional API keys (Shodan, Censys, VirusTotal, Hunter, SecurityTrails) live in `~/.theHarvester/api-keys.yaml` (set `chmod 600 ~/.theHarvester/api-keys.yaml`; never commit API keys to Git).

### 4.6 Practical Command Examples
```bash
# Passive collection using crtsh and rapiddns only, saving JSON + XML reports
theHarvester -d example.com -b crtsh,rapiddns -f ./harvester_example

# List all currently supported passive sources and version
theHarvester -h
```

### 4.7 Sample Output Interpretation
Outputs grouped sections (`[*] ASNS found`, `[*] IPs found`, `[*] Emails found`, `[*] Hosts found`) plus `harvester_example.json`. Cross-check returned hosts against DNS resolution before assuming they are currently live.

### 4.8 Limitations and Common Errors
- Search-engine scraping sources (`google`, `bing`, `yahoo`) frequently hit CAPTCHAs or HTTP `429` blocks—prefer structured passive API sources (`crtsh`, `certspotter`, `otx`, `urlscan`, `shodan`) for reliable automation.

### 4.9 OPSEC and Operational Considerations
- Avoid passing `-c` (DNS brute-force) or `-n` (active DNS resolution) unless explicitly authorized for active interaction with target infrastructure.
- Treat harvested email addresses ethically—use solely for defensive exposure auditing, never unauthorized phishing.

### 4.10 References
- theHarvester Official GitHub & Wiki — [https://github.com/laramies/theHarvester](https://github.com/laramies/theHarvester)
