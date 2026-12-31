---
title: "Perintah-Perintah Esensial"
linkTitle: "05. Perintah Esensial"
weight: 50
description: "Latih perintah inti Linux sehari-hari untuk menavigasi direktori, mengelola file secara aman, memeriksa teks, mencari dengan grep dan find, serta mengedit file menggunakan nano."
level: "Beginner"
tags:
  - linux
  - beginner
  - commands
  - files
  - nano
  - grep
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Cara menavigasi direktori dengan `pwd`, `ls -la`, dan `cd`.
- Cara membuat, menyalin, memindahkan, mengganti nama, dan menghapus file serta folder secara aman dengan `mkdir`, `touch`, `cp`, `mv`, dan `rm`.
- Cara membaca dan memeriksa file teks dengan `cat`, `less`, `head`, dan `tail`.
- Cara mencari teks dengan `grep`, menemukan lokasi file dengan `find`, serta mengedit file secara rapi di `nano`.

### Mengapa Hal Ini Penting

Hanya 15 perintah sehari-hari saja sudah menangani sekitar 90% pekerjaan rutin di Linux. Menguasainya di dalam folder latihan yang aman akan membangun memori otot yang kuat sehingga Anda dapat membaca file konfigurasi, menata proyek, dan memecahkan masalah log dengan percaya diri.

### Prasyarat

- Telah menyelesaikan [04. Penggunaan Terminal Dasar](/id/linux/04-basic-terminal-usage/).
- Akses ke terminal Debian atau Ubuntu sebagai pengguna biasa.

## Konsep Dasar

Linux mengikuti filosofi desain yang sederhana: perintah-perintah kecil dan terfokus yang masing-masing mengerjakan satu tugas dengan baik. Anda tidak perlu menghafal ratusan opsi—memahami fungsi inti setiap perintah dan memeriksa `--help` saat diperlukan sudah cukup untuk tugas sehari-hari.

Satu kebiasaan keselamatan penting yang wajib dipelajari sekarang: **terminal tidak memiliki Recycle Bin atau Trash**. Saat Anda menghapus file dengan `rm`, file tersebut langsung terhapus seketika. Selalu periksa ulang folder Anda saat ini (`pwd`) dan path target sebelum menghapus apa pun, serta hindari menggabungkan flag rekursif dan paksa (`-r` dan `-f`) secara sembarangan.

## Konsep Inti

### Referensi Cepat Perintah Sehari-hari

| Kategori | Perintah | Penggunaan Umum | Fungsinya |
| :--- | :--- | :--- | :--- |
| **Navigasi** | `pwd` | `pwd` | Mencetak direktori kerja Anda saat ini |
| **Navigasi** | `ls` | `ls -la` | Menampilkan semua file (termasuk file tersembunyi berawalan `.`) secara rinci |
| **Navigasi** | `cd` | `cd ~/practice` | Berpindah ke direktori yang ditentukan |
| **Kelola** | `mkdir` | `mkdir -p a/b` | Membuat direktori (beserta folder induknya dengan `-p`) |
| **Kelola** | `touch` | `touch note.txt` | Membuat file kosong (atau memperbarui stempel waktunya) |
| **Kelola** | `cp` | `cp a.txt b.txt` | Menyalin file (gunakan `cp -r` untuk direktori) |
| **Kelola** | `mv` | `mv old.txt new.txt` | Memindahkan atau mengganti nama file atau direktori |
| **Kelola** | `rm` | `rm -i old.txt` | Menghapus file (`-i` meminta konfirmasi; `-r` untuk folder) |
| **Periksa** | `cat` | `cat note.txt` | Mencetak seluruh isi file pendek ke layar |
| **Periksa** | `less` | `less /etc/services` | Melihat file panjang satu halaman per waktu (`q` untuk keluar) |
| **Periksa** | `head` / `tail` | `head -n 5 file` / `tail -n 5 file` | Menampilkan N baris pertama atau terakhir dari sebuah file |
| **Cari** | `grep` | `grep -i "word" file` | Mencari teks yang cocok di dalam file (`-i` mengabaikan huruf besar/kecil) |
| **Cari** | `find` | `find . -name "*.txt"` | Mencari file berdasarkan nama di bawah suatu direktori |
| **Edit** | `nano` | `nano note.txt` | Membuka editor teks terminal yang ramah pemula |

### Pengingat Penghapusan Aman

> **Peringatan Keselamatan:** Perlakukan `rm` dengan hati-hati—terutama penghapusan rekursif (`rm -r`) dan penghapusan paksa (`rm -f`). Jangan pernah menjalankan `rm` dengan wildcard (`*`) atau dengan `sudo` kecuali Anda telah memeriksa path pastinya terlebih dahulu. Bagi pemula, penggunaan `rm -i` (mode interaktif) menambahkan konfirmasi yang membantu sebelum setiap penghapusan.

## Contoh Praktis

Buat direktori latihan terisolasi di dalam folder home Anda agar setiap contoh 100% aman.

### 1. Navigasi dan Membuat Ruang Kerja Latihan

```bash
mkdir -p ~/linux-practice/notes
cd ~/linux-practice
pwd
```

Output yang diharapkan:

```text
/home/student/linux-practice
```

### 2. Membuat, Menyalin, Memindahkan, dan Melihat Daftar File

```bash
touch notes/todo.txt
printf "Learn pwd and ls\nPractice grep and find\nEdit files with nano\nReview permissions\n" > notes/todo.txt
cp notes/todo.txt notes/todo-backup.txt
mv notes/todo-backup.txt notes/archive.txt
ls -la notes
```

Output yang diharapkan:

```text
total 16
drwxr-xr-x 2 student student 4096 Dec 10 12:40 .
drwxr-xr-x 3 student student 4096 Dec 10 12:40 ..
-rw-r--r-- 1 student student   81 Dec 10 12:40 archive.txt
-rw-r--r-- 1 student student   81 Dec 10 12:40 todo.txt
```

### 3. Membaca File dengan `cat`, `head`, `tail`, dan `less`

```bash
cat notes/todo.txt
head -n 2 notes/todo.txt
tail -n 1 notes/todo.txt
```

Output yang diharapkan:

```text
Learn pwd and ls
Practice grep and find
Edit files with nano
Review permissions
Learn pwd and ls
Practice grep and find
Review permissions
```

Untuk file sistem yang lebih panjang, gunakan `less` alih-alih `cat` agar teks tidak membanjiri terminal Anda:

```bash
less /etc/os-release
```

*(Tekan `q` untuk kembali ke prompt shell.)*

### 4. Mencari Teks dengan `grep` dan Menemukan File dengan `find`

Cari di dalam `notes/todo.txt` baris yang mengandung kata `grep` (tidak peka huruf besar-kecil, menampilkan nomor baris dengan `-n`):

```bash
grep -in "grep" notes/todo.txt
```

Output yang diharapkan:

```text
2:Practice grep and find
```

Temukan semua file `.txt` di dalam direktori `~/linux-practice` Anda:

```bash
find ~/linux-practice -type f -name "*.txt"
```

Output yang diharapkan:

```text
/home/student/linux-practice/notes/todo.txt
/home/student/linux-practice/notes/archive.txt
```

### 5. Mengedit File dengan `nano`

Buka sebuah file di `nano`:

```bash
nano notes/todo.txt
```

Di dalam `nano`, perhatikan bilah pintasan di bagian bawah (`^` berarti tombol `Ctrl`):

- **`Ctrl+O`**, lalu **`Enter`** — Menyimpan (Write Out) file.
- **`Ctrl+X`** — Keluar dari `nano`.

### 6. Menghapus File Latihan dengan Aman

Gunakan `-i` agar Linux bertanya sebelum menghapus:

```bash
rm -i notes/archive.txt
```

Output yang diharapkan:

```text
rm: remove regular file 'notes/archive.txt'? y
```

## Uji Pemahaman

1. Apa yang ditampilkan oleh `ls -la` yang tidak ditampilkan oleh `ls` biasa?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `-l` menampilkan kolom terperinci (izin akses, pemilik, ukuran, tanggal modifikasi), dan `-a` menyertakan file tersembunyi yang namanya diawali dengan titik (`.`).
   </details>

2. Apa perbedaan antara `grep` dan `find`?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `grep` mencari teks yang cocok di dalam isi file, sedangkan `find` menelusuri direktori untuk menemukan file dan folder berdasarkan atribut seperti nama atau tipe.
   </details>

3. Mengapa pemula sebaiknya menggunakan `less` daripada `cat` untuk file berukuran besar?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `cat` mencetak seluruh isi file ke layar sekaligus, sedangkan `less` menampilkannya satu halaman per waktu dengan dukungan gulir dan pencarian.
   </details>

4. Di `nano`, dua pintasan mana yang digunakan untuk menyimpan file dan keluar dari editor?
   <details>
   <summary>Tampilkan Jawaban</summary>
   `Ctrl+O` (lalu `Enter`) menyimpan file, dan `Ctrl+X` keluar dari `nano`.
   </details>

## Bacaan Lanjutan

- [Manual GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html)
- [Linux man-pages — `grep(1)`](https://man7.org/linux/man-pages/man1/grep.1.html)
- [Linux man-pages — `find(1)`](https://man7.org/linux/man-pages/man1/find.1.html)
- [Dokumentasi GNU nano](https://www.nano-editor.org/docs.php)
- [Berikutnya: Pengguna dan Izin Akses](/id/linux/06-users-and-permissions/)
