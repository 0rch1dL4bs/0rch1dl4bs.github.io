---
title: "Administrasi Sistem Dasar"
linkTitle: "09. Administrasi Sistem Dasar"
weight: 90
description: "Pantau proses yang berjalan, memori, dan penggunaan disk secara aman, kelola layanan systemd sehari-hari dengan systemctl, serta periksa log sistem menggunakan journalctl dan /var/log/."
level: "Beginner"
tags:
  - linux
  - beginner
  - sysadmin
  - systemctl
  - journalctl
  - monitoring
  - logs
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Cara melihat proses yang sedang berjalan menggunakan `ps aux`, `top`, dan `htop`.
- Cara memeriksa memori yang tersedia (`free -h`), ruang disk (`df -h`), dan perangkat blok yang terpasang (`lsblk` baca-saja).
- Cara memeriksa dan mengendalikan layanan latar belakang dengan `systemctl` (`status`, `start`, `stop`, `restart`, `enable`).
- Cara membaca log layanan terbaru dengan `journalctl -u <service> -n 20` dan memeriksa file log standar di dalam `/var/log/`.

### Mengapa Hal Ini Penting

Bahkan sebagai pemula, Anda akan secara rutin perlu menjawab empat pertanyaan operasional dasar: *Apa yang sedang berjalan saat ini? Apakah saya hampir kehabisan RAM atau ruang disk? Apakah suatu layanan aktif? Mengapa sesuatu gagal?* Perintah dalam modul terakhir ini memberi Anda visibilitas baca-saja yang jelas dan kendali yang aman atas sistem Linux yang sehat.

### Prasyarat

- Telah menyelesaikan [08. Jaringan Dasar](/id/linux/08-basic-networking/).
- VM Debian 13 atau Ubuntu 24.04 dengan akses `sudo`.

## Konsep Dasar

Tiga pilar membentuk administrasi sistem Linux sehari-hari:

1. **Proses & Sumber Daya:** Setiap program yang berjalan adalah sebuah **proses** dengan **PID** (Process ID) unik yang mengonsumsi CPU dan RAM, sedangkan file berada di sistem file yang di-mount pada penyimpanan blok.
2. **Layanan (`systemd`):** Program latar belakang yang mulai otomatis dan terus berjalan—seperti SSH (`ssh`), cron (`cron`), atau sinkronisasi waktu (`systemd-timesyncd`)—disebut **layanan (service)** (atau daemon) dan dikelola secara konsisten oleh `systemd` melalui `systemctl`.
3. **Log (`journald` dan `/var/log/`):** Saat sebuah layanan dimulai, dimuat ulang, atau menemui error, Linux mencatat pesan berstempel waktu ke dalam **jurnal systemd** (dibaca dengan `journalctl`) dan ke file log teks polos di dalam `/var/log/`.

## Konsep Inti

### Daftar Periksa Kesehatan Sistem Sehari-hari

```mermaid
flowchart TD
    CHECK["Pemeriksaan Kesehatan Sistem"] --> PROC["Proses & CPU\nps aux / top / htop"]
    CHECK --> RES["Memori & Disk\nfree -h / df -h / lsblk"]
    CHECK --> SVC["Layanan Latar Belakang\nsystemctl status"]
    CHECK --> LOG["Log & Diagnostik\njournalctl / /var/log/"]
```

### Perintah Inti Administrasi

| Area | Perintah | Yang Ditampilkan atau Dilakukan |
| :--- | :--- | :--- |
| **Proses** | `ps aux` | Mencetak cuplikan seluruh proses yang sedang berjalan beserta PID, CPU%, dan MEM% |
| **Proses** | `top` / `htop` | Pemantau interaktif langsung untuk CPU, memori, dan proses teratas (`q` untuk keluar) |
| **Memori** | `free -h` | Menampilkan total, terpakai, dan RAM/swap tersedia dalam satuan yang mudah dibaca (`Gi`/`Mi`) |
| **Ruang Disk** | `df -h` | Menampilkan ruang kosong dan terpakai pada sistem file yang di-mount |
| **Perangkat Blok** | `lsblk` | Tampilan pohon baca-saja untuk disk, partisi, ukuran, dan titik mount |
| **Layanan** | `systemctl status <svc>` | Menampilkan apakah layanan aktif, diaktifkan saat boot, serta baris log terbarunya |
| **Layanan** | `sudo systemctl start/stop/restart <svc>` | Memulai, menghentikan, atau memulai ulang layanan saat ini juga |
| **Layanan** | `sudo systemctl enable <svc>` | Mengonfigurasi layanan agar otomatis berjalan saat boot (`disable` menonaktifkannya) |
| **Log** | `journalctl -u <svc> -n 20` | Menampilkan 20 entri jurnal terbaru untuk layanan tertentu |

> **Perbedaan Penting:** `systemctl start` menjalankan layanan **sekarang** (hingga reboot), sedangkan `systemctl enable` memastikannya berjalan **otomatis saat boot berikutnya**. Keduanya adalah kendali yang terpisah.

## Contoh Praktis

Semua perintah pemeriksaan di bawah ini sepenuhnya aman dan bersifat baca-saja pada Debian 13 maupun Ubuntu 24.04.

### 1. Memeriksa Proses yang Berjalan

Lihat beberapa proses pertama yang sedang berjalan dalam bentuk cuplikan:

```bash
ps aux | head -n 6
```

Output yang diharapkan:

```text
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1  0.0  0.3  21540 12480 ?        Ss   12:10   0:01 /sbin/init
student     1104  0.0  0.1   8540  5120 pts/0    Ss   12:20   0:00 -bash
student     1488  0.0  0.1   9200  3840 pts/0    R+   13:05   0:00 ps aux
```

Untuk tampilan langsung (live), jalankan `top` (sudah terinstal bawaan) atau `htop`, lalu tekan **`q`** untuk keluar.

### 2. Memeriksa Memori, Ruang Disk, dan Perangkat Blok

```bash
free -h
df -h -x tmpfs -x devtmpfs
lsblk
```

Output yang diharapkan (`free -h`):

```text
               total        used        free      shared  buff/cache   available
Mem:           3.8Gi       482Mi       2.9Gi        12Mi       510Mi       3.1Gi
Swap:          975Mi          0B       975Mi
```

Perhatikan kolom **`available`**—itulah jumlah realistis RAM yang bebas untuk aplikasi baru (Linux sengaja memanfaatkan RAM luang sebagai cache disk untuk mempercepat pembacaan).

Output yang diharapkan (`df -h` dan `lsblk`):

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        19G  3.2G   15G  18% /
```

```text
NAME   MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
sda      8:0    0   20G  0 disk
├─sda1   8:1    0   19G  0 part /
└─sda2   8:2    0    1G  0 part [SWAP]
```

### 3. Memeriksa dan Mengelola Layanan dengan `systemctl`

Periksa layanan penjadwalan bawaan `cron` (baca-saja):

```bash
systemctl status cron --no-pager
```

Output yang diharapkan:

```text
● cron.service - Regular background program processing daemon
     Loaded: loaded (/usr/lib/systemd/system/cron.service; enabled; preset: enabled)
     Active: active (running) since Thu 2026-12-10 12:10:12 UTC; 58min ago
   Main PID: 540 (cron)
      Tasks: 1 (limit: 4615)
     Memory: 1.4M
```

Latih memulai ulang `cron` secara aman dan pastikan layanan aktif serta diaktifkan saat boot:

```bash
sudo systemctl restart cron
systemctl is-active cron
systemctl is-enabled cron
```

Output yang diharapkan:

```text
active
enabled
```

Anda dapat mengelola layanan apa saja dengan cara yang sama menggunakan `start`, `stop`, `restart`, atau `enable`.

### 4. Membaca Log Layanan dan `/var/log/`

Periksa 20 entri jurnal terbaru untuk `cron`:

```bash
journalctl -u cron -n 20 --no-pager
```

Output yang diharapkan (disingkat):

```text
Dec 10 12:10:12 linux-lab-01 systemd[1]: Started cron.service - Regular background program processing daemon.
Dec 10 13:08:04 linux-lab-01 systemd[1]: Stopped cron.service - Regular background program processing daemon.
Dec 10 13:08:04 linux-lab-01 systemd[1]: Started cron.service - Regular background program processing daemon.
```

Anda juga dapat memeriksa log teks polos di dalam `/var/log/`, seperti riwayat paket APT terbaru:

```bash
tail -n 10 /var/log/apt/history.log
```

Output yang diharapkan (disingkat):

```text
Start-Date: 2026-12-10  12:58:10
Commandline: apt install -y htop
Install: htop:amd64 (3.4.1-1)
End-Date: 2026-12-10  12:58:14
```

## Uji Pemahaman

1. Kolom mana pada `free -h` yang paling tepat menggambarkan berapa banyak RAM yang sebenarnya siap untuk program baru?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Kolom `available`, karena Linux menggunakan memori kosong untuk cache disk yang dapat diklaim kembali (`buff/cache`) dan langsung dibebaskan ketika aplikasi membutuhkan RAM.
   </details>

2. Apa perbedaan antara `sudo systemctl start ssh` dan `sudo systemctl enable ssh`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `start` menjalankan layanan segera untuk sesi saat ini, sedangkan `enable` mengonfigurasi layanan agar berjalan otomatis setiap kali sistem melakukan boot.
   </details>

3. Perintah mana yang menampilkan 20 baris log terakhir untuk layanan bernama `cron`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `journalctl -u cron -n 20`
   </details>

4. Apa yang ditampilkan oleh `df -h` dibandingkan dengan `lsblk`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `df -h` menampilkan penggunaan ruang disk (ukuran, terpakai, tersedia, persentase) pada sistem file yang di-mount, sedangkan `lsblk` menampilkan pohon perangkat blok fisik/virtual, partisi, dan titik mount.
   </details>

## Bacaan Lanjutan

- [Linux man-pages — `systemctl(1)`](https://man7.org/linux/man-pages/man1/systemctl.1.html)
- [Linux man-pages — `journalctl(1)`](https://man7.org/linux/man-pages/man1/journalctl.1.html)
- [The Debian Administrator's Handbook](https://debian-handbook.info/)
- [Kembali ke Ringkasan Dasar-Dasar Linux](/id/linux/)
- [Jalur Berikutnya: Dasar-Dasar Jaringan](/id/networking/)
