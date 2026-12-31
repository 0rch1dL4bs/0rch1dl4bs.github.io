---
title: "Penggunaan Terminal Dasar"
linkTitle: "04. Penggunaan Terminal Dasar"
weight: 40
description: "Mulai terbiasa dengan terminal Linux: baca prompt shell, pahami sintaks perintah, gunakan tab completion dan riwayat perintah, baca bantuan bawaan serta halaman man, dan gabungkan perintah dengan pipe serta redirect."
level: "Beginner"
tags:
  - linux
  - beginner
  - terminal
  - bash
  - cli
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Cara membaca **prompt shell** bawaan Bash (`user@host:~$`).
- Anatomi standar sebuah perintah Linux: `command [options] [arguments]`.
- Kebiasaan terminal yang menghemat waktu: **Tab completion**, **riwayat perintah (history)**, `Ctrl+C`, dan `Ctrl+L`.
- Cara mendapatkan bantuan instan bawaan menggunakan `--help` dan halaman `man`.
- Cara mengirim output ke file dengan redirect (`>`, `>>`) dan merangkai perintah bersama menggunakan pipe (`|`).

### Mengapa Hal Ini Penting

Menu grafis berubah-ubah di setiap distribusi dan lingkungan desktop, dan banyak server Linux bahkan tidak memiliki desktop sama sekali. Terminal—yang ditenagai oleh sebuah **shell** seperti **Bash**—memberi Anda satu cara yang cepat, andal, dan dapat diulang untuk mengendalikan mesin Linux mana pun.

### Prasyarat

- Telah menyelesaikan [03. Sistem File dan Struktur Direktori](/id/linux/03-filesystem-and-directory-structure/).
- Jendela terminal Linux terbuka di VM Debian atau Ubuntu Anda.

## Konsep Dasar

Saat Anda membuka aplikasi terminal, aplikasi tersebut menjalankan sebuah **shell**—program yang membaca perintah yang Anda ketik, menjalankannya, dan mencetak hasilnya kembali ke layar. Di Debian dan Ubuntu, shell interaktif bawaannya adalah **Bash** (Bourne Again Shell).

Perhatikan baik-baik prompt yang umum muncul:

```text
student@linux-lab-01:~$
```

Setiap bagiannya memberi informasi yang berguna:

- `student` — nama pengguna (username) Anda yang sedang login.
- `linux-lab-01` — hostname mesin tersebut.
- `~` — direktori kerja Anda saat ini (`~` berarti `/home/student`).
- `$` — menandakan shell pengguna biasa (prompt `#` menandakan superuser `root`).

## Konsep Inti

### Anatomi Sebuah Perintah

Hampir setiap perintah Linux mengikuti pola sederhana yang sama:

```text
command  [options]  [arguments]
   │         │           │
   ls       -la       /home/student
```

- **Command (Perintah):** Program yang ingin Anda jalankan (misalnya `ls`).
- **Options (Opsi / flag):** Mengubah perilaku perintah. Opsi pendek memakai satu tanda hubung (`-l`, `-a`, atau digabung menjadi `-la`); opsi panjang memakai dua tanda hubung (`--all`, `--human-readable`).
- **Arguments (Argumen):** Target yang dikenai perintah, seperti nama file atau direktori.

### Pintasan Keyboard dan Fitur Produktivitas

| Pintasan / Fitur | Fungsinya | Kapan Digunakan |
| :--- | :--- | :--- |
| **`Tab`** | Melengkapi nama perintah dan path file secara otomatis | Setiap kali mengetik path panjang (tekan dua kali untuk melihat semua kecocokan) |
| **Panah `Up` / `Down`** | Menelusuri perintah yang sebelumnya diketik | Menjalankan ulang atau sedikit menyunting perintah terbaru |
| **`history`** | Menampilkan daftar riwayat perintah terbaru Anda | Mencari perintah yang pernah Anda jalankan sebelumnya |
| **`Ctrl+C`** | Langsung membatalkan/menghentikan perintah yang sedang berjalan | Menghentikan perintah yang macet atau terus mencetak output tanpa henti |
| **`Ctrl+L`** | Membersihkan layar terminal (sama seperti mengetik `clear`) | Merapikan ruang kerja tanpa menghapus riwayat |

### Redirect (`>`, `>>`) dan Pipe (`|`)

Setiap perintah memiliki input standar, output standar (teks normal), dan error standar. Anda dapat mengarahkan output standar dengan mudah:

```mermaid
flowchart LR
    CMD1["Output Perintah"] -->|">"| OVER["Timpa File"]
    CMD1 -->|">>"| APP["Tambahkan ke File"]
    CMD1 -->|"|"| CMD2["Input Perintah Berikutnya"]
```

- **`>` (redirect timpa/overwrite):** Menyimpan output perintah ke dalam file, membuatnya jika belum ada—atau **mengganti** seluruh isinya jika sudah ada.
- **`>>` (redirect tambah/append):** Menambahkan output perintah ke **bagian akhir** file tanpa menghapus baris yang sudah ada.
- **`|` (pipe):** Mengalirkan output dari perintah di sisi kiri langsung sebagai input ke perintah di sisi kanan.

## Contoh Praktis

Jalankan contoh aman ini di dalam direktori home Anda untuk melatih alur kerja terminal.

### 1. Meminta Bantuan dari Perintah (`--help` dan `man`)

Sebagian besar perintah mencetak ringkasan singkat dengan `--help`:

```bash
ls --help | head -n 5
```

Output yang diharapkan:

```text
Usage: ls [OPTION]... [FILE]...
List information about the FILEs (the current directory by default).
Sort entries alphabetically if none of -cftuvSUX nor --sort is specified.

Mandatory arguments to long options are mandatory for short options too.
```

Untuk halaman manual lengkap, gunakan `man`:

```bash
man ls
```

Di dalam `man`, gunakan tombol panah atau `Space` untuk menggulir, tekan `/` diikuti sebuah kata untuk mencari, dan tekan **`q`** untuk keluar kembali ke prompt.

### 2. Mengarahkan Output ke File (`>` dan `>>`)

Buat file kecil di `/tmp` lalu tambahkan baris kedua:

```bash
echo "First line of notes" > /tmp/terminal-demo.txt
echo "Second line of notes" >> /tmp/terminal-demo.txt
cat /tmp/terminal-demo.txt
```

Output yang diharapkan:

```text
First line of notes
Second line of notes
```

### 3. Menggabungkan Perintah dengan Pipe (`|`)

Hitung berapa banyak entri yang ada di dalam `/etc` dengan mengalirkan output `ls` ke `wc -l` (penghitung kata/baris):

```bash
ls /etc | wc -l
```

Output yang diharapkan (angka pastinya berbeda tergantung paket yang terinstal):

```text
142
```

### 4. Memeriksa Riwayat Perintah Terbaru

Tampilkan 5 perintah terakhir yang Anda masukkan:

```bash
history | tail -n 5
```

Output yang diharapkan:

```text
   12  echo "First line of notes" > /tmp/terminal-demo.txt
   13  echo "Second line of notes" >> /tmp/terminal-demo.txt
   14  cat /tmp/terminal-demo.txt
   15  ls /etc | wc -l
   16  history | tail -n 5
```

Bersihkan file demo Anda setelah selesai:

```bash
rm /tmp/terminal-demo.txt
```

## Uji Pemahaman

1. Apa arti simbol `$` di bagian akhir `student@linux-lab-01:~$`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Simbol tersebut menandakan Anda menjalankan shell sebagai pengguna standar (non-root). Prompt `#` menandakan superuser `root`.
   </details>

2. Apa perbedaan antara `>` dan `>>`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `>` menimpa file target dengan output baru, sedangkan `>>` menambahkan output baru ke bagian akhir file tanpa menghapus isi yang sudah ada.
   </details>

3. Pintasan keyboard mana yang membatalkan perintah yang sedang berjalan di terminal?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `Ctrl+C` mengirim sinyal interupsi untuk menghentikan perintah foreground yang aktif.
   </details>

4. Bagaimana cara keluar dari halaman manual yang dibuka dengan `man`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   Tekan tombol `q`.
   </details>

## Bacaan Lanjutan

- [Linux man-pages — Manual `bash(1)`](https://man7.org/linux/man-pages/man1/bash.1.html)
- [Linux man-pages — Manual `man(1)`](https://man7.org/linux/man-pages/man1/man.1.html)
- [Tutorial Ubuntu — Baris Perintah Linux untuk Pemula](https://ubuntu.com/tutorials/command-line-for-beginners)
- [Berikutnya: Perintah-Perintah Esensial](/id/linux/05-essential-commands/)
