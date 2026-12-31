---
title: "Dasar-Dasar Bash untuk Administrasi Linux"
linkTitle: "02. Dasar-Dasar Bash"
weight: 20
description: "Pelajari dasar-dasar skrip Bash yang defensif dan bersih dari peringatan ShellCheck untuk administrasi Linux yang berulang, pemeriksaan kesehatan sistem, dan ringkasan log yang aman."
level: "Beginner"
tags:
  - bash
  - linux
  - shell-scripting
  - administration
  - automation
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Cara memulai skrip Bash yang andal menggunakan shebang portabel (`#!/usr/bin/env bash`) dan mode ketat (`set -euo pipefail`).
- Cara menggunakan variabel, tanda kutip ganda yang benar, substitusi perintah (`$(...)`), dan kode keluar (`$?`).
- Cara menulis kondisional yang rapi (`if` / `[[ ... ]]`) dan perulangan `for` tanpa jebakan umum di shell.
- Cara membuat skrip dapat dieksekusi dengan `chmod +x` dan menerapkannya pada pemeriksaan kesehatan Linux yang aman serta penghitungan baris log.

### Mengapa Ini Penting

Setiap server Linux sudah dilengkapi dengan shell. Saat Anda perlu memeriksa kapasitas disk, menghitung entri galat pada berkas log, atau mengumpulkan diagnostik sistem rutin di banyak host, mengubah perintah terminal manual menjadi skrip Bash yang rapi akan menghemat waktu dan mencegah kesalahan salin-tempel. Menulis skrip secara hati-hati—dengan penanganan galat yang ketat dan pengutipan (quoting) yang tepat—juga mencegah bug yang tidak disengaja ketika nama berkas mengandung spasi atau perintah gagal secara tiba-tiba.

### Prasyarat

- Pemahaman dasar navigasi terminal Linux, izin berkas (`chmod`), dan utilitas teks (`grep`, `wc`, `df`, `free`) dari domain [Linux](/id/linux/).
- Penyelesaian modul [01. Dasar-Dasar Python untuk Otomatisasi Keamanan](/id/programming/01-python-fundamentals-for-security-automation/) sangat membantu, meskipun tidak diwajibkan.

---

## Dasar-Dasar

### Shebang dan Mode Ketat (Strict Mode)

Setiap skrip Bash sebaiknya diawali dengan dua baris pelindung:

```bash
#!/usr/bin/env bash
set -euo pipefail
```

- **`#!/usr/bin/env bash`** memberi tahu Linux untuk mencari dan menjalankan `bash` dari `PATH` pengguna.
- **`set -e`** langsung menghentikan skrip jika suatu perintah gagal (mengembalikan kode keluar bukan nol).
- **`set -u`** memperlakukan penggunaan variabel yang belum ditetapkan sebagai galat, alih-alih memperluasnya secara diam-diam menjadi teks kosong.
- **`set -o pipefail`** memastikan pipeline seperti `cmd1 | cmd2` gagal jika *salah satu* perintah di dalam pipeline gagal, bukan hanya perintah terakhir.

### Variabel dan Pengutipan yang Aman

Tetapkan nilai variabel **tanpa spasi di sekitar `=`**, dan bungkus ekspansi variabel dengan **tanda kutip ganda (`"$var"`)** setiap kali Anda mereferensikannya:

```bash
service_name="nginx"
log_path="/var/log/app logs/status.log"

printf 'Checking service: %s\n' "$service_name"
printf 'Reading path    : %s\n' "$log_path"
```

- **Tanda kutip ganda (`"..."`)** mempertahankan spasi dan mencegah pemecahan kata (word splitting) sambil tetap mengekspansi `$variabel`.
- **Tanda kutip tunggal (`'...'`)** memperlakukan semuanya secara literal—bahkan `$service_name` tetap menjadi teks biasa.

### Substitusi Perintah dan Kode Keluar

- **Substitusi perintah (`$(...)`)** menangkap output standar dari sebuah perintah ke dalam variabel:

```bash
current_host="$(hostname)"
```

- **Kode keluar (exit code)** melaporkan apakah suatu perintah berhasil (`0`) atau gagal (`1` hingga `255`). Variabel khusus `$?` menyimpan kode keluar dari perintah yang paling baru selesai dijalankan.

### Kondisional (`if` / `[[ ... ]]`) dan Perulangan `for`

Di Bash, utamakan `[[ ... ]]` daripada kurung siku tunggal `[ ... ]` untuk pengujian string dan berkas yang lebih aman, dan gunakan `(( ... ))` untuk perbandingan bilangan bulat:

```bash
threshold=80
disk_used=65

if [[ -f "/etc/os-release" ]]; then
  printf 'OS release file found.\n'
fi

if (( disk_used >= threshold )); then
  printf 'WARNING: Disk usage is high.\n'
else
  printf 'OK: Disk usage is within limits.\n'
fi
```

Perulangan `for` melakukan iterasi secara rapi pada daftar kata atau glob berkas yang tetap:

```bash
for level in INFO WARN ERROR; do
  printf 'Checking severity: %s\n' "$level"
done
```

### Membuat Skrip Dapat Dieksekusi

Setelah menyimpan skrip (misalnya, `health_check.sh`), berikan izin eksekusi kepada pemiliknya dan jalankan dengan `./`:

```bash
chmod +x health_check.sh
./health_check.sh
```

---

## Konsep Inti

### Eksekusi Bash dan Alur Galat Ketat

Saat `set -euo pipefail` aktif, Bash memeriksa kode keluar perintah di setiap langkah sehingga galat tidak menjalar secara diam-diam ke perintah berikutnya.

```mermaid
flowchart TD
    A["Mulai Skrip\n#!/usr/bin/env bash\nset -euo pipefail"] --> B["Validasi Argumen dan Input\n(if [[ ... ]])"]
    B -->|Input Tidak Valid| C["Cetak Cara Pakai ke stderr\nexit 1"]
    B -->|Input Valid| D["Jalankan Perintah dan Perulangan\n(Substitusi Perintah dan Pipe)"]
    D --> E{"Kode Keluar == 0?"}
    E -->|Tidak| F["Berhenti Seketika\n(Keluar Bukan Nol)"]
    E -->|Ya| G["Cetak Ringkasan Terstruktur\nexit 0"]
```

### Operator Uji `[[ ... ]]` yang Umum

| Operator | Arti | Contoh |
|---|---|---|
| `[[ -f "$path" ]]` | Benar jika `$path` ada dan berupa berkas reguler | `if [[ -f "$log_file" ]]; then` |
| `[[ -d "$path" ]]` | Benar jika `$path` ada dan berupa direktori | `if [[ -d "/var/log" ]]; then` |
| `[[ -r "$path" ]]` | Benar jika `$path` dapat dibaca | `if [[ -r "$config" ]]; then` |
| `[[ -z "$str" ]]` | Benar jika string `$str` kosong | `if [[ -z "$username" ]]; then` |
| `[[ -n "$str" ]]` | Benar jika string `$str` tidak kosong | `if [[ -n "$hostname" ]]; then` |
| `[[ "$a" == "$b" ]]` | Benar jika kedua string sama | `if [[ "$status" == "OK" ]]; then` |

### Variabel Khusus dan Kebiasaan Aman yang Penting

| Variabel / Kebiasaan | Tujuan | Mengapa Ini Penting |
|---|---|---|
| `$0` | Nama skrip yang sedang berjalan | Berguna untuk pesan `Usage: $0 <file>` yang jelas |
| `$1`, `$2`, ... | Argumen posisional pertama, kedua, ... | Meneruskan nama berkas atau ambang batas ke dalam skrip |
| `$#` | Jumlah argumen posisional yang diberikan | Memungkinkan Anda memverifikasi argumen wajib telah diberikan |
| `$?` | Status keluar dari perintah terakhir (`0` = berhasil) | Menggerakkan kondisional dan pelaporan galat |
| `printf` daripada `echo` | Output terformat yang konsisten | Menghindari perilaku flag `echo` yang tidak konsisten antar shell |
| Selalu kutip `"$var"` | Mencegah word splitting dan globbing | Penting untuk kebersihan ShellCheck dan jalur yang mengandung spasi |

---

## Contoh Praktis

Kedua skrip di bawah ini ditulis agar **bersih dari peringatan ShellCheck** (pengutipan yang tepat, `printf`, `[[ ]]`, `(( ))`, tanpa `cat` yang tidak perlu, dan penanganan aman untuk kode keluar ketika tidak ada kecocokan).

### Contoh 1: Skrip Ringkasan Kesehatan Disk dan Memori

Skrip ini mengumpulkan hostname, stempel waktu UTC, penggunaan RAM, dan persentase penggunaan sistem berkas root (`/`), lalu membandingkan penggunaan disk root dengan ambang batas yang dapat dikonfigurasi (bawaan `80`%).

Simpan sebagai `health_check.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

DISK_THRESHOLD="${1:-80}"

if [[ ! "$DISK_THRESHOLD" =~ ^[0-9]+$ ]]; then
  printf 'Error: threshold must be a whole number (0-100).\n' >&2
  exit 1
fi

host_name="$(hostname)"
timestamp="$(date -u '+%Y-%m-%d %H:%M:%S UTC')"
disk_usage="$(df -P / | awk 'NR==2 {gsub(/%/, "", $(NF-1)); print $(NF-1)}')"
mem_summary="$(free -m | awk 'NR==2 {printf "%sMB used / %sMB total", $3, $2}')"

printf '=== System Health Summary ===\n'
printf 'Host      : %s\n' "$host_name"
printf 'Timestamp : %s\n' "$timestamp"
printf 'Memory    : %s\n' "$mem_summary"
printf 'Root Disk : %s%% used (threshold: %s%%)\n' "$disk_usage" "$DISK_THRESHOLD"

if (( disk_usage >= DISK_THRESHOLD )); then
  printf 'Status    : WARNING - Root disk usage reached threshold.\n'
else
  printf 'Status    : OK - Root disk usage is within normal limits.\n'
fi
```

Buat agar dapat dieksekusi dan jalankan:

```bash
chmod +x health_check.sh
./health_check.sh 80
```

**Output yang Diharapkan** (nilai pasti host, stempel waktu, memori, dan disk bervariasi menurut mesin):

```text
=== System Health Summary ===
Host      : debian-lab
Timestamp : 2026-01-15 09:15:00 UTC
Memory    : 1420MB used / 4096MB total
Root Disk : 34% used (threshold: 80%)
Status    : OK - Root disk usage is within normal limits.
```

---

### Contoh 2: Penghitung Baris Log yang Aman dan Ringkasan Tingkat Keparahan

Skrip ini menerima jalur berkas log sebagai `$1`, memverifikasi keberadaan berkas, menghitung total baris dengan `wc -l`, dan melakukan iterasi untuk tingkat keparahan `INFO`, `WARN`, serta `ERROR`. Perhatikan `|| true` setelah `grep -c`: ketika `grep` menemukan nol kecocokan, ia mencetak `0` dan mengembalikan kode keluar `1`. Di bawah `set -euo pipefail`, `|| true` menjaga skrip tetap berjalan rapi sambil mempertahankan hitungan `0`.

Pertama, buat berkas log contoh `sample_app.log`:

```bash
cat <<'EOF' > sample_app.log
2026-01-15 09:00:01 INFO  Service started on port 8080
2026-01-15 09:02:14 INFO  Health check passed
2026-01-15 09:05:30 WARN  Slow response from cache node
2026-01-15 09:06:12 ERROR Database connection timed out
2026-01-15 09:06:45 INFO  Reconnected to database
2026-01-15 09:09:10 WARN  Disk usage at 78%
EOF
```

Sekarang simpan skrip penghitung sebagai `count_logs.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  printf 'Usage: %s <log_file>\n' "$0" >&2
  exit 1
fi

log_file="$1"

if [[ ! -f "$log_file" ]]; then
  printf 'Error: file not found: %s\n' "$log_file" >&2
  exit 1
fi

total_lines="$(wc -l < "$log_file" | tr -d '[:space:]')"
printf 'Log File    : %s\n' "$log_file"
printf 'Total Lines : %s\n' "$total_lines"
printf -- '-----------------------------\n'

for level in INFO WARN ERROR; do
  count="$(grep -c -- "$level" "$log_file" || true)"
  printf '%-6s : %s\n' "$level" "$count"
done
```

Buat agar dapat dieksekusi dan jalankan pada `sample_app.log`:

```bash
chmod +x count_logs.sh
./count_logs.sh sample_app.log
```

**Output yang Diharapkan:**

```text
Log File    : sample_app.log
Total Lines : 6
-----------------------------
INFO   : 3
WARN   : 2
ERROR  : 1
```

Anda juga dapat memvalidasi sintaks sebelum menjalankan skrip Bash apa pun dengan `bash -n count_logs.sh`, dan jika `shellcheck` terpasang, lakukan linting dengan `shellcheck count_logs.sh`.

---

## Uji Pemahaman

1. Apa fungsi masing-masing flag dalam `set -euo pipefail`?
<details>
<summary>Lihat Jawaban</summary>
<code>-e</code> langsung keluar jika suatu perintah gagal dengan kode keluar bukan nol; <code>-u</code> memperlakukan ekspansi variabel yang belum ditetapkan sebagai galat; <code>-o pipefail</code> membuat pipeline gagal jika salah satu perintah di dalamnya gagal, bukan hanya memeriksa perintah terakhir.
</details>

2. Mengapa Anda harus menulis `"$log_file"` dalam tanda kutip ganda alih-alih membiarkan `$log_file` tanpa tanda kutip?
<details>
<summary>Lihat Jawaban</summary>
Mengutip ekspansi variabel mencegah shell memecah jalur berkas yang mengandung spasi menjadi beberapa argumen terpisah dan menghentikan karakter wildcard (seperti <code>*</code> atau <code>?</code>) di dalam variabel agar tidak terekspansi secara tidak terduga.
</details>

3. Dalam `count_logs.sh`, mengapa `|| true` ditambahkan pada `count="$(grep -c -- "$level" "$log_file" || true)"`?
<details>
<summary>Lihat Jawaban</summary>
Ketika <code>grep -c</code> menemukan nol baris yang cocok, ia menghasilkan output <code>0</code> dan keluar dengan kode status <code>1</code>. Dengan <code>set -e</code> aktif, kode keluar bukan nol itu akan menghentikan skrip lebih awal. Menambahkan <code>|| true</code> mempertahankan output <code>0</code> sekaligus mencegah penghentian yang tidak diinginkan.
</details>

4. Perintah apa yang memberikan izin eksekusi pada skrip Bash yang baru dibuat agar Anda dapat menjalankannya dengan `./script.sh`?
<details>
<summary>Lihat Jawaban</summary>
<code>chmod +x script.sh</code> menambahkan izin eksekusi pada berkas sehingga Linux dapat menjalankannya secara langsung melalui baris shebang <code>#!/usr/bin/env bash</code>.
</details>

---

## Bacaan Lanjutan

- [Manual Referensi GNU Bash](https://www.gnu.org/software/bash/manual/bash.html) — Referensi resmi untuk sintaks Bash, perintah bawaan, dan aturan pengutipan.
- [Wiki ShellCheck](https://www.shellcheck.net/wiki/) — Penjelasan jelas mengenai kesalahan umum skrip shell dan cara memperbaikinya.
- [Halaman Manual `chmod` Linux](https://man7.org/linux/man-pages/man1/chmod.1.html) — Dokumentasi resmi untuk izin mode berkas.
- **Modul Berikutnya:** [03. HTML, CSS, dan JavaScript untuk Kesadaran Keamanan Web](/id/programming/03-html-css-js-for-web-security-awareness/)
