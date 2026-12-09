---
title: "Python & Bash OSINT Automation Scripting"
linkTitle: "03. Python & Bash Automation"
weight: 30
description: "Modular, production-clean Python and Bash OSINT automation scripts for DNS collection, Certificate Transparency parsing, ASN/IP enrichment, IOC normalization, deduplication, JSON/CSV processing, and reporting."
category: "OSINT & CTI"
tags:
  - "osint"
  - "automation"
  - "python"
  - "bash"
  - "scripting"
  - "ioc-normalization"
---

## Learning Objectives

- Write clean, readable **Bash** and **Python 3** OSINT automation scripts with explicit input/output contracts, structured UTC logging, error handling, polite rate limiting, and environment-variable secret handling.
- Automate **DNS record collection**, **Certificate Transparency JSON parsing**, **ASN enrichment**, **IOC extraction/defanging**, **deduplication**, and **Markdown investigation report generation**.

---

## 1. Engineering Principles for OSINT Scripts

1. **Never Hardcode API Keys:** Always load keys via `os.environ.get("API_KEY_NAME")` (or `0600` config files outside Git); fail gracefully to local/free sources when optional keys are absent.
2. **Respect Rate Limits & Backoff:** Always add explicit sleep intervals (`time.sleep(1.0)`) and exponential retry backoff on HTTP `429`/`503` so public OSINT services (`crt.sh`, RDAP, Wayback) do not ban your research IP.
3. **Preserve Raw Inputs Separately:** Never overwrite raw collected JSON/CSV files in place; write normalized/deduplicated outputs to a `processed/` folder and hash raw inputs with `sha256sum`.
4. **Defang Indicators Automatically:** Every report/CSV emitted for human analysts should defang URLs, domains, and IPs (`[.]`, `hxxps://`).

---

## 2. Modular Bash Script: Polite DNS & Passive Subdomain Collection

Save as `collect_dns_passive.sh` (runs cleanly on Debian/Ubuntu/Kali with `dig` and optional `subfinder`):

```bash
#!/usr/bin/env bash
set -euo pipefail

# Usage: ./collect_dns_passive.sh <authorized_domain> <output_dir>
# Example (RFC 2606 safe domain): ./collect_dns_passive.sh example.com ./out_example

DOMAIN="${1:?Usage: $0 <domain> <output_dir>}"
OUT_DIR="${2:-./osint_out}"
mkdir -p "$OUT_DIR"

log() { printf '%s [INFO] %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*"; }

log "Collecting standard DNS records for $DOMAIN"
{
  for rtype in A AAAA CNAME MX NS TXT CAA SOA; do
    echo "=== $rtype ==="
    dig +short +time=3 +tries=2 "$DOMAIN" "$rtype" || true
    sleep 0.5  # Polite rate limit
  done
} > "$OUT_DIR/dns_records.txt"

if command -v subfinder >/dev/null 2>&1; then
  log "Running passive Subfinder enumeration (rate-limited)"
  subfinder -d "$DOMAIN" -silent -rl 5 -oJ -o "$OUT_DIR/subfinder.jsonl"
else
  log "subfinder not found; skipping passive subdomain sweep"
fi

sha256sum "$OUT_DIR"/* > "$OUT_DIR/evidence.sha256"
log "Collection complete. Evidence manifest written to $OUT_DIR/evidence.sha256"
```

---

## 3. Modular Python 3 Script: CT/Subfinder Merge, ASN Enrichment, IOC Normalization & Reporting

This self-contained Python 3 script (verified locally with zero third-party dependencies beyond Python stdlib) demonstrates:
- Safe optional API key lookup via environment variables,
- Parsing Certificate Transparency JSON (`ct_export.json`) + Subfinder JSONL (`subfinder.jsonl`) + Passive DNS JSON (`passive_dns.json`),
- Joining ASN/organization ownership (`asn_enrichment.csv`),
- Deduplicating FQDNs and classifying attack-surface tiers,
- Extracting, normalizing, and defanging IPv4/domain/SHA-256 IOCs from raw notes,
- Generating both `merged_assets.csv` and a hashed Markdown report (`osint_report.md`).

```python
#!/usr/bin/env python3
"""Modular OSINT Pipeline: CT/Subfinder/CSV Merge, IOC Normalization, Dedup & Markdown Report."""
import csv
import hashlib
import json
import logging
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)sZ [%(levelname)s] %(message)s")
logging.Formatter.converter = time.gmtime

IPV4_RE = re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")
SHA256_RE = re.compile(r"\b[a-fA-F0-9]{64}\b")
DOMAIN_RE = re.compile(r"\b(?:[a-zA-Z0-9-]+\.)+(?:example|invalid|test|com|net|org)\b")

def defang(indicator: str) -> str:
    return indicator.replace("https://", "hxxps://").replace("http://", "hxxp://").replace(".", "[.]")

def safe_api_key(env_name: str) -> str | None:
    val = os.environ.get(env_name)
    if not val:
        logging.info("Optional API key %s not set; running in offline/local-dataset mode.", env_name)
    return val

def parse_ct_json(path: Path) -> set[str]:
    hosts: set[str] = set()
    data = json.loads(path.read_text(encoding="utf-8"))
    for entry in data:
        for line in str(entry.get("name_value", "")).splitlines():
            clean = line.strip().lower().lstrip("*.")
            if clean:
                hosts.add(clean)
    return hosts

def parse_subfinder_jsonl(path: Path) -> dict[str, set[str]]:
    sources_by_host: dict[str, set[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        host = str(obj.get("host", "")).strip().lower()
        src = str(obj.get("source", "unknown")).strip().lower()
        if host:
            sources_by_host.setdefault(host, set()).add(src)
    return sources_by_host

def load_asn_csv(path: Path) -> dict[str, dict]:
    mapping: dict[str, dict] = {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            mapping[row["ip"].strip()] = {
                "asn": row["asn"].strip(),
                "org": row["org"].strip(),
                "ownership": row["ownership"].strip(),
            }
    return mapping

def extract_and_normalize_iocs(raw_text: str) -> dict[str, list[str]]:
    ips = sorted({defang(m) for m in IPV4_RE.findall(raw_text)})
    hashes = sorted({m.lower() for m in SHA256_RE.findall(raw_text)})
    domains = sorted({defang(m.lower()) for m in DOMAIN_RE.findall(raw_text)})
    return {"ipv4_defanged": ips, "domains_defanged": domains, "sha256": hashes}

def run_pipeline(work_dir: Path) -> None:
    _ = safe_api_key("OSINT_CT_API_KEY")
    ct_hosts = parse_ct_json(work_dir / "ct_export.json")
    sf_map = parse_subfinder_jsonl(work_dir / "subfinder.jsonl")
    asn_map = load_asn_csv(work_dir / "asn_enrichment.csv")
    pdns = json.loads((work_dir / "passive_dns.json").read_text(encoding="utf-8"))

    all_hosts = sorted(ct_hosts | set(sf_map.keys()) | set(pdns.keys()))
    records = []
    for h in all_hosts:
        sources = sorted(sf_map.get(h, set()) | ({"ct_log"} if h in ct_hosts else set()))
        ip = pdns.get(h, "UNRESOLVED")
        asn_info = asn_map.get(ip, {"asn": "N/A", "org": "Unknown", "ownership": "Unverified"})
        tier = "Tier-1 (High)" if any(k in h for k in ("vpn", "sso", "admin", "api")) else (
            "Tier-2 (Shadow/Dev)" if any(k in h for k in ("dev", "staging", "old")) else "Tier-3 (Standard)"
        )
        records.append({"fqdn": h, "ip": ip, "sources": ",".join(sources), "tier": tier, **asn_info})

    out_csv = work_dir / "merged_assets.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["fqdn", "ip", "asn", "org", "ownership", "tier", "sources"])
        writer.writeheader()
        writer.writerows(records)

    iocs = extract_and_normalize_iocs((work_dir / "incident_notes.txt").read_text(encoding="utf-8"))
    report_md = work_dir / "osint_report.md"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        f"# Automated OSINT Pipeline Report ({now})",
        "",
        f"- **Unique FQDNs Discovered:** {len(records)}",
        f"- **Defanged IPs Extracted:** {len(iocs['ipv4_defanged'])}",
        f"- **SHA-256 Hashes Extracted:** {len(iocs['sha256'])}",
        "",
        "## Prioritized Asset Inventory",
        "| FQDN | IP | ASN | Org | Tier | Sources |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in records:
        lines.append(f"| `{defang(r['fqdn'])}` | `{defang(r['ip'])}` | {r['asn']} | {r['org']} | {r['tier']} | {r['sources']} |")
    report_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    digest = hashlib.sha256(report_md.read_bytes()).hexdigest()[:16]
    logging.info("Pipeline complete: %d assets -> %s (sha256:%s)", len(records), report_md.name, digest)
```

---

## 4. Common Mistakes, OPSEC & References

- **Mistake — Unhandled `JSONDecodeError` or HTTP `429`:** Public CT/WHOIS APIs periodically return HTML rate-limit error pages instead of JSON; wrap network fetches in `try/except`, check `resp.status_code == 200`, and log raw error responses cleanly.
- **OPSEC:** Never commit `.env` files, `provider-config.yaml`, or raw client CSV dumps to shared Git repositories.
- **References:**
  - Python `logging`, `csv`, `json`, `urllib` Stdlib Docs — [https://docs.python.org/3/library/](https://docs.python.org/3/library/)
  - `jq` Manual — [https://jqlang.github.io/jq/manual/](https://jqlang.github.io/jq/manual/)
  - Run this complete automation pipeline hands-on in [OSINT-LAB-06: OSINT Automation Pipeline](/osint/labs/osint-lab-06-osint-automation-pipeline/).
