---
title: "05. Autentikasi dan Otorisasi"
linkTitle: "05. Autentikasi dan Otorisasi"
weight: 50
description: "Kuasai kerangka kerja AAA, faktor autentikasi, password manager, MFA dan passkey FIDO2, Role-Based Access Control (RBAC), serta perbedaan hashing vs. enkripsi."
level: "Beginner"
tags:
  - cybersecurity
  - authentication
  - authorization
  - mfa
  - rbac
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Perbedaan antara **Identification**, **Authentication**, **Authorization**, dan **Accounting (AAA)**
- Tiga **faktor autentikasi** klasik serta mengapa **Multi-Factor Authentication (MFA)** dan **FIDO2/passkeys** penting
- Kebersihan kata sandi praktis menggunakan *passphrase* dan *password manager*
- Bagaimana **Role-Based Access Control (RBAC)** menata izin akses dengan rapi
- Perbedaan konseptual antara **hashing** dan **enkripsi** untuk pemula

### Mengapa Ini Penting

Kredensial yang dicuri atau lemah merupakan salah satu penyebab paling umum pengambilalihan akun. Memahami bagaimana sistem memverifikasi identitas Anda dan menentukan apa yang boleh Anda lakukan membantu Anda mengunci akun pribadi serta merancang aturan akses yang lebih aman di tempat kerja.

### Prasyarat

- [02. CIA Triad](/id/cybersecurity/02-cia-triad/)
- [04. Kontrol Keamanan Dasar](/id/cybersecurity/04-basic-security-controls/)

## Dasar-Dasar

Saat Anda masuk ke situs web, kotak masuk email, atau komputer Linux, empat langkah berbeda berlangsung di balik layar — sering dirangkum sebagai **Identification + AAA**:

```mermaid
flowchart LR
    I["1. Identification (Klaim Siapa Anda: Username)"] --> A1["2. Authentication (Buktikan Siapa Anda: Password + MFA)"]
    A1 --> A2["3. Authorization (Periksa Apa yang Boleh Dilakukan: Izin / Role)"]
    A2 --> A3["4. Accounting (Catat Apa yang Dilakukan: Log Audit)"]
```

| Tahap | Pertanyaan Inti | Contoh Sehari-hari |
| :--- | :--- | :--- |
| **Identification** | Anda mengaku sebagai siapa? | Mengetik `alex@example.com` atau menunjukkan nomor kartu perpustakaan |
| **Authentication** | Bisakah Anda membuktikan klaim itu? | Memasukkan kata sandi ditambah menyetujui kode aplikasi autentikator atau kunci keamanan FIDO2 |
| **Authorization** | Apa yang diizinkan untuk Anda akses? | Diperbolehkan membaca laporan bersama, tetapi tidak boleh menghapus server |
| **Accounting** | Tindakan apa yang dilakukan dan kapan? | Log login menunjukkan `alex` masuk pada 09:15 UTC dan mengunduh sebuah file |

Kesalahan umum pemula adalah mencampuradukkan **Authentication** (membuktikan identitas) dan **Authorization** (memberikan izin). Bayangkan keamanan bandara: menunjukkan paspor membuktikan siapa Anda (**Authentication**); *boarding pass* Anda menentukan gerbang dan kursi mana yang boleh Anda masuki (**Authorization**).

## Konsep Inti

### Faktor Autentikasi dan MFA

Autentikasi bergantung pada satu atau lebih dari tiga **faktor** utama:

| Kategori Faktor | Arti Sederhana | Contoh |
| :--- | :--- | :--- |
| **Something you know** (Pengetahuan) | Informasi rahasia dalam ingatan Anda | Kata sandi, *passphrase*, PIN |
| **Something you have** (Kepemilikan) | Benda fisik atau kriptografis yang Anda kendalikan | Kunci keamanan perangkat keras (FIDO2/WebAuthn), aplikasi autentikator smartphone (TOTP), smart card |
| **Something you are** (Biometrik/Inherence) | Karakteristik biologis | Sidik jari, pengenalan wajah |

**Multi-Factor Authentication (MFA)** mensyaratkan **minimal dua kategori yang berbeda** (misalnya kata sandi *ditambah* aplikasi autentikator). Meminta kata sandi *ditambah* PIN **bukanlah** MFA sejati karena keduanya sama-sama termasuk "something you know".

#### Spektrum Kekuatan MFA

- **Kode teks SMS**: Lebih baik daripada tanpa MFA, tetapi rentan terhadap *SIM-swapping* dan *phishing*.
- **Aplikasi autentikator (TOTP)**: Jauh lebih kuat — kode dihasilkan secara lokal di perangkat Anda setiap 30 detik.
- **FIDO2 / WebAuthn (Security Keys & Passkeys)**: Pilihan sehari-hari paling kuat bagi pemula maupun organisasi. Karena FIDO2 mengikat login Anda secara kriptografis ke domain situs web sah yang persis sama, metode ini **tahan terhadap phishing** — situs tiruan palsu tidak dapat menipu kunci tersebut untuk berautentikasi.

### Kebersihan Kata Sandi dan Password Manager

Manusia sangat buruk dalam menciptakan dan mengingat puluhan kata sandi acak yang unik. Panduan modern dari NIST (SP 800-63B) menekankan **panjang dan keunikan** dibandingkan aturan kompleksitas yang membingungkan:

1. **Jangan pernah menggunakan ulang kata sandi di berbagai situs**: Jika satu situs mengalami kebocoran data, penyerang menguji kredensial yang bocor tersebut di situs email dan perbankan.
2. **Gunakan *passphrase* panjang atau kata sandi hasil generator**: Targetkan minimal 12–16+ karakter (misalnya *passphrase* acak 4 kata untuk kata sandi utama Anda, dan kata sandi acak unik 16+ karakter untuk setiap situs web).
3. **Gunakan *password manager* tepercaya**: Anda cukup menghafal satu *master passphrase* yang kuat (dilindungi MFA), dan pengelola tersebut menyimpan kata sandi unik untuk setiap akun secara aman.
4. **Hindari rotasi berkala yang tidak perlu**: Mengubah kata sandi yang sudah kuat dan unik setiap 30 hari sering mendorong orang memakai pola lemah (`Spring2026!`). Sebaliknya, ubah kata sandi segera jika Anda mencurigai adanya kompromi atau kebocoran.

### Role-Based Access Control (RBAC)

Mengelola izin satu pengguna demi satu pengguna dengan cepat menjadi berantakan saat tim membesar. **Role-Based Access Control (RBAC)** menetapkan izin ke **peran (*roles*)** (fungsi pekerjaan) alih-alih ke individu, lalu menempatkan pengguna ke dalam peran tersebut:

```mermaid
flowchart LR
    U1["Pengguna: Maya"] --> R1["Peran: Support Analyst"]
    U2["Pengguna: Sam"] --> R1
    U3["Pengguna: Priya"] --> R2["Peran: System Admin"]
    R1 --> P1["Baca Tiket & Lihat Log"]
    R2 --> P2["Kelola Pembaruan & Konfigurasi Sistem"]
```

Ketika Maya berpindah jabatan atau meninggalkan perusahaan, memperbarui atau mencabut perannya secara rapi memperbarui seluruh izinnya di satu tempat — mendukung **Prinsip Least Privilege**.

### Hashing vs. Enkripsi (Konsep Pemula)

Pemula sering bertanya: *"Apakah kata sandi dienkripsi atau di-hash?"* Memahami perbedaannya sangat penting:

| Properti | Enkripsi (*Encryption*) | Hashing |
| :--- | :--- | :--- |
| **Arah** | **Dua arah** (dapat dikembalikan dengan kunci yang tepat) | **Satu arah** (tidak dapat dikembalikan ke input aslinya) |
| **Tujuan** | Menjaga kerahasiaan data sembari memungkinkan dekripsi oleh pihak berwenang nanti | Memverifikasi integritas atau memverifikasi kata sandi tanpa menyimpan kata sandi teks biasa |
| **Contoh Pemula** | Enkripsi disk penuh, lalu lintas web HTTPS/TLS, brankas *password manager* | Membandingkan `sha256sum` sebuah file, memverifikasi kata sandi login pengguna di server |

Situs web yang dirancang dengan baik melakukan **hash** terhadap kata sandi Anda (menggunakan algoritma *password-hashing* yang lambat dan diberi *salt*, seperti Argon2id atau bcrypt) alih-alih menyimpannya dalam teks biasa atau enkripsi dua arah. Saat Anda login, situs melakukan hash terhadap apa yang Anda ketik dan memeriksa apakah hasilnya cocok dengan hash yang tersimpan.

## Contoh Praktis

### Contoh 1: Audit Penguatan Akun Pribadi

Tinjau tiga akun terpenting Anda (biasanya: **email utama**, **password manager**, dan **bank utama**) menggunakan daftar periksa ini:

- [ ] Kata sandi unik dan tidak dipakai ulang di situs web mana pun lainnya
- [ ] Panjang kata sandi minimal 14–16 karakter
- [ ] MFA diaktifkan (utamakan passkey/kunci keamanan FIDO2 atau aplikasi autentikator TOTP dibandingkan SMS)
- [ ] Kode pemulihan (*recovery codes*) disimpan dengan aman secara offline (bukan hanya di akun email yang sama!)

### Contoh 2: Melihat Hashing Satu Arah Secara Lokal (Linux)

Anda dapat mengamati cara kerja hash kriptografis secara aman di terminal Anda (sambil mengingat bahwa penyimpanan kata sandi nyata menggunakan algoritma khusus dengan *salt* seperti Argon2id, sementara `sha256sum` mengilustrasikan konsep dasar sidik jari satu arah):

```bash
# Input yang sama selalu menghasilkan hash yang persis sama
printf "orchid-demo-passphrase" | sha256sum

# Mengubah satu huruf saja menghasilkan hash yang sama sekali berbeda
printf "Orchid-demo-passphrase" | sha256sum
```

Perhatikan bahwa Anda tidak dapat merekonstruksi `"orchid-demo-passphrase"` hanya dengan melihat output heksadesimalnya, dan bahkan mengubah huruf kecil `o` menjadi huruf besar `O` mengubah seluruh hash.

## Uji Pemahaman

1. Seorang pengguna berhasil masuk ke portal perusahaan menggunakan username, kata sandi, dan kode autentikator, tetapi menerima pesan "Access Denied" saat mengklik halaman Penggajian (Payroll). Tahap mana yang berhasil dan tahap mana yang memblokirnya?
<details>
<summary>Tampilkan Jawaban</summary>
**Authentication** berhasil (sistem memverifikasi siapa pengguna tersebut), sedangkan **Authorization** memblokirnya (peran pengguna tidak memiliki izin untuk melihat halaman Penggajian).
</details>

2. Mengapa passkey FIDO2 dan kunci keamanan perangkat keras dianggap lebih tahan terhadap *phishing* dibandingkan kode SMS?
<details>
<summary>Tampilkan Jawaban</summary>
FIDO2 memverifikasi domain situs web yang persis sama secara kriptografis sebelum menyelesaikan autentikasi. Bahkan jika pengguna tertipu mengunjungi situs *phishing* tiruan, kunci tersebut tidak akan menghasilkan respons yang valid untuk domain palsu itu.
</details>

3. Apa perbedaan utama antara enkripsi dan hashing?
<details>
<summary>Tampilkan Jawaban</summary>
**Enkripsi** bersifat dapat dibalik (dua arah) dengan kunci yang benar agar pihak berwenang dapat membaca data aslinya, sedangkan **hashing** bersifat satu arah dan digunakan untuk memverifikasi integritas atau mencocokkan kata sandi tanpa menyimpan nilai aslinya.
</details>

4. Mengapa organisasi lebih memilih Role-Based Access Control (RBAC) daripada menetapkan izin satu per satu untuk setiap karyawan?
<details>
<summary>Tampilkan Jawaban</summary>
RBAC mengelompokkan izin berdasarkan fungsi pekerjaan, sehingga proses *onboarding*, perpindahan peran, audit, dan penegakan *Least Privilege* menjadi jauh lebih sederhana serta tidak rawan kesalahan.
</details>

## Bacaan Lanjutan

- [NIST SP 800-63B: Digital Identity Guidelines (Authentication)](https://pages.nist.gov/800-63-3/sp800-63b.html) — Panduan modern resmi mengenai kata sandi, MFA, dan kekuatan autentikasi.
- [CISA: More Than a Password (MFA Guidance)](https://www.cisa.gov/MFA) — Gambaran ramah pemula tentang mengaktifkan MFA dan memilih opsi yang tahan *phishing*.
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) — Referensi defensif tentang konsep autentikasi yang aman.
- **Modul Berikutnya**: [06. Dasar-Dasar Keamanan Endpoint](/id/cybersecurity/06-endpoint-security-fundamentals/)
