---
title: "Manajemen Paket"
linkTitle: "07. Manajemen Paket"
weight: 70
description: "Pelajari cara kerja repositori perangkat lunak Debian dan Ubuntu serta kuasai perintah APT dan dpkg sehari-hari untuk memperbarui, mencari, memeriksa, menginstal, dan menghapus paket secara bersih."
level: "Beginner"
tags:
  - linux
  - beginner
  - apt
  - dpkg
  - packages
  - debian
  - ubuntu
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Bagaimana **manajer paket** Linux dan **repositori** bertanda tangan digital menjaga instalasi perangkat lunak tetap mudah dan aman.
- Alur kerja **APT** esensial di Debian/Ubuntu: `sudo apt update`, `sudo apt upgrade`, `apt search`, `apt show`, `sudo apt install`, `sudo apt remove`, dan `sudo apt autoremove`.
- Cara memeriksa paket yang sedang terinstal menggunakan `dpkg -l`.

### Mengapa Hal Ini Penting

Alih-alih mencari installer dari situs web acak, Linux memungkinkan Anda menginstal, memperbarui, dan menghapus ribuan aplikasi terverifikasi dari satu katalog tepercaya menggunakan perintah yang singkat dan konsisten. Menjaga paket tetap mutakhir juga merupakan pertahanan termudah Anda terhadap kerentanan perangkat lunak yang sudah diketahui.

### Prasyarat

- Telah menyelesaikan [06. Pengguna dan Izin Akses](/id/linux/06-users-and-permissions/).
- VM Debian 13 atau Ubuntu 24.04 dengan akses internet dan hak `sudo`.

## Konsep Dasar

Perangkat lunak di Debian dan Ubuntu didistribusikan sebagai **paket** `.deb` yang disimpan di katalog daring resmi bernama **repositori**. Setiap paket mencantumkan **dependensi** (pustaka atau alat lain yang dibutuhkannya agar dapat berjalan) dan diverifikasi secara kriptografis oleh sistem Anda secara otomatis.

Dua alat yang saling terkait bekerja bersama:

- **`apt` (Advanced Package Tool):** Alat tingkat tinggi yang ramah pemula untuk penggunaan sehari-hari. Alat ini mengunduh daftar paket dari repositori, menyelesaikan dependensi secara otomatis, menginstal pembaruan, dan menghapus pustaka yang tidak lagi terpakai.
- **`dpkg` (Debian Package Manager):** Mesin tingkat rendah di balik `apt` yang menangani file `.deb` lokal dan melacak apa saja yang terinstal di mesin.

## Konsep Inti

### Alur Kerja APT Sehari-hari

```mermaid
flowchart LR
    U["sudo apt update\n(Segarkan katalog)"] --> UP["sudo apt upgrade\n(Instal perbaikan keamanan & bug)"]
    U --> S["apt search / apt show\n(Cari & periksa paket)"]
    S --> I["sudo apt install\n(Instal beserta dependensi)"]
    I --> R["sudo apt remove +\nsudo apt autoremove\n(Hapus instalasi secara bersih)"]
```

### Referensi Perintah APT dan `dpkg`

| Perintah | Perlu `sudo`? | Tujuan |
| :--- | :---: | :--- |
| `sudo apt update` | Ya | Mengunduh indeks paket terbaru dari repositori terkonfigurasi (**belum** memutakhirkan apa pun) |
| `sudo apt upgrade` | Ya | Memutakhirkan semua paket yang terinstal saat ini ke versi repositori terbaru |
| `apt search <term>` | Tidak | Mencari nama dan deskripsi paket |
| `apt show <pkg>` | Tidak | Menampilkan versi, ukuran, dependensi, dan deskripsi sebuah paket |
| `sudo apt install <pkg>` | Ya | Mengunduh dan menginstal paket beserta dependensi yang diperlukan |
| `sudo apt remove <pkg>` | Ya | Menghapus paket sambil mempertahankan file konfigurasinya (gunakan `purge` untuk menghapus konfigurasi juga) |
| `sudo apt autoremove` | Ya | Menghapus paket dependensi sisa yang tidak lagi dibutuhkan oleh paket lain |
| `dpkg -l` | Tidak | Menampilkan daftar paket yang terinstal beserta versi persisnya |

> **Tips Pemula:** Berpeganglah pada repositori resmi Debian atau Ubuntu sebisa mungkin. Hindari menempelkan skrip repositori pihak ketiga secara acak dari internet ke terminal Anda—paket resmi sudah diuji bersama dan menerima pembaruan keamanan otomatis.

## Contoh Praktis

Jalankan siklus hidup paket yang lengkap dan aman menggunakan pemantau sistem ringan `htop`.

### 1. Segarkan Daftar Paket dan Periksa Pembaruan

Selalu jalankan `apt update` terlebih dahulu agar sistem Anda mengetahui versi paket terbaru:

```bash
sudo apt update
sudo apt upgrade
```

Output yang diharapkan (ringkasan):

```text
Hit:1 http://deb.debian.org/debian trixie InRelease
Hit:2 http://security.debian.org/debian-security trixie-security InRelease
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
All packages are up to date.
```

### 2. Cari dan Periksa Paket Sebelum Menginstal

Perhatikan bahwa kueri baca-saja (`search` dan `show`) tidak memerlukan `sudo`:

```bash
apt search "^htop$"
apt show htop
```

Output yang diharapkan (`apt show htop`, disingkat):

```text
Package: htop
Version: 3.4.1-1
Priority: optional
Section: utils
Installed-Size: 412 kB
Maintainer: Debian Maintainers
Description: interactive processes viewer
 Htop is an ncurses-based process viewer similar to top, but it
 allows one to scroll the list vertically and horizontally.
```

### 3. Instal Paket

```bash
sudo apt install -y htop
```

Output yang diharapkan (ringkasan):

```text
Installing:
  htop

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
Setting up htop (3.4.1-1) ...
```

### 4. Verifikasi Paket Terinstal dengan `dpkg -l`

Periksa apakah `htop` terinstal dan lihat versi persisnya:

```bash
dpkg -l htop
```

Output yang diharapkan:

```text
Desired=Unknown/Install/Remove/Purge/Hold
| Status=Not/Inst/Conf-files/Unpacked/halF-conf/Half-inst/trig-aWait/Trig-pend
|/ Err?=(none)/Reinst-required (Status,Err: uppercase=bad)
||/ Name           Version      Architecture Description
+++-==============-============-============-=================================
ii  htop           3.4.1-1      amd64        interactive processes viewer
```

Huruf `ii` di sebelah kiri berarti paket **ditandai untuk diinstal** dan **saat ini terinstal** dengan bersih. Anda juga dapat mencari semua paket terinstal dengan mengalirkan `dpkg -l` ke `grep`, seperti `dpkg -l | grep curl`.

### 5. Hapus Paket dan Bersihkan Dependensi yang Tidak Terpakai

Jika Anda memutuskan tidak lagi memerlukan suatu paket (mari uji dengan alat kecil yang aman seperti `tree`, atau simpan `htop` untuk Pelajaran 09):

```bash
sudo apt remove -y tree
sudo apt autoremove -y
```

Output yang diharapkan (ringkasan):

```text
Removing tree (2.2.1-1) ...
0 upgraded, 0 newly installed, 0 to remove and 0 not upgraded.
```

## Uji Pemahaman

1. Apa perbedaan antara `sudo apt update` dan `sudo apt upgrade`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `sudo apt update` menyegarkan daftar lokal paket dan versi yang tersedia dari repositori tanpa mengubah perangkat lunak yang terinstal. `sudo apt upgrade` benar-benar mengunduh dan menginstal versi lebih baru untuk paket yang sudah terinstal.
   </details>

2. Perintah mana yang memungkinkan Anda mencari dan memeriksa paket tanpa memerlukan `sudo`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `apt search <keyword>` dan `apt show <package-name>`.
   </details>

3. Apa fungsi `sudo apt autoremove`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Menghapus paket dependensi yang terinstal otomatis dan tidak lagi dibutuhkan oleh perangkat lunak lain yang masih terinstal.
   </details>

4. Pada output `dpkg -l`, apa arti `ii` di sebelah nama paket?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Paket tersebut diinginkan untuk diinstal dan saat ini terinstal dengan benar.
   </details>

## Bacaan Lanjutan

- [Referensi Debian — Manajemen Paket](https://www.debian.org/doc/manuals/debian-reference/ch02.en.html)
- [Dokumentasi Server Ubuntu — Manajemen Paket](https://ubuntu.com/server/docs/package-management)
- [Linux man-pages — `apt(8)`](https://manpages.debian.org/stable/apt/apt.8.en.html)
- [Berikutnya: Jaringan Dasar](/id/linux/08-basic-networking/)
