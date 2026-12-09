---
title: "pfSense Firewall & DoS Mitigation"
linkTitle: "03. pfSense Firewall & DoS Defense"
description: "pfSense stateful firewall architecture, WAN/LAN segmentation, DHCP, rule evaluation order, DoS/SYN flood defense, and hardening."
weight: 3
category: "Network Security"
tags:
  - "pfsense"
  - "firewall"
  - "security"
  - "dos"
  - "beginner"
  - "intermediate"
---

## 1. Overview

**pfSense** is an open-source, FreeBSD-based stateful firewall and routing platform powered by OpenBSD's **Packet Filter (`pf`)**. Widely deployed in labs, SMBs, branch offices, and virtualized perimeter environments, pfSense combines Layer 3/4 stateful inspection, NAT, DHCP/DNS services, VPN gateways (IPsec, OpenVPN, WireGuard), and extensible threat-defense packages (`pfBlockerNG`, Snort, Suricata) behind a clean WebGUI and console shell.

This guide covers pfSense's segmented perimeter architecture, initial interface and DHCP provisioning, stateful rule evaluation order, Denial-of-Service (DoS) / SYN flood mitigation strategies, and production hardening.

---

## 2. WAN/LAN Segmentation Architecture

A standard two-zone pfSense deployment isolates internal workloads (`LAN`) from external untrusted networks (`WAN`):

```text
                    [ Upstream Home / ISP Router ]
                          192.168.0.1/24
                                 |
         +-----------------------+-----------------------+
         |  External / WAN Segment (192.168.0.0/24)      |
         |                                               |
   [ External Host / Attacker ]                   vtnet0 (WAN - Bridged)
      192.168.0.200/24                            e.g., 192.168.0.254/24
                                                          |
                                             +------------+------------+
                                             |     pfSense Firewall    |
                                             |  - Stateful PF Engine   |
                                             |  - Default Deny on WAN  |
                                             |  - NAT + DHCP + Logging |
                                             +------------+------------+
                                                          |
                                                  vtnet1 (LAN - Internal)
                                                      192.168.1.1/24
                                                DHCP: .100 - .199 / DNS Relay
                                                          |
                                             +------------+------------+
                                             |  Internal LabNet / LAN  |
                                             |     192.168.1.0/24      |
                                             +------------+------------+
                                                          |
                                                 [ Internal Workload ]
                                                    192.168.1.100/24
```

### Default Interface Posture

| Interface | Typical NIC (KVM/VBox) | Default Policy | Purpose |
| :--- | :--- | :--- | :--- |
| **WAN** | `vtnet0` / `em0` | **Implicit Deny All Inbound** (+ Block RFC1918 & Bogon networks) | Untrusted external uplink; receives DHCP or static public IP |
| **LAN** | `vtnet1` / `em1` | **Default Allow LAN-to-Any** + Anti-Lockout Rule (TCP 443/80/22) | Trusted internal subnet; provides default gateway, DHCP, and DNS |

---

## 3. Initial Provisioning & WebGUI Access

### 3.1 Console Interface Assignment

After installing pfSense (`pfSense-CE-2.7.x`), the FreeBSD console menu drives initial setup:
1. Select **`1) Assign Interfaces`**: map `vtnet0` → **WAN** (Bridged) and `vtnet1` → **LAN** (Internal segment).
2. Select **`2) Set interface(s) IP address`** if customizing the default LAN subnet (`192.168.1.1/24`) or configuring a static WAN IP. Leave WAN as **DHCP** when upstream provides leases automatically.
3. Note the assigned WAN IP displayed in the console summary.

### 3.2 Accessing the WebGUI Safely

- **Standard / Production Method (Recommended):** Always manage pfSense from the **LAN** interface (or a dedicated Management VLAN) at `https://192.168.1.1` (default credentials: `admin` / `pfsense` — change immediately on first login).
- **Isolated Lab WAN Access Method:** If you must bootstrap management from an isolated host network over the WAN interface in a virtual lab:
  1. Open pfSense console option **`8) Shell`** and temporarily suspend PF filtering with `pfctl -d`.
  2. Log into `https://<PFSENSE_WAN_IP>` and create an explicit WAN pass rule:
     - **Path:** `Firewall → Rules → WAN → Add`
     - **Action:** `Pass` | **Protocol:** `TCP` | **Source:** `<Management Subnet / Host>` | **Destination:** `WAN address` | **Port:** `443 (HTTPS)`
     - **Description:** `Allow GUI access from isolated lab network`
  3. Click **Save → Apply Changes** (applying rules automatically reloads and re-enables PF; you can also verify with `pfctl -e`).

> **Security Warning:** Never expose the pfSense WebGUI (`443/tcp`) or SSH (`22/tcp`) on a public Internet-facing WAN interface. Use an encrypted VPN (WireGuard/IPsec) or jump host for remote administration.

### 3.3 LAN DHCP Server Configuration

Navigate to **`Services → DHCP Server → LAN`**:
1. Check **Enable DHCP server on LAN interface**.
2. Set the allocation range (e.g., `192.168.1.100` – `192.168.1.199`).
3. Configure **DNS servers** (leave blank to advertise pfSense's own Unbound DNS Resolver at `192.168.1.1`, or point to an upstream resolver such as `192.168.0.1` in a nested lab).
4. Click **Save** and **Apply Changes**.

---

## 4. Stateful Firewall Rule Evaluation Order

Understanding pfSense's packet evaluation order is critical for preventing rule-shadowing bugs and blocking attacks effectively:

```mermaid
flowchart TD
    Pkt["Incoming Packet on Interface"] --> State{"Matches Existing PF State Table?"}
    State -->|"Yes"| PassState["Fast-Path Permit - Stateful Return Traffic"]
    State -->|"No - New Flow"| Float["1. Floating Rules - Quick Rules Stop Evaluation"]
    Float --> Group["2. Interface Group Rules"]
    Group --> Intf["3. Interface Rules Top-to-Bottom - First Match Wins"]
    Intf -->|"Explicit Pass / Block / Reject"| Action["Execute Matched Action + Optional Log"]
    Intf -->|"No Match"| DefaultDeny["4. Implicit Default Deny - Drop Packet"]
```

### Key Operational Rules

1. **Ingress Filtering:** Interface rules filter traffic **entering** that specific interface (e.g., rules on `WAN` filter external traffic entering from the Internet; rules on `LAN` filter traffic initiated by internal hosts).
2. **Top-Down, First Match Wins:** pfSense processes rules from top to bottom and stops on the **first** matching rule. **Specific `Block` rules must always be placed ABOVE broader `Pass` rules.**
3. **Stateful Behavior:** When a `Pass` rule allows an outbound request (e.g., LAN → WAN HTTPS), PF inserts an entry into the **state table** (`Diagnostics → States`). Return packets automatically pass without needing a reverse WAN rule.
4. **Resetting States After Blocking:** Adding a new `Block` rule stops *new* connections immediately, but an already-established flood or session may continue until its existing state expires or is manually killed via **`Diagnostics → States → Reset States`** (or `pfctl -k <attacker-ip>`).
5. **Block vs. Reject:**
   - **Block** silently drops packets (preferred on **WAN** to avoid revealing host presence or amplifying reflection).
   - **Reject** drops packets and returns a TCP RST or ICMP Unreachable (preferred on **LAN** so internal clients fail fast instead of hanging until timeout).

---

## 5. DoS & SYN Flood Concepts and Mitigation Strategy

### 5.1 Common Volumetric & State-Exhaustion Attacks

| Attack Type | Mechanism | Impact on Target / Firewall |
| :--- | :--- | :--- |
| **ICMP Echo Flood** | Floods target with high-rate ICMP Echo Requests (`hping3 -1 --flood`) | Saturates link bandwidth, NIC queues, and host CPU interrupts |
| **TCP SYN Flood** | Sends rapid TCP `SYN` packets without completing the 3-way handshake (`hping3 --flood -S -p 80`) | Exhausts firewall **state table** and server half-open (`SYN_RECV`) backlog queues |
| **UDP Flood** | High-volume UDP datagrams to random or service ports (e.g., DNS 53, NTP 123) | Consumes upstream bandwidth and triggers ICMP Port Unreachable storms |

### 5.2 Multi-Layered Mitigation in pfSense

1. **Top-Priority Explicit Block Rules with Logging:**
   - Place a `Block` rule at the **top** of the `WAN` ruleset matching the offending source IP/subnet, enable **Log packets that are handled by this rule**, and monitor drops under **`Status → System Logs → Firewall`**.
2. **Advanced Per-Rule Rate & State Limits (`Display Advanced` on Pass Rules):**
   For legitimately exposed services (e.g., a public HTTPS VIP), configure PF connection-rate throttling directly on the `Pass` rule:
   - **Max. src. states:** Cap simultaneous states per source IP (e.g., `50`).
   - **Max. src. conn. Rate / Seconds:** Limit new TCP connections per source (e.g., `15 / 5` seconds). Offenders exceeding the threshold are automatically inserted into PF's built-in `virusprot` block table.
   - **TCP State / SYN Proxy (`Synproxy State`):** Instructs pfSense to complete the TCP 3-way handshake on behalf of backend servers, shielding servers from spoofed half-open SYN floods.
3. **Firewall State Table Optimization (`System → Advanced → Firewall & NAT`):**
   - Set **Firewall Optimization Options** to **`Aggressive`** under flood conditions so stale half-open states expire faster.
   - Increase **Firewall Maximum States** proportionally to available RAM (~1 KB per state).
4. **Automated Threat Blocking & IPS Packages:**
   - **`pfBlockerNG`**: Blocks known malicious IP feeds, GeoIP regions, and botnet C2 lists at the edge.
   - **Suricata / Snort**: Provides signature-based inline IPS inspection for application-layer floods and exploit payloads.

---

## 6. Operational Hardening Checklist

- **Change Default Credentials & Rename `admin`:** Create a named administrative account, assign admin privileges, and disable or strictly secure the default `admin` account.
- **Disable WAN Management & Enable RFC1918/Bogon Blocking:** On public WAN interfaces, verify **Block private networks and loopback addresses** and **Block bogon networks** are checked (`Interfaces → WAN`).
- **Replace Default "Allow Any" LAN Rule:** For sensitive environments, replace the default LAN-to-any pass rule with explicit egress rules (DNS, HTTP/HTTPS, NTP) aligned with [Zero Trust principles](/networking/04-network-security/01-zero-trust-network-architecture/).
- **Enable Centralized Syslog:** Forward firewall logs (`Status → System Logs → Settings`) to an external SIEM or syslog collector so logs survive appliance crashes or floods.
- **Keep Packages & Firmware Updated:** Regularly patch FreeBSD/pfSense base images and disable unused services.

---

## 7. Hands-on Practice

Build and test a complete two-zone pfSense firewall with Kali Linux and Ubuntu in [Lab 03: pfSense DoS Defense Lab](/networking/04-network-security/labs/03-pfsense-dos-defense-lab/).
