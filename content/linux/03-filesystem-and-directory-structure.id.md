---
title: "Sistem File dan Struktur Direktori"
linkTitle: "03. Struktur Sistem File"
weight: 30
description: "Jelajahi Linux Filesystem Hierarchy Standard (FHS), pahami direktori penting seperti /home, /etc, /var, /usr, dan /tmp, serta kuasai perbedaan path absolut dan path relatif."
level: "Beginner"
tags:
  - linux
  - beginner
  - filesystem
  - fhs
  - directories
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Bagaimana Linux menyusun setiap file dan folder ke dalam satu pohon direktori terpadu yang berawal dari `/`.
- Fungsi direktori standar yang paling penting: `/`, `/home`, `/etc`, `/var`, `/usr`, `/tmp`, `/bin`, dan `/var/log`.
- Perbedaan antara **path absolut** dan **path relatif**, beserta pintasan seperti `.`, `..`, dan `~`.

### Mengapa Hal Ini Penting

Jika Anda berasal dari Windows, Anda terbiasa dengan huruf drive seperti `C:\` dan `D:\`. Linux bekerja secara berbeda: semuanya berada di bawah satu pohon root. Mengetahui lokasi file konfigurasi, dokumen pribadi, program, dan file log membuat navigasi di baris perintah terasa intuitif alih-alih membingungkan.

### Prasyarat

- Telah menyelesaikan [02. Instalasi dan Pengaturan Dasar Sistem](/id/linux/02-installation-and-basic-setup/).
- Akses ke terminal Debian atau Ubuntu.

## Konsep Dasar

Linux mengikuti **Filesystem Hierarchy Standard (FHS)**, sebuah konvensi bersama yang menjaga tata letak direktori tetap konsisten di berbagai distribusi. Alih-alih memakai huruf drive terpisah, Linux menggunakan **satu pohon terbalik** yang puncaknya disebut **direktori root**, ditulis sederhana dengan satu garis miring ke depan: `/`.

Bahkan perangkat penyimpanan tambahan (seperti drive USB atau disk kedua) ditempelkan—atau **di-mount**—ke sebuah direktori di dalam pohon tunggal ini. Perhatikan juga dua aturan penting Linux berikut:

1. **Garis miring ke depan (`/`)** memisahkan nama direktori, bukan garis miring terbalik (`\`).
2. **Nama file bersifat peka huruf besar-kecil (case-sensitive):** `Notes.txt` dan `notes.txt` adalah dua file yang sama sekali berbeda.

## Konsep Inti

### Pohon Direktori Linux

```mermaid
flowchart TD
    ROOT["/ (Direktori Root)"] --> BIN["/bin (Perintah Pengguna -> /usr/bin)"]
    ROOT --> ETC["/etc (Konfigurasi Sistem)"]
    ROOT --> HOME["/home (Direktori Pribadi Pengguna)"]
    ROOT --> TMP["/tmp (File Sementara)"]
    ROOT --> USR["/usr (Program Pengguna & Data Bersama)"]
    ROOT --> VAR["/var (Data Variabel)"]
    HOME --> USER["/home/student"]
    VAR --> LOG["/var/log (Log Sistem & Aplikasi)"]
```

*(Pada sistem Debian dan Ubuntu modern, `/bin` adalah symbolic link yang mengarah ke `/usr/bin` sebagai bagian dari tata letak merged-`/usr`, sehingga kedua path tersebut berfungsi secara mulus.)*

### Direktori Utama yang Wajib Diketahui Pemula

| Direktori | Tujuan | Contoh Umum |
| :--- | :--- | :--- |
| **`/`** | Puncak dari seluruh pohon sistem file (direktori root) | Induk dari setiap direktori lain di sistem |
| **`/home`** | Direktori home pribadi untuk pengguna biasa | `/home/student/Documents`, `/home/student/notes.txt` |
| **`/etc`** | File konfigurasi seluruh sistem (sebagian besar berupa teks polos) | `/etc/hostname`, `/etc/hosts`, `/etc/os-release` |
| **`/var`** | Data variabel yang berubah saat sistem berjalan | Cache, file spool, basis data, dan log |
| **`/var/log`** | File log sistem, layanan, dan keamanan | `/var/log/apt/history.log`, `/var/log/dpkg.log` |
| **`/usr`** | Aplikasi terinstal, pustaka, dan dokumentasi | `/usr/bin/nano`, `/usr/share/doc/` |
| **`/bin`** | Biner perintah pengguna esensial (tertaut ke `/usr/bin`) | `ls`, `cp`, `mv`, `cat`, `bash` |
| **`/tmp`** | Ruang sementara yang dibersihkan saat reboot | File jangka pendek yang dibuat aplikasi atau skrip |

### Path Absolut vs. Path Relatif

Sebuah **path** memberi tahu Linux di mana menemukan file atau folder. Ada dua cara menuliskannya:

- **Path absolut:** Selalu dimulai dengan `/` dan menelusuri rute persis dari direktori root. Path ini bekerja di mana pun direktori kerja Anda saat ini.
  - Contoh: `/home/student/projects/notes.txt`
- **Path relatif:** **Tidak** dimulai dengan `/`. Path ini dievaluasi mulai dari direktori kerja Anda saat ini.
  - Contoh: Jika Anda sedang berada di `/home/student`, path relatif `projects/notes.txt` menunjuk ke file yang sama persis.

### Pintasan Path Esensial

| Pintasan | Arti | Contoh |
| :--- | :--- | :--- |
| **`~`** | Direktori home Anda sendiri (`/home/<username>`) | `cd ~` kembali ke home dari mana saja |
| **`.`** | Direktori saat ini | `./script.sh` merujuk ke file tepat di folder ini |
| **`..`** | Direktori induk (satu tingkat ke atas) | `cd ..` berpindah naik satu folder |

## Contoh Praktis

Coba perintah baca-saja (read-only) yang aman ini di terminal Anda untuk menjelajahi tata letak sistem file pada Debian 13 atau Ubuntu 24.04.

### 1. Melihat Daftar Direktori Root Tingkat Atas

```bash
ls /
```

Output yang diharapkan:

```text
bin  boot  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
```

### 2. Memeriksa Direktori Saat Ini dan Path Home Anda

```bash
pwd
echo "$HOME"
```

Output yang diharapkan:

```text
/home/student
/home/student
```

### 3. Membandingkan Path Absolut dan Relatif

Periksa file konfigurasi menggunakan path absolut, lalu periksa `/var/log`:

```bash
ls -ld /etc /var/log /tmp
```

Output yang diharapkan:

```text
drwxr-xr-x 95 root root 4096 Dec 10 12:20 /etc
drwxr-xr-x  8 root root 4096 Dec 10 12:15 /var/log
drwxrwxrwt 12 root root 4096 Dec 10 12:35 /tmp
```

Perhatikan huruf `t` di bagian akhir izin `/tmp`—itu adalah sticky bit, yang memungkinkan semua pengguna membuat file sementara di sana sekaligus mencegah mereka menghapus file milik pengguna lain.

### 4. Melihat Pohon Direktori Kecil dengan Aman

Jika Anda menginstal `tree` pada pelajaran sebelumnya, tampilkan dua tingkat di bawah `/home`:

```bash
tree -L 2 /home
```

Output yang diharapkan:

```text
/home
└── student
    ├── Desktop
    ├── Documents
    └── Downloads

4 directories, 0 files
```

## Uji Pemahaman

1. Apa perbedaan antara `/` dan `/home/student`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `/` adalah direktori root di puncak tertinggi seluruh sistem file Linux, sedangkan `/home/student` adalah direktori home pribadi milik pengguna `student`.
   </details>

2. Di mana file konfigurasi tingkat sistem disimpan di Linux?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Di dalam `/etc`.
   </details>

3. Apakah `Documents/report.txt` merupakan path absolut atau path relatif?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Path relatif karena tidak dimulai dengan `/`.
   </details>

4. Apa yang diwakili oleh `..` dalam sebuah path Linux?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Direktori induk (satu tingkat di atas direktori kerja saat ini).
   </details>

## Bacaan Lanjutan

- [Linux man-pages — `hier(7)` Deskripsi Hierarki Sistem File](https://man7.org/linux/man-pages/man7/hier.7.html)
- [Ringkasan Filesystem Hierarchy Standard (FHS)](https://refspecs.linuxfoundation.org/fhs.shtml)
- [The Debian Administrator's Handbook — Tata Letak Sistem File](https://debian-handbook.info/)
- [Berikutnya: Penggunaan Terminal Dasar](/id/linux/04-basic-terminal-usage/)
