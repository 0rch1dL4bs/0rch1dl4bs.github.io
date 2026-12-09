---
title: "Router & Switch Administration Basics"
linkTitle: "04. Router & Switch Basics"
description: "Initial device access, CLI/GUI administration, backups, upgrades, and security hardening for MikroTik RouterOS and Cisco IOS."
weight: 4
category: "Networking Fundamentals"
tags: ["fundamentals", "administration", "mikrotik", "routeros", "cisco", "ios", "beginner"]
---

## 1. Overview

Before deploying routing protocols or complex security policies, every network engineer must master day-zero device onboarding: connecting safely to new hardware, applying baseline addressing and encrypted remote access, saving and exporting configurations, updating firmware, and hardening management interfaces.

This guide presents side-by-side operational fundamentals for **MikroTik RouterOS (v6 & v7)** and **Cisco IOS**.

---

## 2. Standard Out-of-Band & In-Band Management Topology

```text
                       +-----------------------------+
                       |      Admin Workstation      |
                       |  IP: 192.168.10.10/24       |
                       |  Tools: WinBox 4, SSH,      |
                       |         Serial Terminal     |
                       +------+---------------+------+
                              |               |
         +--------------------+               +--------------------+
         | Ethernet (IP/MAC-WinBox/SSH)       | RS-232/USB Console |
         |                                    | or SSH (TCP/22)    |
         v                                    v                    |
  +------+--------------------+        +------+--------------------+
  |   MikroTik RouterBOARD    |        |   Cisco Router / Switch   |
  |   ether1 (WAN): DHCP      |        |   Con0: 9600 8N1          |
  |   ether2 (LAN):           |        |   Gi0/1 / SVI VLAN 10:    |
  |     192.168.10.1/24       |        |     192.168.10.2/24       |
  +---------------------------+        +---------------------------+
```

---

## 3. Vendor Administration Guides

### MikroTik RouterOS Configuration

**MikroTik RouterOS** is a Linux-based routing operating system that runs on **RouterBOARD** hardware (MIPSBE, ARM, ARM64, TILE, MMIPS), **x86** servers, and virtualized **CHR (Cloud Hosted Router)** instances (KVM, VMware, VirtualBox, AWS, Azure).

#### 3.1 Access Methods & WinBox 3 vs. WinBox 4

| Access Method | Interface Type | Requires IP? | Default Port / Protocol | Notes |
|---------------|----------------|:------------:|-------------------------|-------|
| **WinBox (IP)** | Native GUI | Yes | TCP `8291` | Primary admin tool for RouterOS |
| **MAC-WinBox** | Native GUI | **No** | UDP `20561` + MNDP (`5678`) | Layer 2 recovery when IP is missing/broken |
| **SSH** | CLI | Yes | TCP `22` | Recommended for scripts & remote CLI |
| **WebFig** | Browser GUI | Yes | TCP `80` / `443` | Zero-install web UI (`http://192.168.88.1`) |
| **Serial Console** | CLI | **No** | RS-232 (`115200 8N1`) | Direct hardware recovery on rackmount models |
| **REST / RouterOS API** | Programmatic | Yes | TCP `443` / `8728` / `8729` | Automation (Ansible, Python, monitoring) |

**WinBox 3 (ROS v6 era) vs. WinBox 4 (ROS v7 era):**
- **Platform Support:** WinBox 3 is Windows-native (requires Wine on Linux/macOS); **WinBox 4** is cross-platform native on **Linux, macOS, and Windows** with native Dark Mode.
- **UI Layout:** WinBox 3 uses single-column dialogs with a blue `+` icon; WinBox 4 uses multi-column responsive forms with a `+ New` button and updated ROS v7 routing menus (`Routing → Tables`, `Routing → Rules`).
- **Default Factory Credentials:** Default LAN IP is `192.168.88.1/24` on bridged LAN ports (`ether2–ether5`; `ether1` is WAN DHCP Client). Older units default to user `admin` with a blank password; modern RouterBOARDs ship with a **unique factory password printed on the device sticker**.

#### 3.2 Safe Mode & CLI Essentials

**Safe Mode** is MikroTik's built-in configuration safety net. Activate it before modifying firewall rules, IP addresses, or VLAN filtering:
- **WinBox:** Click the **Safe Mode** button in the top toolbar.
- **CLI:** Press **`Ctrl+X`** (`<SAFE>` appears in the prompt).
- If your administrative session disconnects unexpectedly, RouterOS automatically **rolls back** all changes made since entering Safe Mode. Toggle Safe Mode off once verified to commit changes permanently.

**CLI Shortcuts:** `<Tab>` autocompletes commands, double `<Tab>` lists available subcommands, `?` displays context help, and `<Up>/<Down>` navigates command history.

#### 3.3 Baseline Day-Zero Setup (WAN, LAN, DHCP, DNS, NAT)

This baseline syntax works identically on **RouterOS v6 and RouterOS v7**:

```routeros
# 1. Set device identity & timezone
/system identity set name=RTR-EDGE-01
/system clock set time-zone-name=Asia/Jakarta

# 2. Label interfaces clearly
/interface ethernet
set [find default-name=ether1] name=ether1-WAN comment="ISP Uplink"
set [find default-name=ether2] name=ether2-LAN comment="Internal LAN"

# 3. Configure WAN (DHCP Client) & LAN static IP
/ip dhcp-client add interface=ether1-WAN add-default-route=yes use-peer-dns=no disabled=no
/ip address add address=192.168.10.1/24 interface=ether2-LAN

# 4. Configure LAN IP Pool & DHCP Server
/ip pool add name=pool-lan ranges=192.168.10.100-192.168.10.200
/ip dhcp-server add name=dhcp-lan interface=ether2-LAN address-pool=pool-lan lease-time=1d disabled=no
/ip dhcp-server network add address=192.168.10.0/24 gateway=192.168.10.1 dns-server=192.168.10.1

# 5. Configure DNS Resolver (allow LAN clients to query the router)
/ip dns set servers=1.1.1.1,9.9.9.9 allow-remote-requests=yes

# 6. Enable NAT Masquerade for Internet sharing
/ip firewall nat add chain=srcnat out-interface=ether1-WAN action=masquerade comment="LAN-to-WAN NAT"

# 7. Sync system clock via NTP (RouterBOARDs lack battery-backed RTC)
#    ROS v7 syntax:
/system ntp client set enabled=yes
/system ntp client servers add address=pool.ntp.org
#    (In ROS v6 SNTP: /system ntp client set enabled=yes primary-ntp=162.159.200.1)
```

> **Firewall Note for DNS:** When `allow-remote-requests=yes` is enabled, always drop incoming UDP/TCP port `53` on the `input` chain from `ether1-WAN` so your router does not become an open DNS amplifier!

#### 3.4 Users, Services & MNDP Hardening

Never leave the default `admin` account or unencrypted management services exposed to the WAN:

```routeros
# 1. Create a named admin user (group: full, write, or read) and disable/restrict default 'admin'
/user add name=netadmin group=full password="StrongPass!ChangeMe" address=192.168.10.0/24
/user disable admin

# 2. Disable unused/insecure services and restrict SSH & WinBox to the management subnet
/ip service
disable telnet,ftp,www,api,api-ssl
set ssh address=192.168.10.0/24
set winbox address=192.168.10.0/24

# 3. Restrict MNDP / MAC-WinBox discovery to LAN only (never advertise on WAN!)
/interface list add name=LAN
/interface list member add list=LAN interface=ether2-LAN
/ip neighbor discovery-settings set discover-interface-list=LAN
/tool mac-server set allowed-interface-list=LAN
/tool mac-server mac-winbox set allowed-interface-list=LAN
```

#### 3.5 Configuration Backup (`.backup`) vs. Export (`.rsc`)

RouterOS offers two distinct backup formats—understand when to use each:

| Attribute | Binary Backup (`.backup`) | Script Export (`.rsc`) |
|-----------|---------------------------|------------------------|
| **Format** | Encrypted binary snapshot | Plain-text RouterOS CLI script (human-readable & editable) |
| **Includes Users & Passwords?** | **Yes** (plus certificates & MAC addresses) | **No** (users/passwords are excluded for security; use `show-sensitive` carefully on v7 for VPN/Wi-Fi secrets) |
| **Portability** | **Same device/model only** (restoring onto another router duplicates MAC addresses!) | **Cross-device portable** (ideal for migrations, Git version control, auditing) |
| **CLI Command** | `/system backup save name=daily-backup` | `/export file=baseline-config` *(ROS v7: add `show-sensitive` only for encrypted storage)* |
| **Restore Command** | `/system backup load name=daily-backup.backup` | `/import file-name=baseline-config.rsc` |

#### 3.6 Upgrades, Packages, RouterBOOT & Netinstall

- **Release Channels:** `long-term` (security/stability fixes only), `stable` (recommended for production), `testing` (release candidates).
- **Online Upgrade:** `System → Packages → Check For Updates → Download & Install`, or CLI:
  ```routeros
  /system package update set channel=stable
  /system package update check-for-updates
  /system package update install
  ```
- **Offline Upgrade / Downgrade:** Match your exact CPU architecture (`/system resource print`), upload the `.npk` file to `/Files`, then reboot (or click **Downgrade** under `System → Packages` for an older `.npk`).
- **RouterBOOT Firmware:** After upgrading RouterOS, also update the bootloader firmware to match:
  ```routeros
  /system routerboard print
  /system routerboard upgrade
  /system reboot
  ```
- **Package Management:** Extra packages (e.g., `wireguard` built-in on v7, `user-manager`, `container`, `iot`, `wifi-qcom`) must match the exact RouterOS version. Unused packages can be disabled or uninstalled to free flash storage.
- **Hard Reset & Netinstall Recovery:**
  - **Configuration Reset (CLI):** `/system reset-configuration no-defaults=yes skip-backup=yes`
  - **Netinstall:** Used to cleanly reinstall RouterOS when a RouterBOARD fails to boot or credentials are lost. Connect an Ethernet cable directly to `ether1` (or the designated Boot port on CCR/RB1xxx), set a static IP on your PC in the same subnet as Netinstall's Net Booting IP, hold the physical **Reset** button while powering on until the device appears in Netinstall (~15–20 seconds), select the matching `.npk`, and install.

#### 3.7 RouterOS Licensing Overview

- **RouterBOARD Hardware:** Ships with a perpetual, non-expiring license preinstalled (typically **Level 4** on SOHO/AP devices, **Level 5/6** on enterprise/CCR units).
- **x86 Licenses:** Bound to the storage drive (`Level 3` = CPE/client only; `Level 4` = WISP/AP; `Level 5` = higher tunnel/hotspot limits; `Level 6` = unlimited).
- **CHR (Cloud Hosted Router) Licenses:** Transferable between VMs and tiered by per-interface throughput cap:
  - **Free:** 1 Mbps per interface (ideal for GNS3/EVE-NG labs!)
  - **P1:** 1 Gbps | **P10:** 10 Gbps | **P-Unlimited:** Unlimited throughput (60-day trial available).

#### 3.8 Built-in Diagnostic Tools

```routeros
/tool ping 1.1.1.1 count=5
/tool traceroute 1.1.1.1
/tool torch interface=ether1-WAN src-address=0.0.0.0/0 dst-address=0.0.0.0/0
/interface monitor-traffic ether1-WAN once
/system resource print
```

---

### Cisco IOS Configuration

#### 3.9 Hardware Memory Architecture

| Memory Type | Volatility | Purpose |
|-------------|------------|---------|
| **RAM** | Volatile | Stores the active **`running-config`**, routing tables, ARP/MAC tables, and packet buffers |
| **NVRAM** | Non-volatile | Stores the saved **`startup-config`** loaded on boot |
| **Flash** | Non-volatile | Stores the Cisco IOS operating system image (`.bin`) and `vlan.dat` |
| **ROM** | Read-only | POST diagnostics, Bootstrap loader, and ROMMON recovery mode |

#### 3.10 Cisco IOS CLI Modes & Navigation Shortcuts

```text
  Switch>                       User EXEC Mode (limited monitoring)
    |  enable
    v
  Switch#                       Privileged EXEC Mode (full show, debug, save, reload)
    |  configure terminal
    v
  Switch(config)#               Global Configuration Mode (hostname, VLANs, routing, SSH)
    |  interface Gi0/1   (or: line vty 0 15)
    v
  Switch(config-if)#            Sub-Configuration Mode (per-interface / per-line settings)
```

**Essential IOS CLI Shortcuts:**
- `?` — Context-sensitive help (e.g., `show ?` or `sh?`)
- `Tab` — Autocomplete unambiguous command
- `Ctrl+A` / `Ctrl+E` — Jump to start / end of command line
- `Ctrl+Z` (or `end`) — Exit directly back to Privileged EXEC (`#`)
- `Ctrl+Shift+6` — Abort a hung `ping`, `traceroute`, or DNS lookup
- `do <exec-cmd>` — Run a Privileged EXEC command while inside `(config)#` (e.g., `do show ip int brief`)

#### 3.11 Baseline Hostname, Console, Passwords & SSHv2 Hardening

Always prefer **SSHv2** over unencrypted Telnet and store privileged passwords using `enable secret` (salted hash) rather than legacy `enable password`:

```cisco
Switch> enable
Switch# configure terminal

! 1. Hostname, disable accidental DNS lookups, and set login banner
Switch(config)# hostname SW-ACCESS-01
SW-ACCESS-01(config)# no ip domain-lookup
SW-ACCESS-01(config)# banner motd # Authorized Access Only #

! 2. Privileged password, local admin user, and encrypt cleartext passwords
SW-ACCESS-01(config)# enable secret StrongEnableSecret!
SW-ACCESS-01(config)# username netadmin privilege 15 secret StrongAdminPass!
SW-ACCESS-01(config)# service password-encryption

! 3. Console line hygiene (prevent syslog messages from splitting typed commands)
SW-ACCESS-01(config)# line console 0
SW-ACCESS-01(config-line)# login local
SW-ACCESS-01(config-line)# logging synchronous
SW-ACCESS-01(config-line)# exec-timeout 10 0
SW-ACCESS-01(config-line)# exit

! 4. Enable SSHv2 (requires non-default hostname + domain-name + RSA key >= 2048 bits)
SW-ACCESS-01(config)# ip domain-name orchidlabs.local
SW-ACCESS-01(config)# crypto key generate rsa modulus 2048
SW-ACCESS-01(config)# ip ssh version 2

! 5. Restrict VTY remote lines to SSH only using local accounts
SW-ACCESS-01(config)# line vty 0 15
SW-ACCESS-01(config-line)# login local
SW-ACCESS-01(config-line)# transport input ssh
SW-ACCESS-01(config-line)# logging synchronous
SW-ACCESS-01(config-line)# exit
```

#### 3.12 Interface Setup & L2 Switch Management IP

**On a Cisco Router** (interfaces default to `administratively down` and require `no shutdown`):
```cisco
R1(config)# interface GigabitEthernet0/1
R1(config-if)# description LAN-GATEWAY
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown

! Optional Loopback interface (always up; ideal for OSPF/BGP Router-ID)
R1(config)# interface Loopback0
R1(config-if)# ip address 10.255.255.1 255.255.255.255
```

**On a Layer 2 Cisco Switch** (assign management IP to an SVI and set `ip default-gateway` for remote SSH access from other subnets):
```cisco
SW-ACCESS-01(config)# interface Vlan10
SW-ACCESS-01(config-if)# description MANAGEMENT-SVI
SW-ACCESS-01(config-if)# ip address 192.168.10.2 255.255.255.0
SW-ACCESS-01(config-if)# no shutdown
SW-ACCESS-01(config-if)# exit
SW-ACCESS-01(config)# ip default-gateway 192.168.10.1
```

#### 3.13 Saving & Inspecting Configurations

Changes made in Cisco IOS take effect immediately in RAM (`running-config`) but are **lost on reboot** until saved to NVRAM (`startup-config`):

```cisco
SW-ACCESS-01# copy running-config startup-config
! Shorthand alias:
SW-ACCESS-01# write memory

! Verification commands:
SW-ACCESS-01# show running-config
SW-ACCESS-01# show startup-config
SW-ACCESS-01# show ip interface brief
SW-ACCESS-01# show interfaces status
SW-ACCESS-01# show version
SW-ACCESS-01# show arp
```

#### 3.14 Layer 2 Neighbor Discovery: CDP vs. LLDP

- **CDP (Cisco Discovery Protocol):** Cisco-proprietary Layer 2 discovery enabled by default on Cisco devices (60s advertise timer, 180s holdtime).
- **LLDP (IEEE 802.1AB):** Vendor-neutral standard (interoperates with MikroTik, Linux, Juniper, Arista, IP phones); disabled by default on many Cisco IOS platforms (`30s` advertise timer, `120s` holdtime).

```cisco
! Enable LLDP globally
SW-ACCESS-01(config)# lldp run

! Security best practice: disable CDP & LLDP on external/untrusted interfaces
SW-ACCESS-01(config)# interface GigabitEthernet0/0
SW-ACCESS-01(config-if)# no cdp enable
SW-ACCESS-01(config-if)# no lldp transmit
SW-ACCESS-01(config-if)# no lldp receive
SW-ACCESS-01(config-if)# end

! Inspect directly connected Layer 2 neighbors
SW-ACCESS-01# show cdp neighbors
SW-ACCESS-01# show cdp neighbors detail
SW-ACCESS-01# show lldp neighbors
SW-ACCESS-01# show lldp neighbors detail
```

---

## 4. Next Steps

Put Cisco IOS administration and Layer 2 discovery into practice in the [Hands-on Switching Labs](/networking/01-fundamentals/labs/), starting with [Lab 01: VLAN Creation & Port Assignment](/networking/01-fundamentals/labs/01-vlan-lab/) and [Lab 04: CDP & LLDP Neighbor Discovery](/networking/01-fundamentals/labs/04-cdp-and-lldp-lab/).
