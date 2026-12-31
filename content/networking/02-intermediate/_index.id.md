---
title: "02. Jaringan Menengah"
linkTitle: "02. Menengah"
weight: 20
description: "Jaringan operasional tingkat menengah yang mencakup IP routing, routing statis dan dinamis OSPF, NAT/PAT, DNS dan DHCP, firewall stateful, VPN, troubleshooting, serta segmentasi Zero Trust."
level: "Intermediate"
tags: ["networking", "intermediate", "routing", "ospf", "nat", "firewall", "vpn", "troubleshooting"]
---

Dengan bekal switching Layer 2, VLAN, dan subnetting CIDR, bagian ini beralih ke **rekayasa jaringan Layer 3+, layanan inti, dan pertahanan**. Setiap panduan memadukan diagram arsitektur yang jelas dengan perintah Cisco IOS, MikroTik RouterOS v7, dan Linux modern yang telah terverifikasi.

## Alur Pembelajaran

1. [01. Dasar-Dasar Routing](/id/networking/02-intermediate/01-routing-fundamentals/) — Penerusan paket, tabel routing, longest prefix match, default gateway, serta administrative distance vs. metrik.
2. [02. Routing Statis dan Dinamis](/id/networking/02-intermediate/02-static-and-dynamic-routing/) — Rute statis dan failover floating ditambah dasar-dasar single-area OSPF pada Cisco IOS dan MikroTik RouterOS v7.
3. [03. Network Address Translation (NAT)](/id/networking/02-intermediate/03-nat/) — Static NAT, Dynamic NAT, PAT (Overload / Masquerade), dan terminologi Inside/Outside Local vs. Global.
4. [04. DNS dan DHCP](/id/networking/02-intermediate/04-dns-and-dhcp/) — DHCP DORA, relay agent, Cisco DHCP snooping, hierarki DNS, jenis record penting, dan inspeksi `dig`.
5. [05. Dasar-Dasar Firewall](/id/networking/02-intermediate/05-firewall-fundamentals/) — ACL stateless vs. stateful inspection, desain default-deny, zona LAN/WAN/DMZ, dan aturan RouterOS v7 yang diperkeras.
6. [06. Dasar-Dasar VPN](/id/networking/02-intermediate/06-vpn-fundamentals/) — Terowongan site-to-site vs. remote-access serta perbandingan WireGuard, IPsec (IKEv2), dan OpenVPN.
7. [07. Troubleshooting Jaringan](/id/networking/02-intermediate/07-network-troubleshooting/) — Alur kerja troubleshooting terstruktur menggunakan alat Linux modern (`ip`, `ss`, `dig`, `tcpdump`), Cisco IOS, dan RouterOS v7.
8. [08. Keamanan dan Segmentasi Jaringan](/id/networking/02-intermediate/08-network-security-and-segmentation/) — Defense in depth, isolasi DMZ dan manajemen, port security, serta CISA Zero Trust Maturity Model v2.0.

Setelah mempelajari panduan-panduan ini, perkuat pemahaman layanan Layer 3 secara langsung di [Bagian 3: Lab Jaringan Praktis](/id/networking/03-labs/).
