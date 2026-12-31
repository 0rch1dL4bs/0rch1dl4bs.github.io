---
title: "Instalasi dan Pengaturan Dasar Sistem"
linkTitle: "02. Instalasi & Pengaturan"
weight: 20
description: "Pelajari cara menginstal Debian atau Ubuntu secara aman di dalam virtual machine VirtualBox dan menyelesaikan daftar periksa pasca-instalasi yang rapi mencakup pembaruan, hostname, sinkronisasi waktu, dan akses pengguna non-root."
level: "Beginner"
tags:
  - linux
  - beginner
  - installation
  - virtualbox
  - setup
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Cara menginstal Debian 13 atau Ubuntu 24.04 LTS dengan aman di dalam virtual machine **VirtualBox** tanpa berisiko mengganggu sistem operasi utama Anda.
- Pengaturan perangkat keras awal yang direkomendasikan untuk VM latihan Linux.
- Pemeriksaan penting pasca-instalasi: membuat dan menggunakan akun non-root, memperbarui paket perangkat lunak, mengatur hostname yang rapi dengan `hostnamectl`, serta memeriksa sinkronisasi waktu dengan `timedatectl`.

### Mengapa Hal Ini Penting

Berlatih di dalam virtual machine memberi Anda lingkungan sandbox yang aman sehingga kesalahan tidak berdampak sama sekali pada file pribadi Anda. Membangun kebiasaan pengaturan yang bersih sejak hari pertama—menggunakan akun pengguna biasa alih-alih `root`, menjaga paket tetap mutakhir, dan memverifikasi waktu sistem—akan mencegah berbagai masalah di setiap modul berikutnya.

### Prasyarat

- Telah menyelesaikan [01. Pengenalan Linux dan Distribusi](/id/linux/01-linux-introduction-and-distributions/).
- Komputer host dengan RAM minimal 8 GB dan ruang disk kosong 25 GB untuk menjalankan virtual machine.

## Konsep Dasar

Sebuah **virtual machine (VM)** menjalankan sistem operasi tamu (guest OS) secara utuh di dalam jendela pada komputer Windows, macOS, atau Linux Anda yang sudah ada. Hypervisor gratis seperti **Oracle VirtualBox** memungkinkan Anda mengalokasikan sebagian CPU, memori, dan disk untuk Linux, mengambil **snapshot** sebelum bereksperimen, serta mengembalikan sistem dalam hitungan detik jika terjadi kerusakan.

Untuk menginstal Linux di VM, Anda mengunduh **image ISO** resmi (cakram instalasi digital) langsung dari situs web distribusi—seperti `debian.org` atau `ubuntu.com`—lalu melampirkannya sebagai drive optik virtual pada VM.

## Konsep Inti

### Alur Kerja Penyiapan VM VirtualBox yang Aman

```mermaid
flowchart LR
    A["Unduh ISO Resmi"] --> B["Buat VM di VirtualBox"]
    B --> C["Jalankan Installer Terpandu"]
    C --> D["Ambil Snapshot Bersih"]
    D --> E["Daftar Periksa Pasca-Instalasi"]
```

### Pengaturan Awal VM yang Direkomendasikan

| Pengaturan | Minimum untuk CLI / Server | Nyaman untuk Desktop | Catatan |
| :--- | :--- | :--- | :--- |
| **RAM** | 2 GB (2048 MB) | 4 GB (4096 MB) | Sisakan minimal setengah RAM fisik untuk OS host |
| **Core CPU** | 2 vCPU | 2–4 vCPU | Menjaga proses pembaruan dan instalasi paket tetap responsif |
| **Disk Virtual** | 20 GB (dinamis) | 25–30 GB (dinamis) | Alokasi dinamis hanya memakai ruang sesuai pertumbuhan file |
| **Mode Jaringan** | NAT (default) | NAT (default) | Langsung menyediakan akses internet keluar yang aman |

### Pilihan Installer yang Menjaga Proses Tetap Sederhana

- **Partisi Disk:** Di dalam VM khusus, pilih **Guided — use entire disk**. Karena disk virtual terisolasi di dalam satu file pada komputer host Anda, pilihan ini tidak akan menyentuh drive komputer utama Anda.
- **Akun Pengguna:** Buat **pengguna non-root** biasa (misalnya `student`) dengan kata sandi yang kuat. Di Ubuntu, pengguna ini otomatis mendapatkan hak `sudo`. Di Debian, biarkan kata sandi root kosong selama instalasi jika Anda ingin installer mengonfigurasi `sudo` untuk pengguna biasa Anda secara otomatis.
- **Sinkronisasi Waktu:** Sistem Debian dan Ubuntu modern sudah menyertakan satu layanan sinkronisasi waktu bawaan (seperti `systemd-timesyncd`). Tetap gunakan layanan bawaan tersebut—jangan pernah menginstal dua daemon NTP yang saling bersaing (misalnya `systemd-timesyncd` dan `chrony`) secara bersamaan, karena keduanya akan saling berkonflik.

## Contoh Praktis

Setelah login pertama kali ke VM Debian 13 atau Ubuntu 24.04 baru Anda, buka terminal dan jalankan daftar periksa pasca-instalasi lima langkah ini.

### 1. Pastikan Anda Login sebagai Pengguna Non-Root

```bash
whoami
```

Output yang diharapkan:

```text
student
```

Bekerja sebagai pengguna standar melindungi sistem dari perubahan yang tidak disengaja; Anda hanya akan menaikkan hak akses dengan `sudo` saat diperlukan.

### 2. Segarkan Daftar Paket dan Instal Pembaruan

Selalu perbarui instalasi baru agar Anda memulai dengan perbaikan keamanan terbaru:

```bash
sudo apt update && sudo apt upgrade -y
```

Output yang diharapkan (ringkasan):

```text
Hit:1 http://deb.debian.org/debian trixie InRelease
Hit:2 http://security.debian.org/debian-security trixie-security InRelease
Reading package lists... Done
Building dependency tree... Done
All packages are up to date.
```

### 3. Periksa dan Atur Hostname Sistem

Lihat identitas sistem Anda saat ini dengan `hostnamectl`:

```bash
hostnamectl
```

Output yang diharapkan:

```text
 Static hostname: debian-lab
       Icon name: computer-vm
         Chassis: vm
Operating System: Debian GNU/Linux 13 (trixie)
          Kernel: Linux 6.12.22-amd64
    Architecture: x86-64
```

Untuk menetapkan hostname huruf kecil yang jelas (hanya huruf, angka, dan tanda hubung):

```bash
sudo hostnamectl set-hostname linux-lab-01
```

### 4. Verifikasi Tanggal, Zona Waktu, dan Sinkronisasi Jam

Waktu yang akurat sangat penting untuk log sistem, pemeriksaan tanda tangan paket, dan jaringan:

```bash
timedatectl
```

Output yang diharapkan:

```text
               Local time: Thu 2026-12-10 12:30:15 UTC
           Universal time: Thu 2026-12-10 12:30:15 UTC
                 RTC time: Thu 2026-12-10 12:30:15
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

Untuk mengubah zona waktu Anda, lihat daftar zona yang valid atau atur langsung:

```bash
sudo timedatectl set-timezone Asia/Jakarta
```

### 5. Instal Utilitas Awal yang Berguna (Opsional)

Anda dapat menginstal beberapa alat modern sehari-hari tanpa membebani sistem:

```bash
sudo apt install -y curl nano tree
```

Hindari bundel lawas seperti `net-tools`—Linux modern sudah dilengkapi `ip` dan `ss` secara bawaan (dibahas di [08. Jaringan Dasar](/id/linux/08-basic-networking/)).

Setelah daftar periksa selesai, matikan VM dengan bersih (`sudo poweroff`) dan ambil **snapshot VirtualBox** bernama `clean-base` agar Anda selalu memiliki titik pemulihan yang bersih.

## Uji Pemahaman

1. Mengapa virtual machine direkomendasikan untuk belajar Linux?
   <details>
   <summary>Tampilkan Jawaban</summary>
   VM mengisolasi Linux dari komputer host Anda sehingga Anda dapat berlatih instalasi dan perintah dengan aman, serta fitur snapshot memungkinkan Anda memulihkan kondisi bersih dalam hitungan detik jika melakukan kesalahan.
   </details>

2. Perintah mana yang menetapkan hostname sistem permanen baru pada sistem Debian dan Ubuntu modern?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `sudo hostnamectl set-hostname <new-hostname>`
   </details>

3. Apa yang dapat Anda verifikasi menggunakan `timedatectl`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Perintah ini menampilkan waktu lokal, waktu UTC, zona waktu yang dikonfigurasi, serta apakah jam sistem telah tersinkronisasi melalui layanan NTP yang aktif.
   </details>

4. Mengapa Anda harus menghindari menginstal `systemd-timesyncd` dan `chrony` secara bersamaan?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Keduanya adalah layanan sinkronisasi waktu yang saling bersaing; menjalankan dua daemon NTP sekaligus menimbulkan konflik layanan.
   </details>

## Bacaan Lanjutan

- [Panduan Instalasi Debian](https://www.debian.org/releases/stable/installmanual)
- [Tutorial Instalasi Desktop Ubuntu](https://ubuntu.com/tutorials/install-ubuntu-desktop)
- [Manual Pengguna VirtualBox](https://www.virtualbox.org/manual/)
- [Berikutnya: Sistem File dan Struktur Direktori](/id/linux/03-filesystem-and-directory-structure/)
