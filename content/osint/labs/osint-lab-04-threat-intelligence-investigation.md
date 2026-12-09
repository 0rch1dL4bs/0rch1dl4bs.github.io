---
title: "OSINT-LAB-04: Threat Intelligence Investigation & MITRE ATT&CK Mapping"
linkTitle: "OSINT-LAB-04: CTI & ATT&CK"
weight: 40
description: "Workshop-oriented CTI lab: extract, defang, and normalize IOCs from synthetic incident telemetry, enrich indicators against a local threat feed table, map behaviors to MITRE ATT&CK, and draft a TLP:AMBER summary."
category: "OSINT & CTI"
tags:
  - "osint"
  - "lab"
  - "cti"
  - "iocs"
  - "mitre-attack"
  - "tlp"
---

## 1. Lab Objectives

1. Extract raw IPv4, domain, and SHA-256 indicators from unstructured incident telemetry and **defang/normalize** them safely.
2. Enrich indicators against contextual metadata (`ASN`, `shared_cdn`, `age_days`, Admiralty grade) to decide which IOCs are safe for defensive blocking vs. further monitoring.
3. Map observed behaviors accurately to **MITRE ATT&CK** tactics and sub-techniques and prepare a `TLP:AMBER` CTI summary.

## 2. Required Knowledge

- [01. IOCs, TTPs & MITRE ATT&CK Mapping](/osint/threat-intelligence/01-iocs-ttps-and-mitre-attack/)
- [02. Threat Actor Profiling, Campaigns & Intelligence Feeds](/osint/threat-intelligence/02-threat-actor-profiling-campaigns-and-feeds/)

## 3. Environment and Prerequisites

- Debian/Ubuntu/Kali Linux with Python 3.10+.
- 100% safe synthetic telemetry using RFC 2606 domains and RFC 5737 IPs.

## 4. Scenario and Background

Your SOC escalated four log lines from a simulated phishing-to-loader incident targeting fictional **Helios Logistics Group**. Your task as the CTI analyst is to turn these raw log snippets into validated, defanged indicators, identify gaps (`billing-helios[.]example` has no prior feed hit!), map the intrusion chain to MITRE ATT&CK, and recommend detections high on the Pyramid of Pain.

## 5. Step-by-Step Activities

1. Create `lab04_cti_enrichment.py` in `~/osint-labs/lab-04-cti/`.
2. Execute the script to extract, normalize, defang, enrich, and ATT&CK-map the synthetic incident telemetry.
3. Evaluate each enriched IOC's `shared_cdn` flag and Admiralty grade to determine recommended SOC action (Block with TTL vs. Hunt/Monitor).
4. Draft a 1-paragraph `TLP:AMBER` BLUF summary pairing IOC blocking with behavioral `T1539` / `T1059.001` defenses.

## 6. Commands or Scripts

```bash
mkdir -p ~/osint-labs/lab-04-cti && cd ~/osint-labs/lab-04-cti

cat << 'EOF' > lab04_cti_enrichment.py
#!/usr/bin/env python3
import json
import re

RAW_TELEMETRY = """
2026-11-28T14:02:11Z CT_LOG issuer=LetsEncrypt domain=helios-login.example
2026-11-28T16:40:00Z MAIL_GW click url=https://helios-login.example/sso/auth src=sender@billing-helios.example
2026-11-28T16:41:12Z PROXY dst_ip=198.51.100.42 uri=/sso/session_capture
2026-11-28T16:45:05Z EDR file_download sha256=a3f5c9108b2d4e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f proc=powershell.exe
"""

LOCAL_FEED_DB = {
    "198.51.100.42": {"asn": "AS64512", "org": "ExampleVPS", "feed_tag": "credential_harvester", "shared_cdn": False, "grade": "B2"},
    "helios-login.example": {"age_days": 2, "feed_tag": "brand_lookalike", "grade": "A1"},
    "a3f5c9108b2d4e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f": {"family": "SyntheticLoader", "grade": "B1"},
}

ATTACK_MAP = [
    {"evidence": "New lookalike domain helios-login[.]example with CT cert", "tactic": "Resource Development", "technique": "T1583.001"},
    {"evidence": "Malicious SSO link clicked from invoice email", "tactic": "Initial Access", "technique": "T1566.002"},
    {"evidence": "Session cookie capture endpoint /sso/session_capture", "tactic": "Credential Access", "technique": "T1539"},
    {"evidence": "PowerShell execution fetching SyntheticLoader", "tactic": "Execution", "technique": "T1059.001"},
]

def defang(s: str) -> str:
    return s.replace("https://", "hxxps://").replace(".", "[.]").replace("@", "[@]")

def main():
    ips = sorted(set(re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", RAW_TELEMETRY)))
    domains = sorted(set(re.findall(r"\b[a-z0-9-]+\.example\b", RAW_TELEMETRY)))
    hashes = sorted(set(re.findall(r"\b[a-f0-9]{64}\b", RAW_TELEMETRY)))

    print("=== Enriched & Defanged IOCs (TLP:AMBER) ===")
    for item in ips + domains + hashes:
        meta = LOCAL_FEED_DB.get(item, {"note": "no_local_feed_match", "grade": "F6"})
        print(f"  {defang(item):36s} | {json.dumps(meta)}")

    print("\n=== MITRE ATT&CK Behavior Mapping ===")
    for row in ATTACK_MAP:
        print(f"  [{row['technique']}] ({row['tactic']}): {row['evidence']}")

if __name__ == "__main__":
    main()
EOF

python3 lab04_cti_enrichment.py
```

## 7. Expected Output

Observed output from executing `lab04_cti_enrichment.py` locally on Python 3:

```text
=== Enriched & Defanged IOCs (TLP:AMBER) ===
  198[.]51[.]100[.]42                  | {"asn": "AS64512", "org": "ExampleVPS", "feed_tag": "credential_harvester", "shared_cdn": false, "grade": "B2"}
  billing-helios[.]example             | {"note": "no_local_feed_match", "grade": "F6"}
  helios-login[.]example               | {"age_days": 2, "feed_tag": "brand_lookalike", "grade": "A1"}
  a3f5c9108b2d4e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f | {"family": "SyntheticLoader", "grade": "B1"}

=== MITRE ATT&CK Behavior Mapping ===
  [T1583.001] (Resource Development): New lookalike domain helios-login[.]example with CT cert
  [T1566.002] (Initial Access): Malicious SSO link clicked from invoice email
  [T1539] (Credential Access): Session cookie capture endpoint /sso/session_capture
  [T1059.001] (Execution): PowerShell execution fetching SyntheticLoader
```

## 8. Analysis Questions

1. Why was `billing-helios[.]example` automatically graded `F6`? What passive checks should you run before deciding whether it is spoofed or actor-controlled?
2. Why is `shared_cdn: false` on `198[.]51[.]100[.]42` a critical prerequisite before pushing an IP block rule to perimeter firewalls?
3. According to the **Pyramid of Pain**, why will defending against `T1539` (FIDO2/WebAuthn MFA) and `T1059.001` (PowerShell Script Block Logging + Constrained Language Mode) outlast blocking SHA-256 `a3f5c910...`?

## 9. Validation Checklist

- [ ] Every emitted IP, domain, and URL is safely defanged (`[.]`, `hxxps://`).
- [ ] All four indicators extracted and enriched cleanly (including graceful handling of unknown `billing-helios[.]example`).
- [ ] All four observed behaviors mapped to exact MITRE ATT&CK sub-technique IDs.
- [ ] Report header specifies `TLP:AMBER` handling rules and indicator expiration TTL.

## 10. Cleanup Instructions

```bash
rm -rf ~/osint-labs/lab-04-cti
```

## 11. References

- MITRE ATT&CK Enterprise Matrix — [https://attack.mitre.org/](https://attack.mitre.org/)
- OASIS STIX 2.1 Documentation — [https://oasis-open.github.io/cti-documentation/](https://oasis-open.github.io/cti-documentation/)
- FIRST TLP 2.0 — [https://www.first.org/tlp/](https://www.first.org/tlp/)
