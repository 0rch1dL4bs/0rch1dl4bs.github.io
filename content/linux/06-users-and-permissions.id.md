---
title: "Pengguna dan Izin Akses"
linkTitle: "06. Pengguna & Izin Akses"
weight: 60
description: "Pahami pengguna standar dibandingkan root, naikkan hak akses secara aman dengan sudo, baca string izin ls -l, ubah izin akses dengan chmod serta kepemilikan dengan chown, dan kelola akun pengguna dasar."
level: "Beginner"
tags:
  - linux
  - beginner
  - users
  - permissions
  - sudo
  - chmod
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Perbedaan antara akun pengguna standar dan superuser `root`.
- Cara memeriksa identitas Anda dengan `whoami` dan `id`, serta menjalankan perintah administratif secara aman dengan `sudo`.
- Cara membaca izin akses file `rwx` pada output `ls -l`.
- Cara memodifikasi izin akses menggunakan `chmod` mode **simbolik** maupun **oktal**, mengubah kepemilikan dengan `chown`, dan melakukan manajemen pengguna dasar dengan `adduser` serta `usermod`.

### Mengapa Hal Ini Penting

Linux dibangun sejak awal sebagai sistem operasi multi-pengguna (multi-user). Model izin aksesnya melindungi file sistem penting dari penyuntingan yang tidak disengaja dan menjaga file pribadi setiap pengguna tetap privat—menjadikannya salah satu fondasi terpenting baik untuk administrasi sistem maupun keamanan siber.

### Prasyarat

- Telah menyelesaikan [05. Perintah-Perintah Esensial](/id/linux/05-essential-commands/).
- VM Debian 13 atau Ubuntu 24.04 dengan akun pengguna standar yang memiliki akses `sudo`.

## Konsep Dasar

Setiap proses dan file di Linux dimiliki oleh seorang **pengguna (user)** dan sebuah **grup (group)**:

- **Pengguna standar (misalnya `student`):** Dapat bebas membuat dan mengubah file di dalam `/home/student` serta `/tmp`, dan membaca banyak file sistem publik, tetapi tidak dapat mengubah konfigurasi sistem di `/etc` atau menginstal paket.
- **`root` (UID `0`):** Superuser dengan akses tak terbatas ke seluruh sistem.

Alih-alih login langsung sebagai `root`, sistem Debian dan Ubuntu modern mengandalkan **`sudo`** ("superuser do"). Menambahkan `sudo` di depan satu perintah akan meminta kata sandi Anda, menjalankan hanya perintah tersebut dengan hak akses lebih tinggi, dan mencatat tindakannya untuk akuntabilitas. Selalu pertahankan autentikasi kata sandi untuk `sudo`—jangan pernah menonaktifkan permintaan kata sandi `sudo` di mesin belajar atau produksi.

## Konsep Inti

### Memahami Izin Akses `ls -l`

Saat Anda menjalankan `ls -l`, 10 karakter pertama menjelaskan tipe file dan tiga set izin akses: **Owner / Pemilik (u)**, **Group / Grup (g)**, dan **Others / Lainnya (o)**.

```text
-  rw-  r--  r--   1  student  student  128  Dec 10 12:45  notes.txt
│  │    │    │        │        │
│  │    │    │        │        └─ Grup pemilik
│  │    │    │        └────────── Pemilik file
│  │    │    └─────────────────── Others (o): baca saja
│  │    └──────────────────────── Group  (g): baca saja
│  └───────────────────────────── Owner  (u): baca + tulis
└──────────────────────────────── Tipe file (- = file biasa, d = direktori)
```

### Huruf Izin Akses dan Nilai Oktal

| Huruf | Nilai Oktal | Arti pada File Biasa | Arti pada Direktori |
| :---: | :---: | :--- | :--- |
| **`r`** | **4** | Membaca isi file | Melihat daftar file di dalam direktori (`ls`) |
| **`w`** | **2** | Mengubah isi file | Membuat, mengganti nama, atau menghapus file di dalamnya |
| **`x`** | **1** | Menjalankan file sebagai program/skrip | Memasuki (`cd` ke dalam) direktori |
| **`-`** | **0** | Izin ditolak | Izin ditolak |

Jumlahkan angka untuk setiap kelompok (Owner, Group, Others) untuk membentuk **mode oktal** 3 digit:

| Mode Oktal | Padanan Simbolik | Penggunaan Umum |
| :---: | :---: | :--- |
| **`644`** | `rw-r--r--` | File teks dan konfigurasi standar (pemilik mengedit, semua membaca) |
| **`600`** | `rw-------` | File privat seperti catatan pribadi atau kunci (hanya pemilik) |
| **`755`** | `rwxr-xr-x` | Direktori standar dan skrip yang dapat dieksekusi |
| **`700`** | `rwx------` | Direktori privat yang hanya dapat diakses pemilik |

Hindari mengatur `777` (`rwxrwxrwx`) untuk "memperbaiki" error izin akses—pengaturan tersebut memberi semua pengguna di sistem hak tulis dan eksekusi penuh, yang merupakan risiko keamanan yang tidak perlu.

## Contoh Praktis

Coba perintah aman ini di VM Debian atau Ubuntu Anda.

### 1. Memeriksa Identitas Pengguna dan Keanggotaan Grup

```bash
whoami
id
```

Output yang diharapkan:

```text
student
uid=1000(student) gid=1000(student) groups=1000(student),27(sudo)
```

Terlihatnya `27(sudo)` memastikan bahwa `student` diizinkan menjalankan perintah administratif dengan `sudo`.

### 2. Mengubah Izin Akses dengan `chmod` Simbolik dan Oktal

Buat skrip latihan kecil di `~/linux-practice`:

```bash
mkdir -p ~/linux-practice
printf '#!/bin/bash\necho "Hello from Linux!"\n' > ~/linux-practice/hello.sh
ls -l ~/linux-practice/hello.sh
```

Output yang diharapkan:

```text
-rw-r--r-- 1 student student 38 Dec 10 12:50 /home/student/linux-practice/hello.sh
```

Tambahkan izin eksekusi untuk pemilik menggunakan mode **simbolik** (`u+x`), lalu jalankan:

```bash
chmod u+x ~/linux-practice/hello.sh
ls -l ~/linux-practice/hello.sh
~/linux-practice/hello.sh
```

Output yang diharapkan:

```text
-rwxr--r-- 1 student student 38 Dec 10 12:50 /home/student/linux-practice/hello.sh
Hello from Linux!
```

Sekarang jadikan file tersebut privat hanya untuk pemilik menggunakan mode **oktal** (`700` untuk file eksekusi khusus pemilik, atau `600` untuk file teks non-eksekusi):

```bash
chmod 700 ~/linux-practice/hello.sh
ls -l ~/linux-practice/hello.sh
```

Output yang diharapkan:

```text
-rwx------ 1 student student 38 Dec 10 12:50 /home/student/linux-practice/hello.sh
```

### 3. Manajemen Pengguna Dasar dan `chown`

Di Debian dan Ubuntu, `adduser` adalah perintah interaktif yang ramah untuk membuat pengguna lokal baru (lengkap dengan direktori home dan permintaan kata sandi):

```bash
sudo adduser labguest
```

Output yang diharapkan (ringkasan):

```text
info: Adding user `labguest' ...
info: Adding new group `labguest' (1001) ...
info: Adding new user `labguest' (1001) with group `labguest' (1001) ...
info: Creating home directory `/home/labguest' ...
New password:
```

Untuk menambahkan pengguna yang sudah ada ke grup tambahan dengan aman, selalu sertakan `-a` (append/tambahkan) dan `-G` (groups) bersama `usermod`—menghilangkan `-a` akan menggantikan grup sekunder mereka yang sudah ada:

```bash
sudo usermod -aG users labguest
id labguest
```

Output yang diharapkan:

```text
uid=1001(labguest) gid=1001(labguest) groups=1001(labguest),100(users)
```

Untuk mengubah pemilik dan grup sebuah file, gunakan `chown user:group <path>`:

```bash
sudo touch /tmp/shared-note.txt
sudo chown labguest:labguest /tmp/shared-note.txt
ls -l /tmp/shared-note.txt
```

Output yang diharapkan:

```text
-rw-r--r-- 1 labguest labguest 0 Dec 10 12:55 /tmp/shared-note.txt
```

Bersihkan file uji Anda (dan pengguna uji opsional jika diinginkan):

```bash
sudo rm /tmp/shared-note.txt
sudo deluser --remove-home labguest
```

## Uji Pemahaman

1. Izin akses apa saja yang diberikan oleh mode oktal `644`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Pemilik mendapatkan baca dan tulis (`6 = 4+2`), grup mendapatkan baca saja (`4`), dan lainnya mendapatkan baca saja (`4`), ditulis secara simbolik sebagai `rw-r--r--`.
   </details>

2. Mengapa Anda harus selalu menggunakan `-aG` (bukan hanya `-G`) saat menambahkan pengguna ke grup tambahan dengan `usermod`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `-a` menambahkan grup baru ke daftar grup sekunder pengguna yang sudah ada. Tanpa `-a`, `usermod -G` akan menghapus pengguna dari semua grup sekunder lainnya (seperti `sudo`).
   </details>

3. Apa arti izin `x` pada sebuah direktori?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Izin tersebut memungkinkan pengguna melintasi direktori (masuk dengan `cd` dan mengakses path yang diketahui di dalamnya).
   </details>

4. Perintah mana yang menampilkan UID, GID, dan semua grup yang Anda ikuti?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `id`
   </details>

## Bacaan Lanjutan

- [Linux man-pages — `chmod(1)`](https://man7.org/linux/man-pages/man1/chmod.1.html)
- [Linux man-pages — `chown(1)`](https://man7.org/linux/man-pages/man1/chown.1.html)
- [Debian Wiki — sudo](https://wiki.debian.org/sudo)
- [Dokumentasi Server Ubuntu — Manajemen Pengguna](https://ubuntu.com/server/docs/how-to-manage-users)
- [Berikutnya: Manajemen Paket](/id/linux/07-package-management/)
