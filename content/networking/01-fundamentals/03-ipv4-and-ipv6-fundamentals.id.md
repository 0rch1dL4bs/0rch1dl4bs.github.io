---
title: "Dasar-Dasar IPv4 dan IPv6"
linkTitle: "03. IPv4 & IPv6"
weight: 30
description: "Pelajari konversi biner ke desimal, struktur IPv4, alamat privat RFC 1918 vs. publik, loopback dan APIPA, serta notasi 128-bit dan aturan kompresi IPv6."
level: "Beginner"
tags: ["networking", "beginner", "ipv4", "ipv6", "binary", "rfc1918"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Bagaimana komputer merepresentasikan alamat IP dalam biner dan cara mengonversi oktet 8-bit antara biner dan desimal.
- Struktur alamat **IPv4** 32-bit, termasuk rentang publik vs. privat RFC 1918, loopback, dan APIPA.
- Mengapa **IPv6** diciptakan, bagaimana alamat heksadesimal 128-bit ditulis, dan dua aturan kompresi resmi IPv6.

### Mengapa Ini Penting
Setiap keputusan routing, kebijakan firewall, DNS record, dan desain subnet bertumpu pada pengalamatan IP. Memahami nilai bit biner membuat subnetting terasa mudah, dan memahami IPv4 maupun IPv6 mempersiapkan Anda untuk jaringan enterprise serta cloud dual-stack modern.

### Prasyarat
- [02. Model OSI dan TCP/IP](/id/networking/01-fundamentals/02-osi-and-tcpip-models/)

---

## Konsep Dasar

**Alamat IP (Internet Protocol)** adalah pengidentifikasi logis Layer 3 yang ditetapkan ke sebuah antarmuka jaringan. Berbeda dengan alamat MAC—yang mengidentifikasi kartu jaringan pada satu tautan lokal—alamat IP bersifat **hierarkis**: bagian awal mengidentifikasi **jaringan**, dan bagian sisanya mengidentifikasi **host** di dalam jaringan tersebut.

### Dasar-Dasar Biner dan Desimal

Komputer memproses alamat IP sepenuhnya dalam bentuk biner (`0` dan `1`). Alamat IPv4 memiliki panjang **32 bit**, dibagi menjadi empat kelompok 8-bit yang disebut **oktet**. Setiap posisi bit di dalam oktet merepresentasikan perpangkatan 2:

| Posisi Bit | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Nilai Desimal** | **128** | **64** | **32** | **16** | **8** | **4** | **2** | **1** |

- Nilai minimum satu oktet: `00000000` = `0`
- Nilai maksimum satu oktet: `11111111` = `128 + 64 + 32 + 16 + 8 + 4 + 2 + 1` = `255`

#### Contoh Konversi Terpandu: `192.168.10.25`
- `192` = `128 + 64` → `11000000`
- `168` = `128 + 32 + 8` → `10101000`
- `10` = `8 + 2` → `00001010`
- `25` = `16 + 8 + 1` → `00011001`

Representasi biner 32-bit lengkap: `11000000.10101000.00001010.00011001`.

---

## Konsep Inti

### Struktur Alamat IPv4 dan Rentang Khusus

Karena 32 bit hanya menghasilkan total $2^{32} = 4.294.967.296$ alamat IPv4—jauh lebih sedikit dibandingkan jumlah perangkat yang terhubung di seluruh dunia—standar IETF membagi ruang IPv4 menjadi alamat **publik (dapat di-route secara global)** dan rentang **tujuan khusus / privat**.

```mermaid
flowchart TD
    IPV4["Ruang Alamat IPv4 (32-bit · ~4,29 Miliar)"]
    PUB["IP Publik Dapat Di-route Secara Global<br/>Dialokasikan oleh RIR (ARIN, RIPE, APNIC, dll.)"]
    PRIV["IP Privat RFC 1918<br/>10.0.0.0/8 · 172.16.0.0/12 · 192.168.0.0/16"]
    SPEC["Rentang Penggunaan Khusus<br/>Loopback 127.0.0.0/8 · APIPA 169.254.0.0/16<br/>CGNAT 100.64.0.0/10 · Dokumentasi TEST-NET"]

    IPV4 --> PUB
    IPV4 --> PRIV
    IPV4 --> SPEC
```

| Rentang | CIDR | Standar | Kegunaan |
| :--- | :--- | :--- | :--- |
| `10.0.0.0` – `10.255.255.255` | `10.0.0.0/8` | RFC 1918 | Jaringan enterprise privat (~16,7 juta alamat) |
| `172.16.0.0` – `172.31.255.255` | `172.16.0.0/12` | RFC 1918 | Jaringan privat skala menengah/besar (~1 juta alamat) |
| `192.168.0.0` – `192.168.255.255` | `192.168.0.0/16` | RFC 1918 | LAN rumah dan kantor kecil privat (65.536 alamat) |
| `127.0.0.0` – `127.255.255.255` | `127.0.0.0/8` | RFC 1122 | **Loopback** (`127.0.0.1` menguji stack TCP/IP milik host sendiri) |
| `169.254.0.0` – `169.254.255.255` | `169.254.0.0/16` | RFC 3927 | **APIPA / Link-Local** (otomatis ditetapkan saat DHCP gagal) |
| `100.64.0.0` – `100.127.255.255` | `100.64.0.0/10` | RFC 6598 | Carrier-Grade NAT (ruang alamat bersama ISP) |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | Masing-masing `/24` | RFC 5737 | Contoh dokumentasi & lab (`TEST-NET-1/2/3`) |

> **Penting:** Alamat privat RFC 1918 **tidak di-route di internet publik**. Host internal mencapai internet dengan menerjemahkan IP privat ke IP publik melalui **NAT** (dibahas pada [Bagian 2: NAT](/id/networking/02-intermediate/03-nat/)).

### Struktur IPv6 (Pengalamatan 128-Bit)

**IPv6** (RFC 8200) mengatasi kehabisan IPv4 secara permanen dengan **alamat 128-bit** ($2^{128} \approx 3,4 \times 10^{38}$ alamat). Karena menulis 128 bit biner tidak praktis, IPv6 menggunakan **8 kelompok (hextet) yang masing-masing terdiri dari 4 digit heksadesimal** dan dipisahkan oleh titik dua (`:`). Setiap digit heksadesimal merepresentasikan 4 bit (`0`–`9`, `a`–`f`).

Contoh lengkap tanpa kompresi:
```text
2001:0db8:0000:0000:0000:0000:0000:0001
```

#### Dua Aturan Kompresi Resmi IPv6 (RFC 5952)
1. **Hilangkan Angka Nol di Depan (*Leading Zeros*)** pada setiap kelompok 16-bit (`0db8` → `db8`, `0000` → `0`, `0001` → `1`). Jangan pernah menghapus angka nol di belakang (`0100` menjadi `100`, bukan `1`).
2. **Kompres Satu Rangkaian Terpanjang Kelompok Nol Penuh dengan `::`:** Ganti rangkaian berurutan terpanjang yang terdiri dari dua atau lebih kelompok `:0:` dengan titik dua ganda (`::`). Anda hanya boleh menggunakan `::` **sekali** per alamat; jika lebih dari sekali, alamat tersebut menjadi ambigu.

Menerapkan kedua aturan pada `2001:0db8:0000:0000:0000:0000:0000:0001`:
1. Hilangkan angka nol di depan: `2001:db8:0:0:0:0:0:1`
2. Ringkas kelompok nol berurutan: **`2001:db8::1`**

#### Jenis-Jenis Alamat IPv6 Utama

| Jenis | Prefix | Padanan IPv4 | Cakupan / Penggunaan |
| :--- | :--- | :--- | :--- |
| **Global Unicast (GUA)** | `2000::/3` | IPv4 Publik | Dapat di-route secara global di internet (misalnya `2001:db8::/32` untuk dokumentasi) |
| **Unique Local (ULA)** | `fc00::/7` (`fd00::/8`) | Privat RFC 1918 | Routing internal privat; tidak di-route di internet publik |
| **Link-Local** | `fe80::/10` | APIPA (`169.254/16`) | Wajib ada di setiap antarmuka IPv6; digunakan untuk Neighbor Discovery & gateway |
| **Loopback** | `::1/128` | `127.0.0.1/8` | Pengujian mandiri host lokal |
| **Multicast** | `ff00::/8` | `224.0.0.0/4` | Pengiriman satu-ke-banyak (IPv6 **tidak memiliki** alamat broadcast!) |

---

## Contoh Praktik

### 1. Melihat Alamat IPv4 dan IPv6 Sekaligus di Linux
```bash
ip address show
```
Cari `inet` (IPv4) dan `inet6` (IPv6):
```text
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500
    link/ether 52:54:00:1a:2b:3c brd ff:ff:ff:ff:ff:ff
    inet 192.168.10.25/24 brd 192.168.10.255 scope global dynamic eth0
    inet6 2001:db8:10::25/64 scope global
    inet6 fe80::5054:ff:fe1a:2b3c/64 scope link
```
Perhatikan bahwa `eth0` memiliki alamat IPv6 Global Unicast (`scope global`) sekaligus alamat Link-Local otomatis (`fe80::.../64`, `scope link`).

### 2. Menguji Loopback pada IPv4 dan IPv6
```bash
ping -c 2 127.0.0.1
ping -6 -c 2 ::1
```

### 3. Pemeriksaan Cepat Biner & Kompresi Menggunakan Python
```bash
python3 -c 'import ipaddress; print(ipaddress.IPv6Address("2001:0db8:0000:0000:0042:0000:0000:0001"))'
```
Output:
```text
2001:db8::42:0:0:1
```
Perhatikan bagaimana RFC 5952 memilih rangkaian nol **paling kiri** ketika panjangnya seri (`0:0`) untuk `::` sementara rangkaian kedua hanya dikompres dengan penghapusan nol di depan (`0:0`).

---

## Uji Pemahaman

1. **Konversikan oktet IPv4 desimal `212` ke dalam biner 8-bit.**
<details>
<summary>Lihat Jawaban</summary>
<code>212 = 128 + 64 + 16 + 4</code> → <strong><code>11010100</code></strong> (128+64=192; +16=208; +4=212).
</details>

2. **Sebuah workstation di LAN kantor menunjukkan alamat IPv4 `169.254.48.19` dan tidak dapat mengakses internet. Apa yang ditunjukkan oleh alamat ini?**
<details>
<summary>Lihat Jawaban</summary>
<code>169.254.0.0/16</code> adalah <strong>APIPA (Automatic Private IP Addressing / link-local)</strong>. Workstation gagal memperoleh lease dari server DHCP sehingga menetapkan IP link-local untuk dirinya sendiri.
</details>

3. **Kompres alamat IPv6 `fe80:0000:0000:0000:020c:29ff:fe4a:00b0` menggunakan aturan RFC 5952.**
<details>
<summary>Lihat Jawaban</summary>
<strong><code>fe80::20c:29ff:fe4a:b0</code></strong> — tiga kelompok <code>0000</code> berurutan diringkas menjadi <code>::</code>, dan angka nol di depan dihapus dari <code>020c</code> serta <code>00b0</code> (dengan mempertahankan angka nol di belakang pada <code>b0</code>).
</details>

4. **Mengapa `2001:db8::1::2` merupakan alamat IPv6 yang tidak valid?**
<details>
<summary>Lihat Jawaban</summary>
Singkatan <code>::</code> hanya boleh muncul <strong>paling banyak satu kali</strong> dalam satu alamat IPv6. Menggunakannya dua kali membuat mustahil untuk mengetahui berapa banyak kelompok 16-bit bernilai nol di masing-masing celah.
</details>

---

## Bacaan Lanjutan

- [RFC 1918 — Address Allocation for Private Internets](https://datatracker.ietf.org/doc/html/rfc1918)
- [RFC 5952 — A Recommendation for IPv6 Address Text Representation](https://datatracker.ietf.org/doc/html/rfc5952)
- [RFC 8200 — Internet Protocol, Version 6 (IPv6) Specification](https://datatracker.ietf.org/doc/html/rfc8200)
- **Modul Berikutnya:** [04. Subnetting & CIDR](/id/networking/01-fundamentals/04-subnetting/)
