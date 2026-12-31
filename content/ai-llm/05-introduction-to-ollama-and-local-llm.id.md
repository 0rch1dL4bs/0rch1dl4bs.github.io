---
title: "Pengenalan Ollama dan LLM Lokal"
linkTitle: "05. Pengenalan Ollama"
weight: 50
description: "Panduan praktik pemula untuk Ollama: gambaran instalasi aman, perintah CLI dasar, pemeriksaan API localhost, dan memilih model kecil 1B-3B untuk laptop."
level: "Basic"
tags:
  - ai
  - llm
  - ollama
  - local-llm
  - cli
  - basic
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Apa itu **Ollama** dan mengapa alat ini populer bagi pemula untuk menjalankan LLM lokal.
- Cara memasang Ollama secara aman dari sumber resminya (`https://ollama.com`).
- Perintah CLI Ollama yang penting: `ollama pull`, `ollama run`, `ollama list`, dan `ollama rm`.
- Cara melakukan **pemeriksaan API localhost** dasar di `http://127.0.0.1:11434`.
- Cara memilih **model 1B–3B parameter** yang kecil dan ramah pemula sehingga berjalan nyaman di laptop.

### Mengapa Hal Ini Penting

Menjalankan LLM kecil secara langsung di terminal Anda mengubah konsep AI abstrak menjadi sesuatu yang nyata dan praktis. Anda dapat bereksperimen secara offline, mengamati penggunaan memori secara langsung, serta melihat bagaimana layanan lokal mendengarkan di `127.0.0.1`—sekaligus memperkuat dasar-dasar AI dan Linux/Networking.

### Prasyarat

- Telah menyelesaikan [04. Konsep AI Lokal dan Cloud](/id/ai-llm/04-local-and-cloud-ai-concepts/).
- Terbiasa menjalankan perintah dasar di terminal (lihat [Linux](/id/linux/) jika Anda perlu penyegaran).

## Dasar-Dasar

**Ollama** adalah runtime lokal gratis dan ringan yang membuat pengunduhan serta pengoperasian LLM *open-weights* semudah menjalankan satu perintah di terminal Anda.

Biasanya, menjalankan model *open-weights* dari nol mengharuskan Anda memasang runtime khusus, mengunduh file bobot terkompresi secara manual, dan mengonfigurasi pengaturan memori. Ollama menggabungkan langkah-langkah tersebut menjadi satu alat yang rapi dengan dua bagian:

1. **Layanan Latar Belakang Ollama (Server):** Berjalan diam-diam di mesin lokal Anda dan secara default hanya mendengarkan pada alamat *loopback* komputer Anda (`http://127.0.0.1:11434`), yang berarti perangkat lain di internet tidak dapat menjangkaunya secara default.
2. **Antarmuka Baris Perintah Ollama (CLI):** Perintah `ollama` yang Anda ketik di terminal untuk mengunduh model, memulai obrolan interaktif, menampilkan daftar model terpasang, atau menghapus model yang tidak lagi dibutuhkan.

## Konsep Inti

### Cara Kerja Ollama di Mesin Anda

```mermaid
flowchart LR
    CLI["CLI Terminal (ollama run)"] -->|"HTTP pada Loopback (127.0.0.1:11434)"| SRV["Layanan Lokal Ollama"]
    SRV -->|"Memuat Bobot"| MOD["File Model Lokal (mis. 1B-3B Terkuantisasi)"]
    MOD -->|"Token yang Dihasilkan"| SRV
    SRV -->|"Output Teks Streaming"| CLI
```

### Gambaran Instalasi yang Aman

Selalu unduh Ollama secara ketat dari situs web resminya: **[https://ollama.com](https://ollama.com)**.

- **Windows & macOS:** Unduh penginstal grafis resmi langsung dari `https://ollama.com/download` dan ikuti panduan instalasi standar.
- **Linux:** Kunjungi `https://ollama.com/download/linux` untuk meninjau petunjuk instalasi resmi atau mengunduh arsip rilis resmi. Sebagai kebiasaan keamanan siber yang baik, selalu periksa skrip instalasi apa pun sebelum menjalankannya alih-alih langsung menyalurkan skrip jarak jauh (*piping*) ke dalam shell.

Setelah instalasi, verifikasi bahwa CLI sudah tersedia:

```bash
ollama --version
```

### Perintah CLI Inti Ollama

| Perintah | Tujuan | Contoh |
|---|---|---|
| `ollama pull <model>` | Mengunduh model tanpa memulai obrolan | `ollama pull llama3.2:1b` |
| `ollama run <model>` | Memulai obrolan interaktif (otomatis mengunduh jika belum terunduh) | `ollama run llama3.2:1b` |
| `ollama list` | Menampilkan semua model yang telah diunduh beserta ukuran disknya | `ollama list` |
| `ollama rm <model>` | Menghapus model yang sudah diunduh untuk mengosongkan ruang disk | `ollama rm llama3.2:1b` |
| `ollama ps` | Menampilkan model mana yang saat ini dimuat di memori | `ollama ps` |

Di dalam sesi `ollama run` interaktif, ketik `/help` untuk melihat perintah obrolan bawaan dan `/bye` untuk keluar kembali ke prompt terminal normal Anda.

### Memilih Model Ramah Pemula untuk Laptop (1B–3B)

Jika Anda menggunakan laptop standar dengan RAM 8 GB hingga 16 GB dan tanpa GPU kelas atas, mulailah dengan **model kecil 1B hingga 3B parameter**. Model ini diunduh dengan cepat (sekitar 1 GB hingga 2,5 GB) dan merespons dengan lancar:

| Contoh Tag Model | Ukuran Parameter | Perkiraan Ukuran Unduhan | Penggunaan Pemula Terbaik |
|---|---|---|---|
| `llama3.2:1b` | ~1 Miliar | ~1.3 GB | Pengujian sangat cepat di laptop RAM 8 GB yang sederhana |
| `qwen2.5:1.5b` | ~1.5 Miliar | ~1.0 GB | Penjelasan ringan dan ringkasan perintah cepat |
| `llama3.2:3b` | ~3 Miliar | ~2.0 GB | Keseimbangan menyeluruh antara kecepatan dan kejelasan di RAM 8–16 GB |
| `gemma2:2b` | ~2 Miliar | ~1.6 GB | Tanya jawab teks serbaguna yang ringkas dan ringkasan catatan |

Nama dan ketersediaan model terus berkembang dari waktu ke waktu—selalu telusuri katalog terbaru di **[https://ollama.com/library](https://ollama.com/library)** untuk memverifikasi tag dan ukuran persisnya sebelum melakukan *pull*.

## Contoh Praktis

### Langkah 1: Unduh dan Tampilkan Daftar Model Kecil

Tarik (*pull*) model kecil 1B parameter dan verifikasi kemunculannya di pustaka lokal Anda:

```bash
ollama pull llama3.2:1b
ollama list
```

Contoh keluaran:

```text
NAME           ID              SIZE      MODIFIED
llama3.2:1b    baf6a787fdff    1.3 GB    Just now
```

### Langkah 2: Mulai Obrolan Interaktif Sederhana

Jalankan model di terminal Anda dan ajukan pertanyaan IT dasar:

```bash
ollama run llama3.2:1b
```

Di dalam prompt interaktif (`>>>`), coba ajukan pertanyaan pemula yang jelas dan aman:

```text
>>> Jelaskan perbedaan antara HTTP dan HTTPS dalam tiga poin singkat.
```

Setelah selesai, keluar dengan rapi:

```text
>>> /bye
```

### Langkah 3: Pemeriksaan Kesehatan API Localhost Dasar

Ollama menyediakan endpoint HTTP lokal di `http://127.0.0.1:11434`. Memeriksanya dengan `curl` adalah cara yang aman untuk memastikan layanan lokal sedang berjalan—dan cara yang bagus untuk berlatih permintaan HTTP localhost dasar:

```bash
curl http://127.0.0.1:11434/
```

Respons yang diharapkan saat Ollama berjalan:

```text
Ollama is running
```

Anda juga dapat menampilkan daftar model yang terpasang secara lokal melalui endpoint tag *read-only*:

```bash
curl http://127.0.0.1:11434/api/tags
```

> **Tips Keamanan:** Pastikan Ollama tetap terikat ke `127.0.0.1` (localhost) pada komputer pribadi Anda. Jangan mengekspos port `11434` ke jaringan publik atau Wi-Fi yang tidak tepercaya tanpa konfigurasi firewall dan kontrol autentikasi yang tepat.

### Langkah 4: Bersihkan Ruang Disk

Ketika Anda ingin menghapus model yang tidak lagi dibutuhkan:

```bash
ollama rm llama3.2:1b
ollama list
```

## Uji Pemahaman

1. **Apa perbedaan antara `ollama pull` dan `ollama run`?**
   <details><summary>Tampilkan Jawaban</summary>
   <code>ollama pull</code> mengunduh model ke komputer Anda tanpa memulai obrolan, sedangkan <code>ollama run</code> memulai sesi obrolan interaktif (dan mengunduh modelnya terlebih dahulu jika belum tersimpan secara lokal).
   </details>

2. **Mengapa `http://127.0.0.1:11434` aman untuk pengujian lokal di laptop Anda sendiri?**
   <details><summary>Tampilkan Jawaban</summary>
   <code>127.0.0.1</code> adalah alamat <em>loopback</em> (localhost), yang berarti hanya perangkat lunak yang berjalan di komputer Anda sendiri yang dapat terhubung ke port tersebut secara default—bukan mesin lain di internet.
   </details>

3. **Mengapa pemula dengan laptop RAM 8 GB sebaiknya memulai dengan model 1B–3B parameter alih-alih model 70B?**
   <details><summary>Tampilkan Jawaban</summary>
   Model terkuantisasi 1B–3B hanya membutuhkan sekitar 1–2,5 GB penyimpanan dan RAM yang moderat, sehingga dapat berjalan mulus di laptop standar. Model 70B membutuhkan memori yang jauh lebih besar daripada yang dimiliki laptop standar.
   </details>

4. **Perintah apa yang menghapus model lokal yang tidak terpakai untuk mengembalikan ruang disk?**
   <details><summary>Tampilkan Jawaban</summary>
   <code>ollama rm &lt;model-name&gt;</code> menghapus model yang ditentukan dari penyimpanan lokal.
   </details>

## Bacaan Lanjutan

- [Ollama — Official Website & Downloads](https://ollama.com/)
- [Ollama — Official Documentation](https://github.com/ollama/ollama/tree/main/docs)
- [Ollama — Official Model Library](https://ollama.com/library)
- **Modul Berikutnya:** [06. Aplikasi Dasar AI dalam IT dan Keamanan Siber](/id/ai-llm/06-basic-ai-applications-in-it-and-cybersecurity/)
