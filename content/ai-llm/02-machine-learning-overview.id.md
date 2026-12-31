---
title: "Gambaran Umum Machine Learning"
linkTitle: "02. Gambaran Umum ML"
weight: 20
description: "Pelajari secara intuitif cara kerja Machine Learning: dataset, training vs. inference, Supervised, Unsupervised, dan Reinforcement Learning, serta Deep Learning dan Neural Networks."
level: "Basic"
tags:
  - ai
  - machine-learning
  - deep-learning
  - neural-networks
  - basic
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Bagaimana sistem **Machine Learning (ML)** mempelajari pola dari *dataset* alih-alih aturan yang ditulis manual.
- Perbedaan antara **dataset**, **training** (pelatihan), dan **inference** (inferensi).
- Penjelasan intuitif mengenai **Supervised Learning**, **Unsupervised Learning**, dan **Reinforcement Learning**.
- Apa itu **Deep Learning** dan **Neural Networks** pada tingkat konseptual tanpa matematika rumit.

### Mengapa Hal Ini Penting

Large Language Models dibangun di atas fondasi Machine Learning dan Deep Learning. Memahami bagaimana model dilatih dan bagaimana model membuat prediksi (*inference*) menjelaskan mengapa kualitas data sangat penting, mengapa pelatihan model membutuhkan perangkat keras berat, dan mengapa menjalankan model yang sudah jadi jauh lebih cepat daripada melatihnya.

### Prasyarat

- Telah menyelesaikan [01. Dasar-Dasar Artificial Intelligence](/id/ai-llm/01-artificial-intelligence-fundamentals/).

## Dasar-Dasar

**Machine Learning (ML)** adalah cara membangun perangkat lunak dengan memperlihatkan banyak contoh kepada komputer (sebuah **dataset**) sehingga komputer dapat menyesuaikan pengaturan internalnya (**parameter** atau **bobot/weights**) secara otomatis hingga prediksinya akurat.

Bayangkan proses belajar mengenali email spam:

1. Anda mengumpulkan ribuan email masa lalu (**Dataset**).
2. Komputer mempelajari contoh-contoh tersebut berulang kali dan menyesuaikan pendeteksi pola internalnya (**Training**).
3. Anda menyimpan pendeteksi pola yang dihasilkan sebagai file yang disebut **Model**.
4. Ketika email baru masuk, model yang tersimpan mengevaluasinya dan mengeluarkan prediksi seperti "94% kemungkinan spam" (**Inference**).

Dua gagasan inti membuat Machine Learning jauh lebih mudah dipahami:

- **Garbage in, garbage out:** Jika dataset pelatihan sudah usang, tidak lengkap, atau bias, model yang dihasilkan akan mewarisi kekurangan yang sama.
- **Training vs. Inference:** Melatih model besar dapat memakan waktu berminggu-minggu pada perangkat keras pusat data khusus, sedangkan **inference** (menggunakan model yang sudah jadi untuk menjawab pertanyaan atau mengklasifikasikan item) dapat terjadi dalam hitungan milidetik hingga detik—terkadang bahkan di laptop biasa.

## Konsep Inti

### Siklus Hidup Machine Learning

```mermaid
flowchart LR
    D["Dataset Pelatihan (Contoh)"] --> T["Proses Training (Pelajari Pola)"]
    T --> M["Model Terlatih (Bobot Tersimpan)"]
    N["Input Baru yang Belum Dilihat"] --> I["Inference (Buat Prediksi)"]
    M --> I
    I --> O["Output (Label, Skor, atau Teks)"]
```

### Tiga Jenis Utama Machine Learning

Sebagian besar penjelasan ML untuk pemula mengelompokkan pendekatan pembelajaran ke dalam tiga kategori intuitif:

| Jenis Pembelajaran | Cara Belajarnya | Analogi Bahasa Sederhana | Contoh Umum |
|---|---|---|---|
| **Supervised Learning** | Belajar dari contoh **berlabel** (input dipasangkan dengan jawaban yang benar) | Belajar dengan kartu *flashcard* yang menampilkan pertanyaan di depan dan jawaban di belakang | Penyaringan spam, memprediksi harga rumah, mengklasifikasikan lalu lintas jaringan sebagai normal vs. mencurigakan |
| **Unsupervised Learning** | Menemukan kelompok atau pola tersembunyi dalam data **tanpa label** | Menyortir sekotak kabel campur berdasarkan bentuk dan warna tanpa diberi nama kategori terlebih dahulu | Pengelompokan pelanggan, pengklasteran peristiwa log serupa, mendeteksi perilaku dasar yang tidak biasa (deteksi anomali) |
| **Reinforcement Learning** | Belajar melalui *trial and error*, menerima **hadiah (reward)** untuk tindakan baik dan penalti untuk tindakan buruk | Melatih anjing dengan camilan saat melakukan trik yang benar | Bot pemain game, navigasi robotika, penyetelan halus (*fine-tuning*) asisten AI agar memberi respons yang lebih membantu |

### Deep Learning dan Neural Networks (Gambaran Intuitif)

**Neural Networks** (Jaringan Saraf Tiruan) adalah keluarga model Machine Learning yang terinspirasi secara longgar oleh cara neuron yang saling terhubung meneruskan sinyal di dalam otak. Dalam perangkat lunak, neural network terdiri atas lapisan-lapisan sakelar numerik sederhana (*node*) yang saling terhubung:

- **Input Layer (Lapisan Masukan):** Menerima data mentah yang diubah menjadi angka (piksel gambar, gelombang audio, atau potongan kata).
- **Hidden Layers (Lapisan Tersembunyi):** Menggabungkan fitur sederhana menjadi pola yang lebih kompleks. Pada jaringan gambar, lapisan awal mungkin mengenali tepian, lapisan tengah mengenali bentuk seperti roda atau jendela, dan lapisan yang lebih dalam mengenali sebuah "mobil".
- **Output Layer (Lapisan Keluaran):** Menghasilkan prediksi akhir (misalnya, "Mobil: 97%").

Ketika sebuah neural network memiliki **banyak** lapisan tersembunyi yang bertumpuk, hal itu disebut **Deep Learning**. Deep Learning unggul pada data tidak terstruktur—seperti gambar, audio, dan bahasa manusia—itulah sebabnya Large Language Models modern dibangun menggunakan deep neural networks.

```mermaid
flowchart LR
    In["Input Layer (Data Mentah)"] --> H1["Hidden Layer 1 (Pola Sederhana)"]
    H1 --> H2["Hidden Layer 2 (Fitur Gabungan)"]
    H2 --> Out["Output Layer (Prediksi Akhir)"]
```

## Contoh Praktis

### Mencocokkan Masalah IT dengan Jenis Pembelajaran ML

Saat mengevaluasi fitur IT atau keamanan dasar yang menggunakan Machine Learning, identifikasi gaya pembelajaran mana yang sesuai dengan tugasnya:

| Kasus Penggunaan IT atau Keamanan | Jenis ML yang Paling Mungkin | Apa yang Dibutuhkan Sistem |
|---|---|---|
| Mengategorikan tiket *helpdesk* ke dalam "Networking," "Hardware," atau "Account Access" | Supervised Learning | Ribuan tiket masa lalu yang sudah diberi label departemen yang benar |
| Mengelompokkan ribuan baris log firewall harian untuk melihat lonjakan tak biasa pada koneksi keluar | Unsupervised Learning | Log lalu lintas normal historis (tidak perlu label jenis serangan sebelumnya) |
| Mengajarkan pengontrol pendingin simulasi agar menjaga suhu ruang server tetap stabil dengan daya minimal | Reinforcement Learning | Lingkungan simulasi dengan skor hadiah untuk daya rendah dan suhu aman |

### Memeriksa Training vs. Inference di Alat Sehari-hari

Gunakan perbandingan cepat ini setiap kali Anda mendengar istilah teknis tentang perangkat keras AI atau file model:

- **Saat Anda mengunduh model *open-weights* ke laptop Anda:** Anda sedang mengunduh **model terlatih** agar mesin Anda dapat menjalankan **inference**. Anda *tidak* melatih model dari awal.
- **Saat sebuah perusahaan mengatakan model memiliki "knowledge cutoff" (batas waktu pengetahuan):** Batas waktu tersebut menandai kapan **dataset pelatihan** model berhenti diperbarui. Selama *inference*, model hanya mengetahui apa yang terekam dalam bobot pelatihan tersebut kecuali alat pencarian eksternal memberinya teks yang lebih baru.

## Uji Pemahaman

1. **Apa perbedaan antara *training* dan *inference* dalam Machine Learning?**
   <details><summary>Tampilkan Jawaban</summary>
   <strong>Training</strong> adalah proses ketika model mempelajari pola dari dataset dan menyesuaikan parameter internalnya. <strong>Inference</strong> adalah penggunaan model yang sudah terlatih untuk menghasilkan prediksi atau jawaban pada input baru yang belum pernah dilihat.
   </details>

2. **Jenis Machine Learning manakah yang menggunakan contoh berlabel berisi input dan jawaban benar yang sudah diketahui?**
   <details><summary>Tampilkan Jawaban</summary>
   <strong>Supervised Learning</strong> menggunakan data berlabel sehingga model dapat membandingkan tebakannya dengan jawaban benar yang sudah diketahui selama proses pelatihan.
   </details>

3. **Mengapa Deep Learning disebut "deep" (dalam)?**
   <details><summary>Tampilkan Jawaban</summary>
   Disebut "deep" karena neural network tersebut memiliki banyak lapisan tersembunyi (<em>hidden layers</em>) yang bertumpuk, sehingga mampu membangun konsep kompleks (seperti makna bahasa atau objek utuh) dari pola-pola yang lebih sederhana.
   </details>

4. **Jika sebuah organisasi melatih model perutean tiket menggunakan tiket historis yang berantakan dan salah label, apa yang kemungkinan akan terjadi?**
   <details><summary>Tampilkan Jawaban</summary>
   Model akan mempelajari pola yang tidak akurat tersebut dan membuat prediksi perutean yang tidak andal—sebuah contoh nyata dari prinsip "garbage in, garbage out".
   </details>

## Bacaan Lanjutan

- [Google — Machine Learning Crash Course (Introductory Modules)](https://developers.google.com/machine-learning/crash-course)
- [IBM — What Is Machine Learning?](https://www.ibm.com/think/topics/machine-learning)
- [IBM — What Is Deep Learning?](https://www.ibm.com/think/topics/deep-learning)
- **Modul Berikutnya:** [03. Large Language Models (LLMs)](/id/ai-llm/03-large-language-models/)
