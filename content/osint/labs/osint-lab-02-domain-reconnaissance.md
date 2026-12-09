---
title: "OSINT-LAB-02: Domain Reconnaissance & Attack Surface Inventory"
linkTitle: "OSINT-LAB-02: Domain Recon"
weight: 20
description: "Hands-on passive reconnaissance workshop using a prepared synthetic dataset for helios-logistics.example: Certificate Transparency parsing, subdomain deduplication, passive DNS, ASN classification, and attack surface prioritization."
category: "OSINT & CTI"
tags:
  - "osint"
  - "lab"
  - "reconnaissance"
  - "dns"
  - "certificate-transparency"
  - "asn"
---

## 1. Lab Objectives

1. Parse a realistic **Certificate Transparency (CT) JSON export** and **Subfinder JSONL output** to extract, clean, and deduplicate subdomains.
2. Correlate discovered FQDNs with **passive DNS** and **ASN/organization ownership** data to distinguish org-owned infrastructure from shared CDNs and cloud IaaS.
3. Produce a risk-prioritized **Attack Surface Inventory** (Tier 1 / Tier 2 / Tier 3) without sending a single unauthorized packet to external servers.

## 2. Required Knowledge

- [01. Passive vs. Active Reconnaissance](/osint/reconnaissance-footprinting/01-passive-and-active-reconnaissance/)
- [02. DNS Enumeration, Certificate Transparency & ASN Mapping](/osint/reconnaissance-footprinting/02-dns-certificate-transparency-and-asn/)

## 3. Environment and Prerequisites

- Debian/Ubuntu/Kali Linux with `jq`, `python3`, `dig`, and `sort`.
- 100% safe local synthetic dataset using RFC 2606 (`helios-logistics.example`) and RFC 5737 documentation IPs (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).

## 4. Scenario and Background

Continuing the passive assessment for fictional **Helios Logistics Group**, you received exported passive artifacts from CT logs (`ct_export.json`), `subfinder` (`subfinder.jsonl`), passive DNS (`passive_dns.json`), and RIR/ASN lookups (`asn_enrichment.csv`). Your goal is to normalize these raw artifacts into a prioritized external attack-surface inventory and flag high-priority assets for internal IT review.

## 5. Step-by-Step Activities

1. Create the synthetic dataset locally in `~/osint-labs/lab-02-recon/`.
2. Extract and clean unique hostnames from `ct_export.json` and `subfinder.jsonl` using `jq` and standard POSIX tools.
3. Join FQDNs against `passive_dns.json` and `asn_enrichment.csv` using Python to separate Org-Owned (`AS64510`), Shared Cloud (`AS64520`), Shared CDN (`AS64501`), and Unresolved (`NXDOMAIN`/historical) hosts.
4. Optional safe live DNS exercise: run `dig` against RFC 2606 `example.com` to observe real `A`, `AAAA`, `NS`, and `TXT` records.

## 6. Commands or Scripts

```bash
mkdir -p ~/osint-labs/lab-02-recon && cd ~/osint-labs/lab-02-recon

# 1. Seed synthetic passive reconnaissance dataset (RFC 2606 / RFC 5737 safe)
cat << 'EOF' > ct_export.json
[
  {"name_value": "*.helios-logistics.example\nvpn-eu.helios-logistics.example"},
  {"name_value": "staging-api.helios-logistics.example\nwww.helios-logistics.example"}
]
EOF

cat << 'EOF' > subfinder.jsonl
{"host":"www.helios-logistics.example","source":"crtsh"}
{"host":"sso.helios-logistics.example","source":"rapiddns"}
{"host":"vpn-eu.helios-logistics.example","source":"certspotter"}
{"host":"old-dev.helios-logistics.example","source":"waybackarchive"}
EOF

cat << 'EOF' > passive_dns.json
{
  "www.helios-logistics.example": "203.0.113.10",
  "sso.helios-logistics.example": "192.0.2.25",
  "vpn-eu.helios-logistics.example": "192.0.2.30",
  "staging-api.helios-logistics.example": "198.51.100.14",
  "old-dev.helios-logistics.example": "UNRESOLVED"
}
EOF

cat << 'EOF' > asn_enrichment.csv
ip,asn,org,ownership
203.0.113.10,AS64501,ExampleCDN Edge,Shared CDN
192.0.2.25,AS64510,Helios Logistics Net,Org-Owned
192.0.2.30,AS64510,Helios Logistics Net,Org-Owned
198.51.100.14,AS64520,ExampleCloud IaaS,Cloud Shared
EOF

# 2. Extract and deduplicate unique FQDNs using jq
{
  jq -r '.[].name_value' ct_export.json
  jq -r '.host' subfinder.jsonl
} | sed 's/^\*\.//' | tr '[:upper:]' '[:lower:]' | sort -u > unique_fqdns.txt

echo "=== Deduplicated FQDNs ==="
cat unique_fqdns.txt

# 3. Correlate passive DNS + ASN ownership + risk tier
python3 - << 'PY'
import csv, json
pdns = json.load(open("passive_dns.json"))
asn = {r["ip"]: r for r in csv.DictReader(open("asn_enrichment.csv"))}
print("\n=== Prioritized Attack Surface Inventory ===")
for h in open("unique_fqdns.txt").read().splitlines():
    ip = pdns.get(h, "UNRESOLVED")
    info = asn.get(ip, {"asn": "N/A", "org": "Unknown", "ownership": "Unverified"})
    tier = "Tier-1 (Auth/Edge)" if any(k in h for k in ("vpn", "sso", "api")) else (
        "Tier-2 (Shadow/Dev)" if any(k in h for k in ("dev", "staging", "old")) else "Tier-3 (Standard)"
    )
    print(f"{h:38s} | {ip:14s} | {info['asn']:7s} | {info['ownership']:12s} | {tier}")
PY
```

## 7. Expected Output

Observed output on Debian/Ubuntu Linux with `jq` and Python 3 (verified locally via the matching pipeline):

```text
=== Deduplicated FQDNs ===
helios-logistics.example
old-dev.helios-logistics.example
sso.helios-logistics.example
staging-api.helios-logistics.example
vpn-eu.helios-logistics.example
www.helios-logistics.example

=== Prioritized Attack Surface Inventory ===
helios-logistics.example               | UNRESOLVED     | N/A     | Unverified   | Tier-3 (Standard)
old-dev.helios-logistics.example       | UNRESOLVED     | N/A     | Unverified   | Tier-2 (Shadow/Dev)
sso.helios-logistics.example           | 192.0.2.25     | AS64510 | Org-Owned    | Tier-1 (Auth/Edge)
staging-api.helios-logistics.example   | 198.51.100.14  | AS64520 | Cloud Shared | Tier-1 (Auth/Edge)
vpn-eu.helios-logistics.example        | 192.0.2.30     | AS64510 | Org-Owned    | Tier-1 (Auth/Edge)
www.helios-logistics.example           | 203.0.113.10   | AS64501 | Shared CDN   | Tier-3 (Standard)
```

## 8. Analysis Questions

1. Why should `vpn-eu.helios-logistics.example` and `staging-api.helios-logistics.example` be prioritized ahead of `www.helios-logistics.example` during an authorized security review?
2. Why would running a port scan against `203.0.113.10` (`AS64501`, Shared CDN) violate standard Rules of Engagement even if `www.helios-logistics.example` is in scope?
3. What specific vulnerability class should defenders investigate when a historical Wayback subdomain like `old-dev.helios-logistics.example` has a stale `CNAME` pointing to an unclaimed cloud service?

## 9. Validation Checklist

- [ ] Wildcard prefix `*.` stripped cleanly from `ct_export.json`.
- [ ] All 6 unique FQDNs deduplicated and sorted lowercase.
- [ ] Each host mapped to IP, ASN, ownership category, and risk tier.
- [ ] Zero active packets sent to unauthorized external infrastructure.

## 10. Cleanup Instructions

```bash
rm -rf ~/osint-labs/lab-02-recon
```

## 11. References

- RFC 9162 (Certificate Transparency v2.0) — [https://datatracker.ietf.org/doc/html/rfc9162](https://datatracker.ietf.org/doc/html/rfc9162)
- ProjectDiscovery Subfinder Documentation — [https://docs.projectdiscovery.io/tools/subfinder/overview](https://docs.projectdiscovery.io/tools/subfinder/overview)
- RIPEstat Data API — [https://stat.ripe.net/docs/02.data-api/](https://stat.ripe.net/docs/02.data-api/)
