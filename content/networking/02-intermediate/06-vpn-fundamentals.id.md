---
title: "Dasar-Dasar VPN"
linkTitle: "06. Dasar-Dasar VPN"
weight: 60
description: "Pahami VPN site-to-site vs. remote-access, dasar tunneling dan enkripsi, serta bandingkan WireGuard, IPsec (IKEv2), dan OpenVPN secara aman."
level: "Intermediate"
tags: ["networking", "intermediate", "vpn", "wireguard", "ipsec", "openvpn", "encryption"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara **Virtual Private Network (VPN)** menciptakan terowongan terenkripsi melintasi jaringan tidak tepercaya seperti internet publik.
- Perbedaan arsitektur antara **Site-to-Site VPN** dan **Remote-Access VPN** (serta routing *split-tunnel* vs. *full-tunnel*).
- Kelebihan, kompromi, dan protokol dari **WireGuard**, **IPsec (IKEv2)**, serta **OpenVPN**.
- Mengapa protokol lama seperti **PPTP** rusak secara kriptografis dan tidak boleh pernah digunakan.

### Mengapa Ini Penting
Karyawan jarak jauh, banyak kantor cabang, dan infrastruktur hybrid cloud semuanya bergantung pada terowongan VPN untuk menjangkau sumber daya privat RFC 1918 tanpa mengekspos layanan internal secara langsung ke internet publik.

### Prasyarat
- [03. Network Address Translation (NAT)](/id/networking/02-intermediate/03-nat/)
- [05. Dasar-Dasar Firewall](/id/networking/02-intermediate/05-firewall-fundamentals/)

---

## Konsep Dasar

Sebuah **VPN (Virtual Private Network)** menggabungkan dua mekanisme inti:
1. **Tunneling (Enkapsulasi):** Membungkus paket IP privat asli (mis. `10.10.0.25 → 10.20.0.10`) ke dalam paket IP/UDP/TCP luar yang baru dengan alamat antara dua endpoint VPN publik (`203.0.113.10 → 198.51.100.20`).
2. **Kriptografi:** Melindungi paket yang dienkapsulasi dengan:
   - **Kerahasiaan (Enkripsi):** Mengacak payload menggunakan *cipher* terautentikasi modern (mis. `ChaCha20-Poly1305` atau `AES-256-GCM`).
   - **Integritas:** Mendeteksi setiap modifikasi selama transmisi.
   - **Autentikasi:** Memverifikasi identitas *peer* melalui pasangan kunci publik/privat atau sertifikat digital X.509 (dikelola di bawah `/certificate` pada MikroTik RouterOS v7).

### Site-to-Site vs. Remote-Access VPN

```mermaid
flowchart LR
    subgraph SITEA["Kantor Pusat (10.10.0.0/24)"]
        PCA["Server Pusat"] --- GWA["Gateway VPN Pusat<br/>203.0.113.10"]
    end

    subgraph SITEB["Kantor Cabang (10.20.0.0/24)"]
        GWB["Gateway Cabang<br/>198.51.100.20"] --- PCB["PC Cabang"]
    end

    REM["Laptop Jarak Jauh<br/>(Klien VPN)"]

    GWA <==>|"Terowongan Terenkripsi Site-to-Site<br/>(Selalu Aktif Gateway ↔ Gateway)"| GWB
    REM <==>|"Terowongan Remote-Access<br/>(Klien Pengguna ↔ Gateway Pusat)"| GWA
```

- **Site-to-Site VPN:** Menghubungkan dua router/firewall secara permanen sehingga seluruh subnet (`10.10.0.0/24` ↔ `10.20.0.0/24`) berkomunikasi secara transparan tanpa memasang perangkat lunak VPN di setiap PC kantor.
- **Remote-Access VPN:** Menjalankan aplikasi klien pada laptop atau perangkat seluler individu untuk terhubung secara aman kembali ke gateway perusahaan.
  - **Split Tunnel:** Hanya trafik yang ditujukan ke subnet privat perusahaan yang masuk ke VPN; penjelajahan web biasa langsung keluar melalui koneksi internet lokal pengguna.
  - **Full Tunnel (`0.0.0.0/0`):** Seluruh trafik diarahkan melalui gateway VPN—memberikan inspeksi penuh pada Wi-Fi publik yang tidak tepercaya dengan konsekuensi konsumsi bandwidth gateway tambahan.

---

## Konsep Inti

### Membandingkan Protokol VPN Modern

| Fitur | WireGuard | IPsec (IKEv2 / ESP) | OpenVPN |
| :--- | :--- | :--- | :--- |
| **Transpor & Port** | UDP (default `51820`) | UDP `500` (IKE) & `4500` (NAT-T), IP Proto `50` (ESP) | UDP `1194` (disarankan) atau TCP `443` |
| **Kriptografi** | Suite modern tetap (`Noise`, `Curve25519`, `ChaCha20-Poly1305`, `BLAKE2s`) | Dapat dinegosiasikan (gunakan `IKEv2` + `AES-256-GCM` + `SHA-256` / `DH Group 14+`) | Kanal kontrol TLS 1.3 + kanal data `AES-256-GCM` / `ChaCha20-Poly1305` |
| **Performa** | Sangat tinggi (*kernel-space*, basis kode minimal ~4.000 baris) | Tinggi (akselerasi perangkat keras AES-NI pada router enterprise) | Sedang (meningkat dengan offload kernel OpenVPN DCO) |
| **Penembusan Firewall** | Cepat melalui UDP; senyap terhadap pemindai tidak sah | Memerlukan NAT-T (`UDP/4500`) saat melintasi perangkat NAT | Fallback sangat baik melalui `TCP/443` di Wi-Fi hotel/perusahaan yang ketat |
| **Kasus Penggunaan Terbaik** | Site-to-site modern, mesh Linux/MikroTik/cloud, roaming seluler | Site-to-site enterprise multi-vendor (Cisco ↔ MikroTik ↔ Cloud VPC) | Penerapan remote-access matang yang butuh X.509 PKI + fallback TCP/443 |

> **Peringatan Keamanan — Jangan Pernah Gunakan PPTP (atau L2TP Tanpa Enkripsi):**
> **PPTP (Point-to-Point Tunneling Protocol)** bergantung pada kriptografi usang MS-CHAPv2 / MPPE yang dapat diretas secara offline dalam hitungan menit. Demikian pula, **IKEv1 dengan Aggressive Mode** dan cipher **DES/3DES/MD5/SHA-1** sudah usang (*deprecated*). Selalu gunakan **WireGuard**, **IPsec IKEv2**, atau **OpenVPN (TLS)**.

---

## Contoh Praktis

### 1. MikroTik RouterOS v7: Gateway WireGuard Site-to-Site / Remote Native

RouterOS v7 menyertakan dukungan WireGuard tingkat kernel secara native, menjadikan pengaturannya ringkas dan cepat:

```routeros
# 1. Buat antarmuka WireGuard (menghasilkan pasangan kunci Curve25519 secara otomatis)
/interface wireguard add name=wg0 listen-port=51820

# 2. Berikan IP subnet terowongan ke gateway lokal
/ip address add address=10.255.0.1/24 interface=wg0

# 3. Tambahkan peer jarak jauh menggunakan public key dan allowed subnets-nya
/interface wireguard peers add interface=wg0 \
    public-key="<REMOTE_PEER_PUBLIC_KEY>" \
    allowed-address=10.255.0.2/32,10.20.0.0/24 \
    persistent-keepalive=25s

# 4. Rutekan subnet cabang jarak jauh melewati terowongan WireGuard
/ip route add dst-address=10.20.0.0/24 gateway=wg0

# 5. Izinkan WireGuard UDP/51820 pada chain input WAN router
/ip firewall filter add chain=input in-interface-list=WAN protocol=udp \
    dst-port=51820 action=accept place-before=0 \
    comment="Allow WireGuard VPN"
```

Verifikasi stempel waktu jabat tangan (*handshake*) aktif dan penghitung byte WireGuard:
```routeros
/interface wireguard print
/interface wireguard peers print detail
```

### 2. Memeriksa Status WireGuard pada Klien Linux
```bash
sudo wg show
```
Perhatikan `latest handshake:` (seharusnya di bawah ~2 menit pada peer aktif) serta peningkatan angka `transfer: ... received, ... sent`.

### 3. Mengelola Sertifikat X.509 pada RouterOS v7 (Untuk PKI IKEv2 / OpenVPN)
Saat menerapkan terowongan IKEv2 atau OpenVPN berbasis sertifikat di RouterOS v7, kelola CA serta sertifikat server/klien Anda di bawah menu `/certificate` (memastikan tanggal validitas dan CRL):
```routeros
/certificate print detail
```

---

## Uji Pemahaman

1. **Mengapa WireGuard tetap benar-benar senyap saat dipindai oleh pemindai port tidak sah pada UDP/51820?**
<details>
<summary>Lihat Jawaban</summary>
WireGuard langsung membuang paket apa pun yang tidak terautentikasi secara kriptografis terhadap public key peer yang telah dikonfigurasi—tanpa mengirimkan <strong>respons sama sekali</strong> ke pengirim tak dikenal, sehingga mencegah pemindai melakukan <em>fingerprinting</em> layanan atau memicu banjir DoS handshake.
</details>

2. **Mengapa PPTP tidak dapat diterima bahkan untuk lab remote-access sementara yang singkat?**
<details>
<summary>Lihat Jawaban</summary>
Autentikasi PPTP (MS-CHAPv2) dan enkripsinya (MPPE/RC4) sudah rusak secara kriptografis dan dapat dipecahkan dengan cepat menggunakan alat yang tersedia untuk publik, sehingga memberi rasa aman yang palsu. Gunakan WireGuard, IPsec IKEv2, atau OpenVPN sebagai gantinya.
</details>

3. **Kapan Anda sebaiknya memilih VPN remote-access Full-Tunnel dibandingkan VPN Split-Tunnel?**
<details>
<summary>Lihat Jawaban</summary>
Pilih VPN <strong>Full-Tunnel</strong> saat pengguna jarak jauh beroperasi di jaringan tidak tepercaya (seperti Wi-Fi publik bandara/kafe) atau ketika kebijakan keamanan mengharuskan seluruh trafik internet keluar melewati pemfilteran DNS perusahaan dan firewall perimeter.
</details>

---

## Bacaan Lanjutan

- [WireGuard — Protocol & Cryptography Whitepaper](https://www.wireguard.com/protocol/)
- [RFC 7296 — Internet Key Exchange Protocol Version 2 (IKEv2)](https://datatracker.ietf.org/doc/html/rfc7296)
- [Dokumentasi MikroTik — WireGuard (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/69664792/WireGuard)
- **Modul Berikutnya:** [07. Troubleshooting Jaringan](/id/networking/02-intermediate/07-network-troubleshooting/)
