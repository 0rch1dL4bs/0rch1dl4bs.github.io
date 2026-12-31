---
title: "Dasar-Dasar Firewall"
linkTitle: "05. Dasar-Dasar Firewall"
weight: 50
description: "Bandingkan ACL stateless vs. stateful inspection, terapkan zona keamanan default-deny (LAN/WAN/DMZ), dan bangun aturan firewall input serta forward MikroTik RouterOS v7 yang aman."
level: "Intermediate"
tags: ["networking", "intermediate", "firewall", "acl", "stateful", "mikrotik", "cisco"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Perbedaan operasional antara **pemfilteran paket stateless (Standard & Extended ACL)** dan **firewall stateful inspection**.
- Mengapa firewall modern menegakkan postur keamanan **Default-Deny (Implicit Deny All)**.
- Cara **Zona Keamanan (LAN, WAN, DMZ)** mengendalikan aliran trafik *north-south* dan *east-west*.
- Konfigurasi **Cisco IOS Extended ACL** serta firewall stateful `input` dan `forward` **MikroTik RouterOS v7** yang akurat.

### Mengapa Ini Penting
Routing menghubungkan jaringan satu sama lain; firewall menentukan **siapa yang diizinkan berbicara dengan siapa, melalui port mana, dan ke arah mana**. Satu kondisi antarmuka yang terlewat atau aturan izin yang terlalu longgar dapat mengekspos antarmuka manajemen internal langsung ke internet.

### Prasyarat
- [01. Dasar-Dasar Jaringan](/id/networking/01-fundamentals/01-networking-fundamentals/) (Port TCP/UDP & 3-way handshake)
- [03. Network Address Translation (NAT)](/id/networking/02-intermediate/03-nat/)

---

## Konsep Dasar

Sebuah **firewall** memeriksa trafik jaringan terhadap daftar aturan kebijakan yang terurut (dievaluasi **dari atas ke bawah, kecocokan pertama yang menang**) dan melakukan tindakan: **Accept (Permit)**, **Drop (Buang Diam-Diam)**, atau **Reject (Drop + ICMP/TCP Reset)**.

### Prinsip Default-Deny
Setiap firewall yang aman mengakhiri kebijakannya dengan aturan **Drop Everything Else** baik secara eksplisit maupun implisit:
- **Allowlist (Default-Deny):** Mengizinkan secara eksplisit hanya aliran bisnis yang diperlukan (mis. LAN → WAN HTTPS/DNS), lalu membuang seluruh trafik sisanya. **Ini adalah praktik terbaik yang wajib diterapkan.**
- **Blocklist (Default-Allow):** Mengizinkan semuanya kecuali IP/port buruk yang diketahui—rapuh dan mudah dilewati penyerang yang memutar IP atau port.

### Stateless vs. Stateful Inspection

| Kemampuan | Filter Paket Stateless (ACL Router) | Stateful Firewall (Connection Tracking) |
| :--- | :--- | :--- |
| **Memori Koneksi** | Tidak ada — mengevaluasi setiap paket secara terpisah | Melacak sesi aktif (`new`, `established`, `related`, `invalid`) dalam tabel state |
| **Penanganan Trafik Balasan** | Membutuhkan aturan cermin eksplisit yang mengizinkan port balasan *ephemeral* | Otomatis mengizinkan paket balasan valid milik sesi `established,related` |
| **Granularitas** | Standard ACL: Source IP saja; Extended ACL: Src/Dst IP, Protokol, Port | State sesi Layer 3/4 penuh + zona antarmuka + pembatasan laju (*rate limit*) |
| **Penempatan Umum** | Antarmuka router, batas VLAN switch, pemfilteran transit sederhana | Gateway perimeter, batas LAN/DMZ/WAN, firewall host (`nftables`/`ufw`) |

---

## Konsep Inti

### Zona Keamanan: LAN, WAN, dan DMZ

Alih-alih menulis aturan yang kacau antarmuka demi antarmuka, firewall mengelompokkan antarmuka ke dalam **zona** kepercayaan:

```mermaid
flowchart LR
    WAN["Zona WAN (Tidak Tepercaya)<br/>Internet Publik"]
    FW["Firewall Perimeter Stateful<br/>Kebijakan Default-Deny"]
    DMZ["Zona DMZ (Semi-Tepercaya)<br/>Web Publik / Mail / Reverse Proxy<br/>10.20.0.0/24"]
    LAN["Zona LAN (Tepercaya)<br/>Workstation Staf & DB Internal<br/>10.10.0.0/24"]

    WAN <-->|"Izinkan HANYA TCP/443 ke DMZ"| FW
    FW <-->|"Inspeksi Ketat"| DMZ
    LAN -->|"Izinkan Keluar (HTTP/S, DNS)"| FW
    DMZ -.->|"BLOKIR DMZ → LAN Tanpa Permintaan"| LAN
```

- **WAN → LAN:** Diblokir **secara ketat** (hanya trafik balasan *established* untuk sesi yang dimulai dari LAN yang diizinkan).
- **WAN → DMZ:** Diizinkan **hanya** untuk layanan tertentu yang dipublikasikan (seperti TCP/443 ke reverse proxy).
- **DMZ → LAN:** **Diblokir secara default** (kecuali port API/database dengan cakupan sempit jika diperlukan), memastikan server web publik yang diretas tidak dapat memindai workstation internal dengan bebas.

### Memahami Chain Firewall RouterOS (`input` vs. `forward`)
Salah satu kesalahan pemula paling umum pada `iptables`/`nftables` Linux dan MikroTik RouterOS adalah tertukarnya dua chain filter utama:
- **Chain `input`:** Trafik yang **ditujukan KE router itu sendiri** (SSH, Winbox, resolver DNS, ping ke IP router, OSPF). Melindungi `input` berarti melindungi bidang manajemen (*management plane*) router!
- **Chain `forward`:** Trafik yang **melewati router** antarjaringan (LAN ↔ WAN, LAN ↔ DMZ).

---

## Contoh Praktis

### 1. Cisco IOS: Extended Named ACL (Pemfilteran Stateless)
Standard ACL (`1`–`99`) hanya mencocokkan Source IP dan harus ditempatkan **sedekat mungkin dengan tujuan** agar tidak memblokir secara berlebihan. Extended ACL (`100`–`199` atau bernama) mencocokkan Source IP, Destination IP, protokol, dan port, serta harus ditempatkan **sedekat mungkin dengan sumber**:

```cisco
! Izinkan LAN (10.10.0.0/24) menjangkau Web Server DMZ (10.20.0.10) hanya via HTTPS;
! blokir akses LAN langsung ke sisa DMZ, izinkan semua trafik keluar lainnya.
R1(config)# ip access-list extended LAN_IN
R1(config-ext-nacl)# permit tcp 10.10.0.0 0.0.0.255 host 10.20.0.10 eq 443
R1(config-ext-nacl)# deny ip 10.10.0.0 0.0.0.255 10.20.0.0 0.0.0.255 log
R1(config-ext-nacl)# permit ip 10.10.0.0 0.0.0.255 any
R1(config-ext-nacl)# exit

R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group LAN_IN in
R1(config-if)# end
```

Verifikasi jumlah kecocokan (*hit count*):
```cisco
R1# show access-lists LAN_IN
```

### 2. MikroTik RouterOS v7: Firewall Stateful `input` dan `forward` yang Diperkeras

Selalu definisikan daftar antarmuka eksplisit (`WAN` dan `LAN`) dan **selalu sertakan `in-interface-list=WAN`** pada aturan proteksi WAN agar Anda tidak pernah secara tidak sengaja membuang trafik manajemen LAN internal yang sah:

```routeros
# 1. Definisikan daftar antarmuka
/interface list add name=WAN
/interface list add name=LAN
/interface list member add list=WAN interface=ether1
/interface list member add list=LAN interface=bridge1

# 2. INPUT CHAIN (Lindungi router itu sendiri)
/ip firewall filter add chain=input connection-state=established,related,untracked \
    action=accept comment="Accept established/related to router"
/ip firewall filter add chain=input connection-state=invalid \
    action=drop comment="Drop invalid packets to router"
/ip firewall filter add chain=input protocol=icmp \
    action=accept comment="Allow ICMP diagnostics"
/ip firewall filter add chain=input in-interface-list=WAN \
    action=drop comment="Drop all unsolicited traffic from WAN to router"

# 3. FORWARD CHAIN (Lindungi klien LAN di belakang router)
/ip firewall filter add chain=forward action=fasttrack-connection \
    connection-state=established,related hw-offload=yes comment="FastTrack established"
/ip firewall filter add chain=forward connection-state=established,related,untracked \
    action=accept comment="Accept established/related transit"
/ip firewall filter add chain=forward connection-state=invalid \
    action=drop comment="Drop invalid transit packets"
/ip firewall filter add chain=forward in-interface-list=WAN connection-state=new \
    connection-nat-state=!dstnat action=drop \
    comment="Drop all unsolicited WAN traffic not explicitly DST-NATted"
```

Verifikasi penghitung aturan aktif pada RouterOS v7:
```routeros
/ip firewall filter print stats
```

> **Tips Keamanan:** Saat mengedit aturan firewall dari jarak jauh melalui SSH atau Winbox di MikroTik, selalu aktifkan **Safe Mode (`Ctrl+X`)** terlebih dahulu—jika aturan yang salah konfigurasi mengunci akses Anda, RouterOS secara otomatis membatalkan (*rollback*) perubahan setelah sesi terputus.

---

## Uji Pemahaman

1. **Anda ingin memblokir percobaan SSH (`TCP/22`) yang tidak diminta dari internet yang menargetkan IP publik router MikroTik Anda sendiri. Di chain firewall mana aturan tersebut harus ditempatkan?**
<details>
<summary>Lihat Jawaban</summary>
Di <strong>chain <code>input</code></strong> (dengan <code>in-interface-list=WAN</code>), karena trafik tersebut ditujukan langsung ke router itu sendiri, bukan melewatinya menuju host LAN.
</details>

2. **Mengapa menempatkan `connection-state=established,related action=accept` di urutan paling atas kumpulan aturan firewall stateful meningkatkan keamanan sekaligus performa?**
<details>
<summary>Lihat Jawaban</summary>
Aturan ini mengizinkan paket balasan yang sah untuk sesi keluar yang sudah disetujui tanpa membuka aturan port masuk secara luas, dan langsung mencocokkan ~95%+ paket pada aturan #1 alih-alih mengevaluasi seluruh daftar aturan untuk setiap paket.
</details>

3. **Mengapa Extended ACL Cisco yang stateless diletakkan sedekat mungkin dengan *sumber*, sedangkan Standard ACL diletakkan sedekat mungkin dengan *tujuan*?**
<details>
<summary>Lihat Jawaban</summary>
Extended ACL menyaring berdasarkan IP/port sumber dan tujuan sekaligus, sehingga meletakkannya dekat sumber akan membuang trafik yang tidak diinginkan seketika tanpa membuang-buang bandwidth hulu. Standard ACL <em>hanya</em> menyaring berdasarkan IP sumber—jika diletakkan dekat sumber, aturan itu akan memblokir host tersebut menjangkau <em>semua</em> tujuan, bukan hanya target yang dimaksud.
</details>

---

## Bacaan Lanjutan

- [Dokumentasi MikroTik — Building Advanced Firewalls (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/328513/Building+Advanced+Firewall)
- [Cisco — Configure Commonly Used IP ACLs](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html)
- [NIST SP 800-41 Rev. 1 — Guidelines on Firewalls and Firewall Policy](https://csrc.nist.gov/pubs/sp/800/41/r1/final)
- **Modul Berikutnya:** [06. Dasar-Dasar VPN](/id/networking/02-intermediate/06-vpn-fundamentals/)
