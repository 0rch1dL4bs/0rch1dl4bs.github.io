---
title: "Network Address Translation (NAT)"
linkTitle: "03. NAT & PAT"
weight: 30
description: "Pahami mengapa NAT ada, Static NAT, Dynamic NAT, PAT (Overload / Masquerade), istilah Inside/Outside Local dan Global, serta contoh Cisco IOS dan RouterOS v7."
level: "Intermediate"
tags: ["networking", "intermediate", "nat", "pat", "masquerade", "cisco", "mikrotik"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Mengapa **Network Address Translation (NAT)** diperkenalkan untuk memperpanjang umur IPv4 bersama pengalamatan privat RFC 1918.
- Tiga jenis NAT: **Static NAT**, **Dynamic NAT**, dan **PAT (Port Address Translation / Overload / Masquerade)**.
- Cara membaca alamat **Inside Local**, **Inside Global**, **Outside Local**, dan **Outside Global** secara akurat.
- Cara mengonfigurasi Static NAT dan PAT pada **Cisco IOS** serta `masquerade` / `dst-nat` pada **MikroTik RouterOS v7**.

### Mengapa Ini Penting
Hampir setiap jaringan IPv4 rumahan, kantor cabang, dan perusahaan berada di balik NAT. Memahami bagaimana router tepi (*edge router*) menulis ulang header IP dan port TCP/UDP sangat penting untuk memublikasikan layanan internal dengan aman, mendiagnosis trafik balasan yang gagal, dan membaca log firewall.

### Prasyarat
- [03. Dasar-Dasar IPv4 dan IPv6](/id/networking/01-fundamentals/03-ipv4-and-ipv6-fundamentals/)
- [01. Dasar-Dasar Routing](/id/networking/02-intermediate/01-routing-fundamentals/)

---

## Konsep Dasar

Rentang IPv4 privat (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) memungkinkan jutaan organisasi menggunakan ulang subnet internal yang persis sama—tetapi ISP membuang paket RFC 1918 di internet publik.

**NAT (RFC 3022)** menjembatani celah tersebut di tepi jaringan:
1. Ketika host internal mengirim paket menuju internet, router NAT **menulis ulang Source IP privat** menjadi IP publik yang dapat dirutekan (dan dengan PAT, melacak atau menulis ulang Source Port) serta menyimpan pemetaan itu dalam **tabel translasi NAT**.
2. Ketika server jarak jauh membalas ke IP publik tersebut, router NAT mencari pemetaan yang aktif, **mengembalikan Destination IP (dan port) privat**, lalu meneruskan balasan ke host internal.

> **Klarifikasi Keamanan:** NAT adalah **mekanisme penghematan alamat, bukan firewall**. Meskipun stateful NAT menyembunyikan topologi privat dan secara default memblokir koneksi masuk yang tidak diminta, kontrol akses yang sesungguhnya tetap memerlukan aturan firewall eksplisit.

---

## Konsep Inti

### Empat Istilah Alamat NAT

Cisco dan ujian sertifikasi industri mengklasifikasikan setiap alamat dalam tabel translasi NAT berdasarkan dua sumbu: **Inside vs. Outside** (milik siapa host tersebut?) dan **Local vs. Global** (dari mana alamat tersebut dilihat?).

| Istilah | Arti | Contoh (PC1 → Web Server) |
| :--- | :--- | :--- |
| **Inside Local** | IP privat yang diberikan ke host internal sebagaimana terlihat **di dalam** LAN | `10.1.1.101` |
| **Inside Global** | IP publik yang mewakili host internal tersebut sebagaimana terlihat **di luar** di internet | `203.0.113.10` |
| **Outside Local** | IP host eksternal sebagaimana terlihat dari dalam LAN (biasanya identik dengan Outside Global) | `93.184.216.34` |
| **Outside Global** | IP publik asli dari host eksternal di internet | `93.184.216.34` |

### Static NAT vs. Dynamic NAT vs. PAT (Overload)

| Jenis NAT | Rasio Pemetaan | Cara Kerja | Kasus Penggunaan Umum |
| :--- | :---: | :--- | :--- |
| **Static NAT** | **1 : 1** (tetap) | Memetakan satu IP privat secara permanen ke satu IP publik khusus | Server yang menghadap publik (web/mail/host DMZ) yang membutuhkan akses masuk konsisten |
| **Dynamic NAT** | **1 : 1** (berkumpulan/*pooled*) | Menyewakan IP publik dari sebuah pool ke host internal berdasarkan siapa cepat dia dapat; gagal jika pool habis | Skenario lama ketika IP publik khusus dibagi bergilir di antara host |
| **PAT (NAT Overload / Masquerade)** | **Banyak : 1** | Memetakan ratusan atau ribuan host privat ke **satu** IP publik menggunakan port sumber TCP/UDP Layer 4 yang unik | Akses internet standar untuk rumah, kantor, dan gateway keluar enterprise |

### Cara PAT Melakukan Multipleks Banyak Host Internal

```mermaid
sequenceDiagram
    participant PC1 as PC1 (10.1.1.101)
    participant PC2 as PC2 (10.1.1.102)
    participant R1 as Router NAT Tepi<br/>WAN IP: 203.0.113.10
    participant WEB as Web Server (93.184.216.34:443)

    PC1->>R1: Src 10.1.1.101:51000 → Dst 93.184.216.34:443
    Note over R1: Entri Tabel PAT 1:<br/>203.0.113.10:51000 ↔ 10.1.1.101:51000
    R1->>WEB: Src 203.0.113.10:51000 → Dst 93.184.216.34:443

    PC2->>R1: Src 10.1.1.102:51000 → Dst 93.184.216.34:443
    Note over R1: Port 51000 terpakai! Tulis ulang port:<br/>203.0.113.10:51001 ↔ 10.1.1.102:51000
    R1->>WEB: Src 203.0.113.10:51001 → Dst 93.184.216.34:443

    WEB-->>R1: Balasan ke 203.0.113.10:51001
    R1-->>PC2: Diterjemahkan balik ke 10.1.1.102:51000
```

Perhatikan bahwa meskipun `PC1` dan `PC2` kebetulan memilih *ephemeral source port* yang persis sama (`51000`), router NAT menulis ulang salah satunya (`51001`) sehingga setiap sesi aktif tetap tidak ambigu.

---

## Contoh Praktis

### 1. Cisco IOS: Static NAT dan PAT (Overload)

```cisco
! 1. Tetapkan antarmuka inside dan outside
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip nat inside
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip nat outside
R1(config-if)# exit

! 2A. Static NAT 1:1 untuk server DMZ internal
R1(config)# ip nat inside source static 10.1.1.50 203.0.113.50

! 2B. PAT (Overload) untuk semua pengguna LAN internal yang berbagi IP WAN Gi0/1
R1(config)# access-list 10 permit 10.1.1.0 0.0.0.255
R1(config)# ip nat inside source list 10 interface GigabitEthernet0/1 overload
R1(config)# end
```

Verifikasi translasi aktif dan penghitung (*hit counter*) pada Cisco IOS:
```cisco
R1# show ip nat translations
R1# show ip nat statistics
```

### 2. MikroTik RouterOS v7: Masquerade Keluar (PAT) dan Port Forwarding (`dst-nat`)

Di RouterOS v7, `action=masquerade` secara otomatis melacak IP antarmuka WAN saat ini (ideal untuk uplink WAN DHCP/PPPoE dinamis), sedangkan `action=src-nat` lebih disarankan jika Anda memiliki IP WAN statis tetap:

```routeros
# PAT keluar (Masquerade) untuk semua trafik LAN yang keluar melalui daftar antarmuka WAN
/ip firewall nat add chain=srcnat out-interface-list=WAN action=masquerade \
    comment="Default PAT masquerade to WAN"

# Opsional: Publikasikan server HTTPS internal di TCP/443 melalui Destination NAT (Port Forward)
/ip firewall nat add chain=dstnat in-interface-list=WAN protocol=tcp dst-port=443 \
    action=dst-nat to-addresses=10.1.1.50 to-ports=443 \
    comment="Forward HTTPS to DMZ Web Server"
```

Verifikasi aturan NAT aktif dan entri *connection tracking* pada RouterOS v7:
```routeros
/ip firewall nat print stats
/ip firewall connection print where srcnat
```

---

## Uji Pemahaman

1. **Sebuah workstation cabang dengan IP `192.168.10.25` mengakses `1.1.1.1` melalui router yang memiliki IP WAN publik `198.51.100.5`. Cocokkan `192.168.10.25` dan `198.51.100.5` dengan terminologi NAT yang tepat.**
<details>
<summary>Lihat Jawaban</summary>
<code>192.168.10.25</code> adalah alamat <strong>Inside Local</strong>, dan <code>198.51.100.5</code> adalah alamat <strong>Inside Global</strong>.
</details>

2. **Bagaimana PAT memungkinkan 200 PC kantor internal menjelajah web secara bersamaan hanya dengan satu alamat IPv4 publik?**
<details>
<summary>Lihat Jawaban</summary>
PAT melacak (dan menulis ulang bila perlu) <strong>nomor port sumber TCP/UDP Layer 4</strong> yang unik bersama IP publik yang digunakan bersama di tabel translasinya, sehingga paket balasan dapat dicocokkan kembali ke host dan sesi internal yang tepat.
</details>

3. **Pada router Cisco, mengapa aturan `ip nat inside source list 10 interface Gi0/1 overload` yang baru dikonfigurasi bisa menunjukkan nol hit pada `show ip nat statistics`?**
<details>
<summary>Lihat Jawaban</summary>
Penyebab umum meliputi lupa menerapkan <code>ip nat inside</code> dan <code>ip nat outside</code> pada antarmuka yang benar, tertukarnya penetapan inside/outside, atau menulis ACL yang tidak cocok dengan subnet sumber internal yang sebenarnya.
</details>

---

## Bacaan Lanjutan

- [RFC 3022 — Traditional IP Network Address Translator (Traditional NAT)](https://datatracker.ietf.org/doc/html/rfc3022)
- [Cisco — Configure Network Address Translation](https://www.cisco.com/c/en/us/support/docs/ip/network-address-translation-nat/13772-12.html)
- [Dokumentasi MikroTik — NAT (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/3211299/NAT)
- **Latihan Praktik:** [Lab 05: Static NAT & PAT Overload](/id/networking/03-labs/05-nat-and-pat-lab/)
- **Modul Berikutnya:** [04. DNS dan DHCP](/id/networking/02-intermediate/04-dns-and-dhcp/)
