---
title: "04. Konsep Intelijen Domain dan IP"
linkTitle: "04. Konsep Intelijen Domain dan IP"
weight: 40
description: "Pahami bagaimana catatan DNS publik, data registrasi RDAP/WHOIS, alamat IP, Autonomous System Numbers (ASN), dan log Certificate Transparency secara pasif mengungkap infrastruktur internet."
level: "Basic"
tags:
  - osint
  - dns
  - rdap
  - asn
  - certificate-transparency
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Apa itu **catatan DNS**, data registrasi **RDAP/WHOIS**, **alamat IP & ASN**, dan **log Certificate Transparency (CT)**.
- Apa yang diungkapkan oleh masing-masing registri teknis publik ini secara *pasif* tentang infrastruktur yang menghadap ke internet.
- Bagaimana tim pertahanan menggunakan catatan publik ini untuk memverifikasi konfigurasi domain mereka sendiri dan mendeteksi eksposur yang tidak terduga.

### Mengapa Ini Penting
Agar internet dapat merutekan lalu lintas, mengirimkan email, dan memverifikasi enkripsi HTTPS, organisasi harus menerbitkan catatan teknis di registri publik global. Memahami catatan dasar ini membantu pemula melihat bagaimana domain, server, dan sertifikat saling terhubung—tanpa pernah melakukan *probing* atau pemindaian terhadap sistem target.

### Prasyarat
- Telah menyelesaikan [03. Teknik Pencarian](/id/osint/03-search-techniques/).
- Latar belakang yang membantu: Konsep dasar [Networking](/id/networking/) (alamat IP dan DNS).

## Konsep Dasar

Setiap kali Anda mengunjungi `https://example.com`, peramban Anda bergantung pada beberapa sistem internet publik yang bekerja bersama:
1. **Data registrasi (RDAP/WHOIS)** mencatat siapa yang mendaftarkan nama domain, melalui registrar mana, dan kapan masa berlakunya habis.
2. **DNS (Domain Name System)** menerjemahkan nama domain yang dapat dibaca manusia menjadi alamat IP dan mencantumkan layanan seperti server email.
3. **Alokasi IP dan ASN** mengidentifikasi operator jaringan mana (seperti ISP atau penyedia cloud) yang mengumumkan blok alamat IP tertentu di internet.
4. **Log Certificate Transparency (CT)** secara publik mencatat sertifikat HTTPS (TLS) yang diterbitkan oleh Certificate Authority tepercaya sehingga sertifikat yang salah terbit dapat dideteksi.

Keempat sistem tersebut memang bersifat publik secara desain agar internet dapat beroperasi dengan andal dan transparan.

## Konsep Inti

### Bagaimana Catatan Infrastruktur Publik Terhubung

```mermaid
flowchart TD
    Dom["Nama Domain<br/>example.com"] --> Reg["RDAP / WHOIS<br/>Registrar, tanggal, nameserver"]
    Dom --> DNS["Catatan DNS Publik<br/>A/AAAA, MX, TXT, NS"]
    Dom --> CT["Log Certificate Transparency<br/>Sertifikat TLS publik &amp; hostname"]
    DNS --> IP["Alamat IP Publik<br/>mis., 192.0.2.10"]
    IP --> ASN["Blok IP &amp; ASN<br/>mis., AS64496 Operator Jaringan"]
```

### 1. Catatan DNS Publik

DNS bertindak sebagai direktori publik internet. Berbagai jenis catatan DNS secara pasif mengungkap pilihan arsitektur tingkat tinggi:

| Jenis Catatan | Tujuan | Apa yang Diungkapkan Secara Pasif |
|---|---|---|
| **A / AAAA** | Memetakan domain ke alamat IPv4 (`A`) atau IPv6 (`AAAA`) | Penyedia hosting atau CDN mana yang melayani situs web tersebut |
| **MX** | Mencantumkan server Mail Exchanger yang menerima email | Layanan email mana yang menangani surat masuk (misalnya, email cloud vs. dikelola sendiri) |
| **NS** | Mengidentifikasi Name Server otoritatif | Penyedia DNS mana yang mengelola catatan domain tersebut |
| **TXT** | Menyimpan string teks bebas untuk verifikasi dan kebijakan email | Kebijakan autentikasi email publik (SPF, DMARC) dan token verifikasi layanan pihak ketiga |
| **CNAME** | Membuat alias yang mengarahkan satu hostname ke hostname lain | Apakah suatu subdomain mengarah ke layanan SaaS atau cloud pihak ketiga |

### 2. Data Registrasi RDAP dan WHOIS

- **WHOIS** adalah protokol berbasis teks lawas untuk melakukan kueri catatan registrasi domain dan IP.
- **RDAP (Registration Data Access Protocol)**, yang distandarisasi dalam RFC 7480, adalah pengganti modern berbasis HTTP/JSON untuk WHOIS. Protokol ini menyediakan keluaran yang terstruktur, konsisten, dan penanganan privasi yang lebih baik.

Karena regulasi privasi modern (seperti GDPR) dan layanan privasi registrar, detail pribadi pemilik umumnya disamarkan (*redacted*). Meskipun disamarkan, catatan RDAP publik tetap menampilkan:
- Nama registrar dan kontak penyalahgunaan (*abuse contact*)
- Tanggal pembuatan, tanggal pembaruan terakhir, dan tanggal kedaluwarsa
- Flag status domain (seperti kunci transfer)
- Nameserver otoritatif

### 3. Alamat IP dan Autonomous System Numbers (ASN)

Alamat IP publik dialokasikan dalam blok oleh lima **Regional Internet Registries (RIR)**: ARIN (Amerika Utara), RIPE NCC (Eropa/Timur Tengah/Asia Tengah), APNIC (Asia-Pasifik), LACNIC (Amerika Latin/Karibia), dan AFRINIC (Afrika).

**Autonomous System Number (ASN)** adalah pengenal unik yang diberikan kepada operator jaringan (seperti ISP, universitas, atau penyedia cloud) yang mengumumkan blok alamat IP di internet global melalui perutean BGP. Memeriksa ASN suatu alamat IP memberi tahu Anda *organisasi atau penyedia cloud mana yang mengoperasikan jaringan tersebut*—bukan lokasi fisik seseorang.

### 4. Log Certificate Transparency (CT)

Agar HTTPS dapat dipercaya, peramban modern mengharuskan sertifikat TLS yang dipercaya secara publik dicatat dalam **log Certificate Transparency (CT)** publik yang hanya dapat ditambahkan (*append-only*).

- **Mengapa CT ada:** Pemilik domain dapat memantau log CT untuk mendeteksi sertifikat yang diterbitkan secara tidak sah atau keliru bagi domain mereka.
- **Apa yang diungkapkan CT secara pasif:** Penerbit sertifikat (CA), tanggal masa berlaku, dan hostname (termasuk subdomain) yang tercantum pada sertifikat publik.

## Contoh Praktis

Semua contoh di bawah ini menggunakan pengenal dokumentasi yang aman yang dicadangkan oleh standar internet: `example.com` (RFC 2606), `192.0.2.10` (RFC 5737), dan `AS64496` (RFC 5398).

### Contoh 1: Menafsirkan Ringkasan Infrastruktur Publik Konseptual

Bayangkan meninjau catatan publik untuk organisasi fiktif yang menggunakan `example.com`:

| Sumber Catatan | Contoh Pengamatan Publik | Interpretasi Pemula |
|---|---|---|
| **RDAP** | Dibuat tahun 1995; registrar tercantum; pendaftar disamarkan | Domain yang sudah lama berdiri dan menggunakan penyamaran privasi standar |
| **DNS (`NS`)** | Dikelola oleh penyedia DNS cloud besar | Hosting DNS dialihdayakan alih-alih dikelola sendiri |
| **DNS (`MX` & `TXT`)** | Penyedia surat cloud tercantum; catatan TXT `v=spf1` dan `_dmarc` tersedia | Organisasi menggunakan email cloud dan menerbitkan kebijakan anti-spoofing |
| **IP / ASN** | `192.0.2.10` diumumkan oleh `AS64496` (Example Hosting Network) | Server web berada di belakang jaringan hosting atau CDN pihak ketiga |
| **Log CT** | Sertifikat TLS terbaru diterbitkan untuk `example.com` dan `www.example.com` | Cakupan HTTPS standar; tidak ada subdomain publik tak terduga yang teramati |

### Contoh 2: Daftar Periksa Audit Mandiri Defensif untuk Pemilik Domain

Jika Anda memiliki domain, Anda dapat memverifikasi kebersihan konfigurasi Anda secara pasif tanpa pemindaian intrusif:
1. **Periksa catatan RDAP Anda:** Pastikan tanggal perpanjangan tidak mendekati batas waktu dan status kunci registrar (*registrar lock*) aktif.
2. **Tinjau catatan DNS `TXT` Anda:** Verifikasi bahwa catatan SPF dan DMARC Anda tersedia serta hapus sisa token verifikasi dari layanan yang tidak lagi Anda gunakan.
3. **Periksa log CT untuk domain Anda:** Pastikan setiap sertifikat yang baru diterbitkan berasal dari layanan sah yang Anda kenali.

## Uji Pemahaman

1. **Mengapa RDAP menggantikan WHOIS lawas?**
   <details>
   <summary>Tampilkan Jawaban</summary>
   RDAP (distandarisasi dalam RFC 7480) menggunakan HTTP dan respons JSON terstruktur, mendukung internasionalisasi, serta menyediakan kontrol akses dan privasi yang terstandarisasi dibandingkan teks biasa WHOIS yang tidak terstruktur.
   </details>

2. **Apa yang dapat diungkapkan oleh catatan DNS `MX` dan `TXT` publik secara pasif tentang suatu domain?**
   <details>
   <summary>Tampilkan Jawaban</summary>
   Catatan `MX` mengidentifikasi server surat mana yang menerima email untuk domain tersebut, sedangkan catatan `TXT` sering memuat kebijakan keamanan email (seperti SPF dan DMARC) serta string verifikasi yang menunjukkan layanan pihak ketiga yang terhubung dengan domain.
   </details>

3. **Apa yang diidentifikasi oleh Autonomous System Number (ASN)?**
   <details>
   <summary>Tampilkan Jawaban</summary>
   ASN mengidentifikasi operator jaringan (seperti ISP, penyedia cloud, atau institusi besar) yang mengelola dan mengumumkan sekumpulan blok alamat IP publik di internet global.
   </details>

4. **Mengapa log Certificate Transparency (CT) dibuat, dan bagaimana tim pertahanan memanfaatkannya?**
   <details>
   <summary>Tampilkan Jawaban</summary>
   Log CT dibuat untuk menjadikan penerbitan sertifikat TLS publik transparan dan dapat diaudit. Tim pertahanan memantau log CT untuk mendeteksi sertifikat yang tidak sah dan memelihara inventaris hostname publik yang akurat di bawah domain mereka sendiri.
   </details>

## Bacaan Lanjutan

- [RFC 7480 — HTTP Usage in the Registration Data Access Protocol (RDAP)](https://datatracker.ietf.org/doc/html/rfc7480) — Spesifikasi IETF primer untuk RDAP.
- [crt.sh — Certificate Transparency Log Search](https://crt.sh/) — Antarmuka web publik untuk memeriksa log Certificate Transparency.
- [IANA — Number Resources & Regional Internet Registries](https://www.iana.org/numbers) — Ringkasan alokasi alamat IP dan ASN global.
- [Cloudflare Learning Center — What Is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/) — Penjelasan ramah pemula mengenai jenis-jenis catatan DNS.
- **Modul Berikutnya:** [05. Konsep Intelijen Media Sosial](/id/osint/05-social-media-intelligence-concepts/)