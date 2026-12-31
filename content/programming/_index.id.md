---
title: "Pemrograman untuk TI & Keamanan"
linkTitle: "Pemrograman"
weight: 40
description: "Dasar-dasar pemrograman ramah pemula yang berfokus secara ketat pada administrasi TI praktis, otomatisasi, kesadaran web, dan keamanan basis data."
level: "Beginner"
tags:
  - programming
  - python
  - bash
  - html-css-js
  - sql
  - beginner
---

## Mengapa Pemula TI & Keamanan Mempelajari Pemrograman yang Terarah

Anda tidak perlu menjadi insinyur perangkat lunak penuh waktu untuk mendapatkan manfaat dari pemrograman di bidang TI dan cybersecurity. Dalam operasional sehari-hari, administrator dan analis mengandalkan seperangkat keterampilan pengodean dasar yang terfokus untuk **mengotomatiskan pemeriksaan berulang**, **membaca log dan output sistem secara akurat**, **memahami bagaimana aplikasi web merender data**, serta **mengenali bagaimana aplikasi berkomunikasi dengan basis data secara aman**.

Domain OrchidLabs ini sengaja dirancang **Khusus Pemula (Beginner Only)** dan dibatasi secara spesifik pada dasar-dasar TI dan keamanan defensif. Alih-alih membahas teori rekayasa perangkat lunak yang luas atau framework yang kompleks, Anda akan membangun literasi praktis di empat alat bernilai tinggi:

- **Python 3** untuk otomatisasi administratif dan keamanan lintas platform yang rapi hanya menggunakan pustaka standar bawaan.
- **Bash** untuk pembuatan skrip baris perintah Linux yang aman dan berulang serta pemeriksaan kesehatan sistem.
- **HTML, CSS, dan JavaScript** untuk memahami cara peramban membangun halaman web dan mengapa penanganan input tidak tepercaya secara aman mencegah celah keamanan sisi klien.
- **SQL Dasar** untuk memahami tabel relasional, kueri inti, dan bagaimana parameterized query melindungi basis data dari risiko injeksi.

## Alur Pembelajaran

```mermaid
flowchart LR
    A["01. Dasar-Dasar Python\n(Otomatisasi & Log)"] --> B["02. Dasar-Dasar Bash\n(Skrip Admin Linux)"]
    B --> C["03. HTML, CSS & JS\n(Peramban & Kesadaran Web)"]
    C --> D["04. Dasar-Dasar SQL\n(Tabel & Kueri Aman)"]
```

## Modul dalam Domain Ini

| # | Modul | Keterampilan Inti | Fokus Praktis Keamanan & TI |
|---|---|---|---|
| 01 | [Dasar-Dasar Python untuk Otomatisasi Keamanan](/id/programming/01-python-fundamentals-for-security-automation/) | Variabel, tipe data, list/dict, kondisional, perulangan, fungsi, I/O berkas yang aman | Memvalidasi alamat IP (`ipaddress`), menghitung login gagal di log, menghitung hash berkas SHA-256 (`hashlib`) |
| 02 | [Dasar-Dasar Bash untuk Administrasi Linux](/id/programming/02-bash-fundamentals-for-linux-administration/) | Shebang, `set -euo pipefail`, pengutipan, kondisional `[[ ]]`, perulangan `for`, kode keluar, `chmod +x` | Skrip ringkasan kesehatan disk dan memori, penghitung tingkat keparahan baris log |
| 03 | [HTML, CSS, dan JavaScript untuk Kesadaran Keamanan Web](/id/programming/03-html-css-js-for-web-security-awareness/) | Struktur & formulir HTML, gaya CSS, DOM & event listener JavaScript | Memahami mengapa input tidak tepercaya di `innerHTML` menimbulkan risiko XSS vs. `textContent` yang aman |
| 04 | [Dasar-Dasar SQL untuk Keamanan Basis Data](/id/programming/04-basic-sql-for-database-security/) | Tabel, baris, kolom, primary key, `SELECT`, `WHERE`, `INSERT`, `UPDATE`, `DELETE` | Membandingkan risiko penggabungan string terhadap parameterized query yang aman menggunakan `sqlite3` Python |

## Prasyarat & Pengaturan yang Disarankan

Sebelum memulai, pastikan Anda sudah terbiasa dengan navigasi terminal dasar dari domain [Linux](/id/linux/). Setiap contoh kode di bagian ini berjalan secara lokal menggunakan alat bawaan:

- **Python 3** (`python3`) — hanya pustaka standar, tidak memerlukan paket pihak ketiga.
- **GNU Bash** (`bash`) — tersedia secara bawaan di Debian, Ubuntu, dan sebagian besar distribusi Linux.
- **Peramban web modern apa pun** — untuk memeriksa contoh HTML, CSS, dan JavaScript secara lokal.
- **SQLite melalui `sqlite3` Python** — terintegrasi langsung ke dalam Python 3 tanpa perlu penyiapan server basis data.

Siap memulai? Awali dengan **[01. Dasar-Dasar Python untuk Otomatisasi Keamanan](/id/programming/01-python-fundamentals-for-security-automation/)**.
