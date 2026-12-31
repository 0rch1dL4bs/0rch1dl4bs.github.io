---
title: "Dasar-Dasar Routing"
linkTitle: "01. Dasar-Dasar Routing"
weight: 10
description: "Pelajari cara router Layer 3 meneruskan paket, membaca tabel routing, menerapkan longest prefix match, menggunakan default gateway, serta mengevaluasi administrative distance vs. metrik."
level: "Intermediate"
tags: ["networking", "intermediate", "routing", "lpm", "administrative-distance"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara router Layer 3 melepas header Layer 2, mencari IP tujuan, mengurangi TTL, dan meneruskan paket hop demi hop.
- Cara **Longest Prefix Match (LPM)** menentukan rute mana yang menang ketika beberapa entri cocok dengan satu IP tujuan.
- Cara **Administrative Distance (AD)** dan **metrik routing** menjalankan peran yang sama sekali berbeda dalam membangun tabel routing.
- Cara host menggunakan **default gateway** dan router menggunakan **default route (`0.0.0.0/0`)**.

### Mengapa Ini Penting
Routing adalah mekanisme yang menghubungkan subnet-subnet independen menjadi jaringan enterprise yang saling terhubung atau menjadi internet global. Kesalahpahaman terhadap Longest Prefix Match atau Administrative Distance adalah salah satu cara tercepat menciptakan jalur asimetris, trafik yang terbuang (*blackholed*), atau tautan *failover* yang gagal berfungsi.

### Prasyarat
- [04. Subnetting & CIDR](/id/networking/01-fundamentals/04-subnetting/)
- [05. Ethernet dan Switching](/id/networking/01-fundamentals/05-ethernet-and-switching/)

---

## Konsep Dasar

Sementara switch meneruskan frame di dalam satu jaringan menggunakan alamat MAC, **router** menghubungkan subnet IP yang berbeda menggunakan **alamat IP Layer 3**.

Saat paket IPv4 tiba di antarmuka masuk (*ingress*) router, router melakukan lima operasi dalam hitungan mikrodetik:
1. **De-enkapsulasi Layer 2:** Memverifikasi Ethernet Frame Check Sequence (FCS) dan melepas header frame Layer 2 yang masuk.
2. **Validasi & Pengurangan TTL:** Mengurangi field **Time to Live (TTL)** IPv4 sebanyak `1` (atau *Hop Limit* pada IPv6). Jika TTL mencapai `0`, paket dibuang dan router mengirimkan pesan ICMP `Time Exceeded` kembali ke pengirim—mencegah *routing loop* tanpa batas.
3. **Pencarian Tabel Routing:** Membandingkan **alamat IP Tujuan** paket terhadap semua prefix di tabel routing (**RIB / FIB**) untuk memilih IP *next-hop* dan antarmuka keluar (*egress*) terbaik.
4. **Resolusi Alamat Layer 2 Next-Hop:** Mencari alamat MAC milik router *next-hop* (atau host yang terhubung langsung) melalui tabel ARP.
5. **Re-enkapsulasi & Transmisi:** Membungkus paket IP ke dalam header Layer 2 yang baru (menggunakan MAC *egress* router sebagai Source MAC dan MAC *next-hop* sebagai Destination MAC) lalu mengirimkannya keluar melalui port *egress*.

---

## Konsep Inti

### Longest Prefix Match (LPM)

Keputusan penerusan paket oleh router mengikuti **satu aturan mutlak di atas segalanya: Longest Prefix Match**. Apa pun protokol, metrik, atau administrative distance-nya, rute dengan **subnet mask paling spesifik (`/prefix` terpanjang)** yang cocok dengan IP tujuan akan selalu menang.

Misalkan tabel routing sebuah router menyimpan empat rute berikut, dan sebuah paket tiba dengan tujuan **`10.10.20.45`**:

| Entri Rute | Panjang Prefix | Cocok dengan `10.10.20.45`? | Hasil |
| :--- | :---: | :---: | :--- |
| `0.0.0.0/0` via `203.0.113.1` | `/0` | Ya (cocok dengan semua alamat) | Terlalu luas |
| `10.0.0.0/8` via `172.16.1.1` | `/8` | Ya (`10.x.x.x`) | Kurang spesifik |
| `10.10.20.0/24` via `172.16.2.1` | `/24` | Ya (`10.10.20.0`–`.255`) | Kurang spesifik |
| **`10.10.20.32/27` via `172.16.3.1`** | **`/27`** | **Ya (`10.10.20.32`–`.63`)** | **PEMENANG (Longest Match!)** |

Meskipun `10.10.20.0/24` merupakan static route dan `10.10.20.32/27` dipelajari melalui OSPF, **`10.10.20.32/27` tetap menang** karena `/27` lebih spesifik daripada `/24`.

### Administrative Distance vs. Metrik

Apa yang terjadi ketika router mempelajari **prefix dan mask yang persis sama** (misalnya `10.20.0.0/24`) dari dua sumber berbeda?

```mermaid
flowchart TD
    PKT["Dua Kandidat Rute untuk Prefix yang PERSIS Sama<br/>(mis. 10.20.0.0/24)"]
    Q1{"Sumber / Protokol Routing Sama?"}
    AD["Bandingkan Administrative Distance (AD)<br/>(AD Lebih Rendah = Sumber Lebih Dipercaya)<br/>Pemenang Dipasang di Tabel Routing"]
    MET["Bandingkan Metrik Protokol<br/>(Cost / Hop Count Lebih Rendah = Jalur Lebih Baik)<br/>Metrik Sama → ECMP Load Balancing"]

    PKT --> Q1
    Q1 -->|"Tidak (mis. Static vs. OSPF)"| AD
    Q1 -->|"Ya (mis. Dua Jalur OSPF)"| MET
```

- **Administrative Distance (AD)** (disebut **Distance** di MikroTik RouterOS): Menilai tingkat *kepercayaan* berbagai sumber routing ketika mengiklankan prefix yang persis sama. **Nilai lebih rendah lebih diprioritaskan.**
- **Metrik:** Digunakan *di dalam satu protokol routing yang sama* (seperti OSPF Cost berdasarkan bandwidth tautan) untuk memilih jalur tercepat. **Nilai lebih rendah lebih diprioritaskan.**

| Sumber Rute | AD Default Cisco IOS | Distance Default MikroTik RouterOS |
| :--- | :---: | :---: |
| Directly Connected | `0` | `0` |
| Static Route | `1` | `1` |
| OSPF (Internal) | `110` | `110` |
| RIP | `120` | `120` |
| Unreachable / Untrusted | `255` | `255` |

### Default Gateway vs. Default Route
- Pada **end host** (Linux, Windows, macOS), **Default Gateway** hanyalah rute default statis lokal (`0.0.0.0/0` melalui IP LAN router lokal) yang memberi tahu host ke mana harus mengirim trafik yang ditujukan ke luar subnet-nya sendiri.
- Pada **router**, **Default Route (`0.0.0.0/0` di IPv4, `::/0` di IPv6)** bertindak sebagai **Gateway of Last Resort**—digunakan hanya ketika tidak ada rute yang lebih spesifik yang cocok.

---

## Contoh Praktis

### 1. Memeriksa Tabel Routing di Linux
```bash
ip route show
```
Contoh output:
```text
default via 192.168.10.1 dev eth0 proto dhcp src 192.168.10.25 metric 100
10.50.0.0/24 via 192.168.10.254 dev eth0 proto static
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.25
```
Tanyakan langsung ke Linux rute mana yang akan dipilih untuk IP tertentu (menguji Longest Prefix Match secara langsung):
```bash
ip route get 10.50.0.15
```
Output:
```text
10.50.0.15 via 192.168.10.254 dev eth0 src 192.168.10.25 uid 1000
```

### 2. Memeriksa Tabel Routing Cisco IOS
```cisco
R1# show ip route
Codes: L - local, C - connected, S - static, O - OSPF

Gateway of last resort is 203.0.113.1 to network 0.0.0.0

S*    0.0.0.0/0 [1/0] via 203.0.113.1
      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.1.1.0/24 is directly connected, GigabitEthernet0/0
L        10.1.1.1/32 is directly connected, GigabitEthernet0/0
O     192.168.20.0/24 [110/2] via 10.1.1.2, 00:12:41, GigabitEthernet0/0
```
Cara membaca `[110/2]`:
- **`110`** = Administrative Distance (OSPF)
- **`2`** = Metrik Cost OSPF (jumlah cost antarmuka keluar di sepanjang jalur)

### 3. Memeriksa Tabel Routing MikroTik RouterOS v7
```routeros
/ip route print
```
Perhatikan flag **`A`** (*Active*) yang menunjukkan kandidat rute mana yang memenangkan pemilihan, bersama **`D`** (*Dynamic*), **`S`** (*Static*), **`C`** (*Connected*), dan **`o`** (OSPF).

---

## Uji Pemahaman

1. **Sebuah router memiliki dua rute: Static route `10.0.0.0/8` (AD 1) via `192.168.1.1`, dan rute OSPF `10.10.5.0/24` (AD 110) via `192.168.1.2`. Next hop mana yang digunakan untuk paket menuju `10.10.5.100`?**
<details>
<summary>Lihat Jawaban</summary>
<strong><code>192.168.1.2</code> (rute OSPF)</strong>. Longest Prefix Match selalu mengalahkan Administrative Distance: <code>/24</code> lebih spesifik dibandingkan <code>/8</code>. Administrative Distance hanya dibandingkan ketika dua rute mengiklankan <em>prefix dan mask yang persis sama</em>.
</details>

2. **Mengapa router mengurangi field TTL IPv4 di setiap hop?**
<details>
<summary>Lihat Jawaban</summary>
Untuk mencegah paket terus berputar selamanya jika terjadi <em>routing loop</em>. Begitu TTL mencapai <code>0</code>, router membuang paket dan mengembalikan pesan error ICMP <code>Time Exceeded</code> (yang juga menjadi cara kerja <code>traceroute</code> menemukan setiap hop di sepanjang jalur).
</details>

3. **Pada output Cisco IOS `O 172.16.4.0/24 [110/21] via 10.0.0.2`, apa arti `110` dan `21`?**
<details>
<summary>Lihat Jawaban</summary>
<code>110</code> adalah <strong>Administrative Distance</strong> milik OSPF, dan <code>21</code> adalah <strong>metrik cost jalur OSPF</strong> untuk mencapai <code>172.16.4.0/24</code>.
</details>

---

## Bacaan Lanjutan

- [RFC 1812 — Requirements for IP Version 4 Routers](https://datatracker.ietf.org/doc/html/rfc1812)
- [Cisco — Route Selection in Cisco Routers](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/8651-21.html)
- [Dokumentasi MikroTik — IP Routing](https://help.mikrotik.com/docs/spaces/ROS/pages/328084/IP+Routing)
- **Modul Berikutnya:** [02. Routing Statis dan Dinamis](/id/networking/02-intermediate/02-static-and-dynamic-routing/)
