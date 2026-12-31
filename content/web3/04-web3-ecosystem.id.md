---
title: "Ekosistem Web3"
linkTitle: "04. Ekosistem Web3"
weight: 40
description: "Jelajahi evolusi dari Web1 dan Web2 ke Web3, serta pahami dApps, jaringan Layer 1 vs. Layer 2, block explorer, penyimpanan terdesentralisasi, dan konsep identitas digital."
level: "Basic"
tags:
  - web3
  - dapps
  - layer-2
  - block-explorer
  - basics
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Bagaimana internet berevolusi melalui **Web1**, **Web2**, dan **Web3**.
- Apa yang membuat **aplikasi terdesentralisasi (dApp)** berbeda dari aplikasi web standar.
- Perbedaan tingkat tinggi antara blockchain **Layer 1** dan jaringan penskalaan **Layer 2**.
- Bagaimana **block explorer**, **penyimpanan terdesentralisasi**, dan **identitas terdesentralisasi** berperan dalam ekosistem ini.

### Mengapa Ini Penting
"Web3" lebih luas daripada sekadar satu cryptocurrency. Istilah ini menggambarkan ekosistem jaringan, antarmuka web, lapisan penskalaan, alat penyimpanan, dan standar identitas yang dibangun di sekitar buku besar terdesentralisasi. Mengenali bagian-bagian ini membantu Anda memahami bagaimana situs web Web3 sehari-hari terhubung ke blockchain di balik layar — dan bagian mana yang benar-benar terdesentralisasi versus yang masih berjalan di server web biasa.

### Prasyarat
- [03. Konsep Smart Contract](/id/web3/03-smart-contract-concepts/)

---

## Konsep Dasar

Untuk memahami apa yang dimaksud dengan "Web3", ada baiknya melihat tiga fase utama World Wide Web:

- **Web1 (Read-Only / Hanya Baca, ~1990-an–awal 2000-an):** Situs web informasi statis yang dikelola oleh universitas, media berita, dan individu. Pengunjung sebagian besar hanya membaca konten tanpa masuk akun (*login*) atau memublikasikan konten.
- **Web2 (Platform Read-Write / Baca-Tulis, ~pertengahan 2000-an–sekarang):** Jejaring sosial interaktif, aplikasi cloud, dan platform e-commerce. Pengguna membuat konten dan berkolaborasi, sementara perusahaan platform besar mengendalikan akun, basis data, dan monetisasi.
- **Web3 (Konsep Read-Write-Own / Baca-Tulis-Miliki):** Ekosistem yang berupaya menggabungkan aplikasi web interaktif dengan **jaringan terdesentralisasi**, di mana pengguna melakukan autentikasi menggunakan wallet kriptografis dan memegang aset atau catatan digital di buku besar terbuka, alih-alih di dalam basis data satu perusahaan saja.

Pada kenyataannya, Web3 tidak menggantikan Web2 dalam semalam. Sebagian besar alat Web3 masih sangat bergantung pada teknologi internet yang sudah dikenal seperti DNS, HTTPS, dan peramban web standar.

---

## Konsep Inti

### Perbandingan Web1 vs. Web2 vs. Web3

| Dimensi | Web1 | Web2 | Web3 |
|---|---|---|---|
| **Mode Utama** | Baca (*Read*) | Baca & Tulis (*Read & Write*) | Baca, Tulis & Kepemilikan Terverifikasi (*Read, Write & Verifiable Ownership*) |
| **Akun Pengguna** | Jarang dibutuhkan | Nama pengguna/kata sandi per platform atau SSO | Alamat wallet kriptografis |
| **Penyimpanan Data & Status** | Server web statis | Basis data cloud terpusat milik perusahaan | Buku besar publik bersama + penyimpanan terdesentralisasi/hibrida |
| **Keunggulan Utama** | Standar terbuka, publikasi sederhana | Pengalaman pengguna kaya, skala global cepat | Akses terbuka, aturan transparan, aset portabel |
| **Kompromi Utama** | Interaktivitas terbatas | Keterikatan platform (*lock-in*) dan kendali terpusat | Tanggung jawab pengguna lebih besar dan batas skalabilitas |

### Aplikasi Terdesentralisasi (dApps)

Sebuah **dApp** tampak seperti situs web biasa di peramban Anda, tetapi *backend*-nya bekerja secara berbeda dari aplikasi web tradisional:

```mermaid
flowchart LR
    U["Peramban Pengguna + Wallet"] --> FE["Frontend Web (HTML/JS)"]
    FE --> RPC["Node Blockchain / Gateway"]
    RPC --> SC["Smart Contract di Blockchain"]
    FE -.-> ST["Penyimpanan Terdesentralisasi (mis. IPFS)"]
```

- **Frontend:** Halaman web biasa yang Anda kunjungi melalui HTTPS. Penting untuk diketahui, antarmuka situs web dApp tetap dapat di-hosting di server terpusat — artinya situs web yang diretas dapat menipu pengguna meskipun blockchain di baliknya aman.
- **Logika Backend:** Transfer aset inti dan perubahan status ditangani oleh **Smart Contract** di blockchain alih-alih basis data perusahaan pribadi.

### Jaringan Layer 1 vs. Layer 2

Blockchain dasar yang populer dapat menjadi padat dan mahal ketika jutaan pengguna mengirimkan transaksi secara bersamaan. Untuk menangani lebih banyak aktivitas tanpa mengorbankan keamanan inti, ekosistem mengembangkan model dua tingkat:

| Fitur | Layer 1 (Blockchain Dasar) | Layer 2 (Jaringan Penskalaan) |
|---|---|---|
| **Peran** | Fondasi penyelesaian (*settlement*) dan keamanan inti | Lapisan eksekusi berkecepatan tinggi yang dibangun di atas Layer 1 |
| **Kecepatan Transaksi** | Lebih lambat (memprioritaskan desentralisasi global) | Konfirmasi lebih cepat |
| **Biaya Umum** | Lebih tinggi saat permintaan puncak | Jauh lebih rendah per transaksi |
| **Cara Kerja Keamanan** | Diamankan langsung oleh *miner* atau *validator*-nya sendiri | Menggabungkan (*batch*) banyak transaksi dan mengirim ringkasan/bukti kembali ke Layer 1 |
| **Contoh** | Bitcoin, Ethereum | Lightning Network (di Bitcoin); jaringan Rollup seperti Arbitrum, Optimism, atau Base (di Ethereum) |

Bayangkan **Layer 1** sebagai pengadilan kliring internasional berkeamanan tinggi dan **Layer 2** sebagai jalur ekspres yang menggabungkan ratusan tanda terima harian bersama-sama sebelum menambatkan ringkasan akhirnya kembali ke Layer 1.

### Pilar Pendukung Ekosistem

1. **Block Explorer:** Mesin pencari publik *read-only* untuk blockchain (seperti Etherscan untuk Ethereum atau Mempool.space untuk Bitcoin). Siapa pun dapat menempelkan alamat wallet atau ID transaksi untuk memeriksa saldo, biaya, stempel waktu, dan status konfirmasi — tanpa perlu membuat akun atau menghubungkan wallet.
2. **Penyimpanan Terdesentralisasi:** Menyimpan file berukuran besar (gambar, video, dokumen) secara langsung di blockchain sangatlah mahal. Sebagai gantinya, proyek sering menyimpan file di jaringan konten *peer-to-peer* seperti **IPFS (InterPlanetary File System)**, di mana file dialamatkan berdasarkan hash kriptografisnya alih-alih lokasi satu server, dan hanya menyimpan tautan referensi kecilnya secara *on-chain*.
3. **Identitas & Penamaan Terdesentralisasi:** Alamat wallet heksadesimal yang panjang seperti `0x71C7...89A2` sulit dibaca oleh manusia. Layanan penamaan (seperti ENS — Ethereum Name Service) memetakan nama yang mudah dibaca manusia seperti `alice.eth` ke alamat wallet, mirip dengan cara DNS memetakan nama domain ke alamat IP. Standar **Decentralized Identifier (DID)** yang lebih luas juga mengeksplorasi cara agar pengguna dapat memegang kredensial digital terverifikasi (seperti ijazah universitas) tanpa bergantung pada satu penyedia *login* saja.

---

## Contoh Praktis

### Panduan 1: Membaca Transaksi Publik di Block Explorer (Read-Only)

Misalkan seseorang mengirimkan hash transaksi (TxID) kepada Anda untuk mengonfirmasi pembayaran. Anda dapat memeriksanya dengan aman di peramban mana pun menggunakan *block explorer* tepercaya — **koneksi wallet tidak pernah diperlukan** hanya untuk melihat data publik:

```text
Transaction Hash : 0x4b9e...7f12
Status           : Confirmed (Finalized)
Block            : 21,451,008  (32 block confirmations)
Timestamp        : 2025-01-16 09:15:40 UTC
From             : 0x1a2b...9c0d
To               : 0x8f7e...3b2a
Value            : 0.25 ETH
Transaction Fee  : 0.00042 ETH
```

Hal yang perlu diverifikasi saat memeriksa tanda terima:
- **Status:** Harus bertuliskan `Success` / `Confirmed`, bukan `Pending` atau `Failed`.
- **Network:** Pastikan Anda melihat blockchain yang tepat (misalnya, Ethereum Mainnet vs. jaringan Layer 2 vs. jaringan uji coba/*testnet* yang tidak bernilai nyata).
- **To Address & Value:** Konfirmasi bahwa alamat tujuan dan jumlah persisnya sesuai dengan yang diharapkan.

### Panduan 2: Mengenali Bagian Terpusat vs. Terdesentralisasi pada Aplikasi Web3

Sebelum mempercayai situs web Web3 mana pun, pisahkan lapisannya secara mental:
- **Domain & UI Situs Web (`app.example.org`):** Menggunakan DNS Web2 dan hosting web standar (dapat dipalsukan atau dibajak seperti situs web lainnya).
- **Logika Smart Contract:** Berada di blockchain publik dan mengikuti aturan yang transparan.
- **Penanda Tangan Wallet (*Wallet Signer*):** Berjalan secara lokal di perangkat Anda dan meminta persetujuan eksplisit sebelum apa pun dikirim ke jaringan.

---

## Uji Pemahaman

1. **Apa pergeseran inti dari Web2 ke Web3?**

<details>
<summary>Tampilkan Jawaban</summary>

Web2 bergantung pada platform terpusat yang mengendalikan akun pengguna, data, dan aset digital di dalam basis data pribadi. Web3 memperkenalkan jaringan terdesentralisasi dan akun berbasis wallet sehingga aset digital dan aturan aplikasi inti dapat berjalan di buku besar terbuka bersama.

</details>

2. **Mengapa jaringan Layer 2 diciptakan di atas blockchain Layer 1?**

<details>
<summary>Tampilkan Jawaban</summary>

Blockchain Layer 1 bisa menjadi lambat dan mahal saat lalu lintas tinggi. Jaringan Layer 2 memproses transaksi lebih cepat dan lebih murah dengan menggabungkan aktivitas serta secara berkala menambatkan ringkasannya kembali ke keamanan Layer 1.

</details>

3. **Apakah Anda perlu menghubungkan wallet cryptocurrency untuk melihat transaksi di block explorer?**

<details>
<summary>Tampilkan Jawaban</summary>

Tidak. *Block explorer* adalah alat pencarian publik yang bersifat **read-only**. Anda tidak pernah perlu menghubungkan wallet atau menandatangani apa pun hanya untuk memeriksa alamat, blok, atau status transaksi.

</details>

4. **Mengapa aplikasi Web3 biasanya menyimpan gambar atau file besar di sistem seperti IPFS alih-alih langsung di dalam blok blockchain?**

<details>
<summary>Tampilkan Jawaban</summary>

Setiap *full node* harus mereplikasi data blockchain, sehingga penyimpanan *on-chain* sangat terbatas dan mahal. Menyimpan file besar di jaringan penyimpanan terdesentralisasi dan hanya menyimpan referensi kriptografis kecil secara *on-chain* menjaga blockchain tetap efisien.

</details>

---

## Bacaan Lanjutan

- [Ethereum.org: Introduction to Web3](https://ethereum.org/en/web3/) — Panduan pemula yang membandingkan prinsip dan keterbatasan Web2 dan Web3.
- [Ethereum.org: Layer 2 Scaling](https://ethereum.org/en/layer-2/) — Penjelasan non-teknis yang jelas tentang bagaimana jaringan Layer 2 melengkapi Layer 1.
- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Latar belakang arsitektur blockchain, node, dan integrasi sistem.
- **Modul Berikutnya:** [05. Wallet dan Transaksi](/id/web3/05-wallets-and-transactions/)