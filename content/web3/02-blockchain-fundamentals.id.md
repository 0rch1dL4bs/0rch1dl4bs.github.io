---
title: "Dasar-Dasar Blockchain"
linkTitle: "02. Dasar-Dasar Blockchain"
weight: 20
description: "Pahami bagaimana blok, hash kriptografis, node terdistribusi, serta konsensus Proof of Work vs. Proof of Stake menciptakan buku besar yang transparan dan tahan manipulasi."
level: "Basic"
tags:
  - web3
  - blockchain
  - hashing
  - consensus
  - basics
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Bagaimana sebuah **blok** mengelompokkan transaksi dan bagaimana **hash kriptografis** menautkan blok-blok menjadi sebuah rantai.
- Apa yang dilakukan **node terdistribusi** untuk menjaga buku besar tetap tersinkronisasi di seluruh dunia.
- Perbedaan tingkat tinggi antara konsensus **Proof of Work (PoW)** dan **Proof of Stake (PoS)**.
- Apa arti **immutability** (ketidakberubahan) dan **transparansi publik** dalam praktiknya — serta apa yang *tidak* dijamin oleh keduanya.

### Mengapa Ini Penting
Kata "blockchain" banyak digunakan dalam diskusi teknologi dan keamanan, sering kali sebagai istilah populer yang kabur maknanya. Mengetahui komponen pembangunnya yang sebenarnya — hash, catatan yang saling tertaut, node independen, dan aturan konsensus — membantu Anda mengevaluasi klaim secara objektif dan memahami mengapa sistem blockchain berperilaku sangat berbeda dari basis data tradisional.

### Prasyarat
- [01. Dasar-Dasar Cryptocurrency](/id/web3/01-cryptocurrency-fundamentals/)

---

## Konsep Dasar

Pada bentuknya yang paling sederhana, **blockchain** adalah buku besar digital *append-only* (hanya dapat ditambah) yang disusun dalam kelompok kronologis yang disebut **blok**. Alih-alih menyimpan catatan dalam satu basis data SQL milik perusahaan di mana seorang administrator dapat mengedit atau menghapus baris lama, blockchain menyalin buku besar tersebut ke ribuan komputer independen yang disebut **node**.

Dua sifat inti menjaga sistem ini tetap utuh:

1. **Penautan tahan manipulasi (*tamper-evident chaining*):** Setiap blok baru menyertakan sidik jari matematis yang unik — sebuah **hash kriptografis** — yang dihitung dari blok sebelumnya. Mengubah satu karakter saja pada blok lama akan mengubah nilai hash-nya dan memutus tautan ke setiap blok setelahnya.
2. **Kesepakatan terdistribusi (Konsensus):** Karena tidak ada satu administrator pun yang memegang kendali, jaringan menggunakan buku aturan bersama yang disebut **mekanisme konsensus** untuk menyepakati blok baru mana yang valid dan harus ditambahkan berikutnya.

---

## Konsep Inti

### Blok dan Penautan Hash Kriptografis

**Fungsi hash kriptografis** mengambil data masukan apa pun (kalimat, file, atau satu blok transaksi) dan mengubahnya menjadi rangkaian karakter dengan panjang tetap yang disebut **hash** atau **digest**.

Sifat utama hash kriptografis:
- **Deterministik:** Masukan yang persis sama selalu menghasilkan hash yang persis sama.
- **Efek longsor (*avalanche effect*):** Mengubah satu digit atau huruf saja akan mengubah seluruh keluaran hash secara drastis.
- **Satu arah (*one-way*):** Anda tidak dapat membalikkan hash kembali menjadi data aslinya.

Karena setiap blok menyimpan **Hash Blok Sebelumnya** di dalam *header*-nya, blok-blok tersebut membentuk rantai tak terputus hingga ke blok pertama (**Genesis Block**):

```mermaid
flowchart LR
    B1["Blok 1 (Genesis) | Prev: 0000... | Hash: 8f3a..."] --> B2["Blok 2 | Prev: 8f3a... | Hash: c41d..."]
    B2 --> B3["Blok 3 | Prev: c41d... | Hash: 9b0e..."]
```

Jika penyerang mengubah transaksi di **Blok 1**, hash Blok 1 berubah dari `8f3a...` menjadi nilai yang sama sekali berbeda. Kini **Blok 2** masih menunjuk ke `8f3a...`, sehingga ketidaksesuaian tersebut langsung terungkap oleh setiap node jujur di jaringan.

### Node Terdistribusi

**Node** hanyalah komputer yang menjalankan perangkat lunak blockchain. Siapa pun dengan komputer standar dan koneksi internet dapat menjalankan node pada jaringan publik. Node menjalankan tiga tugas utama:

1. **Menyimpan salinan buku besar** (*full node* menyimpan seluruh riwayat atau status yang terverifikasi).
2. **Memvalidasi aturan** — menolak transaksi dengan tanda tangan tidak valid atau saldo tidak mencukupi.
3. **Meneruskan data** — menyebarkan transaksi yang valid dan blok yang baru dibuat ke node rekanan (*peer nodes*) di seluruh dunia.

Karena ribuan node menyimpan salinan independen, menonaktifkan satu server atau pusat data tidak akan menjatuhkan jaringan.

### Mekanisme Konsensus: Proof of Work vs. Proof of Stake

Ketika banyak peserta ingin mengusulkan blok berikutnya pada saat yang bersamaan, bagaimana jaringan memilih satu versi riwayat yang sah tanpa penguasa pusat? Itulah tugas **konsensus**. Dua model yang paling banyak digunakan adalah **Proof of Work (PoW)** dan **Proof of Stake (PoS)**.

| Fitur | Proof of Work (PoW) | Proof of Stake (PoS) |
|---|---|---|
| **Pembuat Blok** | **Miner** menggunakan perangkat keras khusus | **Validator** yang mengunci (*staking*) coin asli |
| **Cara Blok Berikutnya Dipilih** | Miner pertama yang memecahkan teka-teki kriptografi yang sulit berhak mengusulkan blok | Protokol memilih validator secara acak semu berdasarkan bobot coin yang di-*stake* |
| **Pencegah Serangan** | Penyerangan membutuhkan listrik dan investasi perangkat keras khusus dalam jumlah besar | Validator yang berbuat curang dapat kehilangan sebagian coin yang di-*stake* ("*slashing*") |
| **Konsumsi Energi** | Tinggi (komputasi berkelanjutan) | Sangat rendah (perangkat keras server standar) |
| **Contoh Terkenal** | Bitcoin | Ethereum (sejak 2022) |

### Immutability dan Transparansi Publik

- **Immutability (Ketahanan terhadap Manipulasi):** Setelah sebuah blok tertimbun di bawah beberapa blok yang lebih baru, mengubahnya akan mengharuskan penulisan ulang seluruh blok berikutnya lebih cepat daripada gabungan seluruh jaringan global. Dalam praktiknya, catatan yang sudah terkonfirmasi di jaringan besar sangat sulit diubah.
- **Transparansi Publik (Pseudonimitas, Bukan Anonimitas):** Blockchain publik seperti Bitcoin dan Ethereum memungkinkan **siapa saja** memeriksa setiap blok, stempel waktu (*timestamp*), jumlah, dan alamat wallet. Meskipun alamat tidak menampilkan nama asli Anda secara langsung, alamat bersifat **pseudonim** — jika sebuah alamat pernah terhubung ke identitas Anda (misalnya melalui bursa yang teregulasi), seluruh riwayat transaksi pada alamat tersebut menjadi terlihat.
- **Garbage In, Garbage Out:** *Immutability* menjamin bahwa data yang tercatat tidak diubah secara diam-diam *setelah* ditulis. Hal ini **tidak** secara otomatis memverifikasi bahwa informasi *off-chain* yang dimasukkan ke blockchain memang benar sejak awal.

---

## Contoh Praktis

### Panduan 1: Bagaimana Manipulasi Memutus Rantai Hash

Bayangkan buku besar 3 blok yang disederhanakan di mana hash setiap blok bergantung pada data transaksinya dan hash sebelumnya:

```text
NORMAL CHAIN (VALID):
  Block #100 | Data: "Alice pays Bob 10"   | Prev: 4a19f0 | Hash: 7c22e1
  Block #101 | Data: "Bob pays Carol 4"    | Prev: 7c22e1 | Hash: 9d04b8
  Block #102 | Data: "Carol pays Dave 2"   | Prev: 9d04b8 | Hash: 1f88c3

TAMPERED CHAIN (INVALID):
  Block #100 | Data: "Alice pays Bob 1000" | Prev: 4a19f0 | Hash: e509a7  <-- Hash changed!
  Block #101 | Data: "Bob pays Carol 4"    | Prev: 7c22e1 | Hash: 9d04b8  <-- MISMATCH! Expects 7c22e1, saw e509a7
  Block #102 | Data: "Carol pays Dave 2"   | Prev: 9d04b8 | Hash: 1f88c3
```

Setiap node yang memeriksa salinan yang dimodifikasi ini melihat bahwa kolom `Prev` pada Blok `#101` (`7c22e1`) tidak lagi cocok dengan hash Blok `#100` yang dihitung ulang (`e509a7`), sehingga rantai yang dimanipulasi tersebut langsung ditolak.

### Panduan 2: Membaca Ringkasan Blok Publik

Saat Anda memeriksa blok mana pun di *block explorer* publik (*read-only*), Anda biasanya akan melihat bidang-bidang seperti berikut:

| Bidang | Contoh Nilai | Artinya |
|---|---|---|
| **Block Height** | `21,450,120` | Posisi berurutan blok ini di dalam rantai |
| **Timestamp** | `2025-01-15 14:22:11 UTC` | Waktu saat blok diusulkan |
| **Block Hash** | `0x8a4f...92c1` | Sidik jari unik blok ini |
| **Parent Hash** | `0x31bc...4e09` | Hash dari Blok `21,450,119` yang menautkan rantai |
| **Transactions** | `164 transactions` | Jumlah aksi pengguna yang dibundel ke dalam blok ini |
| **Proposer / Miner** | `Validator 0x9522...` | Peserta jaringan yang menyusun blok tersebut |

---

## Uji Pemahaman

1. **Apa yang menghubungkan satu blok ke blok sebelumnya dalam sebuah blockchain?**

<details>
<summary>Tampilkan Jawaban</summary>

Setiap blok memuat **hash kriptografis** dari blok sebelumnya di dalam *header*-nya. Karena setiap perubahan pada blok sebelumnya mengubah hash-nya, manipulasi akan langsung memutus tautan ke blok-blok berikutnya.

</details>

2. **Apa perbedaan utama antara cara Proof of Work dan Proof of Stake memilih pembuat blok berikutnya?**

<details>
<summary>Tampilkan Jawaban</summary>

**Proof of Work (PoW)** menggunakan teka-teki komputasi yang dipecahkan oleh *miner* dengan perangkat keras khusus. **Proof of Stake (PoS)** memilih *validator* yang mengunci (*stake*) cryptocurrency asli sebagai jaminan ekonomi, dengan konsumsi listrik yang jauh lebih rendah.

</details>

3. **Apakah blockchain publik seperti Bitcoin dan Ethereum sepenuhnya anonim?**

<details>
<summary>Tampilkan Jawaban</summary>

Tidak. Jaringan tersebut bersifat **pseudonim** dan transparan secara publik. Siapa pun dapat melihat setiap transaksi dan saldo yang terkait dengan suatu alamat, dan jika suatu alamat dikaitkan dengan identitas dunia nyata, seluruh riwayatnya dapat dilacak.

</details>

4. **Apakah memasukkan data ke blockchain otomatis membuktikan bahwa data tersebut benar di dunia nyata?**

<details>
<summary>Tampilkan Jawaban</summary>

Tidak. Blockchain membuat data yang tercatat tahan manipulasi *setelah* ditulis, tetapi tidak dapat secara independen menjamin bahwa informasi *off-chain* yang dimasukkan ke buku besar memang akurat sejak awal.

</details>

---

## Bacaan Lanjutan

- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Penjelasan mendasar yang terperinci mengenai *hashing*, blok, dan model konsensus.
- [Ethereum.org: Consensus Mechanisms](https://ethereum.org/en/developers/docs/consensus-mechanisms/) — Ringkasan konseptual yang jelas tentang Proof of Work dan Proof of Stake.
- [Bitcoin.org: How Does Bitcoin Work?](https://bitcoin.org/en/how-it-works) — Panduan pengantar mengenai blok, *mining*, dan buku besar publik.
- **Modul Berikutnya:** [03. Konsep Smart Contract](/id/web3/03-smart-contract-concepts/)