---
title: "Large Language Models (LLMs)"
linkTitle: "03. Large Language Models"
weight: 30
description: "Panduan bahasa sederhana tentang Large Language Models: token, context window, prompt, parameter, prediksi token berikutnya, dan mengapa LLM terdengar yakin meski keliru."
level: "Basic"
tags:
  - ai
  - llm
  - tokens
  - prompts
  - basic
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Apa itu **Large Language Model (LLM)** dan apa yang dimaksud dengan kata "large" (besar).
- Arti sederhana dari **token**, **context window**, **prompt**, dan **parameter**.
- Bagaimana **prediksi token berikutnya** (*next-token prediction*) mengubah pola teks statistik menjadi jawaban yang lancar.
- Mengapa sebuah LLM dapat terdengar sangat yakin meskipun jawabannya salah.

### Mengapa Hal Ini Penting

Sebagian besar orang pertama kali mengenal AI melalui antarmuka obrolan LLM. Memahami cara kerja LLM dalam memproses teks menghilangkan kesan misterius, membantu Anda menulis *prompt* yang lebih jelas, dan mencegah Anda memperlakukan keluaran yang terdengar lancar sebagai fakta yang pasti benar.

### Prasyarat

- Telah menyelesaikan [02. Gambaran Umum Machine Learning](/id/ai-llm/02-machine-learning-overview/).

## Dasar-Dasar

**Large Language Model (LLM)** adalah model deep learning yang dilatih pada koleksi teks berukuran sangat besar—seperti buku, halaman web, dokumentasi, dan kode sumber—untuk mengenali pola statistik dalam bahasa manusia dan bahasa pemrograman.

Meskipun terasa sangat komunikatif, LLM **tidak** membaca pertanyaan, mencari fakta di ensiklopedia terverifikasi, lalu "berpikir" seperti manusia. Sebaliknya, pada intinya, LLM melakukan **next-token prediction** (prediksi token berikutnya): berdasarkan teks sejauh ini, model menghitung potongan teks kecil (**token**) mana yang paling mungkin muncul berikutnya, menambahkannya, dan mengulang langkah tersebut hingga respons selesai.

Karena model telah menyerap miliaran contoh tata bahasa, penjelasan, dan struktur kode, memprediksi satu token yang paling mungkin secara berurutan menghasilkan paragraf, ringkasan, dan skrip yang sangat koheren.

## Konsep Inti

### Cara Kerja Prediksi Token Berikutnya

```mermaid
flowchart LR
    P["Prompt Pengguna"] --> TK["Pecah menjadi Token"]
    TK --> LLM["Model LLM (Miliaran Parameter)"]
    LLM --> NX["Prediksi Token Berikutnya yang Paling Mungkin"]
    NX --> APP["Tambahkan Token ke Output"]
    APP -->|"Ulangi hingga selesai"| LLM
    APP -->|"Token berhenti tercapai"| OUT["Respons Teks Akhir"]
```

Sebagai contoh, jika Anda mengetik `"The default HTTPS port is"`, data pelatihan model berisi tak terhitung banyaknya dokumen teknis di mana `"443"` mengikuti frasa tersebut. Oleh karena itu, `"443"` memperoleh probabilitas sangat tinggi sebagai token berikutnya.

### Lima Istilah Penting LLM dalam Bahasa Sederhana

| Istilah | Arti dalam Bahasa Sederhana | Analogi Sehari-hari |
|---|---|---|
| **Prompt** | Instruksi, pertanyaan, atau konteks yang Anda kirim ke LLM | Pertanyaan atau ringkasan tugas yang Anda serahkan kepada rekan kerja |
| **Token** | Potongan teks kecil—sering berupa satu kata pendek utuh, bagian dari kata yang lebih panjang, atau tanda baca (rata-rata sekitar 3–4 karakter bahasa Inggris) | Kepingan puzzle individu atau suku kata yang dipakai untuk menyusun kalimat |
| **Context Window** | Jumlah maksimum token yang dapat "dilihat" model sekaligus (termasuk *prompt* Anda, riwayat percakapan, dan balasannya) | Ukuran meja kerja: setelah meja penuh, kertas yang lebih lama akan tergeser jatuh |
| **Parameters** | Miliaran bobot numerik yang dipelajari selama pelatihan (misalnya, `3B` = 3 miliar parameter, `70B` = 70 miliar parameter) | Kapasitas internal model untuk menyimpan pola bahasa yang telah dipelajari |
| **Temperature** | Pengaturan yang mengontrol seberapa terprediksi vs. kreatif pemilihan token (lebih rendah = lebih konsisten; lebih tinggi = lebih bervariasi) | Memutar kenop antara "ikuti jawaban paling aman" dan "coba penyusunan kalimat yang lebih bervariasi" |

### Memahami Ukuran Model (Parameter)

Anda akan sering melihat nama model dengan angka seperti `1B`, `3B`, `8B`, atau `70B`. Huruf `B` berarti **billion parameters** (miliar parameter):

- **Model yang lebih kecil (1B–8B):** Cepat, ringan, dan mampu berjalan secara lokal di laptop atau desktop modern. Sangat baik untuk ringkasan sederhana, penyusunan ulang kalimat, dan bantuan sintaks cepat.
- **Model yang lebih besar (30B–100B+):** Membutuhkan server bertenaga atau GPU cloud, namun umumnya menangani instruksi bernuansa, dokumen lebih panjang, dan penjelasan kompleks secara lebih akurat.

Parameter yang lebih banyak tidak menjamin kesempurnaan—bahkan model terbesar sekalipun tetap memprediksi teks yang paling mungkin, bukan memverifikasi kebenaran.

### Mengapa LLM Terdengar Yakin Meskipun Keliru

Hal yang sering mengejutkan pemula adalah melihat LLM menyebutkan opsi flag perintah yang sepenuhnya dikarang, judul buku palsu, atau jawaban subnet IP yang salah dengan nada tenang dan meyakinkan. Hal ini terjadi karena dua alasan sederhana:

1. **Kelancaran adalah tujuan pelatihannya:** LLM dioptimalkan untuk menghasilkan teks yang *terlihat dan terbaca seperti* jawaban yang masuk akal dan membantu dari data pelatihannya.
2. **Tidak ada pemeriksa kebenaran bawaan:** Kecuali terhubung ke alat atau basis data eksternal yang terverifikasi, model tidak "mengetahui" apakah suatu flag perintah tertentu benar-benar ada di versi Linux Anda—model hanya memprediksi token yang sering muncul di dokumentasi serupa.

Fenomena ini dikenal luas sebagai **halusinasi** (*hallucination* atau konfabulasi), dan Anda akan mempelajari cara praktis menanganinya pada [Modul 07](/id/ai-llm/07-ai-limitations-privacy-and-security-awareness/).

## Contoh Praktis

### Melihat Cara Teks Dipecah Menjadi Token

Meskipun tokenisasi persisnya berbeda-beda di tiap model, kata pendek yang umum biasanya bernilai 1 token, sedangkan kata yang lebih panjang atau teknis terpecah menjadi beberapa bagian:

```text
Contoh kalimat:
"Check systemd logs with journalctl."

Perkiraan pemecahan token:
["Check"] [" system"] ["d"] [" logs"] [" with"] [" journal"] ["ctl"] ["."]
Total: ~8 token
```

Karena **baik** *prompt* masukan Anda maupun keluaran model dihitung ke dalam **context window**, menempelkan file log sebanyak 50.000 baris ke model kecil akan melampaui *context window*-nya—menyebabkan baris-baris awal terpotong atau diabaikan.

### Menulis Prompt Pemula yang Jelas

Karena LLM memprediksi apa yang secara logis mengikuti *prompt* Anda, konteks yang jelas meningkatkan kualitas keluaran secara drastis. Bandingkan *prompt* yang samar dengan *prompt* yang terstruktur:

| Kualitas Prompt | Contoh Prompt | Mengapa Bekerja Lebih Baik (atau Lebih Buruk) |
|---|---|---|
| Samar | `"Explain DNS."` | Terlalu luas; jawabannya bisa terlalu tingkat lanjut atau melewatkan hal yang Anda butuhkan |
| Jelas & Terstruktur | `"Jelaskan bagaimana DNS menerjemahkan nama domain menjadi alamat IP dalam 5 langkah sederhana untuk pemula jaringan. Hindari jargon RFC tingkat lanjut."` | Menentukan topik, format (5 langkah), tingkat audiens (pemula), dan gaya bahasa |

### Daftar Periksa Kesadaran Context Window

Ketika obrolan yang panjang mulai kehilangan jejak instruksi sebelumnya:

1. **Mulai obrolan baru** saat beralih ke topik baru agar teks yang tidak terkait tidak memenuhi *context window*.
2. **Tempelkan hanya cuplikan yang relevan** (misalnya, 20 baris di sekitar pesan error) alih-alih seluruh file log.
3. **Sebutkan ulang batasan penting** (seperti versi sistem operasi) jika percakapan menjadi sangat panjang.

## Uji Pemahaman

1. **Apa yang dimaksud dengan "token" dalam konteks Large Language Model?**
   <details><summary>Tampilkan Jawaban</summary>
   Token adalah potongan teks kecil—seperti kata pendek, bagian dari kata yang lebih panjang, atau tanda baca—yang digunakan LLM untuk membaca masukan dan menghasilkan keluaran satu potongan pada satu waktu.
   </details>

2. **Apa yang terjadi jika percakapan melampaui *context window* milik LLM?**
   <details><summary>Tampilkan Jawaban</summary>
   Model tidak lagi dapat melihat token-token terlama yang keluar dari batas <em>context window</em>, sehingga model dapat melupakan instruksi, file, atau detail sebelumnya dari awal percakapan.
   </details>

3. **Apa arti "3B" pada nama model *open-weights*?**
   <details><summary>Tampilkan Jawaban</summary>
   Artinya model tersebut memiliki sekitar <strong>3 miliar parameter</strong> (bobot numerik internal yang dipelajari selama pelatihan).
   </details>

4. **Mengapa LLM dapat memberikan jawaban teknis yang salah namun terdengar sepenuhnya yakin?**
   <details><summary>Tampilkan Jawaban</summary>
   Karena LLM menghasilkan respons dengan memprediksi token berikutnya yang paling mungkin yang terlihat seperti teks yang lancar dan meyakinkan—bukan dengan memeriksa fakta terhadap sistem langsung yang terverifikasi.
   </details>

## Bacaan Lanjutan

- [IBM — What Are Large Language Models (LLMs)?](https://www.ibm.com/think/topics/large-language-models)
- [Google — Introduction to Generative AI](https://developers.google.com/machine-learning/resources/intro-genai)
- [NIST — AI Risk Management Framework: Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- **Modul Berikutnya:** [04. Konsep AI Lokal dan Cloud](/id/ai-llm/04-local-and-cloud-ai-concepts/)
