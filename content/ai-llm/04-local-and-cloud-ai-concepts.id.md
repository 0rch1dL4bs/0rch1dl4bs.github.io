---
title: "Konsep AI Lokal dan Cloud"
linkTitle: "04. AI Lokal & Cloud"
weight: 40
description: "Bandingkan aplikasi web dan API Cloud AI dengan menjalankan LLM open-weights secara lokal, mencakup privasi, perangkat keras (CPU/RAM/VRAM), biaya, akses offline, dan kualitas model."
level: "Basic"
tags:
  - ai
  - llm
  - cloud-ai
  - local-ai
  - hardware
  - basic
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Bagaimana layanan **Cloud AI** (aplikasi web dan API) berbeda dari **Local AI** (model *open-weights* yang berjalan di perangkat Anda sendiri).
- Dasar-dasar perangkat keras yang memengaruhi kinerja AI lokal: **CPU**, **RAM**, dan **GPU VRAM**.
- Pertukaran (*trade-off*) utama dalam hal **privasi data**, **biaya**, **ketersediaan offline**, dan **kualitas model**.
- Cara menentukan kapan alat cloud atau model lokal lebih cocok untuk tugas pemula.

### Mengapa Hal Ini Penting

Memilih di mana model AI dijalankan adalah keputusan IT praktis sekaligus keputusan privasi. Mengetahui ke mana *prompt* Anda bepergian—melintasi internet ke server penyedia atau tetap sepenuhnya di mesin Anda sendiri—sangat penting sebelum menggunakan AI dengan catatan pribadi atau informasi tempat kerja.

### Prasyarat

- Telah menyelesaikan [03. Large Language Models (LLMs)](/id/ai-llm/03-large-language-models/).

## Dasar-Dasar

Setiap kali Anda mengirim *prompt* ke LLM, **inference** harus dijalankan di suatu komputer. Ada dua pendekatan deployment utama:

1. **Cloud AI:** Anda mengetik ke dalam aplikasi peramban atau mengirim permintaan API melalui HTTPS ke pusat data jarak jauh milik penyedia. Penyedia menjalankan model yang sangat besar di rak GPU enterprise dan mengalirkan respons kembali ke layar Anda.
2. **Local AI:** Anda mengunduh file **model open-weights** ke laptop, desktop, atau server *home lab* Anda sendiri dan menjalankannya dengan perangkat lunak lokal (seperti Ollama). *Prompt* Anda dan balasan model tidak pernah meninggalkan perangkat Anda.

Perhatikan istilah **model open-weights**: artinya bobot numerik terlatih dari model tersebut telah dipublikasikan sehingga siapa pun dapat mengunduh dan menjalankannya secara lokal di bawah lisensi model tersebut.

## Konsep Inti

### Alur Data: Cloud AI vs. Local AI

```mermaid
flowchart TD
    subgraph Cloud["Alur Kerja Cloud AI"]
        U1["Komputer Anda"] -->|"Prompt melalui Internet (HTTPS)"| S1["Server Cloud Penyedia (GPU Enterprise)"]
        S1 -->|"Respons melalui Internet"| U1
    end

    subgraph Local["Alur Kerja Local AI"]
        U2["Komputer Anda (Localhost)"] -->|"Prompt tetap di perangkat"| M2["Runtime Lokal + Bobot Model (CPU / RAM / GPU)"]
        M2 -->|"Respons tetap di perangkat"| U2
    end
```

### Perbandingan Berdampingan

| Dimensi | Cloud AI (Aplikasi Web & API) | Local AI (Open-Weights di Perangkat Anda) |
|---|---|---|
| **Privasi & Lokasi Data** | *Prompt* dikirim ke server eksternal dan diatur oleh ketentuan privasi penyedia | *Prompt* tetap 100% di mesin Anda (ideal untuk catatan belajar offline atau pribadi) |
| **Perangkat Keras yang Dibutuhkan** | Hampir tidak ada—peramban atau klien ringan apa pun dapat bekerja | Bergantung pada ukuran model; membutuhkan RAM atau GPU VRAM yang cukup |
| **Model Biaya** | Tingkat gratis dengan batas, langganan bulanan, atau penagihan API per token | Gratis dijalankan setelah Anda memiliki perangkat kerasnya (ditambah biaya listrik) |
| **Ketersediaan Offline** | Membutuhkan koneksi internet yang aktif | Bekerja sepenuhnya offline setelah model diunduh |
| **Kualitas & Ukuran Model** | Akses ke model terdepan berukuran raksasa dengan penalaran kuat | Model yang lebih kecil (1B–8B di laptop) cepat dan berguna, meski kurang mumpuni untuk tugas kompleks |
| **Pemeliharaan** | Penyedia menangani pembaruan, *uptime*, dan penskalaan | Anda memasang runtime, mengunduh model, dan mengelola ruang disk |

### Dasar Perangkat Keras untuk AI Lokal (CPU, RAM, VRAM)

Menjalankan LLM secara lokal sebagian besar bergantung pada **kapasitas memori** dan **kecepatan memori**, karena komputer harus memuat bobot model ke dalam memori untuk menghasilkan setiap token:

- **RAM (Memori Sistem):** Saat berjalan di laptop standar tanpa GPU khusus, model dimuat ke dalam RAM sistem dan berjalan di **CPU**. Untuk model kecil 1B–3B, RAM 8 GB hingga 16 GB biasanya sudah cukup.
- **VRAM (Memori Video GPU):** Kartu grafis khusus (GPU) memiliki *bandwidth* memori yang jauh lebih cepat daripada RAM sistem standar. Jika sebuah model muat sepenuhnya di dalam **VRAM** GPU, pembuatan teks jauh lebih cepat dibandingkan eksekusi CPU saja.
- **Ruang Disk:** File bobot model biasanya memakan sekitar **1 GB hingga 5 GB** untuk model pemula berukuran kecil (1B–8B parameter) dan jauh lebih besar untuk model berukuran besar.
- **Kuantisasi / Quantization (Catatan Bahasa Sederhana):** Runtime lokal umumnya mendistribusikan model dalam format **terkuantisasi** (terkompresi). Kuantisasi mengecilkan ukuran file dan penggunaan memori—misalnya, memperkecil model 3B menjadi sekitar 2 GB—dengan hanya sedikit pengorbanan presisi, sehingga eksekusi di laptop menjadi praktis.

| Pengaturan Perangkat Keras Umum | Ukuran Model Pemula yang Direkomendasikan | Pengalaman yang Diharapkan |
|---|---|---|
| Laptop standar (8–16 GB RAM, CPU saja) | Model terkuantisasi 1B–3B parameter | Kecepatan baca yang layak pakai; bagus untuk belajar dan tanya jawab cepat |
| Laptop/desktop modern (16–32 GB RAM atau *unified memory* Apple Silicon) | Model terkuantisasi 3B–8B parameter | Kecepatan harian yang mulus untuk ringkasan dan penjelasan |
| Desktop dengan GPU khusus (8–12 GB VRAM) | Model terkuantisasi 3B–8B parameter | Pembuatan token cepat, hampir instan |

## Contoh Praktis

### Memilih Antara Cloud AI dan Local AI

Gunakan panduan keputusan sederhana ini saat memilih tempat menjalankan tugas pemula:

| Tugas | Pilihan Lebih Tepat | Alasan |
|---|---|---|
| Mempelajari konsep jaringan umum (seperti perbedaan TCP dan UDP) | Cloud ataupun Lokal | Tidak ada data sensitif yang terlibat; keduanya menjelaskan konsep publik dengan baik |
| Mempraktikkan perintah LLM di kereta atau di *home lab* tanpa internet (*air-gapped*) | Local AI | Bekerja sepenuhnya offline tanpa memerlukan internet |
| Meninjau catatan *home-lab* pribadi atau kerangka studi internal yang telah disanitasi | Local AI | Menjaga data tetap di mesin Anda sendiri alih-alih mengirimkannya ke pihak ketiga |
| Menjelaskan contoh kode *open-source* publik multi-file yang rumit | Cloud AI (atau model *hosted* yang lebih besar) | Model cloud yang lebih besar menangani konteks panjang dan detail kompleks dengan lebih andal |
| Memproses kata sandi, kunci privat (*private keys*), atau data rahasia perusahaan | **Bukan Keduanya (Jangan tempelkan ke AI publik; ikuti kebijakan perusahaan)** | Rahasia sensitif tidak boleh dimasukkan ke alat AI yang tidak disetujui |

### Memperkirakan Apakah Model Kecil Muat di Mesin Anda

Sebelum mengunduh model lokal, periksa dua angka di komputer Anda:

1. **Ruang disk kosong yang tersedia:** Sisakan setidaknya 5–10 GB ruang kosong agar pengunduhan model 2 GB tidak memenuhi penyimpanan Anda.
2. **Memori kosong yang tersedia (RAM/VRAM):** Sisakan cukup RAM untuk sistem operasi dan peramban Anda (misalnya, pada laptop dengan RAM 8 GB, pilih model berukuran ~1 GB–2 GB seperti model terkuantisasi 1B atau 3B).

## Uji Pemahaman

1. **Apa keunggulan privasi utama dari menjalankan LLM *open-weights* secara lokal dibandingkan menggunakan situs web AI cloud publik?**
   <details><summary>Tampilkan Jawaban</summary>
   Dengan LLM lokal, <em>prompt</em> Anda dan respons yang dihasilkan tetap sepenuhnya berada di komputer Anda sendiri, bukan dikirimkan melalui internet ke server penyedia pihak ketiga.
   </details>

2. **Mengapa GPU khusus dengan VRAM yang cukup biasanya menjalankan LLM lokal jauh lebih cepat daripada CPU saja?**
   <details><summary>Tampilkan Jawaban</summary>
   GPU dirancang untuk beban kerja numerik paralel dan memiliki <em>bandwidth</em> memori yang jauh lebih tinggi daripada RAM sistem standar, sehingga model dapat membaca bobotnya dan memprediksi token jauh lebih cepat.
   </details>

3. **Dalam bahasa sederhana, apa fungsi kuantisasi (*quantization*) untuk model lokal?**
   <details><summary>Tampilkan Jawaban</summary>
   Kuantisasi mengompresi bobot numerik model sehingga model menggunakan lebih sedikit ruang disk dan lebih sedikit RAM/VRAM, memungkinkan laptop yang lebih kecil menjalankan model yang tadinya terlalu besar.
   </details>

4. **Opsi deployment manakah yang bekerja tanpa koneksi internet setelah penyiapan selesai?**
   <details><summary>Tampilkan Jawaban</summary>
   <strong>Local AI</strong> bekerja sepenuhnya offline setelah runtime dan file model selesai diunduh.
   </details>

## Bacaan Lanjutan

- [Ollama — Official Documentation & Model Library](https://ollama.com/library)
- [IBM — Open-Source and Open-Weights AI Overview](https://www.ibm.com/think/topics/open-source-ai)
- [NIST — Cloud Computing & AI Risk Context](https://www.nist.gov/itl/ai-risk-management-framework)
- **Modul Berikutnya:** [05. Pengenalan Ollama dan LLM Lokal](/id/ai-llm/05-introduction-to-ollama-and-local-llm/)
