---
title: "FortiGate Mini Data Center Deployment"
linkTitle: "05. FortiGate Mini DC Deployment"
description: "Mini Data Center deployment with FortiGate 200F and Cisco Catalyst: LACP trunking, Service VLAN, NAT, VIP/DNAT, and logging."
weight: 5
category: "Network Security"
tags:
  - "fortigate"
  - "cisco"
  - "firewall"
  - "lacp"
  - "nat"
  - "security"
  - "intermediate"
  - "advanced"
---

## 1. Overview

This engineering deployment guide walks through a complete **Mini Data Center** perimeter build combining a **FortiGate 200F NGFW**, a **Cisco Catalyst Switch**, and a **Dell Server** hosting an internal private web application.

### Project Requirements

1. Provide out-of-band **Management** access to the FortiGate (`192.168.1.99/24`).
2. Establish resilient **802.3ad LACP Link Aggregation** and **802.1Q VLAN trunking** between the FortiGate and Cisco Catalyst switch.
3. Deliver **secure outbound Internet access** (SNAT) for the internal `SERVICE` network (`VLAN 10`).
4. Publish the private internal **Web Server** (`172.16.0.10`) safely to the Internet via **Virtual IP (VIP) / Destination NAT (DNAT) Port Forwarding**.
5. Enable **session logging** and validate end-to-end connectivity from both internal and external vantage points.

---

## 2. Deployment Topology & IP Addressing Plan

### Physical & Logical Architecture

```text
                                 [ Internet / Public Users ]
                                              |
                                       ISP Gateway
                                       203.99.88.2/24
                                              |
                                      port2 (WAN Zone)
                                     203.99.88.100/24
                                              |
[ Mgmt PC ]                       +-----------+-----------+
192.168.1.100/24 -----(port1)-----|    FortiGate 200F     |
                    192.168.1.99  |   (NAT/Route Mode)    |
                     (Mgmt Zone)  |  - SNAT: LAN -> WAN   |
                                  |  - VIP:  203.99.88.100|
                                  |          -> 172.16.0.10
                                  +-----+-----------+-----+
                                  port3 |           | port4
                                        +=== LACP ==+
                                    Aggregate: AGG-TO-CS
                                  Sub-int: VLAN 10 (SERVICE)
                                       GW: 172.16.0.1/24
                                        +=== LACP ==+
                                  Et0/0 |           | Et0/1
                                  +-----+-----------+-----+
                                  | Cisco Catalyst Switch |
                                  |  Hostname: CS         |
                                  |  Port-channel 10 (SU) |
                                  |  802.1Q Trunk: VLAN 10|
                                  +-----------+-----------+
                                              |
                                       Et0/2 (Access VLAN 10)
                                              |
                                  +-----------+-----------+
                                  | Dell Server / Web App |
                                  |  IP: 172.16.0.10/24   |
                                  |  GW: 172.16.0.1       |
                                  |  TCP 80 / 443         |
                                  +-----------------------+
```

### IP Address Allocation Table

| No. | Zone / Role | Device & Interface | IP Address / Mask | Default Gateway | Notes |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | **WAN** | FortiGate `port2` | `203.99.88.100/24` | `203.99.88.2` | Public ISP uplink |
| 2 | **Mgmt** | FortiGate `port1` | `192.168.1.99/24` | — | Dedicated management (PC: `192.168.1.100/24`) |
| 3 | **LACP Trunk** | FortiGate `port3–port4` ↔ Switch `Et0/0–Et0/1` | *(Layer 2 Trunk)* | — | IEEE 802.3ad Aggregate (`Port-channel 10`) |
| 4 | **Service VLAN** | FortiGate `VLAN10-SERVICE` (on LACP) | `172.16.0.1/24` | — | VLAN ID `10` Gateway |
| 5 | **Web-Server** | Dell Server NIC (Switch `Et0/2`) | `172.16.0.10/24` | `172.16.0.1` | Private web workload published via VIP |

---

## 3. Step-by-Step FortiGate Configuration

### Step 1: Initial Management Interface Setup (Console)

Connect a management workstation (`192.168.1.100/24`) to `port1` (`MGMT`) and verify or configure the management IP via serial console:

```fortios
config system interface
    edit "port1"
        set mode static
        set ip 192.168.1.99 255.255.255.0
        set allowaccess https ssh ping
        set alias "MGMT"
    next
end
```

> **Hardening Note:** While lab setups sometimes include `http` in `allowaccess`, restrict production management interfaces to `https ssh ping` only and change the blank default `admin` password immediately upon browsing to `https://192.168.1.99`.

### Step 2: Configure WAN Interface & Static Default Route

Assign the public ISP IP on `port2` and install the default route pointing to `203.99.88.2`:

```fortios
config system interface
    edit "port2"
        set mode static
        set ip 203.99.88.100 255.255.255.0
        set role wan
        set alias "WAN-ISP"
        set allowaccess ping
    next
end

config router static
    edit 1
        set dst 0.0.0.0/0
        set gateway 203.99.88.2
        set device "port2"
        set comment "Default Route to ISP"
    next
end
```

*GUI Path:* `Network → Interfaces` (configure `port2`), then `Network → Static Routes → Create New`.

### Step 3: Create 802.3ad LACP Aggregate & Service VLAN 10

Bundle `port3` and `port4` into an 802.3ad LACP aggregate interface, then attach the `VLAN10-SERVICE` Layer 3 subinterface on top of the bundle:

```fortios
config system interface
    edit "AGG-TO-CS"
        set type aggregate
        set member "port3" "port4"
        set lacp-mode active
        set alias "LACP-to-Catalyst"
    next
    edit "VLAN10-SERVICE"
        set type vlan
        set interface "AGG-TO-CS"
        set vlanid 10
        set role lan
        set ip 172.16.0.1 255.255.255.0
        set allowaccess ping
        set alias "SERVICE-LAN"
    next
end
```

*GUI Path:* `Network → Interfaces → Create New → Interface` (Type: **802.3ad Aggregate**, Members: `port3`, `port4`), then **Create New → Interface** (Type: **VLAN**, VLAN ID: `10`, Interface: `AGG-TO-CS`, IP: `172.16.0.1/24`).

### Step 4: Configure Outbound LAN-to-WAN NAT Policy & Logging

Create address objects and an outbound firewall policy permitting the `172.16.0.0/24` Service subnet to reach the Internet with SNAT enabled and full traffic logging:

```fortios
config firewall address
    edit "NET_SERVICE_VLAN10"
        set subnet 172.16.0.0 255.255.255.0
    next
end

config firewall policy
    edit 1
        set name "LAN-to-WAN-Outbound"
        set srcintf "VLAN10-SERVICE"
        set dstintf "port2"
        set srcaddr "NET_SERVICE_VLAN10"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set logtraffic all
        set comments "Allow Service VLAN outbound Internet via NAT"
    next
end
```

*GUI Path:* `Policy & Objects → Firewall Policy → Create New` → enable **NAT** and set **Log Allowed Traffic** to **All Sessions**.

### Step 5: Create Virtual IP (VIP) & WAN-to-LAN Port Forwarding Policy

Bind the external public IP (`203.99.88.100`) and web port(s) to the private web server (`172.16.0.10`), then reference the VIP object in an inbound WAN-to-LAN policy:

```fortios
# 1. Define Virtual IP (DNAT mapping for HTTP TCP/80 — repeat for HTTPS TCP/443 as needed)
config firewall vip
    edit "VIP-WEB-SERVER-HTTP"
        set extip 203.99.88.100
        set extintf "port2"
        set mappedip "172.16.0.10"
        set portforward enable
        set protocol tcp
        set extport 80
        set mappedport 80
        set comment "Publish Private Web Server HTTP"
    next
    edit "VIP-WEB-SERVER-HTTPS"
        set extip 203.99.88.100
        set extintf "port2"
        set mappedip "172.16.0.10"
        set portforward enable
        set protocol tcp
        set extport 443
        set mappedport 443
        set comment "Publish Private Web Server HTTPS"
    next
end

# 2. Permit Inbound WAN Traffic to VIP (NAT disabled so Web Server sees true client source IP)
config firewall policy
    edit 2
        set name "WAN-to-LAN-Public-Web"
        set srcintf "port2"
        set dstintf "VLAN10-SERVICE"
        set srcaddr "all"
        set dstaddr "VIP-WEB-SERVER-HTTP" "VIP-WEB-SERVER-HTTPS"
        set action accept
        set schedule "always"
        set service "HTTP" "HTTPS"
        set nat disable
        set logtraffic all
        set utm-status enable
        set ips-sensor "default"
        set comments "Inbound DNAT to Private Web Server"
    next
end
```

> **Design Best Practice:** Notice `set nat disable` on Policy `2`. When publishing an inbound server via a VIP, keep source NAT disabled so the Dell Web Server logs the real external client IP rather than the FortiGate's `172.16.0.1` interface IP. Also attach an IPS/WAF security profile in production.

---

## 4. Cisco Catalyst Switch Configuration

Configure the downstream Cisco Catalyst switch (`CS`) to form the matching 802.3ad LACP Port-Channel trunk toward FortiGate and assign `Eth0/2` as an access port in `VLAN 10`:

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname CS

! 1. Create Service VLAN 10
CS(config)# vlan 10
CS(config-vlan)# name SERVICE
CS(config-vlan)# exit

! 2. Bundle Eth0/0 - Eth0/1 into LACP Port-Channel 10
CS(config)# interface range ethernet 0/0 - 1
CS(config-if-range)# description /// AGG-TO-FGT ///
CS(config-if-range)# channel-group 10 mode active
CS(config-if-range)# no shutdown
CS(config-if-range)# exit

! 3. Configure 802.1Q Trunk on Port-Channel 10 (restrict to allowed VLAN 10)
CS(config)# interface port-channel 10
CS(config-if)# description /// AGG-TO-FGT ///
CS(config-if)# switchport trunk encapsulation dot1q
CS(config-if)# switchport mode trunk
CS(config-if)# switchport trunk allowed vlan 10
CS(config-if)# exit

! 4. Configure Access Port Eth0/2 for Dell Web Server
CS(config)# interface ethernet 0/2
CS(config-if)# description /// TO WEB-SERVER ///
CS(config-if)# switchport mode access
CS(config-if)# switchport access vlan 10
CS(config-if)# switchport nonegotiate
CS(config-if)# spanning-tree portfast
CS(config-if)# no shutdown
CS(config-if)# end

CS# copy running-config startup-config
```

---

## 5. Verification & Service Testing

### 5.1 Switch LACP & Trunk Verification

Verify `Po10(SU)` (Layer 2, In Use) and member ports `Et0/0(P)` and `Et0/1(P)` (Bundled in port-channel):

```text
CS# show etherchannel summary
Number of channel-groups in use: 1
Number of aggregators:           1

Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
10     Po10(SU)        LACP      Et0/0(P)    Et0/1(P)

CS# show interface trunk
Port        Mode             Encapsulation  Status        Native vlan
Po10        on               802.1q         trunking      1

Port        Vlans allowed on trunk
Po10        10

Port        Vlans allowed and active in management domain
Po10        10

Port        Vlans in spanning tree forwarding state and not pruned
Po10        10
```

### 5.2 Outbound Connectivity & FortiGate Logging Verification

1. **From the Dell Web Server (`172.16.0.10`):**
   ```bash
   ping -c 4 172.16.0.1      # Verify VLAN 10 gateway reachability
   ping -c 4 8.8.8.8         # Verify outbound SNAT & ISP routing
   ```
2. **On FortiGate GUI (`Log & Report → Forward Traffic`):**
   Confirm logged entries showing Source `172.16.0.10` → Destination `8.8.8.8`, Policy `LAN-to-WAN-Outbound`, Action `Accept`, and Translated Source IP `203.99.88.100`.
3. **On FortiGate CLI:**
   ```fortios
   diagnose sys session filter src 172.16.0.10
   diagnose sys session list
   ```

### 5.3 Inbound Public Web Server Verification

1. Confirm the web server daemon is listening locally on `172.16.0.10:80` / `:443`.
2. From an external public client (outside the WAN), browse to `http://203.99.88.100` (or `curl -I http://203.99.88.100`).
3. Verify the private web application loads cleanly and check **Forward Traffic Logs** on FortiGate to confirm hits on `WAN-to-LAN-Public-Web` translating destination `203.99.88.100:80` → `172.16.0.10:80`.

---

## 6. Next Steps

Ready to scale FortiGate to multi-tenant and high-availability enterprise topologies? Continue to [FortiGate Advanced: VDOM, HA & SD-WAN](/networking/04-network-security/06-fortigate-advanced-vdom-ha-sdwan/).
