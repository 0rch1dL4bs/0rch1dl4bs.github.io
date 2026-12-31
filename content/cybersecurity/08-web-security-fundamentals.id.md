---
title: "08. Dasar-Dasar Keamanan Web"
linkTitle: "08. Dasar-Dasar Keamanan Web"
weight: 80
description: "Pahami cara kerja HTTP/HTTPS, cookie, dan sesi, kenali konsep utama OWASP Top 10 di tingkat pemula, dan pelajari kebiasaan pengkodean defensif."
level: "Beginner"
tags:
  - cybersecurity
  - web-security
  - http
  - owasp
  - cookies
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Bagaimana browser dan server web berkomunikasi melalui **HTTP dan HTTPS**
- Bagaimana **cookie dan sesi** menjaga Anda tetap login serta apa fungsi *flag* pelindung cookie
- Kesadaran tingkat pemula terhadap empat kategori risiko utama **OWASP Top 10**: Broken Access Control, Injection (termasuk SQL Injection), Cross-Site Scripting (XSS), dan Security Misconfiguration
- **Praktik defensif** inti: validasi input, *parameterized queries*, *output encoding*, dan header keamanan

### Mengapa Ini Penting

Browser web merupakan gerbang utama menuju perbankan, email, belanja, dan tempat kerja cloud. Baik Anda pengguna internet harian, administrator IT yang memeriksa header, maupun pemula yang mempelajari [Programming](/id/programming/), memahami bagaimana aplikasi web dapat gagal membantu Anda mengenali praktik tidak aman dan menghargai pentingnya rekayasa defensif.

### Prasyarat

- [05. Autentikasi dan Otorisasi](/id/cybersecurity/05-authentication-and-authorization/)
- [07. Dasar-Dasar Keamanan Jaringan](/id/cybersecurity/07-network-security-fundamentals/)

## Dasar-Dasar

Setiap kali Anda membuka halaman web, browser Anda (**klien**) mengirimkan **permintaan HTTP (*HTTP request*)** ke **server web**, dan server mengirimkan kembali **respons HTTP (*HTTP response*)** berisi kode status (seperti `200 OK` atau `403 Forbidden`), metadata **header**, serta konten halaman (HTML, CSS, JavaScript, atau JSON).

Karena HTTP sendiri bersifat **stateless** — artinya server tidak otomatis mengingat siapa Anda pada klik sebelumnya — situs web mengandalkan **cookie** dan **sesi (*sessions*)**:

```mermaid
sequenceDiagram
    participant B as Browser Web (Klien)
    participant S as Server Web
    B->>S: 1. Permintaan Login melalui HTTPS (Kredensial)
    S-->>B: 2. Respons + Set-Cookie (ID Sesi Acak)
    B->>S: 3. Permintaan Halaman Berikutnya + Cookie (ID Sesi)
    S-->>B: 4. Halaman Akun yang Diotorisasi
```

### Melindungi Cookie Sesi

Karena siapa pun yang memegang cookie sesi aktif berpotensi menyamar sebagai pengguna yang sedang login, situs web yang dikonfigurasi dengan baik menetapkan atribut pelindung pada cookie sesi:

| Atribut Cookie | Tujuan Defensif |
| :--- | :--- |
| **`Secure`** | Memberitahu browser untuk mengirim cookie *hanya* melalui koneksi HTTPS terenkripsi |
| **`HttpOnly`** | Mencegah JavaScript browser membaca cookie, membantu melindungi sesi jika terdapat bug skrip |
| **`SameSite`** (`Lax` atau `Strict`) | Membatasi kapan browser melampirkan cookie pada permintaan lintas situs (*cross-site requests*), membantu mengurangi tindakan lintas situs yang tidak diinginkan |

## Konsep Inti

### Kesadaran Pemula: Risiko Utama OWASP Top 10

**OWASP Top 10** adalah daftar kesadaran yang dihormati secara luas mengenai risiko keamanan aplikasi web paling kritis. Di tingkat pemula, fokuslah pada pemahaman *apa yang salah secara konseptual* dan *bagaimana pembela mencegahnya*:

| Kategori Risiko | Apa yang Salah (Konseptual) | Perbaikan Defensif |
| :--- | :--- | :--- |
| **Broken Access Control** | Situs memeriksa *siapa* Anda (autentikasi) atau mengandalkan tombol tersembunyi, tetapi lupa memverifikasi *apakah Anda boleh* melihat atau mengubah catatan tertentu (misalnya mengubah nomor faktur di URL lalu melihat tagihan orang lain) | Tegakkan pemeriksaan otorisasi **di server** untuk setiap permintaan, dengan bawaan menolak (*default deny*) |
| **Injection (mis. SQL Injection)** | Aplikasi menyusun perintah basis data dengan menempelkan teks pengguna yang tidak tepercaya langsung ke string kueri, sehingga input pengguna tidak sengaja mengubah struktur perintah | Gunakan **parameterized queries (prepared statements)** agar basis data memperlakukan input pengguna murni sebagai data, bukan instruksi yang dapat dieksekusi |
| **Cross-Site Scripting (XSS)** | Situs web menampilkan teks dari pengguna yang tidak tepercaya (seperti komentar atau bio profil) di dalam halaman web tanpa menetralkan karakter khusus, sehingga browser menafsirkan teks pengguna sebagai skrip aktif | Terapkan **output encoding** yang sadar konteks sebelum merender data di HTML, dan gunakan header **Content Security Policy (CSP)** yang kuat |
| **Security Misconfiguration** | Server berjalan dengan kata sandi bawaan, halaman error debug yang rinci terekspos ke publik, fitur tidak perlu tetap aktif, atau tidak memiliki HTTPS dan header keamanan | Perkuat konfigurasi, matikan mode debug di produksi, hapus komponen yang tidak digunakan, dan wajibkan HTTPS beserta header defensif |

### Pola Pikir Defensif Inti

Hampir setiap celah web klasik berakar pada satu kesalahan: **mempercayai input atau kontrol di sisi browser tanpa verifikasi di sisi server**. Tiga kebiasaan dasar mencegah sebagian besar kesalahan web pemula:

1. **Validasi input di server**: Pastikan data yang masuk sesuai dengan format, panjang, dan tipe yang diharapkan (misalnya menolak huruf pada kolom jumlah angka).
2. **Pisahkan kode dari data**: Selalu gunakan **parameterized queries** untuk basis data (jangan pernah menggabungkan string langsung dengan input pengguna).
3. **Lakukan encode output secara aman**: Lakukan *escape* pada teks yang tidak tepercaya sebelum menampilkannya di HTML agar browser merendernya murni sebagai teks, bukan kode yang dapat dijalankan.

### Header Respons HTTP Defensif yang Bermanfaat

Saat memeriksa header HTTP suatu situs, para pembela mencari header keamanan seperti:

- **`Strict-Transport-Security` (HSTS)**: Memberitahu browser agar terhubung ke situs *hanya* melalui HTTPS.
- **`Content-Security-Policy` (CSP)**: Membatasi sumber skrip, gambar, dan *frame* mana saja yang diizinkan dimuat oleh browser.
- **`X-Content-Type-Options: nosniff`**: Menghentikan browser menebak tipe file berbeda dari yang dinyatakan oleh server.

## Contoh Praktis

### Contoh 1: Konsep Parameterized Query Defensif yang Aman (Python)

Di Python, meneruskan input pengguna sebagai parameter terpisah alih-alih menggabungkan string memastikan mesin basis data memperlakukan input murni sebagai nilai teks:

```python
# Pola defensif: parameterized query (contoh konseptual)
# Placeholder "?" memisahkan instruksi SQL dari data yang diberikan pengguna.
cursor.execute(
    "SELECT id, title FROM articles WHERE category = ?",
    (user_category,)
)
```

Perhatikan mengapa ini lebih aman: meskipun `user_category` berisi tanda baca atau simbol yang tidak biasa, basis data mencari teks literal persis tersebut alih-alih mengubah logika kuerinya.

### Contoh 2: Memeriksa Header HTTP Defensif dengan `curl -I`

Anda dapat memeriksa header respons HTTP publik dengan aman (menggunakan permintaan `HEAD` yang tidak berbahaya melalui `curl -I`) pada situs web edukasi atau standar terkenal untuk melihat header defensif nyata beraksi:

```bash
# Periksa header keamanan HTTP publik (permintaan HEAD read-only)
curl -sI https://owasp.org | grep -iE "^(http/|strict-transport-security|content-security-policy|x-content-type-options|x-frame-options)"
```

Cari `strict-transport-security` dan `x-content-type-options: nosniff` pada output. Anda juga dapat menguji situs yang Anda miliki secara lokal (misalnya server pratinjau Hugo lokal) untuk melihat header mana saja yang hadir.

## Uji Pemahaman

1. Mengapa aplikasi web membutuhkan cookie atau token sesi di atas HTTP?
<details>
<summary>Tampilkan Jawaban</summary>
HTTP bersifat *stateless*, artinya setiap permintaan berdiri sendiri secara bawaan. Cookie dan token sesi memungkinkan situs web mengingat pengguna yang telah terautentikasi di beberapa pemuatan halaman.
</details>

2. Pengaturan flag `HttpOnly` pada cookie sesi melindungi terhadap apa?
<details>
<summary>Tampilkan Jawaban</summary>
Flag ini mencegah JavaScript sisi klien yang berjalan di browser membaca nilai cookie tersebut, sehingga membantu melindungi sesi jika terjadi celah XSS.
</details>

3. Apa teknik pengkodean defensif utama untuk mencegah SQL Injection?
<details>
<summary>Tampilkan Jawaban</summary>
Menggunakan **parameterized queries (prepared statements)** sehingga input pengguna diteruskan murni sebagai data, bukan digabungkan ke dalam string perintah SQL.
</details>

4. Mengapa sekadar menyembunyikan tombol "Admin" di browser tidak cukup untuk mencegah Broken Access Control?
<details>
<summary>Tampilkan Jawaban</summary>
Pengguna atau alat otomatis dapat mengirim permintaan langsung ke URL server tanpa mengklik tombol tersebut. Otorisasi harus selalu diverifikasi di **server** untuk setiap permintaan.
</details>

## Bacaan Lanjutan

- [OWASP Top 10](https://owasp.org/www-project-top-ten/) — Panduan kesadaran standar dari tingkat pemula hingga profesional untuk risiko keamanan aplikasi web.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — Daftar periksa defensif yang jelas untuk validasi input, pencegahan SQL injection, pencegahan XSS, dan manajemen sesi.
- [MDN Web Docs: HTTP Security Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — Penjelasan ramah mengenai HTTPS, cookie, dan Content Security Policy.
- **Modul Berikutnya**: [09. Kesadaran Keamanan](/id/cybersecurity/09-security-awareness/)
