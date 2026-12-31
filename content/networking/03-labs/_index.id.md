---
title: "03. Lab Praktik Jaringan"
linkTitle: "03. Lab Praktik"
weight: 30
description: "Lab praktik jaringan Cisco IOS dengan diagram topologi Mermaid, konfigurasi dasar, tugas terstruktur, dan solusi terverifikasi langkah demi langkah."
level: "Beginner to Intermediate"
tags: ["networking", "labs", "cisco", "ios", "vlan", "trunking", "dhcp", "ospf", "nat", "pat"]
---

Teori baru benar-benar menjadi insting ketika Anda mengonfigurasi interface nyata, mengamati output `show` secara langsung, dan mendiagnosis mengapa trafik gagal sebelum memperbaikinya.

Bagian ini menghimpun **lima lab praktik Cisco IOS terverifikasi** yang dirancang untuk dijalankan di Cisco Packet Tracer, GNS3, EVE-NG, atau Cisco Modeling Labs (CML). Setiap lab dilengkapi **diagram topologi Mermaid** yang rapi, tabel pengalamatan, konfigurasi awal dasar, tugas terpandu, serta solusi terverifikasi langkah demi langkah.

## Indeks Lab

| Lab | Judul | Area Fokus | Tingkat Kesulitan | Prasyarat Teori yang Disarankan |
| :---: | :--- | :--- | :--- | :--- |
| **01** | [Lab 01: Pembuatan VLAN & Penetapan Port](/id/networking/03-labs/01-vlan-lab/) | Database VLAN, penemuan CDP, access port, perilaku orphaned port | Pemula | [06. VLAN](/id/networking/01-fundamentals/06-vlans/) |
| **02** | [Lab 02: Trunking IEEE 802.1Q & DTP](/id/networking/03-labs/02-trunking-lab/) | Trunk `dot1q`, `dynamic desirable`, `dynamic auto`, trunking statis | Pemula | [06. VLAN](/id/networking/01-fundamentals/06-vlans/) |
| **03** | [Lab 03: DHCP Server & Relay Agent](/id/networking/03-labs/03-dhcp-and-relay-lab/) | Pool DHCP Cisco IOS, pengecualian alamat, `ip helper-address`, `giaddr` | Menengah | [04. DNS & DHCP](/id/networking/02-intermediate/04-dns-and-dhcp/) |
| **04** | [Lab 04: Konfigurasi OSPF Multi-Area](/id/networking/03-labs/04-ospf-lab/) | OSPF 3-router 2-area (Area 0 & Area 1), ABR, LSDB Tipe 1–3 | Menengah | [02. Routing Statis & Dinamis](/id/networking/02-intermediate/02-static-and-dynamic-routing/) |
| **05** | [Lab 05: Static NAT & PAT Overload](/id/networking/03-labs/05-nat-and-pat-lab/) | Static NAT 1:1 + PAT Overload Many:1 dengan isolasi rute privat yang bersih | Menengah | [03. NAT & PAT](/id/networking/02-intermediate/03-nat/) |

Mulailah dari [Lab 01: Pembuatan VLAN & Penetapan Port](/id/networking/03-labs/01-vlan-lab/) dan lanjutkan secara berurutan.
