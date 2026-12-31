---
title: "Dasar-Dasar Artificial Intelligence"
linkTitle: "01. Dasar-Dasar AI"
weight: 10
description: "Memahami apa itu Artificial Intelligence, perbedaan sistem berbasis aturan dan sistem pembelajaran, Narrow AI vs. konsep general, serta contoh AI di dunia nyata."
level: "Basic"
tags:
  - ai
  - fundamentals
  - narrow-ai
  - basic
---

## Pendahuluan

### Apa yang Akan Anda Pelajari

- Apa arti **Artificial Intelligence (AI)** dalam konteks komputasi praktis.
- Perbedaan antara **sistem berbasis aturan** (*rule-based systems*) tradisional dan **sistem berbasis pembelajaran** (*learning-based systems*).
- Perbedaan antara **Narrow AI** (AI di dunia nyata saat ini) dan **General AI** yang masih bersifat teoretis.
- Contoh AI sehari-hari yang sudah bekerja di dalam perangkat IT, ponsel, dan alat keamanan.

### Mengapa Hal Ini Penting

Istilah "AI" sering digunakan sebagai kata kunci pemasaran untuk teknologi yang sangat berbeda-beda. Sebelum bekerja dengan Large Language Model atau alat AI lokal, Anda memerlukan pemahaman yang jelas dan realistis tentang apa yang sebenarnya dilakukan AI—dan apa yang tidak dilakukannya.

### Prasyarat

- Pemahaman dasar menggunakan komputer dan peramban web (*web browser*).
- Tidak diperlukan latar belakang pemrograman atau matematika sebelumnya.

## Dasar-Dasar

**Artificial Intelligence (AI)** atau Kecerdasan Buatan adalah istilah payung dalam ilmu komputer untuk sistem perangkat lunak yang dirancang guna menjalankan tugas-tugas yang biasanya membutuhkan kecerdasan manusia, seperti mengenali suara, menerjemahkan bahasa, mengklasifikasikan gambar, atau meringkas teks.

AI bukanlah satu perangkat lunak tunggal atau mesin berpikir yang memiliki kesadaran. Sebaliknya, AI adalah bidang luas yang mencakup berbagai pendekatan—mulai dari pohon keputusan terprogram yang sederhana hingga sistem statistik yang mendeteksi pola dalam kumpulan data berukuran besar.

Salah satu cara paling jelas untuk memahami AI adalah dengan melihat bagaimana istilah-istilah utama berada di dalam satu sama lain:

- **Artificial Intelligence (AI):** Tujuan yang paling luas—membangun mesin yang mampu menjalankan tugas yang tampak cerdas.
- **Machine Learning (ML):** Bagian dari AI di mana perangkat lunak mempelajari pola dari data, bukan sekadar mengikuti aturan yang ditulis secara manual.
- **Deep Learning:** Bagian dari Machine Learning yang menggunakan *neural network* (jaringan saraf tiruan) berlapis-lapis untuk menangani data kompleks seperti gambar, audio, dan bahasa.
- **Generative AI & LLM:** Bagian dari Deep Learning yang berfokus pada pembuatan konten baru—seperti teks, kode, atau gambar—berdasarkan pola yang dipelajari selama pelatihan.

## Konsep Inti

### Keterkaitan Subbidang AI

```mermaid
flowchart TD
    AI["Artificial Intelligence (Bidang Luas)"] --> ML["Machine Learning (Belajar dari Data)"]
    AI --> RB["Sistem Berbasis Aturan (Logika If-Then Eksplisit)"]
    ML --> DL["Deep Learning (Neural Network Berlapis)"]
    DL --> GenAI["Generative AI (Membuat Teks, Gambar, Audio)"]
    GenAI --> LLM["Large Language Models (Asisten Teks & Kode)"]
```

### Sistem Berbasis Aturan vs. Sistem Pembelajaran

Perangkat lunak tradisional bergantung pada **aturan eksplisit** yang ditulis oleh programmer manusia. Jika Anda membuat filter spam menggunakan aturan, Anda mungkin memberi tahu komputer: *"Jika subjek berisi 'FREE PRIZE', pindahkan ke spam."* Cara ini berhasil sampai pengirim spam mengubah ejaannya menjadi *"FR33 PR1ZE."*

Sebaliknya, **sistem pembelajaran** mempelajari ribuan contoh berlabel "spam" dan "bukan spam" serta menemukan pola statistiknya sendiri—seperti kombinasi kata, perilaku pengirim, dan pemformatan—sehingga mampu beradaptasi dengan variasi yang belum pernah dilihat kata demi kata sebelumnya.

| Fitur | Sistem Berbasis Aturan | Sistem AI Berbasis Pembelajaran |
|---|---|---|
| Cara perilaku ditentukan | Aturan `if / then` yang ditulis manusia | Pola yang dipelajari dari data contoh |
| Prediktabilitas | Sangat tinggi; mengikuti logika persis | Probabilistik; menghasilkan keluaran tebakan terbaik |
| Menangani variasi baru | Kesulitan kecuali aturan diperbarui secara manual | Lebih adaptif terhadap input baru yang serupa |
| Kemudahan *debugging* | Mudah melacak aturan mana yang aktif | Lebih sulit menjelaskan setiap keputusan tunggal |
| Contoh umum di IT | ACL firewall dasar, ambang batas peringatan sederhana | Filter spam modern, asisten suara, LLM |

### Narrow AI vs. Konsep General AI

Hampir semua sistem AI yang digunakan di dunia nyata saat ini adalah **Narrow AI** (juga disebut **Weak AI**):

- **Narrow AI:** Dibangun untuk menjalankan serangkaian tugas spesifik dengan baik—seperti mentranskripsi audio, merekomendasikan rute di peta, mendeteksi penipuan kartu kredit, atau menghasilkan respons teks. Bahkan chatbot yang mengesankan pun merupakan Narrow AI: mereka memprediksi pola bahasa, bukan benar-benar memahami dunia fisik.
- **Artificial General Intelligence (AGI):** Konsep teoretis tentang mesin yang dapat belajar dan bernalar di berbagai tugas intelektual sefleksibel manusia. AGI belum ada saat ini; memahami hal ini membantu menjaga ekspektasi tetap realistis saat mengevaluasi alat AI.

### Contoh AI di Dunia Nyata Sehari-hari

Anda sudah berinteraksi dengan sistem Narrow AI setiap hari, sering kali tanpa menyadarinya:

| Kategori | Contoh Dunia Nyata | Apa yang Dilakukan AI |
|---|---|---|
| Komunikasi | Filter spam dan phishing email | Menilai pesan masuk berdasarkan pola bahasa dan metadata yang mencurigakan |
| Navigasi | Aplikasi lalu lintas dan rute | Memprediksi waktu tempuh dari pola kecepatan jalan historis dan *real-time* |
| Aksesibilitas | Teks langsung (*live captions*) dan *speech-to-text* | Mengonversi gelombang suara ucapan menjadi teks tertulis |
| Keuangan | Peringatan penipuan bank | Menandai transaksi kartu yang tidak biasa dibandingkan perilaku belanja normal |
| IT & Produktivitas | Saran pencarian dan asisten teks | Memprediksi kueri yang mungkin dicari, meringkas catatan, atau menjelaskan teks teknis |

## Contoh Praktis

### Mengidentifikasi AI vs. Otomasi Non-AI di IT

Tidak semua alat IT yang terotomatisasi adalah AI. Saat meninjau alat di tempat kerja atau *home lab*, gunakan pemeriksaan klasifikasi cepat berikut:

| Skenario | Otomasi Berbasis Aturan atau AI Pembelajaran? | Mengapa? |
|---|---|---|
| Tugas `cron` mencadangkan `/etc` setiap malam pukul 02:00 | Otomasi Berbasis Aturan | Berjalan pada jadwal tetap tanpa pembelajaran atau prediksi statistik |
| Firewall memblokir port TCP 23 (Telnet) | Otomasi Berbasis Aturan | Menerapkan aturan eksplisit dari administrator |
| Gateway email menandai pesan faktur asing sebagai mencurigakan | AI Pembelajaran (ditambah aturan) | Mengevaluasi pola bahasa dan anomali pengirim yang dipelajari dari data sebelumnya |
| LLM lokal meringkas catatan rilis 10 halaman menjadi 5 poin ringkas | AI Pembelajaran (Generative AI) | Menggunakan pola yang dipelajari dari kumpulan data teks besar untuk membuat ringkasan |

### Daftar Periksa Model Mental Pemula

Sebelum mengandalkan alat apa pun yang berlabel "bertenaga AI", ajukan tiga pertanyaan praktis:

1. **Tugas sempit spesifik apa yang menjadi rancangan alat ini?** (Klasifikasi, transkripsi, pencarian, atau pembuatan teks?)
2. **Apakah keluarannya bersifat pasti atau probabilistik?** (Pemeriksaan berbasis aturan bersifat pasti; prediksi AI bisa keliru dan perlu ditinjau.)
3. **Apa yang terjadi jika alat ini membuat kesalahan?** (Rekomendasi film yang sedikit meleset tidak berbahaya; perintah firewall yang salah dapat memutus akses jaringan.)

## Uji Pemahaman

1. **Apa perbedaan utama antara sistem berbasis aturan dan sistem AI berbasis pembelajaran?**
   <details><summary>Tampilkan Jawaban</summary>
   Sistem berbasis aturan mengikuti instruksi eksplisit yang ditulis manusia (seperti aturan <code>if/then</code>), sedangkan sistem berbasis pembelajaran mengidentifikasi pola statistik dari data contoh untuk menangani input baru yang belum pernah dilihat.
   </details>

2. **Apakah chatbot AI dan asisten suara saat ini merupakan contoh Narrow AI atau Artificial General Intelligence (AGI)?**
   <details><summary>Tampilkan Jawaban</summary>
   Keduanya adalah contoh <strong>Narrow AI</strong>. Meskipun mampu menangani berbagai tugas bahasa, sistem tersebut bekerja melalui prediksi pola statistik, bukan penalaran umum setingkat manusia di semua domain.
   </details>

3. **Sebuah skrip Linux secara otomatis menghapus file log yang berusia lebih dari 30 hari. Apakah ini contoh AI?**
   <details><summary>Tampilkan Jawaban</summary>
   Bukan. Itu adalah otomasi berbasis aturan standar yang mengikuti kondisi tetap (usia file lebih dari 30 hari), bukan sistem yang belajar dari data.
   </details>

4. **Mengapa penting untuk mengingat bahwa keluaran AI bersifat probabilistik?**
   <details><summary>Tampilkan Jawaban</summary>
   Karena sistem probabilistik menghasilkan prediksi tebakan terbaik, bukan fakta yang dijamin kebenarannya. Memahami hal ini mengingatkan pengguna untuk selalu memverifikasi keluaran AI sebelum mengambil tindakan dalam pekerjaan IT atau keamanan.
   </details>

## Bacaan Lanjutan

- [IBM — What Is Artificial Intelligence (AI)?](https://www.ibm.com/think/topics/artificial-intelligence)
- [Google — Introduction to AI Learning Resources](https://ai.google/education/)
- [Stanford HAI — Artificial Intelligence Index & Explainers](https://hai.stanford.edu/)
- [NIST — Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://www.nist.gov/itl/ai-risk-management-framework)
- **Modul Berikutnya:** [02. Gambaran Umum Machine Learning](/id/ai-llm/02-machine-learning-overview/)
