---
title: "DNS, DoH & Dynamic DNS"
linkTitle: "02. DNS, DoH & DDNS"
description: "DNS resolution, router DNS caching, encrypted DNS over HTTPS (DoH) with root CAs, and automated Dynamic DNS on MikroTik & Cisco."
weight: 2
category: "Network Services"
tags: ["dns", "doh", "ddns", "mikrotik", "cisco", "security", "intermediate", "network-services"]
---

## 1. Overview

The **Domain Name System (DNS)** translates human-readable hostnames (such as `www.orchidlabs.local` or `google.com`) into routable IPv4 (`A`) and IPv6 (`AAAA`) addresses. Traditional DNS runs unencrypted over **UDP port 53** (falling back to **TCP port 53** for responses exceeding 512 bytes, EDNS0 truncation, or zone transfers).

In modern edge networks, network engineers manage three distinct DNS capabilities on routers:

1. **Local DNS Caching & Forwarding:** Speeding up LAN lookups, hosting local static records, and optionally intercepting rogue DNS traffic via transparent DNS redirection.
2. **DNS over HTTPS (DoH — RFC 8484):** Encrypting upstream DNS queries inside HTTPS (TCP/443) tunnels to prevent ISP eavesdropping, DNS hijacking, and Man-in-the-Middle (MitM) tampering.
3. **Dynamic DNS (DDNS):** Automatically updating a public DNS hostname whenever an ISP reassigns a dynamic public IPv4 address.

---

## 2. DNS Resolution Architecture

When a LAN client resolves a domain name, its stub resolver delegates recursive traversal to a caching resolver (often the edge router or an internal DNS server), which walks the global DNS hierarchy if the record is not cached.

```mermaid
sequenceDiagram
    participant C as LAN Client
    participant R as Edge Router / Caching Resolver
    participant Root as Root Server (.)
    participant TLD as TLD Server (.com)
    participant Auth as Authoritative NS

    C->>R: 1. Query: www.example.com? (UDP 53)
    Note over R: Checks local static & cache first
    R->>Root: Iterative query
    Root-->>R: 2. Referral to .com NS
    R->>TLD: Iterative query
    TLD-->>R: 3. Referral to example.com NS
    R->>Auth: Iterative query
    Auth-->>R: 4. Answer: 93.184.216.34 (TTL)
    R-->>C: 5. Cached & returned to LAN Client
```

### Common DNS Record Types

| Record | Purpose | Example |
| :--- | :--- | :--- |
| **`A`** | Maps hostname to IPv4 address | `web.orchidlabs.local -> 192.168.10.20` |
| **`AAAA`** | Maps hostname to IPv6 address | `cloudflare-dns.com -> 2606:4700::6810:f8f9` |
| **`CNAME`** | Alias pointing one domain name to another | `www.example.com -> example.com` |
| **`MX`** | Mail exchanger servers with priority | `10 mail.example.com` |
| **`TXT`** | Arbitrary text (SPF, DKIM, DMARC, domain verification) | `"v=spf1 include:_spf.example.com ~all"` |
| **`PTR`** | Reverse DNS lookup (IP address to hostname) | `1.1.1.1.in-addr.arpa -> one.one.one.one` |

---

## 3. DNS over HTTPS (DoH) Architecture & Security

Plaintext UDP/53 queries reveal every domain visited by your network to intermediate transit providers and can be spoofed or redirected. **DNS over HTTPS (DoH)** encapsulates DNS wire-format messages inside standard TLS-encrypted HTTP/2 requests on **TCP port 443**.

```mermaid
sequenceDiagram
    autonumber
    participant Client as LAN Client
    participant Router as MikroTik Router (DoH Proxy)
    participant DoH as Upstream DoH Resolver (1.1.1.1:443)

    Client->>Router: Standard DNS Query (UDP 53, LAN only)
    Note over Router: Cache miss; validates DoH cert via imported Root CA
    Router->>DoH: HTTPS POST /dns-query (TCP 443, TLS Encrypted)
    DoH-->>Router: HTTPS 200 OK (Encrypted DNS Answer)
    Router-->>Client: Standard DNS Reply (UDP 53)
```

### Critical Security Considerations

1. **Always Enable Certificate Verification (`verify-doh-cert=yes`):** Without TLS certificate validation against trusted Root CA certificates, DoH offers encryption *without authentication*, leaving the router vulnerable to active MitM interception.
2. **Protect `allow-remote-requests=yes` From the WAN:** For LAN clients to use the router as their DNS/DoH proxy, `allow-remote-requests=yes` must be enabled. **Never leave UDP/TCP port 53 open on the WAN interface** — an exposed open resolver will be abused in **DNS amplification DDoS attacks** and exhaust your router CPU and uplink. Always drop incoming port 53 on the `input` chain from WAN interfaces.
3. **Bootstrap Resolution Chicken-and-Egg Problem:** If your DoH URL uses a hostname (e.g., `https://cloudflare-dns.com/dns-query` or `https://dns.google/dns-query`), the router must know the IP of that hostname *before* DoH is active. Solve this either by:
   - Adding **static DNS entries** for the DoH FQDN, **or**
   - Using an IP-based DoH endpoint whose TLS certificate includes the IP SAN (such as `https://1.1.1.1/dns-query` for Cloudflare), **or**
   - Keeping a traditional bootstrap DNS server IP (RouterOS uses it strictly to resolve the DoH FQDN, then sends all client queries over DoH).
4. **Accurate System Clock:** TLS certificate validation depends on valid `NotBefore`/`NotAfter` dates. Ensure [NTP Time Synchronization](/networking/03-network-services/03-ntp-time-synchronization/) is working before troubleshooting SSL errors.

---

## 4. Dynamic DNS (DDNS) Architecture

Residential broadband and many business PPPoE/DHCP links receive **dynamic public IPv4 addresses** that change after modem reboots or ISP lease renewals. **DDNS** bridges this gap so VPN peers, remote admins, and self-hosted services can always reach the router via a stable FQDN.

```mermaid
flowchart TD
    ISP["ISP Dynamic WAN"]
    EDGE["Edge Router<br/>1. Detects WAN IP change (e.g. 203.0.113.45)<br/>2. Sends authenticated update (IP Cloud / dns-update / HTTPS webhook)"]
    DDNS["DDNS Provider<br/>3. Updates A record: branch1.ddns.example → 203.0.113.45"]
    ADM["Remote Admin / VPN Peer<br/>Resolves branch1.ddns.example"]

    ISP --> EDGE --> DDNS --> ADM
```

---

## 5. Vendor Configurations

### MikroTik RouterOS Configuration

> **RouterOS v6 vs v7 Note:** Native DoH support was introduced in **RouterOS v6.47** and carries directly into **RouterOS v7**. In RouterOS v7.13+, MikroTik added built-in root CA management and `adlist` / `/ip dns forwarders` (v7.17+) for conditional domain forwarding, whereas v6 requires importing a PEM root certificate manually via `/tool fetch`.

#### 1. Basic Router DNS Caching & Static Entries

```routeros
# Configure upstream resolvers and allow LAN clients to query the router
/ip dns set servers=1.1.1.1,8.8.8.8 allow-remote-requests=yes cache-size=4096KiB

# Add internal static DNS entries
/ip dns static add name=router.orchidlabs.local address=192.168.10.1
/ip dns static add name=nas.orchidlabs.local address=192.168.10.20

# CRITICAL: Block external DNS queries arriving on the WAN interface
/ip firewall filter
add chain=input in-interface=ether1 protocol=udp dst-port=53 action=drop comment="Drop WAN DNS UDP"
add chain=input in-interface=ether1 protocol=tcp dst-port=53 action=drop comment="Drop WAN DNS TCP"
```

#### 2. Transparent DNS Redirection (Enforcing Router DNS)

Force LAN clients with hardcoded external DNS servers (e.g., `8.8.8.8`) to transparently use the router's DNS cache/DoH resolver:

```routeros
/ip firewall nat
add chain=dstnat in-interface=ether2 protocol=udp dst-port=53 action=redirect to-ports=53 comment="Force LAN DNS UDP to Router"
add chain=dstnat in-interface=ether2 protocol=tcp dst-port=53 action=redirect to-ports=53 comment="Force LAN DNS TCP to Router"
```

#### 3. DNS over HTTPS (DoH) Setup

**Option A — Cloudflare via IP Endpoint (Simple, No Static Bootstrap Required):**

```routeros
# 1. Fetch and import DigiCert Global Root CA (valid until Nov 2031)
/tool fetch url=https://cacerts.digicert.com/DigiCertGlobalRootCA.crt.pem
/certificate import file-name=DigiCertGlobalRootCA.crt.pem passphrase=""

# 2. Enable DoH with strict TLS verification and clear plaintext servers
/ip dns set servers="" use-doh-server=https://1.1.1.1/dns-query verify-doh-cert=yes allow-remote-requests=yes
```

*(For malware-blocking DoH via Cloudflare for Families, substitute `https://1.1.1.2/dns-query`.)*

**Option B — FQDN Endpoint (Cloudflare or Google DoH with Static Bootstrap Records):**

```routeros
# 1. Fetch and import the Mozilla/cURL CA bundle
/tool fetch url=https://curl.se/ca/cacert.pem
/certificate import file-name=cacert.pem passphrase=""

# 2a. For Cloudflare FQDN: add static bootstrap A/AAAA records
/ip dns static add name=cloudflare-dns.com address=104.16.248.249
/ip dns static add name=cloudflare-dns.com address=104.16.249.249
/ip dns set servers="" use-doh-server=https://cloudflare-dns.com/dns-query verify-doh-cert=yes allow-remote-requests=yes

# 2b. Alternative — Google DoH (Google requires FQDN, not bare IP):
# /ip dns static add name=dns.google address=8.8.8.8
# /ip dns static add name=dns.google address=8.8.4.4
# /ip dns set servers="" use-doh-server=https://dns.google/dns-query verify-doh-cert=yes allow-remote-requests=yes
```

**Verify & Troubleshoot DoH on MikroTik:**

```routeros
# 1. Run Torch on WAN (ether1) — confirm traffic goes to TCP/443 instead of UDP/53
/tool torch interface=ether1 port=any protocol=any

# 2. Enable temporary DNS debug logging if errors occur
/system logging add topics=dns action=memory

# 3. Inspect cache and active DNS settings
/ip dns print
/ip dns cache print
```

| Common RouterOS DoH Log Error | Root Cause | Resolution |
| :--- | :--- | :--- |
| `SSL: handshake failed: unable to get local issuer certificate (6)` | Missing Root CA certificate or wrong system date/time | Import the provider's Root CA PEM and verify `/system clock print` |
| `DoH server connection error: resolving error` | Router cannot resolve the DoH FQDN (or bare IP entered without `https://`) | Add static DNS entries for the DoH hostname and ensure full `https://.../dns-query` URL |
| `DoH server connection error: connection timeout` | Exhausted concurrent DoH queries/TCP sessions under heavy load | Increase `max-concurrent-queries` and `max-concurrent-tcp-sessions` in `/ip dns` |

#### 4. Dynamic DNS (DDNS) on MikroTik

**Method 1 — Native MikroTik IP Cloud (Zero External Dependencies):**

```routeros
/ip cloud set ddns-enabled=yes ddns-update-interval=5m
/ip cloud force-update
/ip cloud print
# Outputs a permanent FQDN such as: <serial>.sn.mynetname.net
```

**Method 2 — Scheduled Webhook Fetch (e.g., MyTunnel / DuckDNS / Custom HTTPS Token):**

```routeros
# Add a scheduler entry to refresh the public IP every 10 minutes
/system scheduler add name=ddns-webhook interval=10m on-event={
    /tool fetch url="https://ddns.provider.example/update/<YOUR_HOST>/<YOUR_API_TOKEN>" mode=https keep-result=no
}
```

*(Equivalent Linux / OpenWRT cron job: `*/10 * * * * wget -qO /dev/null "https://ddns.provider.example/update/<YOUR_HOST>/<YOUR_API_TOKEN>"`)*

**Method 3 — Interface IP Change Detection Script (`/tool dns-update` for FreeDDNS / ChangeIP):**

Store the following script under `/system script` (named `ddns-update`) and run it on a 5-minute scheduler so updates fire *only* when the WAN IP actually changes:

```routeros
# --- User Configuration (Replace with your own credentials) ---
:local ddnsuser "<YOUR_USERNAME>"
:local ddnspass "<YOUR_PASSWORD_OR_KEY>"
:local ddnshost "branch1.ddns.example"
:local ddnsinterface "pppoe-out1"
# --------------------------------------------------------------

:global ddnslastip
:if ([:len [/interface find name=$ddnsinterface]] = 0) do={
    :log warning "DDNS: Interface $ddnsinterface not found."
} else={
    :local ddnsip [/ip address get [/ip address find interface=$ddnsinterface] address]
    :if ([:typeof $ddnslastip] = "nothing") do={ :set ddnslastip "0.0.0.0/0" }

    :if ([:typeof $ddnsip] = "nothing") do={
        :log warning "DDNS: No IPv4 address assigned on $ddnsinterface."
    } else={
        :if ($ddnsip != $ddnslastip) do={
            :local cleanip [:pick $ddnsip 0 [:find $ddnsip "/"]]
            /tool dns-update name=$ddnshost address=$cleanip key-name=$ddnsuser key=$ddnspass
            :set ddnslastip $ddnsip
            :log info "DDNS: Updated $ddnshost to $cleanip"
        }
    }
}
```

---

### Cisco IOS Configuration

Cisco IOS routers primarily operate as **DNS clients** (resolving hostnames entered in CLI tools like `ping` or `traceroute`) or lightweight **local DNS servers/forwarders**. Enterprise Cisco environments typically run dedicated DNS/DoH resolvers (such as Cisco Umbrella, BIND9, or Unbound) rather than terminating DoH directly on IOS.

#### 1. Cisco IOS DNS Client & Static Host Table

```cisco
configure terminal

! Enable DNS resolution (disable with "no ip domain-lookup" in offline labs)
ip domain-lookup

! Configure default domain suffix and upstream DNS servers
ip domain-name orchidlabs.local
ip name-server 1.1.1.1 8.8.8.8

! Optional: Local static host entries (equivalent to /etc/hosts)
ip host R1 192.168.10.1
ip host WEB-SRV 172.16.0.10
```

#### 2. Cisco IOS Lightweight DNS Server (Caching/Forwarding)

```cisco
configure terminal
ip dns server
ip name-server 1.1.1.1
ip host portal.orchidlabs.local 192.168.10.50
```

#### 3. Cisco IOS DDNS Update Method (HTTP-Based)

```cisco
ip ddns update method MY_DDNS
 HTTP
  add https://<YOUR_USER>:<YOUR_PASS>@members.dyndns.org/nic/update?hostname=<h>&myip=<a>
 interval maximum 1 0 0 0
exit

interface GigabitEthernet0/1
 ip ddns update hostname branch1.ddns.example
 ip ddns update MY_DDNS
exit
```

#### 4. Verification Commands (Cisco IOS)

```cisco
show hosts
show ip dns view
ping www.example.com
```
