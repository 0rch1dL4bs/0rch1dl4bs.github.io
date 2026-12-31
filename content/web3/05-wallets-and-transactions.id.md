---
title: "Wallet dan Transaksi"
linkTitle: "05. Wallet dan Transaksi"
weight: 50
description: "Pahami public address, private key, seed phrase, hot vs. cold wallet, model custodial vs. self-custodial, serta bagaimana transaksi ditandatangani dan disiarkan."
level: "Basic"
tags:
  - web3
  - wallets
  - private-keys
  - seed-phrase
  - transactions
  - basics
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Hubungan antara **public address**, **private key**, dan **seed phrase (12/24 kata)**.
- Pertimbangan antara **hot wallet** dan **cold / hardware wallet**.
- Perbedaan antara wallet **custodial** dan **self-custodial**.
- Langkah demi langkah apa yang sebenarnya terjadi saat Anda menandatangani dan menyiarkan transaksi blockchain.

### Mengapa Ini Penting
Wallet cryptocurrency adalah batas keamanan utama di Web3. Sebagian besar kerugian pengguna tidak terjadi karena matematika blockchain gagal — melainkan karena orang salah memahami apa yang disimpan wallet, membocorkan *seed phrase*, atau menandatangani transaksi tanpa memahami apa yang diotorisasinya.

### Prasyarat
- [04. Ekosistem Web3](/id/web3/04-web3-ecosystem/)

---

## Konsep Dasar

Terlepas dari namanya, **wallet** kripto **tidak** benar-benar menyimpan coin Anda di dalam ponsel, peramban, atau perangkat USB. Ingat dari Modul 1 bahwa saldo Anda berada di buku besar blockchain publik.

Sebaliknya, wallet adalah **gantungan kunci dan penanda tangan transaksi**. Wallet menyimpan kunci kriptografis yang membuktikan bahwa Anda memiliki otoritas untuk memindahkan dana yang tercatat di alamat Anda pada blockchain.

Bayangkan tiga komponen inti wallet seperti kotak surat kaca transparan yang memiliki kunci gembok:
- **Public Address:** Nomor kotak surat Anda. Siapa pun dapat melihatnya dan memasukkan dana ke dalamnya, serta Anda dapat membagikannya dengan aman untuk menerima pembayaran.
- **Private Key:** Kunci fisik unik yang membuka kotak surat tersebut agar dana dapat dikirim keluar. Kunci ini **tidak boleh** dibagikan kepada siapa pun.
- **Seed Phrase (Secret Recovery Phrase):** Daftar berisi **12 atau 24 kata** yang mudah dibaca manusia dan bertindak sebagai cadangan induk (*master backup*) yang secara matematis dapat menghasilkan kembali seluruh *private key* dan *public address* wallet Anda jika perangkat hilang atau rusak.

---

## Konsep Inti

### Hierarki Kunci: Seed Phrase hingga Public Address

```mermaid
flowchart LR
    SP["Seed Phrase (12 atau 24 Kata)"] --> PK["Private Key (Penanda Tangan Rahasia)"]
    PK --> PUB["Public Key"]
    PUB --> ADDR["Public Address (Dapat Dibagikan)"]
```

Perhatikan arah **satu arah** dari panah tersebut:
- Dari **seed phrase** Anda, perangkat lunak wallet dapat menurunkan *private key* dan *public address* Anda secara deterministik.
- Dari **public address**, tidak seorang pun dapat menghitung mundur untuk menemukan *private key* atau *seed phrase* Anda.
- Karena *seed phrase* menghasilkan setiap kunci di dalam wallet, **siapa pun yang memperoleh 12 atau 24 kata Anda memiliki kendali penuh atas setiap aset di wallet tersebut** — bahkan tanpa ponsel atau kata sandi Anda.

### Hot Wallet vs. Cold (Hardware) Wallet

| Fitur | Hot Wallet (Perangkat Lunak) | Cold / Hardware Wallet |
|---|---|---|
| **Paparan Internet** | Berjalan di perangkat yang terhubung internet (ekstensi peramban, aplikasi seluler, aplikasi desktop) | Menyimpan *private key* di dalam perangkat keras *offline* khusus |
| **Kenyamanan** | Tinggi — cepat untuk interaksi kecil yang sering | Sedang — memerlukan koneksi fisik dan konfirmasi pada layar perangkat |
| **Paparan Malware** | Lebih tinggi — *malware* di PC atau ponsel dapat menargetkan memori peramban/aplikasi atau papan klip (*clipboard*) | Jauh lebih rendah — *private key* tidak pernah keluar dari chip perangkat keras, bahkan saat dicolokkan ke komputer |
| **Paling Cocok Untuk** | Saldo pengeluaran harian bernilai kecil | Penyimpanan jangka panjang dan kepemilikan bernilai lebih besar |

### Wallet Custodial vs. Self-Custodial

| Dimensi | Wallet Custodial (mis. Bursa Terpusat) | Wallet Self-Custodial (Non-Custodial) |
|---|---|---|
| **Pemegang Private Key** | Platform/perusahaan memegang kunci atas nama Anda | Anda memegang sendiri *private key* dan *seed phrase* Anda |
| **Login & Pemulihan** | Email, kata sandi, 2FA, dan pemulihan layanan pelanggan | PIN/kata sandi pembuka lokal + cadangan *seed phrase* *offline* Anda |
| **Risiko Utama** | Kebangkrutan platform, pembekuan penarikan, atau pengambilalihan akun | Kehilangan *seed phrase* atau tertipu hingga membocorkannya |
| **Ungkapan Umum** | "Kemudahan dengan kepercayaan pada pihak ketiga" | "Kendali penuh dengan tanggung jawab penuh" |

### Apa yang Terjadi Saat Anda Menandatangani dan Menyiarkan Transaksi

Mengirim dana atau berinteraksi dengan aplikasi mengikuti urutan yang jelas. Yang paling penting, **private key Anda tidak pernah dikirim melalui internet** — hanya **tanda tangan digital** matematis yang dibuat darinya yang disiarkan.

```mermaid
sequenceDiagram
    participant U as Pengguna
    participant W as Perangkat Lunak / Hardware Wallet
    participant N as Node Jaringan Blockchain
    participant L as Buku Besar Publik (Blok)

    U->>W: Buat transfer (Penerima, Jumlah, Biaya)
    W->>U: Tampilkan rincian dan minta konfirmasi
    U->>W: Setujui transaksi
    W->>W: Tandatangani transaksi secara lokal dengan Private Key
    W->>N: Siarkan transaksi tertandatangani (Key tetap rahasia)
    N->>N: Verifikasi tanda tangan dan saldo pengirim
    N->>L: Sertakan transaksi valid di blok berikutnya
```

1. **Penyusunan (*Construction*):** Wallet Anda menyiapkan muatan transaksi (alamat tujuan, jumlah, biaya jaringan, dan nomor urut yang disebut **nonce**).
2. **Peninjauan & Penandatanganan:** Anda memeriksa rinciannya dan menyetujuinya. Wallet Anda menghitung tanda tangan kriptografis secara lokal menggunakan *private key* Anda.
3. **Penyiaran (*Broadcasting*):** Transaksi yang telah ditandatangani dikirim ke node blockchain dan diteruskan ke seluruh jaringan *peer-to-peer* ke dalam area tunggu (sering disebut **mempool**).
4. **Validasi & Konfirmasi:** Node memverifikasi bahwa tanda tangan cocok dengan alamat pengirim dan saldonya cukup untuk jumlah beserta biayanya. Seorang *miner* atau *validator* memasukkan transaksi ke dalam blok baru, memperbarui buku besar secara permanen.

---

## Contoh Praktis

### Panduan 1: Memeriksa Prompt Penandatanganan Wallet Sebelum Mengklik "Confirm"

Sebelum menyetujui transaksi apa pun di *software wallet* atau *hardware wallet*, berhentilah sejenak dan baca setiap kolom yang ditampilkan di layar:

```text
WALLET CONFIRMATION PROMPT
-----------------------------------------
Network        : Ethereum Mainnet
Action         : Send ETH
From           : 0x1a2b...9c0d (Your Account)
To             : 0x8f7e...3b2a
Amount         : 0.15 ETH
Estimated Fee  : 0.0005 ETH
Total Cost     : 0.1505 ETH
-----------------------------------------
[ Reject ]                   [ Confirm ]
```

Kebiasaan verifikasi yang aman pada langkah ini:
1. Pastikan **Network** sesuai dengan yang Anda harapkan (mengirim token di jaringan yang salah dapat menimbulkan kebingungan atau kehilangan saat mengirim ke bursa).
2. Periksa **6 karakter pertama dan 6 karakter terakhir** dari alamat `To` terhadap sumber tepercaya Anda — jangan hanya mengandalkan sekilas 4 karakter pertama.
3. Pastikan **Action** bertuliskan `Send` jika Anda bermaksud mentransfer, bukan permintaan izin tak terduga seperti `Approve` atau `SetApprovalForAll`.

### Panduan 2: Memilih Model Wallet yang Tepat Berdasarkan Skenario

| Skenario | Pilihan Praktis | Alasan |
|---|---|---|
| Menguji aplikasi baru dengan jumlah sangat kecil ($10) | *Hot wallet* terpisah | Membatasi dampak kerugian jika situs tersebut ternyata berbahaya |
| Menyimpan tabungan jangka panjang | *Hardware (cold) wallet* *self-custodial* | Menjaga *private key* tetap terisolasi secara *offline* dari *malware* peramban |
| Membeli kripto pertama kali melalui transfer bank | Bursa *custodial* yang teregulasi (sementara) | Menyediakan jalur masuk fiat (*on-ramp*), meski pengguna jangka panjang perlu memahami risiko *custodial* |

---

## Uji Pemahaman

1. **Di mana sebenarnya coin cryptocurrency Anda disimpan?**

<details>
<summary>Tampilkan Jawaban</summary>

Saldo Anda tercatat di **buku besar blockchain publik**. Wallet Anda hanya menyimpan **private key** (yang diturunkan dari *seed phrase* Anda) yang mengotorisasi pengeluaran dari alamat Anda.

</details>

2. **Apa perbedaan antara public address, private key, dan seed phrase?**

<details>
<summary>Tampilkan Jawaban</summary>

**Public address** aman dibagikan agar orang lain dapat mengirim dana kepada Anda. **Private key** menandatangani transaksi secara kriptografis untuk alamat tertentu dan harus tetap rahasia. **Seed phrase** (12 atau 24 kata) adalah cadangan induk yang dapat menghasilkan kembali seluruh *private key* dalam wallet dan harus dilindungi secara *offline* dengan sangat hati-hati.

</details>

3. **Saat Anda menyiarkan transaksi blockchain, apakah wallet Anda mengirim private key melalui jaringan?**

<details>
<summary>Tampilkan Jawaban</summary>

Tidak. Wallet Anda menggunakan *private key* secara lokal untuk menghasilkan **tanda tangan digital**, dan hanya menyiarkan transaksi yang telah ditandatangani. Node jaringan memverifikasi tanda tangan tersebut secara matematis tanpa pernah melihat *private key* Anda.

</details>

4. **Apa keunggulan utama hardware (cold) wallet dibandingkan hot wallet berbasis peramban?**

<details>
<summary>Tampilkan Jawaban</summary>

*Hardware wallet* menjaga *private key* tetap terisolasi di dalam chip *offline* khusus dan memerlukan konfirmasi fisik pada layar perangkat itu sendiri, sehingga sangat mengurangi risiko pencurian kunci akibat *malware* komputer.

</details>

---

## Bacaan Lanjutan

- [Ethereum.org: Ethereum Wallets](https://ethereum.org/en/wallets/) — Perbandingan yang jelas bagi pemula tentang jenis wallet dan model *custody*.
- [Bitcoin.org: Choose Your Wallet (Konsep Keamanan)](https://bitcoin.org/en/secure-your-wallet) — Panduan mendasar mengenai *private key*, pencadangan, dan penyimpanan *offline*.
- [NISTIR 8202: Blockchain Technology Overview (Kriptografi Kunci Publik & Wallet)](https://csrc.nist.gov/pubs/ir/8202/final) — Penjelasan otoritatif mengenai tanda tangan digital dan manajemen kunci.
- **Modul Berikutnya:** [06. Keamanan Dasar Blockchain](/id/web3/06-basic-blockchain-security/)