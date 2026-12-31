---
title: "Model OSI dan TCP/IP"
linkTitle: "02. Model OSI & TCP/IP"
weight: 20
description: "Pahami model referensi OSI 7-layer, model TCP/IP 4-layer, Protocol Data Unit (PDU), dan enkapsulasi packet langkah demi langkah."
level: "Beginner"
tags: ["networking", "beginner", "osi", "tcp-ip", "encapsulation"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Mengapa komunikasi jaringan dibagi menjadi lapisan-lapisan konseptual yang independen.
- Peran ketujuh layer dalam **Model Referensi OSI** dan pemetaannya ke **Model TCP/IP**.
- Bagaimana proses **enkapsulasi** dan **dekapsulasi** membungkus serta membuka header saat data melintasi jaringan.
- Bagaimana engineer jaringan menggunakan nomor layer ("masalah Layer 2" vs. "masalah Layer 3") untuk mengisolasi gangguan dengan cepat.

### Mengapa Ini Penting
Ketika sebuah aplikasi gagal terhubung, menebak-nebak secara acak hanya membuang waktu berjam-jam. Model OSI dan TCP/IP memberi Anda peta diagnostik universal: Anda dapat memisahkan masalah kabel (Layer 1), masalah switching/VLAN (Layer 2), masalah routing (Layer 3), pemblokiran port firewall (Layer 4), serta galat DNS/TLS/aplikasi (Layer 7) secara sistematis.

### Prasyarat
- [01. Dasar-Dasar Jaringan](/id/networking/01-fundamentals/01-networking-fundamentals/)

---

## Konsep Dasar

Jaringan komputer generasi awal bersifat proprietary—perangkat keras dari satu vendor tidak dapat berkomunikasi dengan mudah dengan perangkat keras dari vendor lain. Untuk mengatasi hal tersebut, badan standardisasi merancang **model jaringan berlapis**.

Pendekatan berlapis memberikan dua keunggulan utama:
- **Modularitas:** Setiap layer memiliki tugas yang sempit dan terdefinisi dengan jelas. Anda dapat meningkatkan media fisik dari kabel tembaga Ethernet ke serat optik atau Wi-Fi (Layer 1–2) tanpa menulis ulang browser web atau HTTPS (Layer 7).
- **Kosakata Bersama:** Engineer di seluruh dunia langsung memahami maksud dari "Layer 2 loop," "rute Layer 3," atau "aturan firewall Layer 4."

Dua model digunakan berdampingan:
1. **Model OSI (Open Systems Interconnection) (ISO/IEC 7498-1):** Model referensi konseptual 7-layer yang banyak digunakan untuk pembelajaran, perancangan, dan troubleshooting.
2. **Model TCP/IP (Internet Protocol Suite) (RFC 1122):** Model praktis 4-layer yang benar-benar menggerakkan internet modern.

---

## Konsep Inti

### Pemetaan Layer OSI ke Model TCP/IP

| Layer OSI | Nama OSI | Layer TCP/IP | Nama PDU | Protokol / Contoh Utama | Perangkat Utama |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **7** | Application | Application | Data | HTTP/HTTPS, DNS, SSH, SMTP, DHCP | OS Host, Reverse Proxy |
| **6** | Presentation | Application | Data | Enkripsi TLS/SSL, UTF-8, JSON, JPEG | OS Host |
| **5** | Session | Application | Data | Pembentukan/pemeliharaan sesi (RPC, sesi TLS) | OS Host |
| **4** | Transport | Transport | Segment (TCP) / Datagram (UDP) | TCP, UDP, QUIC | OS Host, Stateful Firewall |
| **3** | Network | Internet | Packet | IPv4, IPv6, ICMP, OSPF | Router, Layer 3 Switch |
| **2** | Data Link | Network Access | Frame | Ethernet (802.3), Wi-Fi (802.11), 802.1Q, ARP | Switch, NIC, Access Point |
| **1** | Physical | Network Access | Bits | Tembaga Cat6, fiber single/multi-mode, gelombang RF, transceiver SFP | Kabel, Hub, Repeater |

> **Tips Mengingat (Layer 7 turun ke Layer 1):** **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing — *Application, Presentation, Session, Transport, Network, Data Link, Physical*.

### Enkapsulasi dan Dekapsulasi

Ketika pengirim mentransmisikan data, setiap layer menambahkan header kontrolnya sendiri (dan Layer 2 juga menambahkan trailer Frame Check Sequence). Proses pembungkusan dari atas ke bawah ini disebut **enkapsulasi**. Saat packet tiba di tujuan, host penerima melepas setiap header dalam urutan terbalik—**dekapsulasi**—hingga payload asli mencapai aplikasi target.

```mermaid
flowchart TB
    subgraph SENDER["Pengirim (Enkapsulasi: Atas → Bawah)"]
        direction TB
        S7["Layer 7–5: Application<br/>[ HTTP GET /index.html ]"]
        S4["Layer 4: Transport<br/>[ Header TCP | Data ] (Segment)"]
        S3["Layer 3: Network<br/>[ Header IP | Header TCP | Data ] (Packet)"]
        S2["Layer 2: Data Link<br/>[ Header Eth | IP | TCP | Data | FCS ] (Frame)"]
        S1["Layer 1: Physical<br/>01010110 11001010 ... (Sinyal Listrik / Cahaya / RF)"]
        S7 --> S4 --> S3 --> S2 --> S1
    end

    subgraph NET["Transit Jaringan"]
        SW["Switch Layer 2<br/>Membaca Header Eth<br/>Meneruskan Frame"]
        RT["Router Layer 3<br/>Melepas L2 → Membaca Header IP<br/>Mengenkapsulasi Ulang Frame L2 Baru"]
        SW --> RT
    end

    subgraph RECEIVER["Penerima (Dekapsulasi: Bawah → Atas)"]
        direction TB
        R1["Layer 1: Physical<br/>Menerima Bit"]
        R2["Layer 2: Data Link<br/>Memverifikasi FCS & MAC Tujuan"]
        R3["Layer 3: Network<br/>Memverifikasi IP Tujuan"]
        R4["Layer 4: Transport<br/>Mengirim ke Port Tujuan 443"]
        R7["Layer 7–5: Application<br/>Web Server Memproses Permintaan"]
        R1 --> R2 --> R3 --> R4 --> R7
    end

    S1 --> SW
    RT --> R1
```

Perhatikan satu detail penting di tengah diagram:
- **Alamat IP Layer 3 tetap konstan** dari pengirim awal hingga tujuan akhir (kecuali dimodifikasi oleh NAT).
- **Alamat MAC Layer 2 berubah di setiap hop router**, karena header Ethernet hanya mengantarkan frame melintasi tautan fisik saat ini.

---

## Contoh Praktik

### Memeriksa Header Terenkapsulasi dengan `tcpdump`

Anda dapat mengamati Layer 2, 3, dan 4 secara langsung pada sistem Linux menggunakan `tcpdump` (penangkapan packet read-only). Flag `-e` menampilkan header MAC Ethernet Layer 2 bersama header IP Layer 3 dan header TCP/UDP Layer 4:

```bash
sudo tcpdump -i eth0 -n -e -c 3 tcp port 443
```

Contoh output yang diuraikan berdasarkan layer OSI:
```text
14:21:05.112041 52:54:00:1a:2b:3c > 52:54:00:aa:bb:cc, ethertype IPv4 (0x0800), length 74:
    192.168.10.25.54120 > 93.184.216.34.443: Flags [S], seq 1024881, win 64240, length 0
```

| Field Output | Layer OSI | Arti |
| :--- | :---: | :--- |
| `52:54:00:1a:2b:3c > 52:54:00:aa:bb:cc` | **Layer 2** | MAC host sumber mengirim frame ke MAC default gateway |
| `ethertype IPv4 (0x0800)` | **Layer 2 → 3** | Memberi tahu NIC penerima bahwa payload di dalamnya adalah packet IPv4 |
| `192.168.10.25 > 93.184.216.34` | **Layer 3** | Alamat IPv4 sumber dan alamat IPv4 tujuan akhir |
| `.54120 > .443: Flags [S]` | **Layer 4** | Port sumber ephemeral TCP `54120` memulai `SYN` ke port HTTPS `443` |

### Memeriksa Status Tautan pada Layer 1 dan Layer 2
```bash
ip -s link show eth0
```
Perhatikan `state UP` (sinyal fisik Layer 1 terdeteksi) serta penghitung `RX/TX errors` atau `dropped` untuk mendeteksi masalah kabel atau ketidakcocokan duplex lebih awal.

---

## Uji Pemahaman

1. **Saat sebuah packet IP melintasi tiga router dari client di Jakarta ke web server di Frankfurt, alamat header mana yang berubah di setiap hop, dan mana yang tetap end-to-end?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Alamat MAC sumber dan tujuan Ethernet Layer 2</strong> ditulis ulang di setiap hop router untuk masing-masing tautan lokal. <strong>Alamat IP sumber dan tujuan Layer 3</strong> tetap end-to-end (kecuali ada translasi NAT di gateway tepi).
</details>

2. **Layer OSI mana saja yang berkorespondensi dengan satu layer "Application" pada model TCP/IP?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Layer 7 (Application)</strong>, <strong>Layer 6 (Presentation)</strong>, dan <strong>Layer 5 (Session)</strong> pada OSI semuanya dipetakan ke dalam layer Application pada model TCP/IP.
</details>

3. **Seorang pengguna dapat menjalankan `ping 8.8.8.8` dengan sukses dan `curl https://1.1.1.1` berhasil, tetapi mengetik `https://example.com` gagal dengan pesan "Could not resolve host." Layer OSI mana yang kemungkinan besar mengalami gangguan?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Layer 7 (Application)</strong> — khususnya resolusi nama DNS. Layer 1 hingga 4 sudah terbukti berfungsi karena ICMP (`ping`) dan HTTPS menggunakan alamat IP mentah berhasil.
</details>

---

## Bacaan Lanjutan

- [RFC 1122 — Requirements for Internet Hosts — Communication Layers](https://datatracker.ietf.org/doc/html/rfc1122)
- [Cisco — Internetworking Basics (OSI Reference Model)](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13769-5.html)
- **Modul Berikutnya:** [03. Dasar-Dasar IPv4 dan IPv6](/id/networking/01-fundamentals/03-ipv4-and-ipv6-fundamentals/)
