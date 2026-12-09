+++
title = "OSINT Fundamentals"
linkTitle = "Fundamentals"
weight = 10
chapter = false
description = "Core OSINT methodology, intelligence cycle, indicator types, tooling, and investigation workflows."
+++

## A. Overview

OSINT (Open Source Intelligence) in CTF is the discipline of collecting, processing, and analyzing publicly available information to solve intelligence challenges: **identify a threat actor**, **map infrastructure**, **find hidden flags in public data**, **attribute attacks**, **track cryptocurrency flows**, or **reconstruct events from digital breadcrumbs**. Unlike other categories, OSINT rarely involves exploitation — it tests **research methodology, tool proficiency, correlation skills, and analytical rigor**.

CTF OSINT challenges provide: a starting indicator (domain, IP, email, username, hash, wallet address, image, document) and ask for: related infrastructure, owner identity, historical data, geolocation, social connections, or a flag embedded in metadata/public records. The dataset is the **entire public internet** — DNS, SSL certificates, WHOIS, search engines, archives, social media, blockchain, code repositories, leak databases, satellite imagery, and more.

**Role in CTF:** OSINT appears as standalone challenges ("Find the admin's real name," "Locate the C2 server," "Trace the Bitcoin") and as a **force multiplier** for other categories (recon for Web/Pwn, attribution for Forensics, wallet clustering for Blockchain). It tests: patience, creativity, tool automation, and the ability to pivot from one indicator to the next.

**Real-world relevance:** OSINT is foundational for threat intelligence, incident response, red team reconnaissance, fraud investigation, journalism, due diligence, and law enforcement. Professional certifications: OSINT Certified (OSCT), GIAC Open Source Intelligence (GOSI), SANS SEC487/SEC587.

---

## B. Learning Objectives

By completing this category, learners will be able to:

1. **Design and execute** a structured OSINT investigation: requirements → collection → processing → analysis → dissemination
2. **Master core indicator types:** Domains, IPs, ASNs, SSL certs, WHOIS, DNS records, emails, usernames, phone numbers, cryptocurrency addresses, file hashes, images, documents
3. **Use search engines effectively:** Google dorks, Bing, DuckDuckGo, Yandex, Baidu, specialized engines (Shodan, Censys, ZoomEye, FOFA, GreyNoise, BinaryEdge)
4. **Leverage passive DNS & historical data:** DNSDB, SecurityTrails, Farsight, CIRCL, VirusTotal, Hybrid Analysis, URLhaus, AlienVault OTX, MISP
5. **Analyze infrastructure:** IP ranges, hosting providers, CDNs, cloud metadata, Kubernetes/API exposure, server headers, technology fingerprinting
6. **Investigate identities:** Username enumeration, email permutation, social media profiling (LinkedIn, Twitter/X, Facebook, Instagram, GitHub, Telegram, Discord), breach data (HaveIBeenPwned, DeHashed, LeakCheck)
7. **Conduct blockchain OSINT:** Address clustering, transaction graph analysis, exchange labeling, mixer/tornado tracing, DeFi protocol interaction (Etherscan, Arkham, Nansen, Chainalysis, BlockSec Phalcon)
8. **Process geospatial data:** EXIF/metadata, satellite imagery (Google Earth, Sentinel Hub, Maxar), SunCalc, shadow analysis, landmark matching
9. **Automate at scale:** Python (requests, selenium, playwright), CLI tools (amass, subfinder, gau, nuclei, dnsx, httpx), APIs, workflow orchestration
10. **Document findings** with evidence preservation: timestamps, archives (archive.today, web.archive.org), screenshots, chain of custody

---

## C. Core Concepts

### Beginner
- **Intelligence Cycle:** Direction → Collection → Processing → Analysis → Dissemination → Feedback
- **Indicator Types:** Domain, Subdomain, IP (v4/v6), CIDR, ASN, Email, Username, Phone, Crypto Address (BTC/ETH/SOL), Hash (MD5/SHA1/SHA256), File, Image, Document
- **Search Engine Operators:** `site:`, `filetype:`, `intitle:`, `inurl:`, `intext:`, `before:`, `after:`, `..` (range), `-` (exclude), `""` (exact), `OR`, `AROUND(n)`
- **Google Dorks:** `site:github.com "api_key"`, `intitle:"index of" "parent directory"`, `filetype:pdf "confidential"`, `inurl:/admin site:target.com`
- **WHOIS & Registration:** Registrar, creation/expiry dates, name servers, registrant/org (often redacted), historical WHOIS (DomainTools, SecurityTrails, ViewDNS)
- **DNS Records:** A, AAAA, CNAME, MX, TXT (SPF/DMARC/DKIM), NS, SOA, CAA, PTR — `dig`, `host`, `nslookup`, `dnsx`, `massdns`
- **SSL/TLS Certificates:** Subject, SANs, Issuer, Validity, Serial, Fingerprint (SHA1/SHA256), CT Logs (crt.sh, Censys, CertSpotter) — pivot via cert to domains
- **Passive DNS:** Historical resolutions (domain → IP, IP → domains) — SecurityTrails, Farsight DNSDB, CIRCL, VirusTotal, Hybrid Analysis
- **Archives & Snapshots:** Wayback Machine (web.archive.org), Archive.today, Perma.cc, Google Cache, Bing Cache — view deleted/changed content
- **Email/Username Tools:** Hunter.io, VoilaNorbert, RocketReach, Sherlock (GitHub), Social-Analyzer, WhatsMyName, Namechk

### Intermediate
- **Infrastructure Mapping:** 
  - ASN → IP ranges (BGPView, Hurricane Electric, RIPEstat)
  - Cloud metadata endpoints (AWS 169.254.169.254, GCP, Azure) — SSRF targets
  - CDN identification (Cloudflare, Akamai, Fastly, CloudFront) — bypass for origin IP
  - Kubernetes/API server exposure (port 6443, 10250, 2379/2380 etcd)
  - Docker registry (port 5000), Jenkins (8080), GitLab (80/443), Jira, Confluence
- **Technology Fingerprinting:** Wappalyzer, BuiltWith, WhatRuns, `httpx -tech-detect`, `nuclei -tags tech` — CMS, frameworks, libraries, servers
- **Code Repository OSINT:** GitHub/GitLab/Bitbucket search (code, commits, issues, wikis), `gitleaks`/`trufflehog` for secrets, `git-dumper` for exposed `.git`, contributors → identities
- **Social Media Intelligence (SOCMINT):** 
  - Twitter/X: Advanced search, `from:`, `to:`, `since:`, `until:`, `min_faves:`, `min_retweets:`, media, lists
  - LinkedIn: Sales Navigator dorks, employee enumeration, skill/role search
  - GitHub: Stars, forks, followers, commit timestamps (timezone inference), PGP keys
  - Telegram: `@username`, group scraping, forward analysis, `tgscan`
  - Discord: Server discovery, message search (limited), user ID → avatar/banner
- **Breach Data:** HaveIBeenPwned API, DeHashed, LeakCheck, Snusbase, IntelX — credential reuse, password patterns, PII correlation
- **Cryptocurrency Tracing:** 
  - Etherscan/Arkham/Nansen/Chainalysis/BlockSec Phalcon — address labels, token holdings, tx graph, counterparties
  - Bitcoin: Blockchain.com, Blockchair, OXT.me — clustering, change addresses, CoinJoin detection
  - Solana: Solscan, SolanaFM — program interactions, token accounts
  - Mixers: Tornado Cash (sanctioned), Wasabi, Samourai — tracing limitations
- **Image/Video Analysis:** EXIF (ExifTool), GPS coordinates, camera model, timestamp, software, thumbnail analysis, error level analysis (ELA), reverse image search (Google Lens, Yandex, TinEye, Bing Visual Search)
- **Document Analysis:** Metadata (ExifTool, `pdfinfo`, `oletools`), author, creation/mod dates, software, hidden text, OCR (Tesseract), printer forensics (MIC)

### Advanced
- **Attribution & Threat Actor Profiling:** TTPs (MITRE ATT&CK), infrastructure overlap (shared IPs, certs, WHOIS, code), malware family clustering (YARA, ssdeep/TLSH), campaign correlation
- **Automation & Scale:** 
  - Frameworks: SpiderFoot, Recon-ng, theHarvester, OSINT-Framework, Maltego (commercial)
  - Custom pipelines: `subfinder → dnsx → httpx → nuclei → notify`
  - Distributed scraping: Playwright/Selenium grid, `ghapi` for GitHub, `tweepy`/`snscrape` for Twitter, `telethon` for Telegram
  - Graph analysis: Neo4j, NetworkX, Linkurious — entity resolution, community detection
- **Dark Web / Underground:** Tor hidden services (`.onion`), Ahmia, Torch, DarkSearch, market/forum monitoring (requires opsec), leak sites (ransomware blogs)
- **Geospatial Intelligence (GEOINT):** 
  - Satellite: Sentinel-2 (10m, free), Landsat (30m), Maxar (0.3m, commercial), Google Earth Pro (historical)
  - SunCalc / ShadowFinder — time/date from shadows
  - PeakFinder, HeyWhatsThat — horizon/panorama matching
  - EXIF GPS → Google Maps / OpenStreetMap verification
- **Aviation/Maritime/RTL-SDR:** ADS-B (FlightRadar24, ADSBExchange), AIS (MarineTraffic), RTL-SDR for local radio (pager, ACARS, weather satellite)
- **Corporate/Business Records:** OpenCorporates, SEC EDGAR, Companies House, SAM.gov, import/export (Panjiva, ImportGenius), patent search (Google Patents, USPTO)
- **Academic/Technical:** Google Scholar, Semantic Scholar, arXiv, DOI, ORCID, GitHub topics, npm/PyPI/crates.io package analysis, Docker Hub images
- **Counter-OSINT / OPSEC:** 
  - Browser fingerprinting (Panopticlick, amiunique.org)
  - VPN/Tor hygiene, isolated VMs, compartmentalized identities
  - Canarytokens, Honeytokens — detect if you're being watched
  - Attribution risk: avoid logging into personal accounts, use dedicated research personas

---

## D. Technical Topics

| Subtopic | Key Concepts |
|----------|--------------|
| **Google Dorks Cheatsheet** | `site:`, `filetype:`, `intitle:`, `inurl:`, `intext:`, `before:`, `after:`, `..`, `-`, `""`, `OR`, `AROUND`, `cache:`, `related:`, `link:` |
| **DNS Enumeration** | `subfinder -d target.com -all`, `amass enum -passive -d target.com`, `dnsx -l subs.txt -a -resp`, `massdns -r resolvers.txt -t A -o S subs.txt` |
| **Certificate Transparency** | `crt.sh/?q=%.target.com`, `certspotter --domain target.com`, `censys certs "target.com"` — extract SANs, find subdomains |
| **Passive DNS Queries** | `securitytrails.com`, `circl.lu/pdns/query/`, `virustotal.com/api/v3/domains/{domain}/resolutions` |
| **Shodan/Censys/ZoomEye** | Filters: `port:`, `org:`, `asn:`, `country:`, `city:`, `hostname:`, `ssl:`, `vuln:`, `product:`, `version:`, `http.title:`, `http.html:` |
| **Nuclei Templates** | `-tags cve,misconfig,exposure,tech,token` — `nuclei -l urls.txt -t ~/nuclei-templates/ -severity critical,high` |
| **GitHub Dorks** | `"api_key" language:json`, `"AWS_SECRET" filename:.env`, `"PRIVATE KEY" extension:pem`, `org:target "password"`, `user:target "BEGIN RSA"` |
| **Email Permutation** | `first.last@`, `flast@`, `firstl@`, `first.last@domain` — verify with `hunter.io` API or SMTP `VRFY`/`RCPT TO` (if open) |
| **Username Enumeration** | `sherlock username`, `social-analyzer`, `whatsmyname.app`, `namechk.com` — check 500+ sites |
| **Blockchain Explorers** | Etherscan (label API), Arkham (entity clustering), Nansen (smart money), Chainalysis (KYT), BlockSec Phalcon (tx simulation) |
| **Bitcoin Clustering** | Common input heuristic, change address detection, CoinJoin identification (Wasabi, JoinMarket, Samourai) |
| **EXIF/Metadata** | `exiftool image.jpg`, `pdfinfo doc.pdf`, `oletools` (Office), `metadata-extractor` (Java) |
| **Reverse Image Search** | Google Lens, Yandex Images, TinEye, Bing Visual Search, `iqdb` (anime/manga) |
| **Satellite Imagery** | Sentinel Hub (EO Browser), Google Earth Pro (historical), Maxar Open Data, NASA Worldview |
| **SunCalc / Shadow Analysis** | `suncalc.org` — sun position (azimuth, altitude) for date/time/lat/lon — verify photo timestamp |
| **Archive.org API** | `web.archive.org/cdx/search/cdx?url=target.com/*&output=json&fl=timestamp,original` |
| **Maltego Transforms** | Entity: Domain, IP, Email, Person, Company, Bitcoin Address — transforms: ToIP, ToDomain, ToEmail, ToPerson, ToBTCCluster |

---

## E. Methodology and Workflow

### 1. Investigation Setup (OpSec First)
```bash
# Dedicated research environment
# - VM (Kali, REMnux, or custom Ubuntu) with snapshot
# - VPN (Mullvad, Proton, IVPN) + Tor Browser (separate)
# - Browser profiles: Research (Firefox + uBlock, Privacy Badger, CanvasBlocker)
# - No personal accounts logged in
# - Dedicated email/phone for registrations (SimpleLogin, AnonAddy, MySudo)

# Tool installation (one-liner)
bash <(curl -s https://raw.githubusercontent.com/edoardottt/awesome-osint/main/install.sh)
# Or manual: go install -v github.com/projectdiscovery/{subfinder,dnsx,httpx,nuclei,naabu,cdncheck,alterx,uncover,mapcidr,asnmap,interactsh-client}@latest
```

### 2. Collection Phase (Passive First)
```bash
# Target: example.com

# 1. Subdomain enumeration (passive)
subfinder -d example.com -all -o subs_passive.txt
amass enum -passive -d example.com -o subs_amass.txt
cat subs_*.txt | sort -u > subs_all.txt

# 2. DNS resolution
dnsx -l subs_all.txt -a -aaaa -cname -mx -txt -ns -soa -resp -json -o dns.json

# 3. HTTP probing
httpx -l subs_all.txt -title -tech-detect -status-code -content-length -json -o http.json

# 4. Certificate transparency
curl -s "https://crt.sh/?q=%.example.com&output=json" | jq -r '.[].name_value' | sed 's/\*\.//g' | sort -u > subs_ct.txt

# 5. Archive URLs
gau example.com --subs --o gau_urls.txt
waybackurls example.com >> gau_urls.txt

# 6. Shodan/Censys (if API key)
shodan domain example.com --output shodan.json
censys domain example.com --output censys.json
```

### 3. Processing & Enrichment
```bash
# Extract interesting findings from HTTP probe
jq -r 'select(.status_code == 200) | .url' http.json > live_urls.txt

# Nuclei scan for vulnerabilities/misconfigs
nuclei -l live_urls.txt -t ~/nuclei-templates/ -severity critical,high,medium -json -o nuclei.json

# Extract secrets from archive URLs
cat gau_urls.txt | grep -E '\.(js|ts|json|env|config|yml|yaml)$' | xargs -I{} curl -s {} | trufflehog stdin --json > secrets.json

# Screenshot live pages (visual triage)
gowitness file -f live_urls.txt -P screenshots/

# Enrich IPs with ASN, Geo, Org
mapcidr -l live_urls.txt -silent | asnmap -silent | jq -r '.asn, .org, .country' > ip_enrichment.txt
```

### 4. Analysis & Pivoting
```bash
# Pivot 1: SSL Cert → Domains (shared cert)
# From dns.json: extract cert SHA256 → search crt.sh/Shodan/Censys for same cert

# Pivot 2: IP → Domains (shared hosting)
# From dns.json: extract A records → reverse IP lookup (viewdns.info, shodan, censys)

# Pivot 3: Analytics/Tracking IDs → Related sites
# Google Analytics (G-XXXXXXXX), GA (UA-XXXXXX-X), Mixpanel, Segment — search in page source

# Pivot 4: Code/Repo → Identities
# GitHub: search org/repo for emails, keys, internal domains, credentials

# Pivot 5: Crypto Address → Entity
# Etherscan/Arkham: address → labels, tx counterparties, contract interactions → cluster
```

### 5. Documentation Template
```markdown
# OSINT Investigation: [Case Name]
**Date:** 2026-12-07
**Analyst:** [Name/Handle]
**Objective:** [Specific question: "Find real identity of @targetuser"]

## Indicators
| Type | Value | Source | Confidence |
|------|-------|--------|------------|
| Domain | target.com | Initial | High |
| Username | targetuser | Twitter | High |
| Email | target@proton.me | GitHub commit | Medium |

## Findings
### Infrastructure
- **IP:** 1.2.3.4 (Cloudflare) → Origin: 5.6.7.8 (Hetzner, DE)
- **Subdomains:** 47 found (dev, staging, api, admin, cdn)
- **Tech Stack:** nginx, Next.js, PostgreSQL, Redis, Kubernetes (exposed API)

### Identity
- **GitHub:** github.com/targetuser → commits reveal: full name, location (UTC+8), PGP key
- **LinkedIn:** linkedin.com/in/targetuser → current role: Senior Dev at CorpX
- **Twitter:** @targetuser → timezone analysis: tweets 02:00-10:00 UTC → likely Asia

### Blockchain
- **ETH:** 0xAbCd... → Arkham label: "Target User" → interacts with Uniswap, Tornado Cash (2023)
- **BTC:** bc1q... → Cluster: 12 addresses → Exchange deposit: Binance (tagged)

## Evidence
- Screenshots: `screenshots/20261207_1430_admin_panel.png`
- Archives: `archive.today/abc123`, `web.archive.org/web/20261201/https://target.com/admin`
- Raw Data: `raw/dns.json`, `raw/http.json`, `raw/nuclei.json`

## Conclusion
[Answer to objective with confidence assessment]
```

---

## F. Tools and Technologies

| Tool | Purpose | Category | Official Link |
|------|---------|----------|---------------|
| **subfinder** | Fast passive subdomain enumeration (30+ sources) | Recon | https://github.com/projectdiscovery/subfinder |
| **amass** | Comprehensive attack surface mapping (active + passive) | Recon | https://github.com/owasp-amass/amass |
| **dnsx** | Fast DNS toolkit (resolve, wildcard filter, PTR, AXFR) | Recon | https://github.com/projectdiscovery/dnsx |
| **httpx** | HTTP probe: status, title, tech, TLS, screenshots | Recon | https://github.com/projectdiscovery/httpx |
| **nuclei** | Template-based vulnerability/misconfig scanner | Scanning | https://github.com/projectdiscovery/nuclei |
| **naabu** | Fast port scanner (SYN/CONNECT/UDP) | Scanning | https://github.com/projectdiscovery/naabu |
| **gau / waybackurls** | URL enumeration from archives (Wayback, CommonCrawl, OTX) | Recon | https://github.com/lc/gau |
| **Shodan / Censys / ZoomEye / FOFA / GreyNoise / BinaryEdge** | Internet-wide scanning APIs (host, cert, vuln search) | Intel Platforms | https://shodan.io / https://censys.io |
| **SecurityTrails / Farsight DNSDB / CIRCL** | Passive DNS, historical WHOIS, domain intelligence | Intel Platforms | https://securitytrails.com / https://dnsdb.info |
| **VirusTotal / Hybrid Analysis / URLhaus / AlienVault OTX** | Malware, URL, file, IP reputation, community intel | Threat Intel | https://virustotal.com |
| **SpiderFoot / Recon-ng / theHarvester / OSINT-Framework** | Automated OSINT frameworks (modular, extensible) | Frameworks | https://github.com/smicallef/spiderfoot |
| **Maltego** | Graph-based link analysis (commercial, free CE) | Analysis | https://www.maltego.com/ |
| **Sherlock / Social-Analyzer / WhatsMyName / Namechk** | Username enumeration across 500+ sites | Identity | https://github.com/sherlock-project/sherlock |
| **ExifTool** | Read/write metadata (images, PDFs, videos, audio) | Forensics | https://exiftool.org/ |
| **TruffleHog / Gitleaks / GitDorker** | Secret scanning (GitHub, GitLab, files, archives) | Secrets | https://github.com/trufflesecurity/trufflehog |
| **Etherscan / Arkham / Nansen / Chainalysis / BlockSec Phalcon** | Blockchain explorers, labeling, clustering, simulation | Blockchain OSINT | https://etherscan.io / https://arkhamintelligence.com |
| **OXT.me / Blockchair / Solscan / SolanaFM** | Bitcoin/Solana explorers, clustering | Blockchain OSINT | https://oxt.me / https://blockchair.com |
| **Sentinel Hub / Google Earth Pro / Maxar / NASA Worldview** | Satellite imagery, historical, multispectral | GEOINT | https://apps.sentinel-hub.com/eo-browser |
| **SunCalc / ShadowFinder / PeakFinder** | Sun position, shadow analysis, horizon matching | GEOINT | https://suncalc.org / https://peakfinder.org |
| **ExifTool / pdfinfo / oletools / metadata-extractor** | Document/image metadata extraction | Forensics | https://exiftool.org / https://github.com/decalage2/oletools |
| **Google Lens / Yandex Images / TinEye / Bing Visual Search** | Reverse image search | Image Intel | https://lens.google.com / https://yandex.com/images |
| **HaveIBeenPwned / DeHashed / LeakCheck / Snusbase / IntelX** | Breach data, credential search | Identity | https://haveibeenpwned.com |

---

## G. Practical Learning Path

### Beginner Exercises
1. **OSINT Framework Walkthrough** — https://osintframework.com/ (explore every category)
2. **Trace Labs CTF** — https://www.tracelabs.org/ (missing persons OSINT, real-world impact)
3. **Google Dorking Practice** — Google Hacking Database (GHDB): https://www.exploit-db.com/google-hacking-database
4. **Username Enumeration** — Run `sherlock` on 10 usernames, verify results manually
5. **Domain Reconnaissance** — Pick a company, map: subdomains, IPs, tech stack, SSL certs, emails, GitHub repos
6. **Image Geolocation** — 10 photos from GeoGuessr / `geonet` / CTF challenges — use EXIF, landmarks, SunCalc
7. **Archive.org Exploration** — Find deleted pages, old API endpoints, leaked configs for a target

### Intermediate Exercises
1. **Infrastructure Mapping** — Given an IP range (ASN), enumerate: all domains, open ports, vulnerabilities, cloud assets, Kubernetes exposure
2. **Threat Actor Attribution** — Public APT report (Mandiant, CrowdStrike, Kaspersky) → reproduce infrastructure mapping: find overlap in certs, WHOIS, code, IPs
3. **Blockchain Tracing** — 
   - ETH: Trace a known hack (Euler, Curve, Nomad) — identify attacker addresses, fund flows, mixer usage
   - BTC: Cluster addresses from a ransomware wallet → find exchange deposit
4. **Social Media Investigation** — Given a Twitter handle: map network (followers/following), timezone analysis, deleted tweets (Wayback), linked accounts
5. **GitHub Secrets Hunt** — `gitleaks`/`trufflehog` on a target org → find valid credentials, internal domains, PII
6. **Certificate Transparency Pivot** — Find all domains sharing a wildcard cert → identify related infrastructure

### Advanced Exercises
1. **Full Attribution Campaign** — 
   - Start: Single phishing domain
   - End: Threat actor identity, infrastructure map, TTPs, victimology, malware family
   - Document in Maltego/Neo4j with evidence
2. **GEOINT Challenge** — 
   - Given: Photo/video with no metadata
   - Find: Exact location (lat/lon), date/time (±1 hour), camera direction
   - Tools: Satellite, SunCalc, PeakFinder, Street View, language/signage analysis
3. **Dark Web Monitoring** — 
   - Set up `.onion` crawler (Ahmia, Torch)
   - Monitor ransomware leak sites for specific org/keyword
   - Correlate with surface web infrastructure
4. **Automation Pipeline** — 
   - Build: `subfinder → dnsx → httpx → nuclei → slack/discord notify`
   - Schedule: Daily/weekly monitoring of target list
   - Enrich: ASN, Geo, Tech, Vulns, Screenshots
5. **Counter-OSINT/OPSEC Exercise** — 
   - Assess your own digital footprint
   - Remove/reduce: data broker opt-outs, account deletion, browser hardening
   - Deploy canarytokens to detect surveillance

---

## H. Common Challenge Patterns

| Pattern | Recognition | Approach |
|---------|-------------|----------|
| **Flag in Metadata** | Image/PDF/Doc provided → flag in EXIF, author, custom field | `exiftool`, `pdfinfo`, `oletools`, `strings`, `binwalk` |
| **Flag in Archive** | Target site → Wayback Machine → old version has flag | `waybackurls`, `gau`, `web.archive.org/cdx/search` |
| **Flag in Git History** | Public repo → flag in commit, deleted file, commit message | `git log --all --oneline`, `git show`, `gitleaks`, `trufflehog` |
| **Flag in DNS TXT** | `dig TXT target.com` or subdomain `_flag.target.com` | `dnsx -l subs.txt -txt -resp` |
| **Flag in SSL Cert** | Certificate SAN or OU field contains flag | `crt.sh`, `openssl s_client -connect host:443 -showcerts` |
| **Flag in Robots/Sitemap** | `/robots.txt`, `/sitemap.xml`, `/.well-known/`, `/security.txt` | `httpx -path /robots.txt,/sitemap.xml,/.well-known/security.txt` |
| **Flag in JS/Source Map** | Frontend bundle → `.map` file reveals source with flag | `httpx -match-regex 'sourceMappingURL'`, download `.map` |
| **Username → Identity** | Handle provided → find real name, location, employer | Sherlock, GitHub commits, LinkedIn, Twitter bio, email permutation |
| **Crypto Address → Flag** | Address given → trace tx → flag in memo/input data/contract | Etherscan/Arkham: "Internal Tx", "Token Transfers", "Input Data" |
| **IP → Hidden Service** | IP provided → find origin behind CDN, or `.onion` on same host | Shodan/Censys: `ssl.cert.subject.cn`, `http.host`, port 80/443 on origin |
| **Image → Location** | Photo given → geolocate | EXIF GPS → verify; else landmarks, shadows (SunCalc), satellite, signage |
| **Document → Author/Org** | PDF/Doc given → extract metadata | `exiftool`, `oletools` (Author, LastModifiedBy, Company, Template) |
| **Breach Data → Credential Reuse** | Email given → find password in breach → test on target | HIBP API, DeHashed → password spray (authorized only!) |
| **Correlation Challenge** | Multiple indicators (domain, IP, email, BTC) → find common owner | Pivot each: WHOIS → IP → domains → certs → emails → GitHub → blockchain |

**Typical Mistakes:**
- Not verifying findings (single source = low confidence) — always cross-reference
- Ignoring timestamps — data changes; archive everything immediately
- Over-relying on one tool/source — use multiple (Shodan ≠ Censys ≠ ZoomEye)
- Poor opsec — researching from personal IP/account burns cover
- Not documenting negative results — "I checked X and found nothing" is valuable
- Assuming automated output is complete — manual verification always needed
- Ignoring legal/ethical boundaries — only authorized targets, no intrusion
- Not using APIs efficiently — rate limits, pagination, field selection
- Giving up too early — OSINT requires persistence; pivot, sleep on it, return

---

## I. Skills and Competencies

After completing this category, a learner should demonstrate:

- **Methodology:** Structured intelligence cycle, requirements-driven collection, evidence-based analysis
- **Tool Mastery:** Proficient with 15+ OSINT tools (CLI, APIs, platforms), knows when to use each
- **Indicator Pivoting:** Fluidly move between domains, IPs, certs, emails, usernames, crypto, images, docs
- **Automation:** Build reusable pipelines (subdomain → vuln → alert), scripting (Python, Bash, Go)
- **Attribution:** Correlate infrastructure, code, behavior, identity — assess confidence levels
- **GEOINT:** Geolocate images/videos using metadata, shadows, landmarks, satellite imagery
- **Blockchain OSINT:** Trace funds, cluster addresses, label entities, simulate transactions
- **OPSEC:** Maintain research compartmentalization, browser hygiene, attribution risk awareness
- **Communication:** Clear intelligence reports with citations, evidence, confidence ratings, actionable recommendations

---

## J. Further Reading

### Frameworks & Methodologies
- **OSINT Framework** — https://osintframework.com/ (curated tool/method directory)
- **Awesome OSINT** — https://github.com/jivoi/awesome-osint (massive curated list)
- **Intelligence Cycle** — https://www.cia.gov/resources/intelligence-cycle/ (official CIA model)
- **MITRE ATT&CK** — https://attack.mitre.org/ (TTPs for threat actor profiling)
- **NATO OSINT Handbook** — https://www.nato.int/docu/lib/handbook/osint/osint.htm

### Books
- *Open Source Intelligence Techniques* — Michael Bazzell (annual updates, practical)
- *The Art of OSINT* — Various authors (OSINT Curious)
- *Hiding from the Internet* — Michael Bazzell (privacy/opsec)
- *OSINT Curious Project* — https://osintcurio.us/ (blog, podcast, tool reviews)

### Certifications & Training
- **OSINT Certified (OSCT)** — https://www.osintcertified.com/
- **SANS SEC487: Open-Source Intelligence (OSINT) Gathering and Analysis**
- **SANS SEC587: Advanced Open-Source Intelligence (OSINT) Analysis**
- **GIAC Open Source Intelligence (GOSI)**
- **Bellingcat Toolkit / Workshops** — https://www.bellingcat.com/resources/

### Practice Platforms
- **Trace Labs CTF** — https://www.tracelabs.org/ (missing persons, real cases)
- **GeoGuessr / City Guesser / GeoHints** — Geolocation practice
- **CTFtime.org** — https://ctftime.org/ (search "osint")
- **HackTheBox / TryHackMe** — OSINT rooms (Searchlight, OSINT, etc.)
- **Grifter's OSINT Challenges** — https://grifter.sh/osint/
- **OSINT Dojo** — https://osintdojo.com/

### Reference Cheatsheets
- **Google Dorks Cheatsheet** — https://github.com/technicaldada/google-dorks-cheatsheet
- **Shodan Filters** — https://www.shodan.io/search/filters
- **Censys Search Syntax** — https://search.censys.io/help
- **Nuclei Template Guide** — https://nuclei.projectdiscovery.io/templating-guide/
- **SpiderFoot Modules** — https://spiderfoot.net/modules/
- **ExifTool Tag Names** — https://exiftool.org/TagNames/

### Newsletters & Communities
- **OSINT Curious** — https://osintcurio.us/ (weekly newsletter, podcast)
- **Bellingcat Newsletter** — https://www.bellingcat.com/newsletter/
- **The OSINT Newsletter** — https://theosintnewsletter.com/
- **r/OSINT** — https://www.reddit.com/r/OSINT/
- **Twitter/X #OSINT hashtag** — Real-time tool drops, techniques, case studies