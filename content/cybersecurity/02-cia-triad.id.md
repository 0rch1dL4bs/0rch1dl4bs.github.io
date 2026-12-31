---
title: "02. CIA Triad"
linkTitle: "02. CIA Triad"
weight: 20
description: "Pelajari tiga properti keamanan inti — Confidentiality, Integrity, dan Availability — ditambah non-repudiation, lengkap dengan contoh sehari-hari dan pemeriksaan lokal Linux yang aman."
level: "Beginner"
tags:
  - cybersecurity
  - cia-triad
  - confidentiality
  - integrity
  - availability
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Apa arti **Confidentiality**, **Integrity**, dan **Availability** dalam bahasa yang sederhana
- Bagaimana insiden keamanan di dunia nyata memengaruhi satu atau lebih bagian dari CIA Triad
- Apa nilai tambah **non-repudiation** terhadap akuntabilitas
- Cara memverifikasi *confidentiality* dan *integrity* di komputer Anda sendiri menggunakan izin file dan hash kriptografis

### Mengapa Ini Penting

Setiap keputusan keamanan — mulai dari mengatur kunci layar hingga memverifikasi unduhan perangkat lunak — ada untuk melindungi setidaknya satu properti dari **CIA Triad**. Memahami ketiga pilar ini memungkinkan Anda menjelaskan *mengapa* suatu pengamanan itu penting serta mengenali kompromi (*trade-off*) saat merancang atau menggunakan sistem.

### Prasyarat

- [01. Dasar-Dasar Cybersecurity](/id/cybersecurity/01-cybersecurity-fundamentals/)
- Opsional: Navigasi file dasar Linux dari [Dasar-Dasar Linux](/id/linux/)

## Dasar-Dasar

**CIA Triad** adalah model dasar yang menjelaskan tiga tujuan utama keamanan informasi:

- **Confidentiality (Kerahasiaan)**: Menjaga agar informasi tetap rahasia dari orang atau sistem yang tidak berwenang.
- **Integrity (Integritas)**: Memastikan informasi dan sistem tetap akurat, lengkap, dan tidak diubah oleh pihak yang tidak berwenang.
- **Availability (Ketersediaan)**: Memastikan pengguna yang berwenang dapat mengakses sistem dan data secara andal saat membutuhkannya.

Keamanan jarang berarti memaksimalkan satu pilar dengan mengorbankan segalanya. Sebagai contoh, mengunci file di dalam brankas offline memberikan *confidentiality* yang sangat tinggi, tetapi *availability* yang buruk jika tim Anda perlu berkolaborasi menggunakannya setiap jam. Keamanan yang baik menyeimbangkan ketiga pilar sesuai cara aset tersebut benar-benar digunakan.

## Konsep Inti

### Bagaimana Ketiga Pilar Saling Terhubung

```mermaid
flowchart TD
    Center["Aset Informasi yang Dilindungi"]
    C["Confidentiality (Cegah Akses Lihat Tidak Sah)"]
    I["Integrity (Cegah Perubahan Tidak Sah)"]
    A["Availability (Pastikan Akses Andal)"]

    Center --- C
    Center --- I
    Center --- A
```

### Perbandingan Detail dan Contoh Dunia Nyata

| Pilar | Pertanyaan Inti | Perlindungan Sehari-hari | Contoh Kegagalan |
| :--- | :--- | :--- | :--- |
| **Confidentiality** | Siapa yang boleh membaca ini? | Kata sandi, izin file, enkripsi (TLS, enkripsi disk penuh) | Seorang karyawan tidak sengaja membagikan spreadsheet penggajian pribadi ke publik |
| **Integrity** | Apakah ini diubah tanpa izin? | Hash kriptografis (`sha256sum`), tanda tangan digital, kontrol versi, izin baca-saja (*read-only*) | Installer yang diunduh dimanipulasi saat transit, atau nominal transfer bank diubah |
| **Availability** | Bisakah pengguna berwenang mengakses ini saat dibutuhkan? | *Backup* rutin, pembaruan perangkat lunak, *uninterruptible power supply* (UPS), redundansi jaringan | Ransomware mengunci akses ke rekam medis klinik, atau kerusakan hardware menghapus drive tanpa *backup* |

### Catatan Singkat tentang Non-Repudiation

Anda akan sering mendengar konsep pendukung keempat disebut bersama CIA Triad: **non-repudiation** (nirsangkal).

**Non-repudiation** berarti seseorang tidak dapat menyangkal secara kredibel bahwa ia telah melakukan suatu tindakan — seperti menandatangani dokumen digital, menyetujui pembelian, atau melakukan perubahan pada server. Dalam praktiknya, sistem mendukung *non-repudiation* melalui akun pengguna individual (tanpa login bersama), log audit yang tahan manipulasi, dan tanda tangan digital.

### Menyeimbangkan Kompromi (*Trade-Off*)

Aset yang berbeda memprioritaskan pilar yang berbeda:

- **Rekam medis pribadi**: Penekanan tertinggi pada **Confidentiality** dan **Integrity** (kebocoran melanggar privasi; dosis yang salah membahayakan pasien), sembari tetap membutuhkan **Availability** saat kondisi darurat.
- **Situs web peringatan cuaca publik**: Datanya bersifat publik sehingga **Confidentiality** rendah, sementara **Integrity** (peringatan yang akurat) dan **Availability** (dapat diakses saat badai) sangat krusial.
- **Mirror unduhan perangkat lunak**: File publik membutuhkan **Integrity** yang tinggi (*checksum* terverifikasi) dan **Availability**.

## Contoh Praktis

### Contoh 1: Melindungi Confidentiality dengan Izin File (Linux)

Di Linux, izin file mengontrol siapa yang boleh membaca, menulis, atau mengeksekusi suatu file. Anda dapat berlatih membatasi catatan pribadi agar hanya akun pengguna Anda sendiri yang dapat membaca atau mengeditnya:

```bash
# Buat file contoh di folder latihan sementara
mkdir -p ~/cia-practice
echo "Private study notes" > ~/cia-practice/secret-note.txt

# Batasi izin sehingga hanya pemilik file yang dapat membaca dan menulis (600)
chmod 600 ~/cia-practice/secret-note.txt

# Verifikasi izin yang dihasilkan (-rw-------)
ls -l ~/cia-practice/secret-note.txt
```

Di sini, `-rw-------` menegakkan **Confidentiality** terhadap akun lokal lain di mesin yang sama dan membantu melindungi **Integrity** dengan mencegah pihak lain memodifikasi file tersebut.

### Contoh 2: Memverifikasi Integrity dengan Hashing Kriptografis (`sha256sum`)

**Hash kriptografis** (seperti SHA-256) menghasilkan sidik jari digital yang unik untuk suatu file. Perubahan satu karakter saja akan menghasilkan hash yang sama sekali berbeda.

```bash
# Buat hash SHA-256 dari file Anda dan simpan sebagai referensi
sha256sum ~/cia-practice/secret-note.txt > ~/cia-practice/secret-note.sha256

# Verifikasi bahwa file cocok dengan sidik jari yang tercatat
sha256sum -c ~/cia-practice/secret-note.sha256
```

Output yang diharapkan:

```text
/home/youruser/cia-practice/secret-note.txt: OK
```

Sekarang uji apa yang terjadi ketika file berubah meski hanya satu karakter:

```bash
# Tambahkan satu karakter untuk menyimulasikan modifikasi tak terduga
echo "!" >> ~/cia-practice/secret-note.txt

# Jalankan ulang pemeriksaan integritas
sha256sum -c ~/cia-practice/secret-note.sha256
```

Output yang diharapkan:

```text
/home/youruser/cia-practice/secret-note.txt: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

Setelah selesai berlatih, bersihkan folder sementara Anda:

```bash
rm -rf ~/cia-practice
```

### Contoh 3: Mendukung Availability di Rumah

Bahkan tanpa server enterprise, Anda dapat memeriksa *Availability* di workstation Anda sendiri dalam dua menit:
1. Pastikan file-file penting Anda tersimpan di lebih dari satu tempat (misalnya di laptop *ditambah* drive eksternal terenkripsi atau *backup* cloud tepercaya).
2. Uji pemulihan (*restore*) satu file contoh dari *backup* Anda untuk memastikan file tersebut benar-benar berfungsi saat dibutuhkan.

## Uji Pemahaman

1. Nilai seorang siswa diam-diam diubah dari B menjadi D di basis data sekolah. Pilar CIA Triad manakah yang paling utama dilanggar?
<details>
<summary>Tampilkan Jawaban</summary>
**Integrity** — data diubah tanpa otorisasi, sehingga menjadi tidak akurat dan tidak dapat dipercaya.
</details>

2. Sebuah usaha kecil mengalami kerusakan hard drive dan tidak memiliki *backup* terbaru, sehingga faktur tidak dapat diakses selama seminggu. Pilar mana yang gagal?
<details>
<summary>Tampilkan Jawaban</summary>
**Availability** — pengguna yang berwenang tidak dapat mengakses data saat mereka membutuhkannya.
</details>

3. Mengapa `sha256sum` berguna saat mengunduh *installer* perangkat lunak dari internet?
<details>
<summary>Tampilkan Jawaban</summary>
Membandingkan hash SHA-256 dari file yang Anda unduh dengan *checksum* resmi penerbit memverifikasi **Integrity** — memastikan file tidak rusak atau dimanipulasi selama proses pengunduhan.
</details>

4. Apa arti *non-repudiation* dalam istilah sederhana?
<details>
<summary>Tampilkan Jawaban</summary>
*Non-repudiation* memberikan bukti yang andal mengenai siapa yang melakukan suatu tindakan (melalui akun unik, log audit, atau tanda tangan digital) sehingga orang tersebut tidak dapat menyangkal secara kredibel bahwa ia melakukannya di kemudian hari.
</details>

## Bacaan Lanjutan

- [NIST CSRC: Confidentiality](https://csrc.nist.gov/glossary/term/confidentiality) — Definisi resmi dan konteks dari NIST.
- [NIST CSRC: Integrity](https://csrc.nist.gov/glossary/term/integrity) — Definisi resmi yang mencakup integritas data dan sistem.
- [NIST CSRC: Availability](https://csrc.nist.gov/glossary/term/availability) — Definisi resmi mengenai akses yang tepat waktu dan andal.
- **Modul Berikutnya**: [03. Ancaman, Kerentanan, dan Risiko](/id/cybersecurity/03-threats-vulnerabilities-and-risks/)
