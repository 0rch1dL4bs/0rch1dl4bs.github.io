---
title: "Jaringan Dasar"
linkTitle: "08. Jaringan Dasar"
weight: 80
description: "Periksa alamat IP, tabel routing, port listening yang terbuka, resolusi DNS, dan respons HTTP menggunakan perintah jaringan Linux modern seperti ip, ping, ss, dig, getent, dan curl."
level: "Beginner"
tags:
  - linux
  - beginner
  - networking
  - ip
  - ss
  - dns
  - curl
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Cara melihat antarmuka jaringan, alamat IP, dan gateway default menggunakan perintah modern `ip a` dan `ip r`.
- Cara menguji konektivitas jaringan dasar secara aman dengan `ping -c 4`.
- Cara memeriksa soket jaringan yang sedang mendengarkan (listening) dengan `ss -tulpn`.
- Cara memeriksa resolusi DNS dengan `getent hosts` dan `dig`, serta memeriksa header server web dengan `curl -I`.
- Fungsi `/etc/hosts` dan `/etc/resolv.conf` pada sebuah host Linux.

### Mengapa Hal Ini Penting

Hampir setiap mesin Linux berkomunikasi melalui jaringan. Mengetahui cara memeriksa alamat IP, memverifikasi routing, menguji DNS, dan melihat layanan apa saja yang sedang listening memungkinkan Anda mendiagnosis sebagian besar masalah konektivitas sehari-hari dalam hitungan detik—tanpa mengubah konfigurasi jaringan sistem apa pun.

### Prasyarat

- Telah menyelesaikan [07. Manajemen Paket](/id/linux/07-package-management/).
- VM Debian 13 atau Ubuntu 24.04 dengan akses jaringan aktif.

## Konsep Dasar

Untuk berkomunikasi melalui jaringan TCP/IP, sistem Linux Anda membutuhkan empat informasi dasar:

1. **Antarmuka Jaringan & Alamat IP:** Adaptor logis atau fisik (seperti `lo` untuk loopback `127.0.0.1` dan `enp0s3` atau `eth0` untuk Ethernet) yang diberi alamat IP.
2. **Gateway Default (Rute):** Alamat router tujuan pengiriman lalu lintas Linux yang ditujukan ke jaringan lain atau internet.
3. **Resolver DNS:** Layanan yang menerjemahkan nama domain ramah manusia (seperti `example.com`) menjadi alamat IP.
4. **Port & Soket:** Titik akhir bernomor (seperti port `22` untuk SSH atau `443` untuk HTTPS) tempat layanan mendengarkan koneksi masuk.

Distribusi Linux modern sudah dilengkapi paket **`iproute2`** (`ip` dan `ss`) secara bawaan. Tutorial lama terkadang menyebut alat yang sudah pensiun, tetapi mempelajari `ip` dan `ss` secara langsung akan mempersiapkan Anda untuk setiap lingkungan Debian, Ubuntu, dan Linux enterprise modern.

## Konsep Inti

### Alur Pemeriksaan Konektivitas Langkah demi Langkah

```mermaid
flowchart LR
    A["1. Periksa Antarmuka & IP\nip a"] --> B["2. Periksa Rute Default\nip r"]
    B --> C["3. Uji Keterjangkauan\nping -c 4"]
    C --> D["4. Uji Resolusi Nama\ngetent hosts / dig"]
    D --> E["5. Periksa Port Listening & HTTP\nss -tulpn / curl -I"]
```

### Perangkat Jaringan Linux Modern

| Perintah | Tujuan | Flag Utama |
| :--- | :--- | :--- |
| `ip a` | Menampilkan antarmuka jaringan serta alamat IPv4/IPv6 | Singkatan dari `ip addr show` |
| `ip r` | Menampilkan tabel routing kernel dan gateway default | Singkatan dari `ip route show` |
| `ping -c 4 <host>` | Mengirim 4 permintaan ICMP echo untuk menguji keterjangkauan | `-c 4` berhenti otomatis setelah 4 paket |
| `ss -tulpn` | Menampilkan soket TCP/UDP yang listening beserta port numerik | `-t` TCP, `-u` UDP, `-l` listening, `-p` proses, `-n` numerik |
| `getent hosts <name>` | Menyelesaikan hostname menggunakan urutan pencarian lengkap sistem | Memeriksa `/etc/hosts` dan DNS |
| `dig +short <domain>` | Mengkueri DNS secara langsung untuk record (dari `dnsutils` / `bind9-dnsutils`) | `+short` memberikan output ringkas |
| `curl -I <url>` | Mengambil hanya header respons HTTP dari server web | `-I` mengirim permintaan `HEAD` yang ringan |

### Dua File Resolusi Nama Penting (Baca-Saja)

- **`/etc/hosts`:** Tabel teks polos lokal yang memetakan alamat IP tertentu ke hostname sebelum (atau berdampingan dengan) DNS—misalnya `127.0.0.1 localhost` atau entri lab internal seperti `192.0.2.10 app.lab.internal`.
- **`/etc/resolv.conf`:** Mencantumkan alamat IP `nameserver` DNS yang dikueri oleh sistem Anda. Pada sistem Debian dan Ubuntu modern, file ini sering dikelola otomatis oleh DHCP atau `systemd-resolved`, jadi perlakukan sebagai baca-saja untuk pemeriksaan alih-alih mengeditnya secara manual.

## Contoh Praktis

Jalankan perintah baca-saja (read-only) yang aman ini di VM Debian 13 atau Ubuntu 24.04 Anda.

### 1. Memeriksa Alamat IP dan Tabel Routing

```bash
ip -br a
ip r
```

Output yang diharapkan (`ip -br a` menampilkan tabel ringkas yang rapi):

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp0s3           UP             10.0.2.15/24 fe80::a00:27ff:fe12:3456/64
```

Output yang diharapkan (`ip r`):

```text
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100
10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 metric 100
```

Di sini, `enp0s3` berstatus `UP` dengan IP `10.0.2.15/24`, dan gateway default-nya adalah `10.0.2.2`.

### 2. Menguji Konektivitas dengan `ping`

Selalu sertakan `-c 4` di Linux (tidak seperti Windows, `ping` Linux berjalan terus sampai Anda menekan `Ctrl+C`):

```bash
ping -c 4 1.1.1.1
```

Output yang diharapkan:

```text
PING 1.1.1.1 (1.1.1.1) 56(84) bytes of data.
64 bytes from 1.1.1.1: icmp_seq=1 ttl=56 time=12.4 ms
64 bytes from 1.1.1.1: icmp_seq=2 ttl=56 time=11.9 ms
64 bytes from 1.1.1.1: icmp_seq=3 ttl=56 time=12.1 ms
64 bytes from 1.1.1.1: icmp_seq=4 ttl=56 time=12.3 ms

--- 1.1.1.1 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3004ms
```

### 3. Memeriksa Resolusi DNS dan File Nama

```bash
getent hosts example.com
cat /etc/hosts
cat /etc/resolv.conf
```

Output yang diharapkan (`getent hosts example.com`):

```text
93.184.215.14   example.com
```

Jika `bind9-dnsutils` terinstal (`sudo apt install -y bind9-dnsutils`), Anda juga dapat mengkueri record DNS secara langsung dengan `dig`:

```bash
dig +short example.com A
```

Output yang diharapkan:

```text
93.184.215.14
```

### 4. Memeriksa Port Listening dan Menguji Endpoint HTTP

Gunakan `sudo ss -tulpn` agar `ss` dapat menampilkan nama proses pemilik untuk layanan sistem:

```bash
sudo ss -tulpn
```

Output yang diharapkan:

```text
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:Port Process
tcp   LISTEN 0      128          0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=612,fd=3))
tcp   LISTEN 0      128             [::]:22           [::]:*    users:(("sshd",pid=612,fd=4))
```

Terakhir, verifikasi konektivitas web keluar dengan membaca hanya header HTTP dari `https://example.com`:

```bash
curl -I https://example.com
```

Output yang diharapkan (baris-baris pertama):

```text
HTTP/2 200
content-type: text/html
etag: "84238dfc8092e5d9c0dac8ef93371a07:1736799080.121134"
```

## Uji Pemahaman

1. Perintah modern mana yang menampilkan gateway default dan tabel routing sistem Anda?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `ip r` (singkatan dari `ip route show`).
   </details>

2. Mengapa Anda sebaiknya menyertakan `-c 4` saat menjalankan `ping` di Linux?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Secara bawaan, `ping` di Linux berjalan terus tanpa henti sampai dihentikan dengan `Ctrl+C`. Menambahkan `-c 4` mengirim tepat 4 paket lalu keluar beserta ringkasannya.
   </details>

3. Apa yang ditampilkan oleh `sudo ss -tulpn`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Semua soket TCP (`-t`) dan UDP (`-u`) yang sedang listening (`-l`) beserta detail proses pemilik (`-p`) dan nomor port numerik (`-n`).
   </details>

4. Apa tujuan dari `/etc/hosts`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   File statis lokal yang memetakan alamat IP ke hostname di mesin tersebut, seperti `127.0.0.1 localhost`.
   </details>

## Bacaan Lanjutan

- [Linux man-pages — `ip(8)`](https://man7.org/linux/man-pages/man8/ip.8.html)
- [Linux man-pages — `ss(8)`](https://man7.org/linux/man-pages/man8/ss.8.html)
- [Jalur Networking OrchidLabs](/id/networking/) — Siap mendalami TCP/IP, subnetting, dan DNS setelah menuntaskan Dasar-Dasar Linux
- [Berikutnya: Administrasi Sistem Dasar](/id/linux/09-basic-system-administration/)
