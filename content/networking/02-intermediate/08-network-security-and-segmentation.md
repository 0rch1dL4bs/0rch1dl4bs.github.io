---
title: "Network Security and Segmentation"
linkTitle: "08. Security & Segmentation"
weight: 80
description: "Protect networks with defense in depth, VLAN and DMZ segmentation, management plane isolation, Layer 2 port security, and the CISA Zero Trust Maturity Model v2.0."
level: "Intermediate"
tags: ["networking", "intermediate", "security", "segmentation", "zero-trust", "cisa", "port-security"]
---

## Introduction

### What You Will Learn
- How **Defense in Depth** layers multiple independent controls so no single failure compromises the entire network.
- How **VLAN segmentation**, **DMZ isolation**, and **dedicated Management Plane separation** contain lateral movement.
- Practical Layer 2 access-port hardening with **Port Security**.
- The structure of the **CISA Zero Trust Maturity Model v2.0** (its **5 pillars** and **3 cross-cutting capabilities**).

### Why It Matters
A flat corporate network acts like a ship with no watertight compartments: one phished laptop or one exposed IoT camera lets an attacker scan servers, reach domain controllers, and tamper with core switches. Segmentation and Zero Trust architecture shrink the blast radius before an incident happens.

### Prerequisites
- [06. VLANs & 802.1Q Trunking](/networking/01-fundamentals/06-vlans/)
- [05. Firewall Fundamentals](/networking/02-intermediate/05-firewall-fundamentals/)

---

## Fundamentals

Traditional "castle-and-moat" networking trusted everything inside the office firewall and distrusted everything outside. Modern networks reject implicit internal trust and instead apply **Defense in Depth**—stacking complementary controls across every layer:

1. **Physical & Layer 2 Access Controls:** Unused switch ports shut down, Port Security limiting MAC addresses, DHCP Snooping blocking rogue DHCP servers.
2. **Network Segmentation (Layer 2 & Layer 3):** Separating users, guest Wi-Fi, IoT/OT devices, DMZ servers, internal databases, and network management into isolated VLANs/subnets with stateful firewall rules between them.
3. **Encrypted Transport & Management:** SSH (key-based), HTTPS/TLS, and WireGuard/IPsec—never cleartext administrative protocols.
4. **Continuous Visibility:** Centralized syslog, flow telemetry, and alerting on anomalous east-west traffic.

---

## Core Concepts

### Segmented Enterprise Zone Architecture & Management Plane Isolation

Every network device has three conceptual planes: the **Data Plane** (forwarding user traffic), the **Control Plane** (OSPF/ARP/STP signaling), and the **Management Plane** (SSH, HTTPS, SNMP, syslog). **Never expose the Management Plane on user VLANs or the public WAN.**

```mermaid
flowchart TB
    WAN["Untrusted WAN / Internet"]
    FW["Core Stateful Firewall / Router"]

    subgraph ZONES["Segmented Internal Zones"]
        DMZ["VLAN 50: DMZ<br/>Public Web / Reverse Proxy<br/>10.50.0.0/24"]
        USER["VLAN 10: Staff Users<br/>Workstations<br/>10.10.0.0/24"]
        GUEST["VLAN 20: Guest & IoT<br/>Internet-Only (Isolated)<br/>10.20.0.0/24"]
        SRV["VLAN 30: Internal Servers<br/>App & Database Tier<br/>10.30.0.0/24"]
        MGMT["VLAN 99: Management Plane<br/>Switch/Router SSH · Jump Host Only<br/>10.99.0.0/24"]
    end

    WAN <--> FW
    FW <--> DMZ
    FW <--> USER
    FW <--> GUEST
    FW <--> SRV
    FW <--> MGMT
```

| Zone | Trust Level | Permitted Flows | Blocked Flows |
| :--- | :--- | :--- | :--- |
| **DMZ (`VLAN 50`)** | Low | Inbound HTTPS from WAN; tightly scoped API calls to `VLAN 30` | Direct DMZ → User LAN or Management |
| **Guest / IoT (`VLAN 20`)** | Untrusted | Outbound internet (HTTP/S, DNS) only | All east-west RFC 1918 internal subnets |
| **Staff Users (`VLAN 10`)** | Medium | Outbound internet + authorized apps in `VLAN 30` | Direct SSH/HTTPS to `VLAN 99` network gear |
| **Management (`VLAN 99`)** | Highest | SSH/HTTPS/Syslog from hardened Admin Jump Host (with MFA) | All unsolicited traffic from User, Guest, DMZ, or WAN |

### CISA Zero Trust Maturity Model v2.0

**Zero Trust** (NIST SP 800-207 & CISA ZTMM v2.0) operates on the principle **"Never trust, always verify"**—access decisions are evaluated per session based on verified identity, device health, and least privilege rather than simply being plugged into an office Ethernet jack.

The **CISA Zero Trust Maturity Model v2.0** organizes Zero Trust into **5 Pillars** and **3 Cross-Cutting Capabilities**, progressing across four maturity stages (*Traditional → Initial → Advanced → Optimal*):

```mermaid
flowchart TB
    subgraph PILLARS["CISA Zero Trust Maturity Model v2.0 — 5 Pillars"]
        direction LR
        P1["1. Identity<br/>Phishing-resistant MFA &<br/>Least Privilege"]
        P2["2. Devices<br/>Inventory, Compliance &<br/>Endpoint Health"]
        P3["3. Networks<br/>Micro-Segmentation &<br/>Encrypted Traffic"]
        P4["4. Applications &<br/>Workloads<br/>App-Level AuthZ & Testing"]
        P5["5. Data<br/>Classification, DLP &<br/>Encryption at Rest/Transit"]
    end

    subgraph CROSS["3 Cross-Cutting Capabilities (Spanning All 5 Pillars)"]
        direction LR
        C1["Visibility and Analytics"]
        C2["Automation and Orchestration"]
        C3["Governance"]
    end

    PILLARS --- CROSS
```

Notice how **Networks** is one pillar among five: strong VLAN/DMZ segmentation, encrypted tunnels, and firewall policies work hand-in-hand with strong Identity (MFA), compliant Devices, hardened Applications, and protected Data.

---

## Practical Examples

### 1. Cisco IOS: Layer 2 Access Port Hardening (Port Security + Unused Ports)

Prevent unauthorized switches or MAC-flooding tools from plugging into office wall jacks by enabling **Port Security** and shutting down all unused ports into a dedicated blackhole VLAN:

```cisco
! 1. Harden an active user access port (allow max 2 MACs: e.g., IP phone + PC)
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# switchport port-security
SW1(config-if)# switchport port-security maximum 2
SW1(config-if)# switchport port-security mac-address sticky
SW1(config-if)# switchport port-security violation restrict
SW1(config-if)# spanning-tree portfast
SW1(config-if)# spanning-tree bpduguard enable

! 2. Park and administratively disable unused switch ports in a dedicated unused VLAN
SW1(config)# vlan 999
SW1(config-vlan)# name UNUSED_BLACKHOLE
SW1(config-vlan)# exit
SW1(config)# interface range GigabitEthernet0/10 - 20
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 999
SW1(config-if-range)# shutdown
SW1(config-if-range)# end
```

Verify Port Security status on Cisco IOS:
```cisco
SW1# show port-security
SW1# show port-security interface GigabitEthernet0/1
```

### 2. MikroTik RouterOS v7: Management Plane Isolation

Restrict router administration exclusively to the dedicated `MGMT` VLAN (`10.99.0.0/24`) and disable insecure legacy services:

```routeros
# Disable unused and cleartext management services
/ip service disable telnet,ftp,www,api,api-ssl

# Restrict SSH and Winbox strictly to the Management subnet
/ip service set ssh address=10.99.0.0/24
/ip service set winbox address=10.99.0.0/24

# Restrict neighbor discovery (MNDP/CDP/LLDP) to trusted management interfaces only
/interface list add name=MGMT
/interface list member add list=MGMT interface=vlan99-mgmt
/ip neighbor discovery-settings set discover-interface-list=MGMT
```

---

## Knowledge Check

1. **What are the 5 pillars and 3 cross-cutting capabilities defined in the CISA Zero Trust Maturity Model v2.0?**
<details>
<summary>Show Answer</summary>
<strong>5 Pillars:</strong> Identity, Devices, Networks, Applications &amp; Workloads, and Data.<br/>
<strong>3 Cross-Cutting Capabilities:</strong> Visibility and Analytics, Automation and Orchestration, and Governance.
</details>

2. **Why should a public-facing web server live inside a DMZ VLAN rather than on the same VLAN as internal employee workstations and databases?**
<details>
<summary>Show Answer</summary>
Public-facing servers have the highest exposure to external attacks. Placing them in an isolated DMZ with strict default-deny firewall rules prevents an attacker who compromises the web server from freely scanning or moving laterally into internal user workstations and management infrastructure.
</details>

3. **In Cisco Port Security, what is the difference between `violation restrict` and `violation shutdown`?**
<details>
<summary>Show Answer</summary>
<code>shutdown</code> (the default) places the port immediately into an <code>err-disabled</code> state until an administrator recovers it (or errdisable recovery runs). <code>restrict</code> drops frames from unauthorized MAC addresses and increments the security violation counter / sends a syslog/SNMP alert while keeping the port up for already-authorized MACs.
</details>

---

## Further Reading

- [CISA — Zero Trust Maturity Model Version 2.0](https://www.cisa.gov/zero-trust-maturity-model)
- [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
- [Cisco — Configuring Port Security](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-9/configuration_guide/sec/b_179_sec_9200_cg/configuring_port_security.html)
- **Next Step:** Put everything into practice in [Part 3: Practical Networking Labs](/networking/03-labs/)!
