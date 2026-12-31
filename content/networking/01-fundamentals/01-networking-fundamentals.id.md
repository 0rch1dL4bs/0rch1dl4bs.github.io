---
title: "Dasar-Dasar Jaringan"
linkTitle: "01. Dasar-Dasar Jaringan"
weight: 10
description: "Konsep inti jaringan untuk pemula: apa itu jaringan, LAN vs. WAN, client dan server, frame vs. packet, TCP vs. UDP, serta port-port umum (well-known ports)."
level: "Beginner"
tags: ["networking", "beginner", "lan", "wan", "tcp", "udp", "ports"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Apa itu jaringan komputer serta peran client, server, switch, dan router.
- Perbedaan antara Local Area Network (LAN) dan Wide Area Network (WAN).
- Bagaimana data disusun menjadi frame, packet, dan segment saat melintasi tautan jaringan.
- Perbedaan antara TCP dan UDP serta port-port umum yang digunakan oleh layanan TI sehari-hari.

### Mengapa Ini Penting
Setiap teknologi modern—aplikasi web, server cloud, basis data, DNS, dan administrasi jarak jauh—bergantung pada komunikasi jaringan yang terprediksi. Memahami cara host meminta layanan melalui port TCP atau UDP memberi Anda kejelasan langsung saat mengonfigurasi firewall, men-troubleshoot konektivitas, atau membaca log sistem.

### Prasyarat
- Pemahaman dasar menggunakan komputer dan terminal/command prompt. Tidak diperlukan latar belakang jaringan sebelumnya.

---

## Konsep Dasar

Sebuah **jaringan komputer** adalah dua perangkat atau lebih yang terhubung melalui kabel fisik (tembaga Ethernet, serat optik) atau gelombang radio nirkabel (Wi-Fi, seluler) sehingga dapat bertukar data dan berbagi sumber daya.

Pada bentuk paling sederhananya, komunikasi jaringan bergantung pada tiga komponen utama:
1. **Endpoint (Host):** Perangkat yang menghasilkan atau menerima data—laptop, smartphone, server Linux, printer, dan sensor IoT.
2. **Perangkat Perantara (Intermediary Devices):** Infrastruktur yang meneruskan data antar-endpoint—**switch** menghubungkan perangkat di dalam jaringan lokal, **wireless access point** menjembatani klien Wi-Fi ke jaringan kabel, dan **router** meneruskan lalu lintas antar jaringan yang berbeda.
3. **Protokol:** Aturan yang disepakati bersama (seperti Ethernet, IP, TCP, dan HTTP) yang mendefinisikan format pesan, pengalamatan, pengaturan waktu, dan penanganan kesalahan agar perangkat dari berbagai vendor dapat saling berkomunikasi.

### Model Client-Server vs. Peer-to-Peer
- **Client-Server:** Sebuah **client** (seperti browser web atau SSH client) memulai permintaan ke **server** (seperti web server HTTPS atau DNS resolver) yang terus mendengarkan pada alamat dan port tertentu. Sebagian besar layanan enterprise dan internet mengikuti model ini.
- **Peer-to-Peer (P2P):** Perangkat berperan sebagai client sekaligus server secara bersamaan, berbagi file atau status secara langsung tanpa satu server terpusat.

### LAN vs. WAN
- **Local Area Network (LAN):** Jaringan berkecepatan tinggi yang mencakup satu lokasi geografis—seperti rumah, satu lantai kantor, atau gedung kampus—yang umumnya dikelola oleh satu organisasi menggunakan switch Ethernet dan Wi-Fi.
- **Wide Area Network (WAN):** Jaringan yang menghubungkan beberapa LAN melintasi kota, negara, atau benua menggunakan tautan penyedia layanan (fiber leased line, broadband, 5G, atau internet publik).

---

## Konsep Inti

### Cara Data Bergerak: Frame, Packet, dan Segment

Protokol jaringan memecah data aplikasi menjadi potongan-potongan kecil yang mudah dikelola dan membungkus setiap potongan dengan header pengalamatan:

```mermaid
flowchart LR
    C["Laptop Client<br/>192.168.10.25<br/>Port Ephemeral 52410"]
    SW["Switch LAN<br/>Meneruskan Frame Layer 2<br/>(Alamat MAC)"]
    R["Edge Router<br/>Meneruskan Packet Layer 3<br/>(Alamat IP)"]
    S["Web Server<br/>93.184.216.34<br/>TCP Port 443 (HTTPS)"]

    C -->|"Frame Ethernet"| SW -->|"Frame Ethernet"| R -->|"Tautan WAN / Packet IP"| S
```

| Nama Unit | Layer Utama | Pengalamatan yang Digunakan | Cakupan |
| :--- | :--- | :--- | :--- |
| **Segment / Datagram** | Transport (TCP/UDP) | **Nomor Port** Sumber & Tujuan | Antar-aplikasi pada endpoint |
| **Packet** | Network (IP) | **Alamat IP** Sumber & Tujuan | End-to-end melintasi banyak router |
| **Frame** | Data Link (Ethernet) | **Alamat MAC** Sumber & Tujuan | Hop-by-hop di dalam satu jaringan lokal |

### TCP vs. UDP

Pada layer Transport, hampir seluruh lalu lintas IP menggunakan **TCP** (Transmission Control Protocol) atau **UDP** (User Datagram Protocol):

| Karakteristik | TCP (RFC 9293) | UDP (RFC 768) |
| :--- | :--- | :--- |
| **Model Koneksi** | Berorientasi koneksi (3-way handshake: `SYN` → `SYN-ACK` → `ACK`) | Tanpa koneksi (mengirim datagram langsung tanpa handshake) |
| **Keandalan** | Pengiriman terjamin dengan konfirmasi (acknowledgment) dan transmisi ulang | Pengiriman *best-effort*; packet yang hilang tidak dikirim ulang oleh UDP |
| **Urutan Data** | Nomor urut (*sequence number*) menyusun kembali byte secara tepat | Tidak ada pengurutan bawaan; aplikasi menanganinya sendiri jika perlu |
| **Overhead Header** | Minimum 20 byte | Tetap 8 byte |
| **Paling Cocok Untuk** | Penjelajahan web (HTTPS), SSH, email (SMTP/IMAP), transfer file, basis data | Kueri DNS, DHCP, sinkronisasi waktu NTP, VoIP, konferensi video, VPN WireGuard |

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Note over Client,Server: TCP Three-Way Handshake
    Client->>Server: SYN (Seq = x)
    Server->>Client: SYN-ACK (Seq = y, Ack = x + 1)
    Client->>Server: ACK (Ack = y + 1)
    Note over Client,Server: Pertukaran Data yang Andal Dimulai
```

### Port dan Layanan Umum (Well-Known Services)

Alamat IP mengidentifikasi sebuah **perangkat**, sedangkan **nomor port 16-bit (`0`–`65535`)** mengidentifikasi **aplikasi atau layanan tertentu** yang berjalan pada perangkat tersebut:
- **Well-Known Ports (`0`–`1023`):** Ditetapkan oleh IANA untuk layanan inti internet dan sistem.
- **Registered Ports (`1024`–`49151`):** Digunakan oleh aplikasi vendor dan pengguna (basis data, aplikasi web, VPN).
- **Dynamic / Ephemeral Ports (`49152`–`65535`):** Dipilih sementara oleh sistem operasi client untuk koneksi keluar.

| Port | Protokol | Layanan | Kegunaan |
| :--- | :--- | :--- | :--- |
| **22** | TCP | SSH | Administrasi command-line jarak jauh terenkripsi dan transfer file (SFTP) |
| **53** | UDP / TCP | DNS | Menerjemahkan nama domain (misalnya `example.com`) menjadi alamat IP |
| **67 / 68** | UDP | DHCP | Memberikan alamat IP, subnet mask, gateway, dan DNS secara otomatis |
| **80** | TCP | HTTP | Lalu lintas web tidak terenkripsi (umumnya dialihkan ke HTTPS) |
| **123** | UDP | NTP | Menyinkronkan jam sistem di seluruh server dan perangkat jaringan |
| **443** | TCP / UDP | HTTPS | Lalu lintas web terenkripsi melalui TLS (UDP/443 digunakan oleh HTTP/3 QUIC) |
| **51820** | UDP | WireGuard | Tunneling VPN terenkripsi yang modern dan ringan |

---

## Contoh Praktik

Anda dapat memeriksa antarmuka jaringan aktif, port yang sedang mendengarkan, serta keterjangkauan langsung dari workstation Linux modern menggunakan perintah read-only standar.

### 1. Memeriksa Antarmuka IP Lokal
```bash
ip -brief address show
```
Contoh output:
```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0             UP             192.168.10.25/24 fe80::a00:27ff:fe4e:66a1/64
```

### 2. Menampilkan Layanan TCP dan UDP yang Sedang Mendengarkan
Gunakan `ss` (Socket Statistics) untuk melihat port lokal mana saja yang menunggu koneksi dari client:
```bash
ss -tulnp
```
- `-t`: Socket TCP
- `-u`: Socket UDP
- `-l`: Hanya socket yang sedang mendengarkan (*listening*)
- `-n`: Menampilkan nomor port numerik alih-alih nama layanan
- `-p`: Menampilkan proses pemiliknya (memerlukan root/sudo untuk proses milik pengguna lain)

### 3. Memverifikasi Keterjangkauan Jaringan Dasar
Kirim empat ICMP Echo Request untuk menguji konektivitas IP end-to-end dan mengukur latensi round-trip:
```bash
ping -c 4 1.1.1.1
```

---

## Uji Pemahaman

1. **Sebuah host mengirim permintaan web dari browser ke server HTTPS jarak jauh. Nomor port apa yang digunakan di sisi server, dan jenis nomor port apa yang dipilih oleh client untuk dirinya sendiri?**
<details>
<summary>Lihat Jawaban</summary>
Server mendengarkan pada well-known port TCP <strong>443</strong> (HTTPS), sedangkan sistem operasi client memilih <strong>port ephemeral</strong> sementara (umumnya pada rentang 49152–65535, atau rentang ephemeral yang dikonfigurasi OS) sebagai port sumbernya.
</details>

2. **Mengapa aplikasi real-time seperti panggilan suara VoIP dan pencarian DNS umumnya menggunakan UDP alih-alih TCP?**
<details>
<summary>Lihat Jawaban</summary>
UDP menghindari latensi 3-way handshake TCP dan penundaan akibat transmisi ulang. Pada VoIP, menunggu transmisi ulang packet audio 20 ms yang hilang menyebabkan suara putus-putus; untuk DNS, satu permintaan/respons kecil jauh lebih cepat melalui UDP (dengan fallback ke TCP bila diperlukan untuk respons besar atau zone transfer).
</details>

3. **Apa perbedaan utama antara switch dan router dalam jaringan kantor kecil?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Switch</strong> menghubungkan perangkat di dalam jaringan lokal (LAN) yang sama dan meneruskan frame Layer 2 menggunakan alamat MAC. <strong>Router</strong> menghubungkan jaringan yang berbeda (seperti LAN kantor dan WAN ISP) serta meneruskan packet Layer 3 menggunakan alamat IP.
</details>

---

## Bacaan Lanjutan

- [RFC 9293 — Transmission Control Protocol (TCP)](https://datatracker.ietf.org/doc/html/rfc9293)
- [RFC 768 — User Datagram Protocol (UDP)](https://datatracker.ietf.org/doc/html/rfc768)
- [IANA Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- **Modul Berikutnya:** [02. Model OSI dan TCP/IP](/id/networking/01-fundamentals/02-osi-and-tcpip-models/)
