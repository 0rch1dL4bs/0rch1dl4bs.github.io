---
title: "Routing Statis dan Dinamis"
linkTitle: "02. Routing Statis & Dinamis"
weight: 20
description: "Konfigurasi static route, default route, failover floating static, dan routing dinamis single-area OSPF pada Cisco IOS serta MikroTik RouterOS v7."
level: "Intermediate"
tags: ["networking", "intermediate", "routing", "static-routing", "ospf", "cisco", "mikrotik"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara mengonfigurasi **static route**, **default route**, dan **floating static route** untuk *failover* WAN otomatis.
- Kapan saatnya beralih dari static routing ke **protokol routing dinamis**.
- Dasar-dasar **OSPFv2 (Open Shortest Path First)** single-area: Router ID, timer Hello/Dead, status *neighbor*, metrik Cost, serta pemilihan DR/BDR.
- Perintah konfigurasi dan diagnostik OSPF terverifikasi pada **Cisco IOS** dan **MikroTik RouterOS v7**.

### Mengapa Ini Penting
Jaringan *stub* berskala kecil berjalan rapi dengan static route, tetapi begitu organisasi mengoperasikan beberapa kampus, tautan WAN redundan, atau router cabang, memperbarui rute secara manual saat tautan terputus menjadi lambat dan rawan kesalahan. OSPF secara otomatis mendeteksi perubahan topologi dan menghitung ulang jalur terpendek bebas *loop* dalam hitungan detik.

### Prasyarat
- [01. Dasar-Dasar Routing](/id/networking/02-intermediate/01-routing-fundamentals/)

---

## Konsep Dasar

Router mengisi tabel routing-nya melalui tiga cara:
1. **Directly Connected Networks:** Dipelajari secara otomatis saat sebuah antarmuka diberi alamat IP dan diaktifkan (*up*).
2. **Static Routes:** Diketik secara manual oleh administrator. Rute ini hampir tidak memakan CPU/bandwidth dan tidak pernah mengiklankan informasi topologi, sehingga ideal untuk tautan *stub* dan default gateway yang terprediksi.
3. **Dynamic Routing Protocols:** Router saling bertukar pembaruan keterjangkauan jaringan secara otomatis dan menghitung jalur optimal menggunakan sebuah algoritma.

### Floating Static Routes (Failover Sederhana)
**Floating static route** adalah static route cadangan yang diberi **Administrative Distance lebih tinggi** daripada rute utama (misalnya AD `10` alih-alih AD default `1`). Selama tautan utama aktif, rute cadangan tetap tersembunyi ("mengambang" / *floating*) di luar tabel routing aktif. Jika antarmuka utama terputus atau gagal melewati pemeriksaan keterjangkauan, rute cadangan segera mengambil alih.

---

## Konsep Inti

### Routing Statis vs. Routing Dinamis

| Karakteristik | Routing Statis | Routing Dinamis (OSPF) |
| :--- | :--- | :--- |
| **Upaya Konfigurasi** | Manual per router; sulit diskalakan di atas ~5–10 router | Pembelajaran rute otomatis di puluhan hingga ratusan router |
| **Pemulihan Kegagalan** | Membutuhkan perubahan manual atau floating static + pemeriksaan tautan/kesehatan | Otomatis melakukan konvergensi ulang menghindari kabel putus atau router mati |
| **Overhead CPU & Bandwidth** | Tidak ada | Rendah hingga sedang (paket Hello + pembaruan LSA saat ada perubahan) |
| **Kasus Penggunaan Terbaik** | Cabang *stub*, default route ke ISP, *failover* dual-WAN sederhana | LAN multi-router, core kampus redundan, WAN hub-and-spoke |

### Dasar-Dasar Single-Area OSPF (RFC 2328)

**OSPF (Open Shortest Path First)** adalah Interior Gateway Protocol (IGP) berbasis **link-state** berstandar terbuka yang menggunakan algoritma **Shortest Path First (SPF) Dijkstra**:
- **Area 0 (Backbone Area):** Setiap jaringan OSPF dimulai dari Area `0` (`0.0.0.0`). Pada implementasi *single-area*, semua antarmuka router yang berpartisipasi berada di Area 0 dan berbagi **Link-State Database (LSDB)** yang identik.
- **Router ID (RID):** Pengenal unik 32-bit (diformat seperti alamat IPv4, mis. `1.1.1.1`) yang dipilih berdasarkan urutan prioritas berikut: (1) `router-id` yang dikonfigurasi manual, (2) IP Loopback aktif tertinggi, (3) IP antarmuka fisik aktif tertinggi.
- **Metrik Cost:** Dihitung dari bandwidth antarmuka (`Reference Bandwidth / Interface Bandwidth`, referensi default Cisco = `100 Mbps`, sehingga FastEthernet = `1` dan GigabitEthernet = `1` kecuali reference bandwidth dinaikkan). Total cost terkecil yang menang.
- **Alamat Multicast:** Router OSPF menemukan *peer* pada tautan *broadcast* menggunakan multicast `224.0.0.5` (**AllSPFRouters**) dan mengirim pembaruan ke DR/BDR pada `224.0.0.6` (**AllDRouters**).

#### Mesin Status Neighbor OSPF
Sebelum dua router OSPF bertukar rute, keduanya melewati tujuh tahap status:

```mermaid
flowchart LR
    DOWN["1. Down"] --> INIT["2. Init<br/>(Hello diterima)"]
    INIT --> TWOWAY["3. 2-Way<br/>(DR/BDR terpilih)"]
    TWOWAY --> EXSTART["4. ExStart<br/>(Master/Slave)"]
    EXSTART --> EXCHANGE["5. Exchange<br/>(Header DBD)"]
    EXCHANGE --> LOADING["6. Loading<br/>(LSR/LSU/LSAck)"]
    LOADING --> FULL["7. Full<br/>(LSDB tersinkron)"]
```

#### Pemilihan DR dan BDR (Tautan Broadcast Multi-Access)
Pada segmen Ethernet bersama yang memiliki banyak router OSPF, membentuk *full mesh* antar setiap pasangan akan membanjiri jaringan dengan pembaruan duplikat. Sebagai gantinya, router memilih:
- **DR (Designated Router):** Pusat sinkronisasi utama untuk segmen Ethernet tersebut.
- **BDR (Backup Designated Router):** Cadangan siaga (*hot standby*) yang siap mengambil alih seketika jika DR gagal.
- **DROTHER:** Router selain DR/BDR tetap berada di status **`2-Way`** satu sama lain dan hanya membentuk *adjacency* **`Full`** dengan DR dan BDR.
- **Penentu Seri Pemilihan:** Prioritas antarmuka OSPF tertinggi (`0`–`255`, default `1`; prioritas `0` berarti tidak ikut pemilihan), lalu **Router ID** tertinggi. Pemilihan bersifat **non-preemptive**—router yang baru menyala dengan Router ID lebih tinggi tidak akan merebut peran DR sampai DR/BDR saat ini mati atau OSPF di-reset.

> **Tips Troubleshooting:** Jika dua *peer* OSPF macet di status `Init` atau tidak pernah membentuk *adjacency*, pastikan kecocokan **Area ID**, **Subnet Mask**, **timer Hello/Dead** (default `10s / 40s` pada tautan *broadcast*), **Autentikasi**, dan **MTU Antarmuka**.

---

## Contoh Praktis

### 1. Cisco IOS: Static, Default, dan Failover Floating Static
```cisco
! Default route utama melalui ISP-1 (AD default = 1)
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.1

! Default route cadangan floating melalui ISP-2 (AD lebih tinggi = 10)
R1(config)# ip route 0.0.0.0 0.0.0.0 198.51.100.1 10

! Static route spesifik menuju subnet cabang jarak jauh
R1(config)# ip route 10.20.0.0 255.255.255.0 10.1.1.2
```

### 2. Cisco IOS: Single-Area OSPF (Area 0)
```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# passive-interface GigabitEthernet0/1
R1(config-router)# network 10.1.1.0 0.0.0.255 area 0
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R1(config-router)# end
```
*(Menetapkan port LAN yang menghadap pengguna sebagai `passive-interface` akan mengiklankan subnet `192.168.10.0/24` ke dalam OSPF tanpa mengirimkan paket Hello OSPF ke PC pengguna akhir.)*

Verifikasi di Cisco IOS:
```cisco
R1# show ip ospf neighbor
R1# show ip ospf interface brief
R1# show ip route ospf
```

### 3. MikroTik RouterOS v7: Floating Static + Single-Area OSPF
```routeros
# Default route utama & cadangan floating menggunakan check-gateway=ping
/ip route add dst-address=0.0.0.0/0 gateway=203.0.113.1 distance=1 check-gateway=ping
/ip route add dst-address=0.0.0.0/0 gateway=198.51.100.1 distance=10

# Instance OSPF v2 single-area dan Area 0
/routing ospf instance add name=ospf-v2 version=2 router-id=1.1.1.1
/routing ospf area add name=backbone area-id=0.0.0.0 instance=ospf-v2

# Pasang OSPF pada tautan transit (aktif) dan subnet LAN (pasif)
/routing ospf interface-template add area=backbone networks=10.1.1.0/24 type=broadcast
/routing ospf interface-template add area=backbone networks=192.168.10.0/24 passive=yes
```

Verifikasi antarmuka OSPF yang **aktif**, *neighbor*, dan rute yang dipelajari pada RouterOS v7:
```routeros
/routing ospf interface print
/routing ospf neighbor print
/ip route print where ospf
```
*(Gunakan `/routing ospf interface print` untuk memeriksa antarmuka OSPF operasional secara langsung, peran DR/BDR, dan timer—bukan sekadar daftar template konfigurasi.)*

---

## Uji Pemahaman

1. **Anda mengonfigurasi dua default route di router Cisco: `ip route 0.0.0.0 0.0.0.0 203.0.113.1` dan `ip route 0.0.0.0 0.0.0.0 198.51.100.1 20`. Rute mana yang muncul di `show ip route` saat operasi normal, dan kapan rute kedua muncul?**
<details>
<summary>Lihat Jawaban</summary>
Hanya <code>203.0.113.1</code> (AD <code>1</code>) yang muncul di <code>show ip route</code> saat operasi normal. Floating static route melalui <code>198.51.100.1</code> (AD <code>20</code>) baru masuk ke tabel routing jika next hop utama atau antarmuka keluarnya mati.
</details>

2. **Dua router OSPF pada tautan Ethernet bersama menampilkan status satu sama lain sebagai `2-Way/DROTHER`. Apakah ini merupakan kesalahan?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Tidak—itu sepenuhnya normal!</strong> Pada segmen Ethernet multi-access, router DROTHER memang berhenti pada status <code>2-Way</code> dengan sesama DROTHER dan hanya membentuk <em>adjacency</em> <code>Full</code> dengan DR dan BDR di segmen tersebut.
</details>

3. **Mengapa merupakan praktik yang baik untuk menandai antarmuka LAN yang menghadap pengguna sebagai `passive` di OSPF?**
<details>
<summary>Lihat Jawaban</summary>
Menandai antarmuka LAN sebagai pasif tetap mengiklankan subnet IP-nya ke dalam OSPF agar router jarak jauh dapat menjangkaunya, sekaligus menghentikan paket Hello OSPF keluar dari port tersebut—menghemat bandwidth dan mencegah perangkat ilegal di LAN pengguna membentuk <em>adjacency</em> neighbor OSPF yang tidak sah.
</details>

---

## Bacaan Lanjutan

- [RFC 2328 — OSPF Version 2](https://datatracker.ietf.org/doc/html/rfc2328)
- [Dokumentasi MikroTik — OSPF (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/328135/OSPF)
- [Cisco — OSPF Design Guide](https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/7039-1.html)
- **Latihan Praktik:** [Lab 04: Konfigurasi Multi-Area OSPF](/id/networking/03-labs/04-ospf-lab/)
- **Modul Berikutnya:** [03. Network Address Translation (NAT)](/id/networking/02-intermediate/03-nat/)
