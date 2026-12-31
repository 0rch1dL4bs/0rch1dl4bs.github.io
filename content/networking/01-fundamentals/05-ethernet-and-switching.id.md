---
title: "Ethernet dan Switching"
linkTitle: "05. Ethernet & Switching"
weight: 50
description: "Pelajari cara kerja frame Ethernet Layer 2, alamat MAC, resolusi ARP, tabel alamat MAC switch, serta domain broadcast vs. domain collision."
level: "Beginner"
tags: ["networking", "beginner", "ethernet", "switching", "mac", "arp"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Struktur **frame Ethernet IEEE 802.3** dan **alamat MAC 48-bit**.
- Bagaimana **ARP (Address Resolution Protocol)** memetakan alamat IPv4 ke alamat MAC lokal.
- Bagaimana switch Ethernet mempelajari, meneruskan, membanjiri (*flood*), dan menghapus entri **tabel alamat MAC** secara dinamis.
- Perbedaan antara **collision domain** dan **broadcast domain**.

### Mengapa Ini Penting
Sebelum sebuah packet meninggalkan kantor Anda atau mencapai router, packet tersebut harus melintasi LAN switch Layer 2. Memahami tabel MAC, cache ARP, dan batas broadcast memungkinkan Anda melacak kesalahan pengkabelan, mengisolasi loop Layer 2, dan mendeteksi serangan ARP spoofing.

### Prasyarat
- [04. Subnetting & CIDR](/id/networking/01-fundamentals/04-subnetting/)

---

## Konsep Dasar

Di dalam satu Local Area Network (LAN), perangkat berkomunikasi pada **Layer 2 (Data Link)** menggunakan frame **Ethernet (IEEE 802.3)**.

### Alamat MAC
Setiap kartu antarmuka jaringan (NIC) Ethernet dan Wi-Fi memiliki **alamat MAC (Media Access Control) 48-bit (6-byte)**, yang biasanya ditulis sebagai 12 digit heksadesimal seperti `00:1a:2b:3c:4d:5e` atau `001a.2b3c.4d5e`:
- **24 bit pertama (3 byte):** **OUI (Organizationally Unique Identifier)** yang ditetapkan oleh IEEE kepada vendor perangkat keras (misalnya Cisco, Intel, MikroTik).
- **24 bit terakhir (3 byte):** Pengidentifikasi unik khusus perangkat yang ditetapkan oleh pabrikan.
- **Broadcast MAC (`ff:ff:ff:ff:ff:ff`):** Dikirimkan ke **setiap** perangkat di dalam broadcast domain Layer 2 yang sama.

### Tata Letak Frame Ethernet II

| Field | Ukuran | Kegunaan |
| :--- | :---: | :--- |
| **Preamble + SFD** | 8 byte | Menyinkronkan clock penerima dan menandai awal frame (framing Layer 1) |
| **Destination MAC** | 6 byte | Alamat MAC NIC target (unicast, multicast, atau `ff:ff:ff:ff:ff:ff`) |
| **Source MAC** | 6 byte | Alamat MAC NIC pengirim (digunakan oleh switch untuk mempelajari lokasi port) |
| **EtherType** | 2 byte | Mengidentifikasi protokol Layer 3 yang dienkapsulasi (`0x0800` = IPv4, `0x0806` = ARP, `0x86DD` = IPv6) |
| **Payload (Data)** | 46–1500 byte | Packet IP yang dienkapsulasi (MTU standar = 1500 byte) |
| **FCS (CRC-32)** | 4 byte | Frame Check Sequence untuk mendeteksi dan membuang frame yang rusak |

---

## Konsep Inti

### Bagaimana ARP Menjembatani Layer 3 dan Layer 2

Misalkan `PC-A` (`192.168.10.10`) ingin mengirim packet IP ke `PC-B` (`192.168.10.20`) pada subnet `/24` yang sama. `PC-A` mengetahui alamat IP `PC-B`, tetapi switch Ethernet hanya memahami **alamat MAC**. `PC-A` memeriksa **cache ARP** lokalnya; jika belum ada entri, ia menjalankan **ARP (RFC 826)**:

```mermaid
sequenceDiagram
    participant PCA as PC-A (192.168.10.10<br/>MAC: AA:AA)
    participant SW as Switch L2
    participant PCB as PC-B (192.168.10.20<br/>MAC: BB:BB)
    participant PCC as PC-C (192.168.10.30<br/>MAC: CC:CC)

    PCA->>SW: ARP Request (Broadcast Dest: FF:FF:FF:FF:FF:FF)<br/>"Siapa yang memiliki 192.168.10.20? Beri tahu 192.168.10.10"
    Note over SW: Mempelajari AA:AA di Port 1<br/>Membanjiri broadcast ke semua port lain
    SW->>PCB: ARP Request (Diteruskan/Flooded)
    SW->>PCC: ARP Request (Diteruskan - PC-C mengabaikan)
    PCB->>SW: ARP Reply (Unicast Dest: AA:AA)<br/>"192.168.10.20 berada di BB:BB"
    Note over SW: Mempelajari BB:BB di Port 2<br/>Meneruskan unicast hanya ke Port 1
    SW->>PCA: ARP Reply (Unicast)
```

> **Bagaimana jika IP tujuan berada pada subnet yang berbeda?** `PC-A` mengetahui bahwa IP target berada di luar subnet mask miliknya, sehingga ia melakukan ARP untuk mendapatkan **alamat MAC Default Gateway-nya**—bukan alamat MAC server jarak jauh.

### Bagaimana Switch Mempelajari dan Meneruskan Frame

Switch Ethernet membangun **Tabel Alamat MAC (tabel CAM)** secara otomatis tanpa konfigurasi manual menggunakan empat tindakan sederhana:
1. **Learn (Mempelajari):** Setiap kali frame tiba di sebuah port, switch memeriksa **Source MAC** dan mencatat `(Source MAC → Port Masuk)` dengan batas waktu (umumnya 300 detik).
2. **Forward (Unicast Diketahui):** Jika **Destination MAC** sudah ada di tabel, switch mengirim frame **hanya** melalui satu port tersebut.
3. **Flood (Unicast Tidak Diketahui / Broadcast):** Jika Destination MAC tidak ada di tabel—atau berupa `ff:ff:ff:ff:ff:ff`—switch menyalin frame ke **semua port aktif dalam VLAN yang sama kecuali port tempat frame masuk**.
4. **Filter (Menyaring):** Jika Destination MAC berada pada port yang **sama** dengan port masuknya, switch membuang frame tersebut.

### Collision Domain vs. Broadcast Domain

| Konsep | Definisi | Dipisahkan Oleh |
| :--- | :--- | :--- |
| **Collision Domain** | Segmen media bersama di mana dua transmisi bersamaan dapat bertabrakan (umum terjadi pada hub Ethernet lawas) | **Setiap port pada switch full-duplex modern** adalah collision domain tersendiri (secara efektif menghilangkan tabrakan) |
| **Broadcast Domain** | Kumpulan seluruh perangkat yang menerima frame broadcast Layer 2 (`ff:ff:ff:ff:ff:ff`) | **Router (antarmuka Layer 3)** dan **VLAN** memisahkan broadcast domain—switch datar (*flat*) menjaga semua port dalam satu broadcast domain |

---

## Contoh Praktik

### 1. Memeriksa Tabel ARP / Neighbor Lokal di Linux
```bash
ip neighbor show
```
Contoh output:
```text
192.168.10.1 dev eth0 lladdr 52:54:00:aa:bb:cc REACHABLE
192.168.10.20 dev eth0 lladdr 52:54:00:11:22:33 STALE
```
- `REACHABLE`: Keterjangkauan dua arah aktif yang baru saja terkonfirmasi.
- `STALE`: Entri cache yang akan diverifikasi ulang saat digunakan berikutnya.
- `INCOMPLETE`: Permintaan ARP telah dikirim dan menunggu balasan (sering menandakan host mati, subnet mask salah, atau terputus di Layer 2).

### 2. Memeriksa Tabel Alamat MAC Switch (Cisco IOS)
```cisco
SW1# show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
   1    0050.7966.6800    DYNAMIC     Gi0/1
   1    0050.7966.6801    DYNAMIC     Gi0/2
```
Hal ini memastikan secara persis di port switch fisik mana NIC setiap host terpasang—sangat berharga saat melacak lokasi fisik workstation atau menemukan perangkat liar (*rogue device*).

### 3. Memeriksa Host yang Terpelajari di MikroTik RouterOS v7
```routeros
/interface bridge host print
```
Menampilkan setiap alamat MAC yang dipelajari, port bridge-nya, VLAN ID (VID), serta apakah entri tersebut bersifat dinamis (`D`) atau lokal (`L`).

---

## Uji Pemahaman

1. **Field mana pada frame Ethernet masuk yang dibaca switch untuk mengisi tabel alamat MAC-nya, dan field mana yang dibaca untuk memutuskan ke mana frame diteruskan?**
<details>
<summary>Lihat Jawaban</summary>
Switch membaca <strong>alamat Source MAC</strong> untuk mempelajari di port mana pengirim berada, dan membaca <strong>alamat Destination MAC</strong> untuk memutuskan ke port keluar mana frame harus diteruskan atau di-flood.
</details>

2. **Sebuah switch Gigabit Ethernet unmanaged 24-port datar memiliki 20 PC yang terpasang tanpa konfigurasi VLAN. Berapa banyak collision domain dan berapa banyak broadcast domain yang ada?**
<details>
<summary>Lihat Jawaban</summary>
Terdapat <strong>20 collision domain aktif</strong> (satu per port switch yang aktif; total 24 port) dan <strong>1 broadcast domain</strong> (karena switch membanjiri broadcast Layer 2 ke seluruh port dalam VLAN yang sama).
</details>

3. **`PC-A` (`192.168.10.10/24`, default gateway `192.168.10.1`) mengirim packet HTTPS ke `93.184.216.34`. Alamat MAC milik siapa yang dimasukkan `PC-A` ke dalam field Destination MAC pada frame Ethernet?**
<details>
<summary>Lihat Jawaban</summary>
<code>PC-A</code> memasukkan alamat MAC dari <strong>default gateway-nya (<code>192.168.10.1</code>)</strong> pada field Destination MAC, karena <code>93.184.216.34</code> berada di luar subnet lokal <code>192.168.10.0/24</code>.
</details>

---

## Bacaan Lanjutan

- [RFC 826 — An Ethernet Address Resolution Protocol (ARP)](https://datatracker.ietf.org/doc/html/rfc826)
- [IEEE 802.3 Ethernet Working Group](https://www.ieee802.org/3/)
- [Cisco — Understanding How Switches Forward Frames](https://www.cisco.com/c/en/us/support/docs/lan-switching/switched-virtual-interfaces-svi/116358-technote-svi-00.html)
- **Modul Berikutnya:** [06. VLAN & Trunking 802.1Q](/id/networking/01-fundamentals/06-vlans/)
