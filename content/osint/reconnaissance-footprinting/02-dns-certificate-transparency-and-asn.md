---
title: "DNS Enumeration, Certificate Transparency & ASN Mapping"
linkTitle: "02. DNS, CT Logs & ASN Mapping"
weight: 20
description: "Technical deep dive into DNS record analysis, Certificate Transparency (CT) log pivoting, subdomain discovery, RIR RDAP queries, and BGP/ASN infrastructure mapping."
category: "OSINT & CTI"
tags:
  - "osint"
  - "dns"
  - "certificate-transparency"
  - "asn"
  - "bgp"
  - "rdap"
---

## Learning Objectives

- Extract rich infrastructure intelligence from every major **DNS resource record type**.
- Query and parse **Certificate Transparency (CT) logs** to uncover subdomains, internal naming conventions, and shared-certificate infrastructure pivots.
- Map **Autonomous System Numbers (ASNs)**, announced BGP prefixes, and **RDAP** registration records to separate organization-owned netblocks from third-party CDNs and cloud providers.

---

## 1. DNS Enumeration & Record Intelligence

DNS is a public directory that exposes far more than IP addresses—it reveals email security posture, SaaS vendors, cloud hosting architectures, and verification tokens:

| DNS Record | Technical Meaning | OSINT / CTI Intelligence Value |
| :--- | :--- | :--- |
| **`A` / `AAAA`** | IPv4 / IPv6 host resolution | Maps domains to hosting IPs, cloud regions, or CDN edge networks |
| **`CNAME`** | Canonical alias to another hostname | Reveals SaaS providers (`*.zendesk.com`, `*.github.io`, `*.azurewebsites.net`) and potential **dangling-CNAME subdomain takeover** risks |
| **`MX`** | Mail exchangers | Identifies email security gateways (Proofpoint, Mimecast, Google Workspace, Microsoft 365) |
| **`NS` / `SOA`** | Authoritative nameservers & zone admin metadata | Shared custom nameservers often cluster related domains owned by the same organization or threat actor |
| **`TXT`** | Arbitrary text (SPF, DMARC, domain verification) | **SPF** (`v=spf1 include:... ip4:...`) exposes authorized outbound mail IP ranges & third-party vendors; verification strings (`google-site-verification=`, `atlassian-domain-verification=`) reveal internal SaaS stack! |
| **`CAA`** | Certification Authority Authorization | Lists which CAs are permitted to issue TLS certificates for the domain |
| **`PTR`** | Reverse DNS (`in-addr.arpa`) | Maps IP addresses back to hosting provider hostnames or mail server FQDNs |

### Practical Safe DNS Inspection (`dig` on RFC 2606 `example.com`)
```bash
# Query multiple standard record types cleanly
for rtype in A AAAA MX NS TXT CAA SOA; do
  echo "=== $rtype ==="
  dig +short example.com "$rtype"
done
```

---

## 2. Certificate Transparency (CT) Log Analysis

Under **RFC 6962 / RFC 9162**, publicly trusted Certificate Authorities (Let's Encrypt, DigiCert, Sectigo, Google Trust Services) must append issued TLS certificates to publicly auditable, append-only **Certificate Transparency (CT) logs**.

### Why CT Logs Are an OSINT Goldmine
- **Zero Target Interaction:** Querying CT aggregators (`crt.sh`, Censys, CertSpotter) is **100% passive**.
- **Subdomain & Internal Hostname Discovery:** Organizations frequently issue public Let's Encrypt certificates for internal-sounding subdomains (`vpn-eu.*`, `jira-dev.*`, `k8s-staging.*`) via DNS-01 challenges—immediately recording those names publicly in CT logs!
- **Subject Alternative Name (SAN) Pivoting:** A single multi-domain TLS certificate often lists 10–50 distinct domains in its `SAN` extension, revealing subsidiary brands or clustered adversary phishing domains sharing one certificate.

### Practical CT JSON Processing (`jq`)
```bash
# Example parsing a saved local CT JSON export (identical schema to crt.sh JSON output)
jq -r '.[].name_value' ct_export.json \
  | tr '\n' '\n' \
  | sed 's/^\*\.//' \
  | tr '[:upper:]' '[:lower:]' \
  | sort -u
```
*(Note: `crt.sh` occasionally rate-limits or times out under heavy public load; always save JSON responses locally once retrieved and handle HTTP `429`/`503` gracefully with exponential backoff.)*

---

## 3. ASN, BGP & IP Infrastructure Mapping

An **Autonomous System Number (ASN)** identifies a network operator announcing IPv4/IPv6 CIDR prefixes over **BGP** (e.g., `AS15169` Google, `AS13335` Cloudflare). Mapping an organization's ASNs and RIR registrations (**RDAP** — the modern structured JSON successor to legacy text WHOIS across ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC) tells an analyst **who actually owns an IP block**:

```mermaid
flowchart LR
    ORG["Target Organization / Domain"] --> DNS["A / AAAA / SPF IP Ranges"]
    DNS --> BGP["BGP / ASN Lookup<br/>Team Cymru · RIPEstat · BGPView"]
    BGP --> PREF["Announced CIDR Prefixes"]
    PREF --> CLASS{"Ownership Classification"}
    CLASS -->|"Org-Owned ASN"| DIRECT["Dedicated Enterprise Netblock"]
    CLASS -->|"Cloud / CDN ASN"| SHARED["Shared Infrastructure<br/>(AWS / GCP / Cloudflare — Do NOT Assume Single Tenant!)"]
```

### Passive ASN Verification Using Team Cymru DNS Interface
Team Cymru provides a widely used passive DNS-based IP-to-ASN lookup (for example, reversing `192.0.2.1` to `1.2.0.192.origin.asn.cymru.com`):
```bash
# Passive ASN lookup via standard DNS TXT query (shown with RFC 5737 documentation IP)
dig +short TXT 1.2.0.192.origin.asn.cymru.com
```

---

## 4. Common Mistakes & Limitations

- **Mistake — Attributing Shared Cloud/CDN IPs to One Organization:** Seeing 500 unrelated domains hosted on a Cloudflare IP (`AS13335`) or an AWS ALB IP (`AS16509`) does **not** mean those domains share an owner—this is a classic false-positive pivot error.
- **Mistake — Treating Expired CT Entries as Live Assets:** CT logs are append-only history; certificates from 2019 remain forever even after servers are decommissioned.
- **Limitation — Wildcard Certificates (`*.example.com`):** Organizations using wildcard TLS certificates hide individual subdomain names from CT logs (requiring passive DNS or other public sources).
- **Limitation — GDPR / Privacy WHOIS Redaction:** Modern RDAP/WHOIS records for individual/European domains redact registrant personal names and emails, shifting investigative focus toward technical infrastructure pivots (`NS`, `MX`, `SPF`, `ASN`, CT `SAN`s).

---

## 5. OPSEC & References

- **OPSEC:** Query public CT/RDAP/BGP APIs through rate-limited scripts and cache responses locally; never run bulk DNS zone transfers (`AXFR`) or wordlist brute-forcing against unauthorized domains.
- **References:**
  - RFC 9162 (Certificate Transparency v2.0) — [https://datatracker.ietf.org/doc/html/rfc9162](https://datatracker.ietf.org/doc/html/rfc9162)
  - RFC 7480–7484 (RDAP — Registration Data Access Protocol) — [https://about.rdap.org/](https://about.rdap.org/)
  - RIPEstat Data API Documentation — [https://stat.ripe.net/docs/02.data-api/](https://stat.ripe.net/docs/02.data-api/)
  - Practice hands-on in [OSINT-LAB-02: Domain Reconnaissance](/osint/labs/osint-lab-02-domain-reconnaissance/).
