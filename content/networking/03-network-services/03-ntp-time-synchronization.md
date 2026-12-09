---
title: "NTP Time Synchronization"
linkTitle: "03. NTP Time Synchronization"
description: "Network Time Protocol stratum hierarchy, clock discipline, timezones/DST, and NTP configuration on MikroTik (v6/v7) and Cisco IOS."
weight: 3
category: "Network Services"
tags: ["ntp", "sntp", "mikrotik", "cisco", "beginner", "network-services"]
---

## 1. Overview

**Network Time Protocol (NTP)** (RFC 5905) synchronizes system clocks across routers, switches, firewalls, and servers over **UDP port 123**. Because many embedded network appliances (including most MikroTik RouterBOARD models) lack a battery-backed Real-Time Clock (RTC/BIOS), their clocks reset to a default epoch timestamp on every reboot until synchronized over the network.

Accurate time synchronization across infrastructure is operationally non-negotiable:

- **Security & Forensic Log Correlation:** Correlating firewall drops, BGP flaps, and IDS alerts across multiple devices in a SIEM is impossible if timestamps drift by minutes or hours.
- **TLS / X.509 Certificate Validation:** Protocols like HTTPS, **DoH**, SSTP, and IPsec IKEv2 immediately reject valid certificates if the router's system date falls outside the certificate's validity window.
- **Authentication & Replay Protection:** Kerberos tickets, TOTP/MFA tokens, RADIUS accounting, and NTP/OSPF cryptographic checks require tight clock alignment.
- **Scheduled Maintenance & Policies:** Time-based firewall rules, automated backups, and QoS time windows depend on accurate local time and Daylight Saving Time (DST) handling.

---

## 2. NTP Stratum Hierarchy

NTP organizes time sources into a hierarchical tree called **Strata** (`0` to `15`). The stratum number represents the hop distance from an authoritative reference clock, **not** an absolute measure of quality — though lower stratum values are closer to the physical source.

```text
  Stratum 0   [ Atomic Clock / GPS Receiver / GNSS Radio ]   (Physical Reference — not on IP network)
                                   |
                                   v  (Directly attached via PPS/Serial)
  Stratum 1   [ Primary Time Server (e.g., time.nist.gov) ]  (Authoritative Stratum 1)
                       /                         \
                      v (UDP 123)                 v (UDP 123)
  Stratum 2   [ ISP / Core NTP Server ]    [ Enterprise Core Router ]
                      |                           |
                      v (UDP 123)                 v (UDP 123)
  Stratum 3   [ Edge / Branch Router ]     [ Distribution Switch ]
                      |
                      v (UDP 123)
  Stratum 4   [ Access Switches / Workstations / IoT Clients ]
```

### Stratum Values at a Glance

| Stratum | Meaning |
| :---: | :--- |
| **0** | Physical reference clock (Cesium/Rubidium atomic clock, GPS/GNSS receiver). Cannot be queried directly over IP. |
| **1** | Primary NTP server directly coupled to a Stratum 0 clock. |
| **2 – 15** | Secondary servers and clients synchronizing over IP; each hop increments the stratum by `+1`. |
| **16** | **Unsynchronized.** Device has no valid time source and refuses to serve authoritative time to downstream clients. |

---

## 3. NTP Operating Modes, Timezones & Convergence

### Operating Modes

- **NTP Client / Server (Unicast):** The most common deployment. A client polls one or more upstream servers (`UDP 123`) and adjusts its clock frequency/offset gradually (slewing) or jumps if drift is large (stepping).
- **NTP Master (Authoritative Local Clock):** Configures a router to act as a synthetic time authority using its own internal hardware clock (`127.127.1.1`) at a configured stratum (e.g., `ntp master 3`), useful in air-gapped labs or isolated campuses without internet NTP access.
- **NTP Symmetric Peer:** Two routers at the same stratum back each other up bidirectionally if one loses its upstream reference.

### Timezones & Daylight Saving Time (DST)

NTP *always* exchanges timestamps in **UTC (Coordinated Universal Time)** on the wire. Timezone offsets (e.g., `Asia/Jakarta` UTC+7, `EST` UTC-5) and DST rules (e.g., `EDT` recurring summer-time) are applied strictly for local display and log formatting.

### Convergence Behavior

NTP does not blindly trust the very first packet from an upstream server. During initial startup:
1. The clock begins in **`NSET` (Never Set)** at **Stratum 16**.
2. Over several polling intervals (`64s` default), the router measures round-trip delay, jitter, and oscillator drift (**`FREQ`** state).
3. Full synchronization (`*` sys.peer in `show ntp associations`) typically takes **3 to 15 minutes** on Cisco IOS.

---

## 4. Vendor Configurations

### MikroTik RouterOS Configuration

> **CRITICAL RouterOS v6 vs v7 Difference:**
> - **RouterOS v6** includes a lightweight **SNTP Client** (`/system ntp client`) in the base `system` package, which supports only two server IPs (`primary-ntp`, `secondary-ntp`) and **cannot** act as an NTP Server. To run a full NTP Server or authenticated NTP Client in v6, you had to manually install the separate **`ntp` extra package** (`.npk`).
> - **RouterOS v7** eliminates the extra package completely: both full **NTP Client** and **NTP Server** are built directly into the base RouterOS image, using a new `/system ntp client servers` list syntax and supporting FQDN hostnames natively.

#### RouterOS v6 — Built-in SNTP Client & Clock

```routeros
# 1. Set local timezone
/system clock set time-zone-name=Asia/Jakarta

# 2. Configure built-in SNTP client (v6 supports primary/secondary IP or FQDN in 6.42+)
/system ntp client set enabled=yes primary-ntp=162.159.200.1 secondary-ntp=162.159.200.123
# Or with server-dns-names in v6.42+:
# /system ntp client set enabled=yes server-dns-names=id.pool.ntp.org,time.cloudflare.com

# 3. Verify synchronization
/system ntp client print
/system clock print
```

#### RouterOS v7 — Unified NTP Client & NTP Server (Built-in)

```routeros
# 1. Set local timezone (autodetect or explicit IANA zone)
/system clock set time-zone-autodetect=no time-zone-name=Asia/Jakarta

# 2. Configure NTP Client with multiple upstream servers
/system ntp client set enabled=yes mode=unicast
/system ntp client servers add address=time.cloudflare.com
/system ntp client servers add address=0.id.pool.ntp.org
/system ntp client servers add address=1.id.pool.ntp.org

# 3. Optional: Enable local NTP Server to serve internal LAN/VLAN clients
/system ntp server set enabled=yes manycast=no broadcast=no multicast=no

# 4. SECURITY: Drop external UDP/123 queries on WAN to prevent NTP amplification abuse
/ip firewall filter add chain=input in-interface=ether1 protocol=udp dst-port=123 action=drop comment="Drop WAN NTP"

# 5. Verify status (look for status: synchronized)
/system ntp client print
/system ntp client servers print
/system clock print
```

---

### Cisco IOS Configuration

#### 1. Configuring an Authoritative NTP Master (Server)

Used when a core router acts as the time authority in an isolated or lab environment:

```cisco
! 1. Set manual clock in Privileged EXEC mode first
INTERNET# clock set 12:00:00 June 28 2024

! 2. Configure timezone and NTP Master stratum in Global Config
INTERNET# configure terminal
INTERNET(config)# clock timezone UTC 0
INTERNET(config)# ntp master 3
INTERNET(config)# end
```

#### 2. Configuring an NTP Client with Timezone & Recurring DST

```cisco
R1# configure terminal

! Point to upstream NTP server (use a loopback IP for routing resilience)
R1(config)# ntp server 1.1.1.1

! Optional: Source NTP packets from a stable Loopback interface
! R1(config)# ntp source Loopback0

! Configure standard timezone offset and recurring Daylight Saving Time
R1(config)# clock timezone EST -5
R1(config)# clock summer-time EDT recurring
R1(config)# end
```

#### 3. Optional NTP Authentication (MD5 Hardening)

```cisco
! Configure identical key ID and secret on both NTP server and client
ntp authenticate
ntp authentication-key 1 md5 SuperSecretNTPKey
ntp trusted-key 1
ntp server 1.1.1.1 key 1
```

#### 4. Verification Commands (Cisco IOS)

```cisco
show clock detail
show ntp status
show ntp associations
show ntp associations detail
```

**Reading `show ntp associations` Symbols:**

| Symbol | Meaning |
| :---: | :--- |
| **`*`** | **`sys.peer`** — Currently selected primary time source (synchronized). |
| **`~`** | **Configured** — Statically defined via `ntp server` or `ntp peer`. |
| **`+`** | **Candidate** — Acceptable backup time source eligible to become `sys.peer`. |
| **`-`** | **Outlier** — Discarded by the clustering algorithm due to high jitter/delay. |
| **`x`** | **Falseticker** — Rejected because its time disagrees with other sources. |

---

## 5. Related Hands-on Lab

Configure an authoritative Stratum 3 NTP Master and verify Stratum 4 client convergence, timezone offsets, and recurring EDT daylight saving time in [Lab 02: NTP Master & Client Lab](/networking/03-network-services/labs/02-ntp-lab/).
