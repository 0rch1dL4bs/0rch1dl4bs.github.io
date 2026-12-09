---
title: "Network Configuration — systemd-networkd & NM"
linkTitle: "01. Network Config"
description: "Configure static IP addressing, hostname, DNS resolution, and network interfaces on Debian 13/Ubuntu 24.04 using NetworkManager (nmcli), systemd-networkd, or netplan."
weight: 1
category: "Networking & Security"
tags:
---

## 1. Overview

Debian 13 defaults to **NetworkManager** for desktop installs and **systemd-networkd** for minimal/server installs. The classic `/etc/network/interfaces` (ifupdown) remains supported but is deprecated. This guide covers all three methods with a focus on `nmcli` (NetworkManager CLI) as the recommended approach.

> **Prerequisites:** Root access. Know your target IP, gateway, DNS servers, and interface name (`ip link`).

---

## 2. Concepts & Background

### Network Stack Options in Debian 13

| Method | Package | Best For | Config Location |
|--------|---------|----------|-----------------|
| **NetworkManager** | `network-manager` | Desktop, laptops, roaming, Wi-Fi, VPN | `/etc/NetworkManager/system-connections/`, `nmcli` |
| **systemd-networkd** | `systemd-networkd` | Servers, containers, static wired, minimal installs | `/etc/systemd/network/*.network` |
| **ifupdown (legacy)** | `ifupdown` | Legacy scripts, old automation | `/etc/network/interfaces` |

**Default on fresh Debian 13 minimal:** `systemd-networkd` + `systemd-resolved`  
**Default on Debian 13 desktop:** `NetworkManager`

### Key Files & Directories

| Path | Purpose |
|------|---------|
| `/etc/hostname` | Static hostname |
| `/etc/hosts` | Local name resolution (localhost + hostname) |
| `/etc/resolv.conf` | DNS resolver config (managed by NetworkManager/systemd-resolved) |
| `/etc/NetworkManager/system-connections/` | NM connection profiles (keyfiles) |
| `/etc/systemd/network/` | systemd-networkd `.network`, `.netdev`, `.link` files |
| `/etc/network/interfaces` | Legacy ifupdown config |

### Interface Naming

Debian 13 uses **predictable interface names** (e.g., `enp3s0`, `eno1`, `wlp2s0`) based on firmware/BIOS. Legacy `eth0`/`wlan0` only if explicitly configured.

```bash
# List interfaces
ip -brief link
# lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
# enp3s0           UP             52:54:00:12:34:56 <BROADCAST,MULTICAST,UP,LOWER_UP>
```

---

## 3. Step-by-Step Procedures

### 3.1 Set Hostname

```bash
# Persistent (survives reboot)
hostnamectl set-hostname server01.orchidlabs.local

# Verify
hostnamectl
# Static hostname: server01.orchidlabs.local
# Icon name: computer-vm
# Chassis: vm
# Machine ID: ...
# Boot ID: ...
# Virtualization: kvm
# Operating System: Debian GNU/Linux 13 (trixie)
# Kernel: Linux 6.12.0-1-amd64
# Architecture: x86-64
```

**Update `/etc/hosts` to match:**

```bash
# Ensure 127.0.1.1 line exists with FQDN and short name
sed -i 's/^127\.0\.1\.1.*/127.0.1.1\tserver01.orchidlabs.local\tserver01/' /etc/hosts

cat /etc/hosts
# 127.0.0.1       localhost
# 127.0.1.1       server01.orchidlabs.local   server01
# ::1             localhost ip6-localhost ip6-loopback
```

---

### 3.2 NetworkManager (nmcli) — Recommended for Most Cases

#### Check Status

```bash
nmcli device status
# DEVICE  TYPE      STATE      CONNECTION
# enp3s0  ethernet  connected  Wired connection 1
# lo      loopback  unmanaged  --
```

#### Create Static IP Connection

```bash
# Replace enp3s0 with your interface name
nmcli con add type ethernet con-name "static-eth0" ifname enp3s0 \
    ipv4.method manual \
    ipv4.addresses 192.168.100.10/24 \
    ipv4.gateway 192.168.100.1 \
    ipv4.dns "192.168.100.1, 8.8.8.8" \
    ipv4.dns-search "orchidlabs.local" \
    connection.autoconnect yes

# Activate
nmcli con up "static-eth0"

# Verify
nmcli -p device show enp3s0
```

#### Modify Existing Connection

```bash
# Change DNS
nmcli con mod "Wired connection 1" ipv4.dns "1.1.1.1 8.8.8.8"
nmcli con mod "Wired connection 1" ipv4.dns-search "orchidlabs.local"
nmcli con up "Wired connection 1"
```

#### Wi-Fi Connection

```bash
nmcli dev wifi list
nmcli dev wifi connect "SSID" password "PASSPHRASE" name "wifi-home"
```

#### Disable IPv6 (if not needed)

```bash
nmcli con mod "static-eth0" ipv6.method disabled
nmcli con up "static-eth0"
```

#### List All Connections

```bash
nmcli con show
# NAME                TYPE      DEVICE
# static-eth0         ethernet  enp3s0
# Wired connection 1  ethernet  --
```

---

### 3.3 systemd-networkd — For Minimal/Server Installs

#### Enable & Start

```bash
systemctl enable --now systemd-networkd systemd-resolved

# Link resolv.conf to systemd-resolved
ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf
```

#### Create `.network` File

```bash
cat > /etc/systemd/network/10-static-eth0.network << 'EOF'
[Match]
Name=enp3s0

[Network]
Address=192.168.100.10/24
Gateway=192.168.100.1
DNS=192.168.100.1
DNS=8.8.8.8
Domains=orchidlabs.local
IPv6AcceptRA=no
EOF
```

#### Create `.link` File (Optional: Rename Interface)

```bash
cat > /etc/systemd/network/10-rename-eth0.link << 'EOF'
[Match]
MACAddress=52:54:00:12:34:56

[Link]
Name=eth0
EOF
```

#### Apply & Verify

```bash
systemctl restart systemd-networkd
networkctl status enp3s0
resolvectl status
```

---

### 3.4 Legacy `/etc/network/interfaces` (ifupdown)

> **Only use if you have existing automation depending on ifupdown.** Install: `apt install ifupdown`

```bash
cat > /etc/network/interfaces << 'EOF'
# Loopback
auto lo
iface lo inet loopback

# Primary interface - static
auto enp3s0
iface enp3s0 inet static
    address 192.168.100.10/24
    gateway 192.168.100.1
    dns-nameservers 192.168.100.1 8.8.8.8
    dns-search orchidlabs.local

# Optional: IPv6
iface enp3s0 inet6 static
    address 2001:db8::10/64
    gateway 2001:db8::1
EOF

# Apply
systemctl restart networking
# Or: ifdown enp3s0 && ifup enp3s0
```

---

### 3.5 Verify Connectivity

```bash
# IP address
ip -4 addr show enp3s0

# Routing
ip route
# default via 192.168.100.1 dev enp3s0
# 192.168.100.0/24 dev enp3s0 proto kernel scope link src 192.168.100.10

# DNS resolution
resolvectl query debian.org
# debian.org: 151.101.2.132 (via 192.168.100.1)

# Ping gateway
ping -c 3 192.168.100.1

# External connectivity
ping -c 3 8.8.8.8
curl -I https://deb.debian.org
```

---

## 4. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| Hostname | `hostnamectl` | Static hostname set |
| `/etc/hosts` | `getent hosts $(hostname)` | Returns 127.0.1.1 with FQDN |
| Interface up | `ip link show enp3s0` | `UP,LOWER_UP` |
| IP assigned | `ip -4 addr show enp3s0` | Correct static IP |
| Default route | `ip route | grep default` | Via correct gateway |
| DNS works | `resolvectl query debian.org` | Returns A/AAAA records |
| External reachable | `ping -c 2 8.8.8.8` | 0% packet loss |
| TLS works | `curl -sI https://deb.debian.org | head -1` | `HTTP/2 200` |

---

## 5. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| `nmcli` not found | NetworkManager not installed | `apt install network-manager` |
| `systemd-networkd` not managing interface | Another manager owns it | `nmcli dev set enp3s0 managed no` then restart systemd-networkd |
| Two DHCP clients running | NetworkManager + systemd-networkd both enabled | Disable one: `systemctl disable --now NetworkManager` |
| DNS not resolving | `/etc/resolv.conf` not a symlink to systemd-resolved | `ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf` |
| IPv6 not disabled | RA still accepted | Add `IPv6AcceptRA=no` in `.network` or `ipv6.method disabled` in NM |
| Hostname not persisted | Cloud-init resets it | `echo 'preserve_hostname: true' > /etc/cloud/cloud.cfg.d/99-hostname.cfg` |
| `networking.service` fails | ifupdown not installed or config error | `apt install ifupdown` or fix `/etc/network/interfaces` |

---

## 6. Reference & Related Topics

### Configuration Files Quick Reference

**NetworkManager (`/etc/NetworkManager/system-connections/*.nmconnection`):**
```ini
[connection]
id=static-eth0
type=ethernet
autoconnect=true

[ethernet]

[ipv4]
method=manual
address1=192.168.100.10/24,192.168.100.1
dns=192.168.100.1;8.8.8.8;
dns-search=orchidlabs.local;

[ipv6]
method=disabled
```

**systemd-networkd (`/etc/systemd/network/*.network`):**
```ini
[Match]
Name=enp3s0

[Network]
Address=192.168.100.10/24
Gateway=192.168.100.1
DNS=192.168.100.1
DNS=8.8.8.8
Domains=orchidlabs.local
IPv6AcceptRA=no
```

### Commands

```bash
# NetworkManager
nmcli con show                    # List connections
nmcli con show "name"             # Detail
nmcli con up/down "name"          # Activate/deactivate
nmcli con mod "name" key value    # Modify
nmcli con delete "name"           # Delete
nmcli device status               # Device state
nmcli dev wifi list               # Scan Wi-Fi

# systemd-networkd
networkctl list                   # All interfaces
networkctl status IFACE           # Detail
networkctl lldp                   # LLDP neighbors
resolvectl status                 # DNS config
resolvectl query NAME             # Test resolution

# Generic
ip -br link                       # Brief interface list
ip -4 addr show IFACE             # IPv4 addresses
ip route                          # Routing table
ss -tulnp                         # Listening ports
```

### Related Guides

- [Configure Services](./04-configure-services.md) — Enable/disable NetworkManager, systemd-networkd
- [Configure APT Sources](./05-configure-apt-sources.md) — Uses network connectivity
- [Update System](./06-update-system.md) — Requires working DNS/routing

### Debian 13 Specifics

- `systemd-resolved` provides `stub-resolv.conf` at `/run/systemd/resolve/stub-resolv.conf`
- NetworkManager 1.48+ supports `ipv4.dns-search` and `ipv4.dns-priority`
- Predictable names: `enpXsY` (PCI), `enoX` (onboard), `ensX` (hotplug), `enxMAC` (USB)
- `cloud-init` may manage network on cloud images; disable with `network: {config: disabled}` in user-data

---

## 7. Lab Exercise

> **Environment:** Debian 13 VM with two NICs: `enp3s0` (management), `enp4s0` (data)  
> **Goal:** Configure dual-homed server with static IPs using NetworkManager

### Tasks

1. **Install NetworkManager** if not present: `apt update && apt install -y network-manager`
2. **Disable systemd-networkd:** `systemctl disable --now systemd-networkd systemd-resolved`
3. **Set hostname:** `server01.orchidlabs.local`
4. **Management NIC (`enp3s0`):** Static `192.168.100.10/24`, GW `192.168.100.1`, DNS `192.168.100.1`
5. **Data NIC (`enp4s0`):** Static `10.0.0.10/24`, no gateway, no DNS
6. **Verify:** Both interfaces up, management reaches internet, data reaches `10.0.0.0/24` only
7. **Test NMCLI-only workflow:** Delete and recreate `enp3s0` connection via `nmcli` only (no file edits)

### Expected Outcome

- `nmcli con show` lists two connections
- `ip route` shows default via `192.168.100.1` on `enp3s0` only
- `resolvectl query debian.org` resolves via management DNS
- `ping 10.0.0.5` works, `ping 8.8.8.8` works (via management)

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) | OrchidLabs*