---
title: "Jaringan (Networking)"
linkTitle: "Jaringan"
weight: 20
description: "Kurikulum jaringan progresif dari fondasi Pemula (OSI, IPv4/IPv6, subnetting, VLAN) hingga tingkat Menengah berupa routing, NAT, DNS/DHCP, firewall, VPN, troubleshooting, dan lab Cisco IOS."
level: "Beginner to Intermediate"
tags: ["networking", "tcp-ip", "subnetting", "vlans", "routing", "security", "labs"]
---

Jaringan komputer merupakan tulang punggung infrastruktur TI modern, cloud computing, dan keamanan siber. Baik saat Anda mengelola server Linux, mendiagnosis aplikasi yang lambat, maupun mengamankan perimeter enterprise, pemahaman tentang cara paket bergerak dari sumber ke tujuan adalah keterampilan yang esensial.

Domain ini disusun sebagai jalur pembelajaran progresif **Pemula hingga Menengah** yang terbagi menjadi tiga bagian: dasar-dasar inti, rekayasa dan keamanan jaringan tingkat menengah, serta lab praktik langsung Cisco IOS.

## Peta Jalan Kurikulum

```mermaid
flowchart LR
    P1["Bagian 1: Dasar-Dasar Pemula<br/>Model · IPv4/IPv6 · Subnetting · Switching · VLAN"]
    P2["Bagian 2: Jaringan Menengah<br/>Routing · OSPF · NAT · DNS/DHCP · Firewall · VPN · Troubleshooting · Zero Trust"]
    P3["Bagian 3: Lab Praktik<br/>5 Lab Langsung Cisco IOS"]

    P1 --> P2 --> P3
```

{{< cards columns="3" >}}
{{< card title="Bagian 1: Dasar-Dasar" icon="network-wired" href="/id/networking/01-fundamentals/" params=`{"accent":"indigo","tags":["Pemula","6 Panduan"]}` >}}
Mulai dari sini untuk menguasai dasar LAN/WAN, model OSI dan TCP/IP, pengalamatan IPv4/IPv6, subnetting biner, Ethernet switching, dan VLAN 802.1Q.
{{< /card >}}

{{< card title="Bagian 2: Tingkat Menengah" icon="layers" href="/id/networking/02-intermediate/" params=`{"accent":"sky","tags":["Menengah","8 Panduan"]}` >}}
Bangun keterampilan operasional dalam IP routing, routing statis dan dinamis OSPF, NAT/PAT, DNS dan DHCP, stateful firewall, VPN, troubleshooting terstruktur, dan segmentasi Zero Trust.
{{< /card >}}

{{< card title="Bagian 3: Lab Praktik" icon="flask" href="/id/networking/03-labs/" params=`{"accent":"emerald","tags":["Pemula hingga Menengah","5 Lab"]}` >}}
Terapkan teori secara langsung pada topologi Cisco IOS yang mencakup VLAN, trunking 802.1Q, DHCP relay, OSPF multi-area, serta Static NAT / PAT Overload.
{{< /card >}}
{{< /cards >}}

## Urutan Belajar yang Disarankan

| Tahap | Bagian | Area Fokus | Tingkat Target |
| :--- | :--- | :--- | :--- |
| **1** | [01. Dasar-Dasar](/id/networking/01-fundamentals/) | Konsep inti, OSI/TCP-IP, IPv4/IPv6, subnetting CIDR, Ethernet/ARP, VLAN | Pemula |
| **2** | [03. Lab (01–02)](/id/networking/03-labs/) | Perkuat konsep Layer 2 melalui lab VLAN dan Trunking Cisco IOS | Pemula |
| **3** | [02. Tingkat Menengah](/id/networking/02-intermediate/) | Tabel routing, routing statis/OSPF, NAT/PAT, DNS/DHCP, firewall, VPN, troubleshooting, segmentasi | Menengah |
| **4** | [03. Lab (03–05)](/id/networking/03-labs/) | Latih layanan Layer 3 dengan lab DHCP Relay, OSPF, dan Static NAT / PAT | Menengah |

Siap untuk memulai? Awali dengan [01. Dasar-Dasar Jaringan](/id/networking/01-fundamentals/01-networking-fundamentals/).

## Ujian Latihan MikroTik (CBT)

Uji keterampilan jaringan dan routing Anda dengan simulasi CBT acak 25 soal (timer 60 menit, analisis topik & pembahasan instan):

{{< cards columns="2" >}}
{{< card title="Ujian MikroTik — Pemula" icon="network-wired" href="https://orchidlabs.pages.dev/mikrotik-beginner" params=`{"accent":"indigo","tags":["Pemula","25 Soal Acak","Bank 67","60 menit"]}` >}}
Dasar-dasar RouterOS, DHCP/ARP, Bridging, dasar Routing, Wireless, Firewall & NAT, QoS, dan Tunnel — tautan langsung: <code>orchidlabs.pages.dev/mikrotik-beginner</code>
{{< /card >}}

{{< card title="Ujian MikroTik — Menengah" icon="layers" href="https://orchidlabs.pages.dev/mikrotik-intermediate" params=`{"accent":"emerald","tags":["Menengah","25 Soal Acak","Bank 72","60 menit"]}` >}}
Static & Policy Routing, ECMP, OSPF Multi-Area, VLAN 802.1Q/QinQ, dan Tunnel (dengan diagram topologi) — tautan langsung: <code>orchidlabs.pages.dev/mikrotik-intermediate</code>
{{< /card >}}
{{< /cards >}}
