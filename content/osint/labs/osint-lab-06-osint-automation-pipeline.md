---
title: "OSINT-LAB-06: Multi-Tool OSINT Automation Pipeline"
linkTitle: "OSINT-LAB-06: Automation Pipeline"
weight: 60
description: "Workshop-oriented OSINT automation lab: combine multi-tool JSON, JSONL, and CSV outputs, deduplicate assets and IOCs, apply safe API key handling and UTC logging, and generate a hashed Markdown investigation report."
category: "OSINT & CTI"
tags:
  - "osint"
  - "lab"
  - "automation"
  - "python"
  - "json"
  - "csv"
---

## 1. Lab Objectives

1. Combine heterogeneous OSINT artifacts (**Certificate Transparency JSON**, **Subfinder JSONL**, **Passive DNS JSON**, **ASN enrichment CSV**, and **raw text notes**) in one automated Python pipeline.
2. Deduplicate FQDNs across overlapping sources while preserving **source provenance** per asset.
3. Extract, normalize, and defang IPv4, domain, and SHA-256 IOCs automatically and generate both machine-readable (`merged_assets.csv`) and analyst-ready (`osint_report.md`) deliverables with SHA-256 integrity logging.

## 2. Required Knowledge

- [02. Recon & Scanning CLI Tools: Amass, Subfinder & Nuclei](/osint/tooling-automation/02-recon-scanners-amass-subfinder-nuclei/)
- [03. Python & Bash OSINT Automation Scripting](/osint/tooling-automation/03-python-and-bash-osint-automation/)

## 3. Environment and Prerequisites

- Debian/Ubuntu/Kali Linux with Python 3.10+ (pure stdlib—zero third-party `pip` packages needed for the core pipeline; optional `subfinder` for authorized live collection).
- 100% synthetic local dataset (`helios-logistics.example`, RFC 5737 IPs).

## 4. Scenario and Background

During recurring monthly attack-surface monitoring for fictional **Helios Logistics Group**, analysts waste hours manually merging CSV exports, stripping wildcard prefixes, deduplicating subdomains, and defanging indicators before briefings. Your goal is to deploy and verify an automated, reproducible Python pipeline that ingests raw tool outputs and generates a standardized Markdown report in under one second.

## 5. Step-by-Step Activities

1. Create the lab directory `~/osint-labs/lab-06-automation/` and save `osint_pipeline.py` (which seeds realistic synthetic tool outputs locally and runs the full merge, enrichment, IOC normalization, and reporting stages).
2. Run `python3 osint_pipeline.py` and inspect both stdout logs (`UTC` timestamps, graceful offline API key check, SHA-256 report digest) and generated artifacts (`merged_assets.csv`, `osint_report.md`).
3. Modify the pipeline to add an automated **diff check** against a previous baseline CSV so newly discovered subdomains trigger an alert line.

## 6. Commands or Scripts

```bash
mkdir -p ~/osint-labs/lab-06-automation && cd ~/osint-labs/lab-06-automation

cat << 'EOF' > osint_pipeline.py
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
    for entry in json.loads(path.read_text(encoding="utf-8")):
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
    with path.open(newline="", encoding="utf-8") as f:
        return {
            row["ip"].strip(): {
                "asn": row["asn"].strip(),
                "org": row["org"].strip(),
                "ownership": row["ownership"].strip(),
            }
            for row in csv.DictReader(f)
        }

def extract_and_normalize_iocs(raw_text: str) -> dict[str, list[str]]:
    return {
        "ipv4_defanged": sorted({defang(m) for m in IPV4_RE.findall(raw_text)}),
        "domains_defanged": sorted({defang(m.lower()) for m in DOMAIN_RE.findall(raw_text)}),
        "sha256": sorted({m.lower() for m in SHA256_RE.findall(raw_text)}),
    }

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
    print(report_md.read_text(encoding="utf-8"))
    print("Normalized IOCs:", json.dumps(iocs, indent=2))

if __name__ == "__main__":
    wd = Path("./sample_data")
    wd.mkdir(parents=True, exist_ok=True)
    (wd / "ct_export.json").write_text(json.dumps([
        {"name_value": "*.helios-logistics.example\nvpn-eu.helios-logistics.example"},
        {"name_value": "staging-api.helios-logistics.example\nwww.helios-logistics.example"},
    ]), encoding="utf-8")
    (wd / "subfinder.jsonl").write_text("\n".join([
        json.dumps({"host": "www.helios-logistics.example", "source": "crtsh"}),
        json.dumps({"host": "sso.helios-logistics.example", "source": "rapiddns"}),
        json.dumps({"host": "vpn-eu.helios-logistics.example", "source": "certspotter"}),
        json.dumps({"host": "old-dev.helios-logistics.example", "source": "waybackarchive"}),
    ]), encoding="utf-8")
    (wd / "passive_dns.json").write_text(json.dumps({
        "www.helios-logistics.example": "203.0.113.10",
        "sso.helios-logistics.example": "192.0.2.25",
        "vpn-eu.helios-logistics.example": "192.0.2.30",
        "staging-api.helios-logistics.example": "198.51.100.14",
        "old-dev.helios-logistics.example": "UNRESOLVED",
    }), encoding="utf-8")
    (wd / "asn_enrichment.csv").write_text(
        "ip,asn,org,ownership\n"
        "203.0.113.10,AS64501,ExampleCDN Edge,Shared CDN\n"
        "192.0.2.25,AS64510,Helios Logistics Net,Org-Owned\n"
        "192.0.2.30,AS64510,Helios Logistics Net,Org-Owned\n"
        "198.51.100.14,AS64520,ExampleCloud IaaS,Cloud Shared\n",
        encoding="utf-8",
    )
    (wd / "incident_notes.txt").write_text(
        "Alert observed callback to https://helios-login.example/auth at 198.51.100.42 "
        "delivering loader sha256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 "
        "and secondary domain staging-api.helios-logistics.example.",
        encoding="utf-8",
    )
    run_pipeline(wd)
EOF

python3 osint_pipeline.py
```

## 7. Expected Output

Observed output from executing `osint_pipeline.py` locally on Python 3:

```text
2026-12-09 09:12:45,675Z [INFO] Optional API key OSINT_CT_API_KEY not set; running in offline/local-dataset mode.
2026-12-09 09:12:45,677Z [INFO] Pipeline complete: 6 assets -> osint_report.md (sha256:535f0d2878ee7ecd)
# Automated OSINT Pipeline Report (2026-12-09T09:12:45Z)

- **Unique FQDNs Discovered:** 6
- **Defanged IPs Extracted:** 1
- **SHA-256 Hashes Extracted:** 1

## Prioritized Asset Inventory
| FQDN | IP | ASN | Org | Tier | Sources |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `helios-logistics[.]example` | `UNRESOLVED` | N/A | Unknown | Tier-3 (Standard) | ct_log |
| `old-dev[.]helios-logistics[.]example` | `UNRESOLVED` | N/A | Unknown | Tier-2 (Shadow/Dev) | waybackarchive |
| `sso[.]helios-logistics[.]example` | `192[.]0[.]2[.]25` | AS64510 | Helios Logistics Net | Tier-1 (High) | rapiddns |
| `staging-api[.]helios-logistics[.]example` | `198[.]51[.]100[.]14` | AS64520 | ExampleCloud IaaS | Tier-1 (High) | ct_log |
| `vpn-eu[.]helios-logistics[.]example` | `192[.]0[.]2[.]30` | AS64510 | Helios Logistics Net | Tier-1 (High) | certspotter,ct_log |
| `www[.]helios-logistics[.]example` | `203[.]0[.]113[.]10` | AS64501 | ExampleCDN Edge | Tier-3 (Standard) | crtsh,ct_log |

Normalized IOCs: {
  "ipv4_defanged": [
    "198[.]51[.]100[.]42"
  ],
  "domains_defanged": [
    "helios-login[.]example",
    "staging-api[.]helios-logistics[.]example"
  ],
  "sha256": [
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ]
}
```

## 8. Analysis Questions

1. Why does `vpn-eu[.]helios-logistics[.]example` list `certspotter,ct_log` in the `Sources` column, and how does tracking multi-source provenance aid Admiralty source evaluation?
2. Why should `os.environ.get("OSINT_CT_API_KEY")` fail gracefully to offline mode rather than hardcoding credentials or crashing silently?
3. What safeguards must be added before connecting this pipeline to live external HTTP APIs (e.g., `crt.sh` or RDAP) on a scheduled daily cron job?

## 9. Validation Checklist

- [ ] `sample_data/merged_assets.csv` created with 6 deduplicated FQDNs and ASN columns.
- [ ] `sample_data/osint_report.md` generated with UTC timestamp, defanged indicators, and SHA-256 digest logged.
- [ ] All extracted IPv4s, domains, and SHA-256 hashes deduplicated and normalized cleanly.
- [ ] Zero API keys hardcoded anywhere in source code.

## 10. Cleanup Instructions

```bash
rm -rf ~/osint-labs/lab-06-automation
```

## 11. References

- Python 3 Standard Library (`csv`, `json`, `hashlib`, `logging`) — [https://docs.python.org/3/library/](https://docs.python.org/3/library/)
- ProjectDiscovery Subfinder JSONL Output — [https://docs.projectdiscovery.io/tools/subfinder/running](https://docs.projectdiscovery.io/tools/subfinder/running)
- `jq` JSON Processor Manual — [https://jqlang.github.io/jq/manual/](https://jqlang.github.io/jq/manual/)
