---
title: "07. Dasar-Dasar Keamanan Jaringan"
linkTitle: "07. Dasar-Dasar Keamanan Jaringan"
weight: 70
description: "Pelajari bagaimana firewall, segmentasi jaringan, Wi-Fi WPA3, enkripsi TLS/HTTPS saat transit, VPN, serta IDS/IPS melindungi data yang bergerak melintasi jaringan."
level: "Beginner"
tags:
  - cybersecurity
  - network-security
  - firewalls
  - tls
  - vpn
  - wifi
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Bagaimana **firewall** dan **segmentasi jaringan** mengontrol lalu lintas antarzona
- Mengapa **WPA3** mengamankan jaringan nirkabel dan apa yang perlu dihindari di Wi-Fi rumah/tamu
- Bagaimana **TLS/HTTPS** melindungi data saat transit (*data in transit*) melintasi internet
- Apa yang sebenarnya dilindungi **VPN** — dan mitos umum seputar VPN
- Perbedaan konseptual antara **IDS** (Deteksi) dan **IPS** (Pencegahan)

### Mengapa Ini Penting

Perangkat jarang beroperasi secara terisolasi; mereka terus-menerus bertukar data melalui Wi-Fi, router rumah, LAN kantor, dan internet publik. Kontrol keamanan jaringan memastikan bahwa lalu lintas yang tidak tepercaya tidak dapat dengan bebas menjangkau sistem sensitif dan penyadap tidak dapat membaca atau memanipulasi data saat transit.

### Prasyarat

- [06. Dasar-Dasar Keamanan Endpoint](/id/cybersecurity/06-endpoint-security-fundamentals/)
- Bacaan pendamping yang disarankan: [Dasar-Dasar Networking](/id/networking/) (untuk alamat IP, port, TCP/IP, DNS, dan VLAN)

## Dasar-Dasar

Keamanan jaringan menjawab dua pertanyaan inti:
1. **Siapa yang diizinkan berbicara dengan siapa?** (Ditegakkan oleh firewall dan segmentasi jaringan)
2. **Apakah percakapan dilindungi saat melintasi kabel atau udara?** (Ditegakkan oleh enkripsi Wi-Fi, TLS/HTTPS, dan VPN)

Jika Anda ingin penyegaran lebih mendalam mengenai cara kerja paket, port, perutean, dan VLAN di balik kontrol ini, tinjau jalur [Networking](/id/networking/) bersamaan dengan pelajaran ini.

## Konsep Inti

### Pertahanan Jaringan Berlapis

```mermaid
flowchart LR
    Internet["Internet Publik"] --> FW["Firewall Perimeter"]
    FW --> IDS["Sensor IDS / IPS"]
    IDS --> Seg1["LAN Tepercaya (Workstation)"]
    IDS --> Seg2["Jaringan Tamu / IoT (Terisolasi)"]
    Seg1 -.->|"TLS / HTTPS"| Internet
```

### 1. Firewall

**Firewall** memeriksa lalu lintas jaringan dan mengizinkan atau memblokir koneksi berdasarkan aturan (seperti alamat IP, port, protokol, atau aplikasi).

- **Firewall jaringan**: Berada di perbatasan antarjaringan (seperti router rumah atau gateway perusahaan) dan menyaring lalu lintas yang masuk atau keluar jaringan.
- **Host firewall**: Berjalan pada perangkat individual (dibahas di Modul 06) sehingga perangkat tetap terlindungi bahkan saat terhubung ke Wi-Fi bersama atau publik.
- **Prinsip default-deny**: Izinkan hanya lalu lintas yang benar-benar dibutuhkan, dan blokir sisanya secara bawaan.

### 2. Segmentasi Jaringan

**Segmentasi jaringan** membagi jaringan yang lebih besar menjadi zona-zona kecil yang terisolasi (sering kali menggunakan subnet atau VLAN terpisah — lihat [Networking](/id/networking/)).

- **Contoh di rumah**: Menempatkan lampu pintar, smart TV, dan ponsel tamu pada **jaringan Wi-Fi Tamu / IoT** terpisah sehingga perangkat pintar yang rentan tidak dapat menjangkau laptop pribadi atau NAS rumah Anda.
- **Contoh bisnis**: Memisahkan workstation kantor korporat, Wi-Fi tamu, dan server sensitif sehingga masalah di satu zona tidak mudah menyebar ke mana-mana.

### 3. Keamanan Nirkabel (WPA3)

Wi-Fi memancarkan data melalui gelombang radio, artinya siapa pun di sekitar berpotensi mendengarkan kecuali jaringannya dienkripsi.

| Standar Keamanan Wi-Fi | Status | Panduan Pemula |
| :--- | :---: | :--- |
| **WEP / Open (Tanpa Enkripsi)** | Rusak / Tidak Aman | Jangan pernah digunakan untuk jaringan pribadi |
| **WPA2-Personal (AES)** | Alternatif yang dapat diterima | Gunakan hanya bila perangkat lama tidak mendukung WPA3; pasangkan dengan *passphrase* kuat |
| **WPA3-Personal (SAE)** | **Direkomendasikan** | Standar modern dengan perlindungan lebih kuat terhadap penebakan kata sandi offline serta enkripsi per perangkat |

Ubah juga login administrator bawaan router Anda, nonaktifkan WPS (Wi-Fi Protected Setup), dan jaga firmware router tetap mutakhir.

### 4. Enkripsi Saat Transit: TLS dan HTTPS

Meskipun Wi-Fi lokal Anda sudah aman, lalu lintas internet Anda melintasi router milik ISP dan jaringan lainnya. **TLS (Transport Layer Security)** mengenkripsi data saat bergerak antara perangkat Anda dan server. Ketika HTTP berjalan di dalam TLS, ia menjadi **HTTPS**.

TLS memberikan tiga perlindungan:
- **Confidentiality**: Penyadap di jaringan tidak dapat membaca kata sandi, pesan, atau nomor kartu kredit Anda.
- **Integrity**: Perantara jaringan tidak dapat diam-diam memodifikasi halaman web saat transit.
- **Autentikasi Server**: Sertifikat digital membantu browser Anda memverifikasi bahwa ia berkomunikasi dengan domain asli (`example.com`), bukan peniru.

### 5. Virtual Private Networks (VPN)

**VPN** membuat terowongan terenkripsi antara perangkat Anda dan server VPN:

- **VPN akses jarak jauh (Tempat kerja)**: Memungkinkan karyawan jarak jauh menjangkau sumber daya kantor internal secara aman seolah-olah berada di jaringan pribadi perusahaan.
- **VPN konsumen (Wi-Fi Publik)**: Mengenkripsi lalu lintas Anda antara perangkat dan penyedia VPN sehingga orang di Wi-Fi kafe yang sama tidak dapat dengan mudah memeriksa lalu lintas tidak terenkripsi atau pencarian DNS Anda.

> **Cek Realitas**: VPN **tidak** membuat Anda anonim, **tidak** menghentikan penipuan *phishing*, dan **tidak** melindungi Anda dari pemasangan malware. VPN hanya memindahkan kepercayaan jaringan dari Wi-Fi/ISP lokal Anda ke penyedia VPN.

### 6. Konsep IDS vs. IPS

Organisasi sering memantau lalu lintas jaringan untuk mencari pola mencurigakan menggunakan **IDS** atau **IPS**:

| Fitur | IDS (Intrusion Detection System) | IPS (Intrusion Prevention System) |
| :--- | :--- | :--- |
| **Fungsi Kontrol** | **Detektif** (memantau dan memberi peringatan) | **Preventif** (memantau dan memblokir secara aktif) |
| **Penempatan** | Menerima salinan lalu lintas (*out-of-band*) | Berada langsung di jalur lalu lintas (*inline*) |
| **Kompromi Utama** | Tidak dapat menghentikan lalu lintas otomatis, tetapi tidak dapat tidak sengaja memutus lalu lintas yang sah | Dapat langsung memblokir ancaman, tetapi *false positive* dapat mengganggu pengguna yang sah |

## Contoh Praktis

### Contoh 1: Memeriksa Detail Koneksi TLS / HTTPS Secara Aman

Dengan menggunakan `curl` di mesin Anda sendiri, Anda dapat memeriksa dengan aman apakah situs web publik mengalihkan HTTP ke HTTPS dan menggunakan TLS modern (tanpa mengubah apa pun di server):

```bash
# Periksa header respons HTTP pada situs standar yang dikenal (hanya permintaan HEAD)
curl -I https://www.nist.gov

# Amati ringkasan jabat tangan TLS (versi protokol dan subjek sertifikat)
curl -sI -v https://www.nist.gov 2>&1 | grep -E "SSL connection using|subject:|expire date:"
```

Cari **TLSv1.3** (atau TLSv1.2) serta sertifikat valid yang cocok dengan hostname yang diminta.

### Contoh 2: Daftar Periksa Keamanan Router Rumah & Wi-Fi

Masuklah ke halaman admin router rumah Anda sendiri (hanya di jaringan milik Anda sendiri!) dan verifikasi lima hal penting pemula ini:

1. **Kata sandi admin router**: Sudah diubah dari bawaan pabrik menjadi *passphrase* unik.
2. **Enkripsi Wi-Fi**: Diatur ke **WPA3-Personal** (atau mode transisi WPA2/WPA3 jika Anda memiliki perangkat lawas).
3. **Isolasi Tamu / IoT**: Diaktifkan untuk ponsel tamu dan perangkat smart home.
4. **Pembaruan firmware**: Diperiksa dan diperbarui ke rilis vendor terbaru.
5. **Administrasi jarak jauh**: Dinonaktifkan dari internet publik (manajemen WAN dimatikan).

## Uji Pemahaman

1. Mengapa menempatkan perangkat smart home pada jaringan Wi-Fi Tamu atau IoT terpisah merupakan contoh yang baik dari segmentasi jaringan?
<details>
<summary>Tampilkan Jawaban</summary>
Hal ini mengisolasi perangkat yang kurang tepercaya atau jarang diperbarui dari laptop utama dan file pribadi Anda, sehingga membatasi dampak jika suatu perangkat IoT pernah disusupi.
</details>

2. Apa perbedaan operasional utama antara IDS dan IPS?
<details>
<summary>Tampilkan Jawaban</summary>
**IDS** (Intrusion Detection System) memantau lalu lintas dan menghasilkan peringatan bagi pembela, sedangkan **IPS** (Intrusion Prevention System) berada di jalur lalu lintas (*inline*) dan dapat secara aktif memblokir atau menjatuhkan lalu lintas mencurigakan secara otomatis.
</details>

3. Apakah menggunakan VPN konsumen melindungi Anda jika Anda mengetikkan kata sandi ke situs web *phishing*?
<details>
<summary>Tampilkan Jawaban</summary>
Tidak. VPN mengenkripsi lalu lintas antara perangkat Anda dan server VPN, tetapi tidak menghentikan Anda menyerahkan kredensial secara sukarela ke situs web penipuan.
</details>

4. Tiga manfaat keamanan apa yang diberikan HTTPS (HTTP melalui TLS) saat Anda terhubung ke sebuah situs web?
<details>
<summary>Tampilkan Jawaban</summary>
**Confidentiality** (enkripsi saat transit), **Integrity** (mendeteksi manipulasi saat transit), dan **Autentikasi Server** (memverifikasi identitas situs melalui sertifikat digitalnya).
</details>

## Bacaan Lanjutan

- [OrchidLabs Dasar-Dasar Networking](/id/networking/) — Bangun fondasi jaringan yang lebih mendalam dalam pengalamatan IP, port, VLAN, perutean, DNS, dan firewall.
- [CISA: Securing Your Home Network](https://www.cisa.gov/resources-tools/resources/securing-your-home-network) — Tips penguatan router dan Wi-Fi yang praktis.
- [NIST SP 800-52 Rev. 2: Guidelines for TLS Implementations](https://csrc.nist.gov/pubs/sp/800/52/r2/final) — Referensi tentang versi TLS modern dan konfigurasi yang aman.
- **Modul Berikutnya**: [08. Dasar-Dasar Keamanan Web](/id/cybersecurity/08-web-security-fundamentals/)
