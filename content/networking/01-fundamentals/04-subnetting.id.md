---
title: "Subnetting dan CIDR"
linkTitle: "04. Subnetting"
weight: 40
description: "Kuasai notasi CIDR, subnet mask, perhitungan ukuran blok, contoh perhitungan langkah demi langkah /24, /26, /28, dan /30, serta pengenalan VLSM."
level: "Beginner"
tags: ["networking", "beginner", "subnetting", "cidr", "vlsm", "ipv4"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Bagaimana subnet mask dan prefix **CIDR** (Classless Inter-Domain Routing) membagi alamat IPv4 menjadi bagian jaringan (*network*) dan bagian host.
- Cara menghitung **alamat network**, **alamat broadcast**, **host pertama/terakhir yang dapat digunakan**, dan **jumlah host yang tersedia** untuk prefix mana pun.
- Perhitungan terpandu langkah demi langkah untuk subnet `/24`, `/26`, `/28`, dan `/30`.
- Bagaimana **VLSM** (Variable Length Subnet Masking) mengalokasikan subnet berukuran tepat tanpa memboroskan ruang IPv4.

### Mengapa Ini Penting
Subnetting adalah salah satu keterampilan paling praktis dalam dunia TI dan jaringan. Cloud VPC, pod Kubernetes, VLAN kantor, tunnel VPN, dan aturan firewall semuanya bergantung pada batas CIDR yang akurat. Satu kesalahan menghitung prefix dapat membuat dua jaringan saling tumpang tindih atau membuka rentang host yang lebih luas dari yang seharusnya dalam aturan akses.

### Prasyarat
- [03. Dasar-Dasar IPv4 dan IPv6](/id/networking/01-fundamentals/03-ipv4-and-ipv6-fundamentals/) (terutama nilai biner 8-bit: 128, 64, 32, 16, 8, 4, 2, 1)

---

## Konsep Dasar

Sebuah alamat IPv4 saja (`192.168.10.150`) tidak memberi tahu komputer di mana bagian network berakhir dan bagian host dimulai. Batas tersebut ditentukan oleh **subnet mask 32-bit** (atau singkatannya berupa **panjang prefix CIDR**, ditulis `/n`, yang diperkenalkan dalam RFC 4632):

- Setiap **bit `1`** pada subnet mask mengidentifikasi **network prefix**.
- Setiap **bit `0`** pada subnet mask mengidentifikasi **bagian host**.

Sebagai contoh, `/26` berarti dua puluh enam bit `1` berturut-turut diikuti enam bit `0`:
```text
Binary Mask:  11111111.11111111.11111111.11000000
Decimal Mask: 255     .255     .255     .192
```

### Tiga Rumus yang Wajib Dikuasai Setiap Engineer
Misalkan $n$ adalah panjang prefix CIDR (bit network) dan $h = 32 - n$ adalah jumlah bit host:
1. **Total Alamat dalam Subnet:** $2^h$
2. **Alamat Host yang Dapat Digunakan:** $2^h - 2$ (dikurangi **Network ID**—seluruh bit host `0`—dan **Broadcast Address**—seluruh bit host `1`)
3. **Ukuran Blok (Kelipatan) pada Oktet Menarik (*Interesting Octet*):** $256 - (\text{nilai mask pada oktet tersebut})$

---

## Konsep Inti

### Tabel Referensi Cepat (`/24` hingga `/30`)

| CIDR | Subnet Mask | Bit Host ($h$) | Ukuran Blok | Total IP ($2^h$) | Host Tersedia ($2^h - 2$) | Contoh Penggunaan Umum |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `/24` | `255.255.255.0` | 8 | 256 (1 blok penuh `/24`) | 256 | **254** | VLAN kantor atau lab standar |
| `/25` | `255.255.255.128` | 7 | 128 | 128 | **126** | VLAN departemen menengah |
| `/26` | `255.255.255.192` | 6 | 64 | 64 | **62** | Kantor kecil atau lantai Wi-Fi |
| `/27` | `255.255.255.224` | 5 | 32 | 32 | **30** | Segmen server kecil atau DMZ |
| `/28` | `255.255.255.240` | 4 | 16 | 16 | **14** | Segmen manajemen khusus atau DMZ kecil |
| `/29` | `255.255.255.248` | 3 | 8 | 8 | **6** | Blok IP publik ISP untuk perangkat tepi |
| `/30` | `255.255.255.252` | 2 | 4 | 4 | **2** | Tautan transit point-to-point antar-router |

> **Catatan:** Untuk tautan router-ke-router, RFC 3021 juga mengizinkan prefix `/31` (2 alamat total, 0 broadcast) pada perangkat modern, meskipun `/30` tetap menjadi standar umum di berbagai lab pemula maupun enterprise.

### Contoh Perhitungan Langkah demi Langkah

#### Contoh 1: `/24` — `192.168.10.42/24`
1. **Mask:** `255.255.255.0` ($h = 32 - 24 = 8$ bit host)
2. **Host Tersedia:** $2^8 - 2 = 256 - 2 = 254$
3. **Alamat Network:** `192.168.10.0` (seluruh 8 bit host bernilai `0`)
4. **Alamat Broadcast:** `192.168.10.255` (seluruh 8 bit host bernilai `1`)
5. **Rentang Host Tersedia:** `192.168.10.1` – `192.168.10.254`

#### Contoh 2: `/26` — `192.168.10.150/26`
1. **Mask:** `255.255.255.192` ($h = 32 - 26 = 6$ bit host)
2. **Ukuran Blok:** $256 - 192 = 64$ pada oktet ke-4.
   Batas jaringan yang valid adalah kelipatan 64: **`0`, `64`, `128`, `192`**.
3. **Cari Posisi `150`:** `150` berada di antara `128` dan `192`.
4. **Alamat Network:** `192.168.10.128`
5. **Alamat Broadcast:** Subnet berikutnya dikurangi 1 → $192 - 1 = 191$ → **`192.168.10.191`**
6. **Rentang Host Tersedia:** **`192.168.10.129` – `192.168.10.190`** ($2^6 - 2 = 62$ host)

#### Contoh 3: `/28` — `10.20.30.55/28`
1. **Mask:** `255.255.255.240` ($h = 32 - 28 = 4$ bit host)
2. **Ukuran Blok:** $256 - 240 = 16$ pada oktet ke-4.
   Kelipatan 16: `0`, `16`, `32`, **`48`**, `64`, …
3. **Cari Posisi `55`:** `55` berada di antara `48` dan `64`.
4. **Alamat Network:** **`10.20.30.48`**
5. **Alamat Broadcast:** $64 - 1 = 63$ → **`10.20.30.63`**
6. **Rentang Host Tersedia:** **`10.20.30.49` – `10.20.30.62`** ($2^4 - 2 = 14$ host)

#### Contoh 4: `/30` — `172.16.1.14/30`
1. **Mask:** `255.255.255.252` ($h = 32 - 30 = 2$ bit host)
2. **Ukuran Blok:** $256 - 252 = 4$ pada oktet ke-4.
   Kelipatan 4: `0`, `4`, `8`, **`12`**, `16`, …
3. **Cari Posisi `14`:** `14` berada di antara `12` dan `16`.
4. **Alamat Network:** **`172.16.1.12`**
5. **Alamat Broadcast:** $16 - 1 = 15$ → **`172.16.1.15`**
6. **Rentang Host Tersedia:** **`172.16.1.13` – `172.16.1.14`** ($2^2 - 2 = 2$ host; `.14` adalah host kedua yang dapat digunakan)

### Pengenalan VLSM (Variable Length Subnet Masking)

Alih-alih membagi blok `192.168.50.0/24` menjadi beberapa subnet berukuran sama—yang memboroskan puluhan alamat pada tautan router point-to-point kecil—**VLSM** memungkinkan Anda memecah panjang prefix yang berbeda dari blok induk yang sama. Selalu alokasikan mulai dari **kebutuhan terbesar hingga terkecil** agar setiap subnet dimulai pada kelipatan ukuran bloknya secara rapi:

```mermaid
flowchart LR
    PARENT["Blok Induk<br/>192.168.50.0/24 (256 IP)"]
    S1["LAN Kantor (50 host)<br/>192.168.50.0/26<br/>.0–.63 (62 tersedia)"]
    S2["VLAN Server (12 host)<br/>192.168.50.64/28<br/>.64–.79 (14 tersedia)"]
    S3["Tautan WAN (2 host)<br/>192.168.50.80/30<br/>.80–.83 (2 tersedia)"]
    FREE["Ruang Belum Dialokasikan<br/>.84–.255 (172 IP bebas)"]

    PARENT --> S1
    PARENT --> S2
    PARENT --> S3
    PARENT --> FREE
```

| Segmen | Kebutuhan Host | Prefix Dipilih | Network / CIDR | Rentang Tersedia | Broadcast |
| :--- | :---: | :---: | :--- | :--- | :--- |
| LAN Kantor | 50 | `/26` (62 tersedia) | `192.168.50.0/26` | `.1` – `.62` | `.63` |
| VLAN Server | 12 | `/28` (14 tersedia) | `192.168.50.64/28` | `.65` – `.78` | `.79` |
| Tautan Router | 2 | `/30` (2 tersedia) | `192.168.50.80/30` | `.81` – `.82` | `.83` |

---

## Contoh Praktik

### Memverifikasi Perhitungan Manual dengan Modul `ipaddress` Python

Jangan pernah menebak di lingkungan produksi—setelah menghitung secara manual, verifikasi blok CIDR mana pun dengan satu perintah:

```bash
python3 -c '
import ipaddress
net = ipaddress.IPv4Interface("192.168.10.150/26").network
hosts = list(net.hosts())
print("Network:  ", net.network_address)
print("Netmask:  ", net.netmask)
print("First:    ", hosts[0])
print("Last:     ", hosts[-1])
print("Broadcast:", net.broadcast_address)
print("Usable:   ", len(hosts))
'
```

Output yang diharapkan:
```text
Network:   192.168.10.128
Netmask:   255.255.255.192
First:     192.168.10.129
Last:      192.168.10.190
Broadcast: 192.168.10.191
Usable:    62
```

### Memeriksa Tumpang Tindih Antara Dua Kandidat Subnet
```bash
python3 -c '
import ipaddress
a = ipaddress.IPv4Network("192.168.50.0/26")
b = ipaddress.IPv4Network("192.168.50.64/28")
print("Overlaps?", a.overlaps(b))
'
```
Output: `Overlaps? False`.

---

## Uji Pemahaman

1. **Apa alamat network, alamat broadcast, dan rentang host yang tersedia untuk `192.168.20.200/26`?**
<details>
<summary>Lihat Jawaban</summary>
Mask <code>/26</code> (<code>255.255.255.192</code>) memiliki ukuran blok 64 (<code>0, 64, 128, 192</code>). Karena 200 berada di dalam blok <code>192–255</code>:
<ul>
<li><strong>Network:</strong> <code>192.168.20.192</code></li>
<li><strong>Host Tersedia:</strong> <code>192.168.20.193</code> – <code>192.168.20.254</code> (62 host)</li>
<li><strong>Broadcast:</strong> <code>192.168.20.255</code></li>
</ul>
</details>

2. **Anda membutuhkan subnet yang mendukung minimal 25 host aktif dengan pemborosan alamat seminimal mungkin. Prefix CIDR mana yang sebaiknya Anda pilih, dan berapa banyak host tersedia yang disediakan?**
<details>
<summary>Lihat Jawaban</summary>
Pilih <strong><code>/27</code></strong> (<code>255.255.255.224</code>). Prefix ini memiliki 5 bit host, menyediakan <code>2^5 - 2 = 30</code> alamat host yang dapat digunakan (<code>/28</code> hanya menyediakan 14).
</details>

3. **Dapatkah `10.0.1.8/30` ditetapkan ke antarmuka router sebagai IP host?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Tidak.</strong> Dengan ukuran blok 4 (<code>0, 4, 8, 12</code>), <code>10.0.1.8</code> adalah <strong>alamat network</strong> dari <code>10.0.1.8/30</code>. IP host yang valid untuk subnet tersebut adalah <code>10.0.1.9</code> dan <code>10.0.1.10</code>, dengan broadcast <code>10.0.1.11</code>.
</details>

4. **Mengapa subnet VLSM harus selalu dialokasikan dari yang terbesar hingga yang terkecil?**
<details>
<summary>Lihat Jawaban</summary>
Subnet yang lebih besar memerlukan penyelarasan biner yang lebih ketat (batas ukuran blok yang lebih besar, seperti kelipatan 64 atau 128). Mengalokasikan dari yang terbesar terlebih dahulu menjamin penyelarasan yang rapi dan berkesinambungan tanpa celah terbuang atau tumpang tindih yang tidak disengaja.
</details>

---

## Bacaan Lanjutan

- [RFC 4632 — Classless Inter-Domain Routing (CIDR): The Internet Address Assignment and Aggregation Plan](https://datatracker.ietf.org/doc/html/rfc4632)
- [RFC 3021 — Using 31-Bit Prefixes on IPv4 Point-to-Point Links](https://datatracker.ietf.org/doc/html/rfc3021)
- [Cisco — IP Addressing and Subnetting for New Users](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)
- **Modul Berikutnya:** [05. Ethernet dan Switching](/id/networking/01-fundamentals/05-ethernet-and-switching/)
