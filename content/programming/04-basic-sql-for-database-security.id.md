---
title: "Dasar-Dasar SQL untuk Keamanan Basis Data"
linkTitle: "04. Dasar-Dasar SQL"
weight: 40
description: "Pelajari dasar-dasar basis data relasional, pernyataan CRUD SQL inti, dan bagaimana parameterized query di sqlite3 Python mencegah risiko SQL Injection."
level: "Beginner"
tags:
  - sql
  - sqlite
  - databases
  - sqli-prevention
  - python
  - security
  - beginner
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Konsep inti basis data relasional: **tabel**, **baris (row)**, **kolom (column)**, dan **kunci utama (primary key)**.
- Cara membaca dan mengubah rekaman menggunakan lima pernyataan dasar SQL: `SELECT`, `WHERE`, `INSERT`, `UPDATE`, dan `DELETE`.
- Mengapa membangun kueri SQL dengan penggabungan string (string concatenation) menimbulkan risiko **SQL Injection (SQLi)**, dan bagaimana **parameterized query** (menggunakan placeholder `?` di `sqlite3` Python) menghilangkan risiko tersebut dengan rapi.

### Mengapa Ini Penting

Hampir setiap aplikasi modern—direktori pengguna, pelacak tiket, sistem inventaris, dan portal web—menyimpan data penting di dalam basis data. Memahami SQL dasar memungkinkan pemula di bidang TI dan keamanan memeriksa rekaman, memverifikasi apa yang sebenarnya dilakukan kueri, dan langsung mengenali satu aturan pengodean basis data yang paling penting: **jangan pernah menggabungkan input pengguna yang tidak tepercaya secara langsung ke dalam string SQL**.

### Prasyarat

- Penyelesaian modul [01. Dasar-Dasar Python untuk Otomatisasi Keamanan](/id/programming/01-python-fundamentals-for-security-automation/).
- Python 3 sudah terpasang secara lokal (Python sudah menyertakan modul `sqlite3` secara bawaan—tidak perlu server basis data eksternal).

---

## Dasar-Dasar

### Komponen Pembangun Basis Data Relasional

**Basis data relasional** mengorganisasi data ke dalam **tabel** yang terstruktur, mirip dengan spreadsheet yang terdefinisi dengan baik:

- **Tabel (Table)**: Kumpulan rekaman yang saling terkait (misalnya, `devices` atau `users`).
- **Kolom (Column / Field)**: Atribut bernama dengan tipe data tertentu, seperti `INTEGER` (bilangan bulat) atau `TEXT` (string).
- **Baris (Row / Record)**: Satu entri lengkap di dalam tabel (misalnya, satu server `web-01`).
- **Primary Key (`PRIMARY KEY`)**: Kolom yang nilainya mengidentifikasi setiap baris dalam tabel secara unik (seperti `id`). Tidak ada dua baris yang boleh memiliki primary key yang sama.

Contoh tabel `devices`:

| `id` (PRIMARY KEY) | `hostname` (`TEXT`) | `owner` (`TEXT`) | `status` (`TEXT`) |
|---|---|---|---|
| `1` | `web-01` | `alice` | `active` |
| `2` | `db-01` | `bob` | `active` |
| `3` | `backup-01` | `carol` | `maintenance` |

### Pernyataan SQL Inti (CRUD)

SQL (**Structured Query Language**) menggunakan empat operasi inti—yang sering disingkat **CRUD** (Create, Read, Update, Delete)—ditambah `WHERE` untuk menargetkan baris tertentu:

- **`INSERT`** — Menambahkan baris baru ke dalam tabel.
- **`SELECT`** (dengan **`WHERE`**) — Membaca kolom dari baris yang memenuhi kondisi.
- **`UPDATE`** (dengan **`WHERE`**) — Mengubah nilai kolom yang ada pada baris yang cocok.
- **`DELETE`** (dengan **`WHERE`**) — Menghapus baris yang cocok dari tabel.

> **Tips keamanan:** Selalu periksa ulang klausa `WHERE` Anda sebelum menjalankan `UPDATE` atau `DELETE`. Melewatkan `WHERE` akan memperbarui atau menghapus *semua* baris di dalam tabel!

---

## Konsep Inti

### Mengapa Penggabungan String Menimbulkan Risiko SQL Injection vs. Parameterized Query

SQL Injection terjadi ketika aplikasi mencampurkan **sintaks perintah SQL** dan **data pengguna yang tidak tepercaya** ke dalam string teks yang sama sebelum mengirimkannya ke mesin basis data. **Parameterized query** (disebut juga prepared statement) mengatasi masalah ini dengan menjaga struktur SQL tetap terpisah sepenuhnya dari nilai input pengguna.

```mermaid
flowchart TD
    Input["Input Pengguna\n(mis., username dari formulir)"] --> Path{"Bagaimana Kueri Dibangun?"}
    Path -->|"Penggabungan String\n(Tidak Aman)"| Unsafe["Teks Kueri Berubah Langsung\nTanda kutip dan kata kunci SQL di-parse sebagai kode\n(Risiko SQL Injection)"]
    Path -->|"Parameterized Query\n(WHERE username = ?)"| Safe["Struktur SQL Dikompilasi Lebih Dulu\nInput Diikat Ketat sebagai Data\n(Standar Aman)"]
```

### Referensi Pernyataan SQL Inti

| Operasi | Pernyataan SQL | Contoh |
|---|---|---|
| Buat tabel | `CREATE TABLE` | `CREATE TABLE devices (id INTEGER PRIMARY KEY, hostname TEXT NOT NULL);` |
| Sisipkan baris | `INSERT INTO ... VALUES` | `INSERT INTO devices (hostname, owner, status) VALUES (?, ?, ?);` |
| Baca baris | `SELECT ... FROM ... WHERE` | `SELECT id, hostname FROM devices WHERE status = ?;` |
| Ubah baris | `UPDATE ... SET ... WHERE` | `UPDATE devices SET status = ? WHERE hostname = ?;` |
| Hapus baris | `DELETE FROM ... WHERE` | `DELETE FROM devices WHERE hostname = ?;` |

### Membandingkan Penggabungan String Tidak Aman vs. Parameterized Query Aman

| Aspek | Penggabungan String Tidak Aman | Parameterized Query Aman (`?`) |
|---|---|---|
| Pola Python | `f"SELECT * FROM users WHERE username = '{user}'"` *(jangan pernah lakukan ini)* | `conn.execute("SELECT * FROM users WHERE username = ?", (user,))` |
| Cara basis data melihat input | Digabung langsung ke dalam sintaks SQL sebelum parsing | Dikirim terpisah sebagai nilai data literal |
| Karakter khusus (`'`, `;`, `--`) | Dapat keluar dari tanda kutip dan mengubah logika kueri | Diperlakukan secara aman sebagai karakter biasa di dalam string |
| Postur keamanan | Rentan terhadap SQL Injection (SQLi) | Pertahanan utama yang direkomendasikan oleh OWASP |

---

## Contoh Praktis

Kedua contoh menggunakan modul bawaan `sqlite3` Python 3 dengan basis data di memori (`":memory:"`), sehingga dapat berjalan bersih di mana saja tanpa membuat berkas sisa atau memasang server basis data.

### Contoh 1: Membuat Tabel dan Menjalankan Pernyataan CRUD Inti

Simpan sebagai `inventory_crud.py`:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE devices (
        id INTEGER PRIMARY KEY,
        hostname TEXT NOT NULL,
        owner TEXT NOT NULL,
        status TEXT NOT NULL
    )
""")

cur.executemany(
    "INSERT INTO devices (hostname, owner, status) VALUES (?, ?, ?)",
    [
        ("web-01", "alice", "active"),
        ("db-01", "bob", "active"),
        ("backup-01", "carol", "maintenance"),
    ],
)
conn.commit()

print("Active devices:")
for row in cur.execute(
    "SELECT id, hostname, owner FROM devices WHERE status = ?",
    ("active",),
):
    print(f"  #{row[0]} | {row[1]:10} | owner={row[2]}")

cur.execute(
    "UPDATE devices SET status = ? WHERE hostname = ?",
    ("active", "backup-01"),
)
cur.execute(
    "DELETE FROM devices WHERE hostname = ?",
    ("web-01",),
)
conn.commit()

print("After UPDATE and DELETE:")
for row in cur.execute(
    "SELECT id, hostname, owner, status FROM devices ORDER BY id"
):
    print(f"  #{row[0]} | {row[1]:10} | owner={row[2]:6} | status={row[3]}")

conn.close()
```

Jalankan skrip:

```bash
python3 inventory_crud.py
```

**Output yang Diharapkan:**

```text
Active devices:
  #1 | web-01     | owner=alice
  #2 | db-01      | owner=bob
After UPDATE and DELETE:
  #2 | db-01      | owner=bob    | status=active
  #3 | backup-01  | owner=carol  | status=active
```

Perhatikan bahwa tuple parameter bernilai tunggal di Python memerlukan tanda koma di akhir—misalnya, `("active",)`—agar Python mengenalinya sebagai tuple, bukan string biasa di dalam tanda kurung.

---

### Contoh 2: Parameterized Query Aman Melindungi dari Input Tak Terduga

Misalkan fungsi login atau pencarian pengguna mencari tabel `users` berdasarkan `username`. Jika seseorang mengirimkan string yang mengandung tanda kutip dan logika SQL—seperti `' OR '1'='1`—kueri hasil penggabungan string yang tidak aman (`"SELECT ... WHERE username = '" + username + "'"`) akan tertulis ulang menjadi kondisi yang cocok dengan *setiap* baris dalam tabel.

Dengan **parameterized query** menggunakan `?`, SQLite hanya mencari username literal yang persis sama dengan `' OR '1'='1`. Karena tidak ada pengguna seperti itu, ia dengan aman mengembalikan list kosong `[]`.

Simpan sebagai `safe_lookup.py`:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        role TEXT NOT NULL
    )
""")
conn.executemany(
    "INSERT INTO users (username, role) VALUES (?, ?)",
    [
        ("alice", "analyst"),
        ("bob", "admin"),
        ("carol", "auditor"),
    ],
)
conn.commit()


def lookup_user_safe(connection: sqlite3.Connection, username: str) -> list[tuple]:
    query = "SELECT id, username, role FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchall()


print("Normal lookup ('alice'):", lookup_user_safe(conn, "alice"))

untrusted_input = "' OR '1'='1"
print("Untrusted lookup (\"' OR '1'='1\"):", lookup_user_safe(conn, untrusted_input))

conn.close()
```

Jalankan skrip:

```bash
python3 safe_lookup.py
```

**Output yang Diharapkan:**

```text
Normal lookup ('alice'): [(1, 'alice', 'analyst')]
Untrusted lookup ("' OR '1'='1"): []
```

Dengan selalu menggunakan placeholder `?` di SQLite (atau placeholder driver yang setara seperti `%s` di pustaka PostgreSQL/MySQL), Anda menjaga struktur SQL dan data pengguna tetap terpisah secara ketat.

---

## Uji Pemahaman

1. Apa peran kolom `PRIMARY KEY` dalam tabel basis data relasional?
<details>
<summary>Lihat Jawaban</summary>
<code>PRIMARY KEY</code> mengidentifikasi setiap baris dalam tabel secara unik sehingga tidak ada dua baris yang dapat memiliki nilai kunci yang sama, menjadikan pencarian, pembaruan, dan relasi antar tabel jelas dan andal.
</details>

2. Apa yang terjadi jika Anda menjalankan `UPDATE devices SET status = 'retired';` tanpa klausa `WHERE`?
<details>
<summary>Lihat Jawaban</summary>
Tanpa klausa <code>WHERE</code> untuk menyaring baris mana yang cocok, SQL menerapkan pembaruan ke <em>setiap baris</em> di dalam tabel <code>devices</code>.
</details>

3. Mengapa parameterized query dengan `?` mencegah SQL Injection bahkan ketika input pengguna mengandung tanda kutip tunggal atau kata kunci SQL?
<details>
<summary>Lihat Jawaban</summary>
Mesin basis data mem-parsing dan mengompilasi struktur perintah SQL terlebih dahulu dengan placeholder <code>?</code>, lalu mengikat nilai yang diberikan pengguna secara ketat sebagai data literal. Tanda kutip atau kata kunci SQL di dalam nilai tersebut tidak pernah ditafsirkan sebagai sintaks SQL yang dapat dieksekusi.
</details>

4. Dalam `sqlite3` Python, mengapa Anda harus menulis `("alice",)` dengan koma di akhir saat meneruskan satu parameter?
<details>
<summary>Lihat Jawaban</summary>
<code>execute()</code> mengharapkan sebuah urutan (seperti tuple) berisi nilai parameter. Di Python, <code>("alice")</code> hanyalah string biasa di dalam tanda kurung, sedangkan <code>("alice",)</code> adalah tuple beranggotakan satu elemen.
</details>

---

## Bacaan Lanjutan

- [Dokumentasi Resmi SQLite](https://www.sqlite.org/docs.html) — Panduan lengkap sintaks SQL dan arsitektur untuk SQLite.
- [Dokumentasi Modul `sqlite3` Python](https://docs.python.org/3/library/sqlite3.html) — Panduan resmi Python untuk parameterized query yang aman dan transaksi.
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — Praktik terbaik defensif untuk mencegah SQL Injection di berbagai bahasa dan basis data.
- **Lanjutkan Belajar:** Kembali ke [Ikhtisar Pemrograman](/id/programming/), terapkan dasar-dasar ini di [Cybersecurity](/id/cybersecurity/), atau jelajahi domain berikutnya: [OT / ICS](/id/ot-ics/).
