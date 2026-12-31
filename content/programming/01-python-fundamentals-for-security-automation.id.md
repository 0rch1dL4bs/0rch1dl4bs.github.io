---
title: "Dasar-Dasar Python untuk Otomatisasi Keamanan"
linkTitle: "01. Dasar-Dasar Python"
weight: 10
description: "Pelajari sintaks Python 3 tingkat pemula, alur kontrol, fungsi, dan penanganan berkas yang aman untuk otomatisasi TI defensif dan keamanan hanya menggunakan pustaka standar."
level: "Beginner"
tags:
  - python
  - automation
  - scripting
  - logs
  - hashlib
  - ipaddress
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Cara menyimpan dan mengelola data menggunakan variabel Python, tipe data dasar, `list`, dan `dict` (dictionary).
- Cara mengontrol alur program dengan kondisional (`if`/`elif`/`else`), perulangan (`for`/`while`), dan fungsi yang dapat digunakan ulang (`def`).
- Cara membaca berkas secara aman menggunakan context manager (`with open(...)`) dan `pathlib.Path`.
- Cara menerapkan pustaka standar bawaan Python 3 (`ipaddress`, `hashlib`, `pathlib`) untuk tugas praktis TI dan keamanan defensif.

### Mengapa Ini Penting

Administrator TI dan analis keamanan sering kali harus memeriksa ratusan baris log, memverifikasi integritas konfigurasi, dan memvalidasi daftar alamat IP. Melakukan tugas ini secara manual memakan waktu dan rentan terhadap kesalahan. Python 3 sudah terpasang secara luas di sistem Linux, mudah dibaca, dan dilengkapi dengan **pustaka standar (standard library)** yang kaya—artinya Anda dapat menulis skrip otomatisasi yang andal tanpa harus memasang paket pihak ketiga.

### Prasyarat

- Pemahaman dasar dalam membuka terminal Linux dan menjalankan perintah (lihat domain [Linux](/id/linux/)).
- Python 3 sudah terpasang secara lokal (periksa dengan `python3 --version`).

---

## Dasar-Dasar

Python adalah bahasa **interpreted**: Anda menulis instruksi yang mudah dibaca manusia di dalam berkas `.py`, lalu interpreter `python3` mengeksekusinya baris demi baris. Python menggunakan **indentasi** (4 spasi per tingkat) untuk mengelompokkan blok kode alih-alih kurung kurawal.

### Variabel dan Tipe Data Dasar

**Variabel** memberi nama pada suatu nilai yang disimpan di memori. Python secara otomatis mengenali tipe data dari setiap nilai:

- **String (`str`)**: Teks di dalam tanda kutip, seperti `"web-01"` atau `'INFO'`.
- **Integer (`int`)**: Bilangan bulat tanpa desimal, seperti `443` atau `3`.
- **Float (`float`)**: Bilangan desimal, seperti `72.5`.
- **Boolean (`bool`)**: Nilai kebenaran logis, yaitu `True` atau `False`.

```python
hostname = "web-01"       # str
ssh_port = 22             # int
cpu_load = 1.45           # float
tls_enabled = True        # bool
```

### List dan Dictionary

Saat bekerja dengan banyak item, dua koleksi bawaan ini mencakup sebagian besar tugas otomatisasi tingkat pemula:

- **List (`list`)**: Urutan item yang teratur di dalam tanda kurung siku `[...]`.
- **Dictionary (`dict`)**: Pasangan kunci-nilai (key-value) di dalam kurung kurawal `{...}`, ideal untuk menghitung kejadian atau memetakan nama ke nilai.

```python
allowed_ports = [22, 80, 443]
failed_logins = {"192.168.10.44": 3, "192.168.10.18": 1}
```

### Kondisional, Perulangan, dan Fungsi

- **Kondisional (`if`, `elif`, `else`)** memilih kode mana yang dijalankan berdasarkan suatu perbandingan.
- **Perulangan `for`** mengulang sebuah aksi untuk setiap item dalam `list`, `dict`, atau berkas.
- **Fungsi (`def`)** membungkus logika yang dapat digunakan ulang di bawah nama yang jelas agar skrip tetap terstruktur dan mudah diuji.

```python
def classify_attempts(count: int, threshold: int = 3) -> str:
    if count >= threshold:
        return "ALERT"
    elif count > 0:
        return "REVIEW"
    else:
        return "OK"
```

### Membaca Berkas dengan Aman

Selalu buka berkas di dalam **blok `with`** (disebut context manager). Python secara otomatis menutup handle berkas saat blok selesai—bahkan jika terjadi kesalahan di tengah proses pembacaan. Menggunakan `pathlib.Path` menjaga jalur berkas (file path) tetap rapi dan mudah dibaca di berbagai sistem operasi.

```python
from pathlib import Path

log_file = Path("app.log")
with log_file.open("r", encoding="utf-8") as handle:
    for line in handle:
        print(line.strip())
```

---

## Konsep Inti

### Cara Kerja Skrip Otomatisasi Defensif

Sebagian besar skrip TI dan keamanan tingkat pemula mengikuti alur kerja empat tahap yang sederhana: membaca input terstruktur atau teks, memvalidasi dan membersihkan setiap rekaman, menerapkan aturan keputusan yang jelas, dan mencetak ringkasan yang mudah dibaca manusia.

```mermaid
flowchart LR
    A["Sumber Input\n(Berkas Log, Konfigurasi, Daftar IP)"] --> B["Parsing & Validasi\n(pathlib, ipaddress, try/except)"]
    B --> C["Filter & Analisis\n(dict, loop, ambang batas)"]
    C --> D["Ringkasan Tindakan\n(Laporan Konsol atau Cek Hash)"]
```

### Tipe Data dan Koleksi Penting di Python

| Tipe | Contoh | Kasus Penggunaan Umum TI / Keamanan |
|---|---|---|
| `str` | `"192.168.10.25"` | Hostname, baris log, username, nilai hash |
| `int` | `443`, `5` | Nomor port, jumlah percobaan ulang, ambang batas peringatan |
| `bool` | `True`, `False` | Penanda fitur (feature flag), hasil pemeriksaan validasi |
| `list` | `["ssh", "https"]` | Daftar terurut berkas, layanan, atau string IP |
| `dict` | `{"192.168.10.44": 3}` | Menghitung login gagal per IP, memetakan host ke pemilik |

### Modul Pustaka Standar Bawaan yang Berguna

| Modul | Tujuan | Contoh Defensif yang Aman |
|---|---|---|
| `pathlib` | Penanganan jalur sistem berkas modern | Memeriksa apakah berkas log ada dan membukanya dengan aman |
| `ipaddress` | Parsing IPv4 dan IPv6 yang ketat | Memvalidasi entri allowlist dan membedakan IP privat vs. global |
| `hashlib` | Fungsi hash kriptografi (mis., SHA-256) | Memverifikasi bahwa berkas konfigurasi atau cadangan tidak diubah |
| `csv` / `json` | Membaca dan menulis berkas terstruktur | Mengekspor inventaris aset atau merangkum log audit |

---

## Contoh Praktis

Setiap contoh di bawah ini menggunakan **modul pustaka standar Python 3 murni** tanpa dependensi eksternal. Simpan masing-masing skrip ke berkas `.py` dan jalankan dengan `python3 <nama_berkas>.py`.

### Contoh 1: Memvalidasi Alamat IP dengan `ipaddress`

Saat skrip membaca alamat IP dari spreadsheet, tiket, atau berkas konfigurasi, kesalahan ketik dapat merusak aturan Firewall atau laporan. Modul `ipaddress` memvalidasi alamat IPv4 dan IPv6 secara aman serta mengidentifikasi apakah suatu alamat dapat dirutekan secara global atau bersifat privat/non-global.

Simpan sebagai `validate_ips.py`:

```python
import ipaddress

candidates = [
    "192.168.10.25",
    "8.8.8.8",
    "2001:db8::1",
    "10.0.0.999",
    "not-an-ip",
]

for item in candidates:
    try:
        ip = ipaddress.ip_address(item)
        scope = "private/non-global" if not ip.is_global else "global"
        print(f"[VALID]   {str(ip):15} -> IPv{ip.version} ({scope})")
    except ValueError:
        print(f"[INVALID] {item:15} -> rejected")
```

Jalankan skrip:

```bash
python3 validate_ips.py
```

**Output yang Diharapkan:**

```text
[VALID]   192.168.10.25   -> IPv4 (private/non-global)
[VALID]   8.8.8.8         -> IPv4 (global)
[VALID]   2001:db8::1     -> IPv6 (private/non-global)
[INVALID] 10.0.0.999      -> rejected
[INVALID] not-an-ip       -> rejected
```

Perhatikan bagaimana `try` / `except ValueError` menangani entri yang tidak valid dengan anggun alih-alih membuat skrip berhenti mendadak (crash).

---

### Contoh 2: Mem-parsing Log Autentikasi untuk Login Gagal

Skrip ini membuat berkas log autentikasi contoh berukuran kecil, membacanya secara aman baris demi baris, menghitung kejadian `login_failed` per alamat IP sumber dalam sebuah dictionary, dan menandai alamat IP yang mencapai ambang batas peringatan yang dikonfigurasi.

Simpan sebagai `check_auth_log.py`:

```python
from pathlib import Path

sample_log = Path("sample_auth.log")
sample_log.write_text(
    "2026-01-15 08:01:10 INFO  login_success user=alice ip=192.168.10.12\n"
    "2026-01-15 08:02:03 WARN  login_failed  user=admin ip=192.168.10.44\n"
    "2026-01-15 08:02:11 WARN  login_failed  user=admin ip=192.168.10.44\n"
    "2026-01-15 08:02:19 WARN  login_failed  user=root  ip=192.168.10.44\n"
    "2026-01-15 08:03:05 WARN  login_failed  user=bob   ip=192.168.10.18\n"
    "2026-01-15 08:04:00 INFO  login_success user=bob   ip=192.168.10.18\n",
    encoding="utf-8",
)


def count_failed_logins(log_path: Path) -> dict[str, int]:
    failed_counts: dict[str, int] = {}
    with log_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if "login_failed" not in line:
                continue
            for token in line.split():
                if token.startswith("ip="):
                    ip_addr = token.split("=", maxsplit=1)[1]
                    failed_counts[ip_addr] = failed_counts.get(ip_addr, 0) + 1
    return failed_counts


counts = count_failed_logins(sample_log)
threshold = 3

for ip_addr, total in sorted(counts.items()):
    status = "ALERT (threshold reached)" if total >= threshold else "OK"
    print(f"{ip_addr:15} | failed={total} | {status}")
```

Jalankan skrip:

```bash
python3 check_auth_log.py
```

**Output yang Diharapkan:**

```text
192.168.10.18   | failed=1 | OK
192.168.10.44   | failed=3 | ALERT (threshold reached)
```

Menggunakan `failed_counts.get(ip_addr, 0) + 1` mencegah terjadinya `KeyError` saat alamat IP baru muncul untuk pertama kalinya.

---

### Contoh 3: Menghitung Hash Integritas Berkas SHA-256 dengan `hashlib`

Verifikasi integritas berkas memastikan bahwa berkas konfigurasi penting atau unduhan perangkat lunak tidak berubah secara tidak terduga. Membaca berkas dalam **mode biner (`"rb"`)** per potongan tetap sebesar 8 KB menjaga penggunaan memori tetap rendah bahkan untuk berkas berukuran besar.

Simpan sebagai `hash_file.py`:

```python
import hashlib
from pathlib import Path

config_file = Path("app_config.txt")
config_file.write_text(
    "service=orchid-portal\nport=8443\ntls=enabled\n",
    encoding="utf-8",
)


def sha256_file(file_path: Path, chunk_size: int = 8192) -> str:
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


computed = sha256_file(config_file)
expected = "e812b64cb91e09068f3427e39dea5c82573574c686efefd78f5c1b0ab570935b"

print(f"File   : {config_file.name}")
print(f"SHA-256: {computed}")
print(f"Match  : {computed == expected}")
```

Jalankan skrip:

```bash
python3 hash_file.py
```

**Output yang Diharapkan:**

```text
File   : app_config.txt
SHA-256: e812b64cb91e09068f3427e39dea5c82573574c686efefd78f5c1b0ab570935b
Match  : True
```

Jika satu karakter saja di dalam `app_config.txt` berubah, nilai hash SHA-256 yang dihasilkan akan berubah total dan `Match` menjadi `False`.

---

## Uji Pemahaman

1. Mengapa Anda sebaiknya membuka berkas di dalam blok `with open(...)` (atau `with path.open(...)`) alih-alih memanggil `open()` secara langsung?
<details>
<summary>Lihat Jawaban</summary>
Context manager <code>with</code> menjamin bahwa Python secara otomatis menutup handle berkas segera setelah blok berakhir, bahkan jika terjadi eksepsi saat membaca atau menulis. Hal ini mencegah kebocoran file descriptor dan penulisan data yang tidak lengkap.
</details>

2. Apa yang terjadi ketika `ipaddress.ip_address("10.0.0.999")` dipanggil, dan bagaimana skrip pemula harus menanganinya?
<details>
<summary>Lihat Jawaban</summary>
Karena <code>999</code> berada di luar rentang oktet IPv4 yang valid (<code>0–255</code>), <code>ipaddress.ip_address()</code> memicu <code>ValueError</code>. Membungkus pemanggilan tersebut dalam blok <code>try</code> / <code>except ValueError</code> memungkinkan skrip mencatat atau menolak entri yang rusak tanpa crash.
</details>

3. Mengapa contoh hashing SHA-256 membuka berkas dalam mode biner (`"rb"`) dan membacanya per potongan (chunk)?
<details>
<summary>Lihat Jawaban</summary>
Hash kriptografi bekerja pada byte mentah alih-alih teks yang didekodekan, sehingga mode biner (<code>"rb"</code>) menghindari galat pengodean dan dapat digunakan untuk semua jenis berkas. Membaca dalam potongan berukuran tetap mencegah kehabisan memori pada berkas berukuran besar.
</details>

4. Dalam skrip penghitung log, mengapa `dict` Python lebih cocok daripada `list` untuk melacak login gagal per alamat IP?
<details>
<summary>Lihat Jawaban</summary>
Dictionary memetakan setiap kunci alamat IP unik secara langsung ke jumlah bilangan bulatnya dengan pencarian yang cepat (<code>failed_counts.get(ip_addr, 0) + 1</code>), sedangkan list mengharuskan pencarian berulang di antara item untuk menemukan dan memperbarui hitungan tiap IP.
</details>

---

## Bacaan Lanjutan

- [Tutorial Resmi Python 3](https://docs.python.org/3/tutorial/) — Panduan inti bahasa Python dari Python Software Foundation.
- [Dokumentasi `pathlib` Python](https://docs.python.org/3/library/pathlib.html) — Jalur sistem berkas berorientasi objek yang aman.
- [Dokumentasi `ipaddress` Python](https://docs.python.org/3/library/ipaddress.html) — Manipulasi dan validasi IPv4 serta IPv6.
- [Dokumentasi `hashlib` Python](https://docs.python.org/3/library/hashlib.html) — Algoritma hash aman termasuk SHA-256.
- **Modul Berikutnya:** [02. Dasar-Dasar Bash untuk Administrasi Linux](/id/programming/02-bash-fundamentals-for-linux-administration/)
