---
title: "Dasar-Dasar Linux"
linkTitle: "Linux"
weight: 10
description: "Jalur terstruktur dan ramah pemula yang membahas distribusi Linux, penyiapan VM yang aman, sistem file, dasar-dasar terminal, perintah esensial, izin akses, paket APT, jaringan dasar, serta administrasi sistem sehari-hari."
level: "Beginner"
tags:
  - linux
  - beginner
  - debian
  - ubuntu
  - cli
---

Selamat datang di jalur **Dasar-Dasar Linux** di OrchidLabs. Linux menggerakkan sebagian besar server web, platform cloud, container, dan perangkat jaringan di dunia—sekaligus menjadi salah satu lingkungan terbaik untuk mempelajari cara kerja sistem operasi yang sesungguhnya.

Jalur ini dirancang khusus untuk **pemula**. Setiap pelajaran menggunakan perintah praktik yang aman dan telah diuji pada **Debian 13 (Trixie)** dan **Ubuntu 24.04 LTS**, bergerak selangkah demi selangkah mulai dari memahami apa itu Linux hingga menavigasi terminal dengan percaya diri dan mengelola tugas sistem sehari-hari.

## Untuk Siapa Jalur Ini

- Pelajar dan pendatang baru dengan sedikit atau tanpa pengalaman Linux sebelumnya.
- Pembelajar TI, jaringan, dan keamanan siber yang membutuhkan fondasi baris perintah yang kokoh.
- Pengguna Windows atau macOS yang menyiapkan virtual machine Linux pertama mereka untuk berlatih.

## Peta Jalan Pembelajaran

Pelajari sembilan pelajaran berikut secara berurutan—setiap modul dibangun secara alami di atas modul sebelumnya.

| # | Pelajaran | Topik Utama | Tingkat |
| :-: | :--- | :--- | :---: |
| 01 | [Pengenalan Linux dan Distribusi](/id/linux/01-linux-introduction-and-distributions/) | Apa itu Linux, model open-source, Ubuntu, Debian, Fedora, Linux Mint | Pemula |
| 02 | [Instalasi dan Pengaturan Dasar Sistem](/id/linux/02-installation-and-basic-setup/) | Penyiapan VM VirtualBox, pengguna non-root, pembaruan awal, `hostnamectl`, `timedatectl` | Pemula |
| 03 | [Sistem File dan Struktur Direktori](/id/linux/03-filesystem-and-directory-structure/) | Tata letak FHS (`/`, `/home`, `/etc`, `/var`, `/usr`, `/tmp`), path absolut vs. relatif | Pemula |
| 04 | [Penggunaan Terminal Dasar](/id/linux/04-basic-terminal-usage/) | Prompt shell, sintaks perintah, tab completion, riwayat, `man`, pipe, redirect | Pemula |
| 05 | [Perintah-Perintah Esensial](/id/linux/05-essential-commands/) | Navigasi, operasi file, melihat teks, mencari dengan `grep` dan `find`, `nano` | Pemula |
| 06 | [Pengguna dan Izin Akses](/id/linux/06-users-and-permissions/) | Pengguna standar vs. `root`, `sudo`, izin `rwx`, `chmod`, `chown`, pembuatan pengguna | Pemula |
| 07 | [Manajemen Paket](/id/linux/07-package-management/) | Alur kerja APT Debian/Ubuntu (`update`, `upgrade`, `search`, `install`, `remove`, `dpkg`) | Pemula |
| 08 | [Jaringan Dasar](/id/linux/08-basic-networking/) | Perintah modern `ip`, `ping`, `ss`, `dig`, `getent`, `curl`, `/etc/hosts`, `/etc/resolv.conf` | Pemula |
| 09 | [Administrasi Sistem Dasar](/id/linux/09-basic-system-administration/) | Proses, pemeriksaan memori dan disk, layanan `systemctl`, `journalctl`, `/var/log/` | Pemula |

## Lingkungan Latihan yang Direkomendasikan

Anda tidak perlu mengganti sistem operasi utama Anda untuk belajar Linux. Cara paling aman untuk mengikuti jalur ini adalah di dalam virtual machine **VirtualBox** gratis yang menjalankan **Debian 13** atau **Ubuntu 24.04 LTS**. Anda dapat mengambil snapshot sebelum mencoba hal baru dan meresetnya kapan saja.

Siap memulai? Mulailah dengan [01. Pengenalan Linux dan Distribusi](/id/linux/01-linux-introduction-and-distributions/). Setelah menuntaskan seluruh sembilan modul, lanjutkan mengasah keterampilan Anda di [Dasar-Dasar Jaringan](/id/networking/).
