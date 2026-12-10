---
title: "Basic Networking"
linkTitle: "08. Basic Networking"
weight: 80
description: "Inspect IP addresses, routing tables, open listening ports, DNS resolution, and HTTP responses using modern Linux networking commands like ip, ping, ss, dig, getent, and curl."
level: "Beginner"
tags:
  - linux
  - beginner
  - networking
  - ip
  - ss
  - dns
  - curl
---

## Introduction

### What You Will Learn

- How to view network interfaces, IP addresses, and the default gateway using modern `ip a` and `ip r`.
- How to test basic network connectivity safely with `ping -c 4`.
- How to inspect listening network sockets with `ss -tulpn`.
- How to check DNS resolution with `getent hosts` and `dig`, and inspect web server headers with `curl -I`.
- What `/etc/hosts` and `/etc/resolv.conf` do on a Linux host.

### Why It Matters

Almost every Linux machine communicates over a network. Knowing how to check your IP address, verify routing, test DNS, and see which services are listening lets you diagnose the majority of everyday connectivity issues in seconds—without modifying any system network configuration.

### Prerequisites

- Completed [07. Package Management](/linux/07-package-management/).
- A Debian 13 or Ubuntu 24.04 VM with active network access.

## Fundamentals

To communicate over a TCP/IP network, your Linux system needs four basic pieces of information:

1. **Network Interface & IP Address:** A logical or physical adapter (such as `lo` for loopback `127.0.0.1` and `enp0s3` or `eth0` for Ethernet) assigned an IP address.
2. **Default Gateway (Route):** The router address where Linux sends traffic destined for other networks or the internet.
3. **DNS Resolver:** A service that translates human-friendly domain names (like `example.com`) into IP addresses.
4. **Ports & Sockets:** Numbered endpoints (such as port `22` for SSH or `443` for HTTPS) where services listen for incoming connections.

Modern Linux distributions come with the **`iproute2`** suite (`ip` and `ss`) preinstalled. Older tutorials sometimes mention retired tools, but learning `ip` and `ss` directly prepares you for every modern Debian, Ubuntu, and enterprise Linux environment.

## Core Concepts

### Step-by-Step Connectivity Check Flow

```mermaid
flowchart LR
    A["1. Check Interface & IP\nip a"] --> B["2. Check Default Route\nip r"]
    B --> C["3. Test Reachability\nping -c 4"]
    C --> D["4. Test Name Resolution\ngetent hosts / dig"]
    D --> E["5. Check Listening Ports & HTTP\nss -tulpn / curl -I"]
```

### Modern Linux Networking Toolkit

| Command | Purpose | Key Flags |
| :--- | :--- | :--- |
| `ip a` | Shows network interfaces and IPv4/IPv6 addresses | Short for `ip addr show` |
| `ip r` | Displays the kernel routing table and default gateway | Short for `ip route show` |
| `ping -c 4 <host>` | Sends 4 ICMP echo requests to test reachability | `-c 4` stops automatically after 4 packets |
| `ss -tulpn` | Lists listening TCP/UDP sockets and numeric ports | `-t` TCP, `-u` UDP, `-l` listening, `-p` process, `-n` numeric |
| `getent hosts <name>` | Resolves a hostname using the system's full lookup order | Checks `/etc/hosts` and DNS |
| `dig +short <domain>` | Queries DNS directly for records (from `dnsutils` / `bind9-dnsutils`) | `+short` gives concise output |
| `curl -I <url>` | Fetches only the HTTP response headers from a web server | `-I` sends a lightweight `HEAD` request |

### Two Important Read-Only Name Resolution Files

- **`/etc/hosts`:** A local plain-text table mapping specific IP addresses to hostnames before (or alongside) DNS—for example, `127.0.0.1 localhost` or internal lab entries like `192.0.2.10 app.lab.internal`.
- **`/etc/resolv.conf`:** Lists the DNS `nameserver` IP addresses your system queries. On modern Debian and Ubuntu systems, this file is often managed automatically by DHCP or `systemd-resolved`, so treat it as read-only for inspection rather than editing it manually.

## Practical Examples

Run these safe, read-only commands in your Debian 13 or Ubuntu 24.04 VM.

### 1. Inspect IP Addresses and the Routing Table

```bash
ip -br a
ip r
```

Expected output (`ip -br a` shows a clean brief table):

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp0s3           UP             10.0.2.15/24 fe80::a00:27ff:fe12:3456/64
```

Expected output (`ip r`):

```text
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100
10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100
```

Here, `enp0s3` is `UP` with IP `10.0.2.15/24`, and the default gateway is `10.0.2.2`.

### 2. Test Connectivity with `ping`

Always include `-c 4` on Linux (unlike Windows, Linux `ping` runs forever until you press `Ctrl+C`):

```bash
ping -c 4 1.1.1.1
```

Expected output:

```text
PING 1.1.1.1 (1.1.1.1) 56(84) bytes of data.
64 bytes from 1.1.1.1: icmp_seq=1 ttl=56 time=12.4 ms
64 bytes from 1.1.1.1: icmp_seq=2 ttl=56 time=11.9 ms
64 bytes from 1.1.1.1: icmp_seq=3 ttl=56 time=12.1 ms
64 bytes from 1.1.1.1: icmp_seq=4 ttl=56 time=12.3 ms

--- 1.1.1.1 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
```

### 3. Check DNS Resolution and Name Files

```bash
getent hosts example.com
cat /etc/hosts
cat /etc/resolv.conf
```

Expected output (`getent hosts example.com`):

```text
93.184.215.14   example.com
```

If `bind9-dnsutils` is installed (`sudo apt install -y bind9-dnsutils`), you can also query DNS records directly with `dig`:

```bash
dig +short example.com A
```

Expected output:

```text
93.184.215.14
```

### 4. Inspect Listening Ports and Test an HTTP Endpoint

Use `sudo ss -tulpn` so `ss` can display the owning process names for system services:

```bash
sudo ss -tulpn
```

Expected output:

```text
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:Port Process
tcp   LISTEN 0      128          0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=612,fd=3))
tcp   LISTEN 0      128             [::]:22           [::]:*    users:(("sshd",pid=612,fd=4))
```

Finally, verify outbound web connectivity by reading only the HTTP headers from `https://example.com`:

```bash
curl -I https://example.com
```

Expected output (first lines):

```text
HTTP/2 200
content-type: text/html
etag: "84238dfc8092e5d9c0dac8ef93371a07:1736799080.121134"
```

## Knowledge Check

1. Which modern command displays your system's default gateway and routing table?
   <details>
   <summary>Show Answer</summary>
   `ip r` (short for `ip route show`).
   </details>

2. Why should you pass `-c 4` when running `ping` on Linux?
   <details>
   <summary>Show Answer</summary>
   By default, Linux `ping` runs indefinitely until interrupted with `Ctrl+C`. Adding `-c 4` sends exactly 4 packets and exits with a summary.
   </details>

3. What does `sudo ss -tulpn` show?
   <details>
   <summary>Show Answer</summary>
   All listening TCP (`-t`) and UDP (`-u`) sockets (`-l`) with owning process details (`-p`) and numeric port numbers (`-n`).
   </details>

4. What is the purpose of `/etc/hosts`?
   <details>
   <summary>Show Answer</summary>
   It is a local static file that maps IP addresses to hostnames on the machine, such as `127.0.0.1 localhost`.
   </details>

## Further Reading

- [Linux man-pages — `ip(8)`](https://man7.org/linux/man-pages/man8/ip.8.html)
- [Linux man-pages — `ss(8)`](https://man7.org/linux/man-pages/man8/ss.8.html)
- [OrchidLabs Networking Track](/networking/) — Ready to go deeper into TCP/IP, subnetting, and DNS after finishing Linux Fundamentals
- [Next: Basic System Administration](/linux/09-basic-system-administration/)
