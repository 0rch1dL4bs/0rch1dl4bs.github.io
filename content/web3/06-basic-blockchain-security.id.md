---
title: "Keamanan Dasar Blockchain"
linkTitle: "06. Keamanan Dasar Blockchain"
weight: 60
description: "Kebiasaan keamanan praktis bagi pemula Web3: melindungi seed phrase, memverifikasi alamat dan URL, kebersihan hardware wallet, mengelola token approval, dan menghadapi sifat tidak dapat dibatalkan."
level: "Basic"
tags:
  - web3
  - security
  - seed-phrase
  - token-approvals
  - hardware-wallet
  - basics
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara menyimpan dan melindungi **seed phrase dan private key** secara aman *offline*.
- Kebiasaan praktis untuk **memverifikasi alamat penerima dan URL situs web**.
- **Kebersihan *hardware wallet*** yang penting mulai dari pembelian hingga penggunaan sehari-hari.
- Apa itu **token approval** dan bagaimana menjaga izin tersebut tetap terkendali.
- Mengapa **ketidakmungkinan pembatalan transaksi (*irreversibility*)** mengubah cara Anda berpikir tentang keamanan.

### Mengapa Ini Penting
Dalam perbankan online tradisional, bank memantau aktivitas mencurigakan, membatalkan tagihan tidak sah, dan mengatur ulang kata sandi yang terlupa. Di blockchain publik, tidak ada tombol "undo" dan tidak ada meja layanan pelanggan yang dapat memulihkan kunci yang dicuri. Kebiasaan keamanan pribadi yang baik adalah pertahanan terkuat Anda.

### Prasyarat
- [05. Wallet dan Transaksi](/id/web3/05-wallets-and-transactions/)

---

## Konsep Dasar

Setiap praktik keamanan di Web3 dibangun di atas satu kenyataan mendasar: **transaksi blockchain yang telah terkonfirmasi bersifat tidak dapat dibatalkan (*irreversible*)**.

Karena tidak ada otoritas pusat yang memiliki buku besar tersebut, tidak seorang pun dapat membekukan transfer yang telah terkonfirmasi, membatalkan alamat tujuan yang salah ketik, atau membalikkan tanda tangan yang keliru Anda setujui. Artinya, keamanan di Web3 bersifat **preventif** alih-alih reaktif — Anda memverifikasi *sebelum* menandatangani, bukannya mengandalkan pemulihan *setelah* terjadi masalah.

---

## Konsep Inti

### 1. Melindungi Seed Phrase dan Private Key

*Seed phrase* 12 atau 24 kata Anda adalah kunci induk untuk segala sesuatu di dalam wallet Anda.

| Lakukan Ini (Aman) | Jangan Pernah Lakukan Ini (Tidak Aman) |
|---|---|
| Tulis kata-kata dengan rapi di atas kertas atau cetak di pelat logam tahan api | Menyimpan kata-kata di catatan cloud, Google Drive, draf email, atau file teks tanpa enkripsi kata sandi |
| Simpan cadangan di lokasi fisik yang aman dan pribadi | Mengambil tangkapan layar (*screenshot*) atau foto *seed phrase* Anda |
| Hanya masukkan *seed phrase* saat pemulihan lokal yang sah pada perangkat tepercaya | Memasukkan *seed phrase* ke situs web, formulir web, *pop-up*, atau obrolan "dukungan teknis" mana pun |
| Verifikasi kata cadangan Anda dengan cermat saat membuat wallet | Membagikan *seed phrase* kepada siapa pun — dukungan resmi **tidak akan pernah** memintanya |

### 2. Memverifikasi Alamat dan URL

Dua kesalahan paling mudah terjadi di Web3 adalah mengunjungi situs web tiruan atau mengirim dana ke alamat yang salah.

- **Tandai (*bookmark*) URL resmi:** Penyerang sering membeli iklan mesin pencari atau mendaftarkan domain tiruan (*typosquatting*, seperti mengganti `l` dengan `1` atau `.org` dengan `.io`). Tandai situs terverifikasi alih-alih mengklik hasil pencarian bersponsor atau balasan di media sosial.
- **Verifikasi alamat lengkap, bukan hanya beberapa karakter pertama:** *Malware* pembajak papan klip (*clipboard-hijacking*) dapat diam-diam menukar alamat yang disalin saat Anda menempelkannya, dan penipuan "*address poisoning*" mengirim transaksi umpan kecil dari alamat yang meniru beberapa karakter pertama dan terakhir seseorang yang pernah Anda bayar sebelumnya. Selalu periksa ulang beberapa segmen alamat yang ditempel — dan **jangan pernah menyalin alamat penerima secara membabi buta dari riwayat transaksi terbaru Anda** tanpa memeriksanya kembali terhadap sumber asli.
- **Kirim transaksi uji coba kecil terlebih dahulu:** Saat mentransfer jumlah yang signifikan ke alamat baru untuk pertama kalinya, kirim jumlah uji coba yang kecil, pastikan tiba dengan aman, baru kemudian kirim sisanya.

### 3. Kebersihan Hardware Wallet

*Hardware wallet* hanya melindungi Anda jika Anda mengikuti kebersihan fisik dan operasional dasar:

1. **Beli hanya dari produsen resmi** (atau pengecer resmi terverifikasi) — jangan pernah membeli *hardware wallet* bekas.
2. **Hasilkan *seed phrase* baru di perangkat itu sendiri.** Jika kotak baru tiba dengan kartu tercetak yang sudah mencantumkan 12 atau 24 kata, perangkat tersebut telah dimanipulasi — jangan gunakan.
3. **Perbarui *firmware*** hanya melalui aplikasi pendamping resmi dari produsen.
4. **Baca layar perangkat keras itu sendiri** sebelum menekan tombol konfirmasi fisik. Meskipun monitor komputer Anda disusupi *malware*, layar *hardware wallet* menampilkan tujuan dan jumlah sebenarnya yang sedang ditandatangani.

### 4. Memahami Token Approval

Saat Anda menggunakan aplikasi web berbasis token (misalnya, menukar satu token dengan token lain), aplikasi tersebut tidak dapat memindahkan token Anda secara otomatis. Pertama, aplikasi meminta Anda menandatangani **token approval** — izin yang memberi Smart Contract tertentu hak untuk membelanjakan hingga jumlah tertentu dari token tersebut dari alamat Anda.

```mermaid
flowchart TD
    U["Wallet Anda Menyimpan 500 USDC"] --> A["Anda Menandatangani Token Approval"]
    A --> L["Persetujuan Terbatas: 50 USDC saja (Risiko Lebih Rendah)"]
    A --> U2["Persetujuan Tak Terbatas: USDC Tak Terhingga (Risiko Lebih Tinggi)"]
    L --> S1["Kontrak hanya dapat memindahkan maksimal 50 USDC"]
    U2 --> S2["Jika kontrak berbahaya atau kelak diretas, seluruh saldo terpapar"]
```

Praktik *token approval* yang aman:
- **Pilih jumlah persis/terbatas** alih-alih persetujuan "Unlimited" kapan pun wallet Anda mengizinkan penetapan batas pengeluaran khusus.
- **Tinjau dan cabut (*revoke*) persetujuan lama secara berkala** yang tidak lagi Anda perlukan menggunakan pemeriksa izin (*allowance checker*) *read-only* yang bereputasi baik (mencabut persetujuan hanya mengirim transaksi *on-chain* kecil yang mengembalikan batas izin ke `0`).
- **Pisahkan wallet berdasarkan peran:** Simpan wallet "brankas" (*vault*) khusus untuk penyimpanan jangka panjang yang **tidak pernah** terhubung ke situs web asing, dan *hot wallet* terpisah bersaldo rendah untuk pengujian atau aplikasi sehari-hari.

---

## Contoh Praktis

### Panduan: Daftar Periksa Keamanan Pra-Transaksi

Jalankan daftar periksa lima langkah ini setiap kali Anda menyiapkan aksi *on-chain*:

```text
[ ] 1. URL CHECK       : Did I open this site from my own bookmark (not an ad or DM link)?
[ ] 2. WALLET CHOICE   : Am I using the right wallet (everyday hot wallet vs. long-term vault)?
[ ] 3. ADDRESS CHECK   : Did I verify the pasted destination address directly against the trusted source?
[ ] 4. ACTION CHECK    : Does the wallet prompt match my intent (Send vs. Approve vs. Sign Message)?
[ ] 5. TEST TRANSFER   : For a first-time large transfer, did I verify a small test transfer first?
```

### Panduan: Mengenali Permintaan Persetujuan Tak Terduga

Misalkan Anda mengunjungi situs yang mengklaim dapat menampilkan tiket acara, lalu wallet Anda tiba-tiba memunculkan *pop-up*:

```text
REQUEST: Approve spending cap for USDC
Spender : 0x99de...41a0 (Unverified Contract)
Amount  : UNLIMITED
```

**Tanda bahaya (*red flag*):** Sekadar *melihat* konten atau *menerima* item tidak pernah memerlukan pemberian izin pengeluaran atas token Anda yang sudah ada. Tindakan yang aman adalah segera mengklik **Reject** dan menutup situs tersebut.

---

## Uji Pemahaman

1. **Mengapa Anda tidak boleh menyimpan foto atau catatan cloud dari seed phrase 12 atau 24 kata Anda?**

<details>
<summary>Tampilkan Jawaban</summary>

Akun cloud, cadangan foto, dan perangkat yang terhubung internet dapat disusupi oleh *phishing*, *credential stuffing*, atau *malware*. Siapa pun yang mengakses gambar atau catatan tersebut dapat merekonstruksi wallet Anda dari jarak jauh dan menguras setiap aset tanpa memerlukan ponsel atau kata sandi Anda.

</details>

2. **Mengapa berbahaya menyalin alamat wallet penerima langsung dari riwayat transaksi terbaru Anda?**

<details>
<summary>Tampilkan Jawaban</summary>

Dalam penipuan "*address poisoning*", penyerang mengirim transaksi umpan kecil dari alamat tiruan yang menyamai beberapa karakter pertama dan terakhir kontak sah Anda, berharap Anda tidak sengaja menyalin dan menempelkan alamat penyerang di lain waktu.

</details>

3. **Apa itu "token approval", dan mengapa persetujuan tak terbatas (unlimited) lebih berisiko daripada yang terbatas?**

<details>
<summary>Tampilkan Jawaban</summary>

**Token approval** memberi Smart Contract izin untuk membelanjakan token tertentu dari wallet Anda. Persetujuan **unlimited** membuat seluruh saldo token tersebut terpapar jika kontrak yang disetujui ternyata berbahaya atau memiliki *bug* di kemudian hari, sedangkan persetujuan terbatas membatasi potensi kerugian hanya pada jumlah yang disetujui.

</details>

4. **Jika Anda membeli hardware wallet dan menemukan kartu di dalam kotak dengan 24 kata yang sudah tercetak di atasnya, apa yang harus Anda lakukan?**

<details>
<summary>Tampilkan Jawaban</summary>

**Jangan gunakan perangkat tersebut.** *Hardware wallet* yang sah selalu menghasilkan *seed phrase* acak yang benar-benar baru langsung di layar perangkat selama penyiapan. Kata-kata yang sudah tercetak berarti orang lain sudah mengetahui frasa pemulihan tersebut dan akan mencuri dana apa pun yang dikirim ke sana.

</details>

---

## Bacaan Lanjutan

- [Ethereum.org: Security and Scam Prevention](https://ethereum.org/en/security/) — Panduan ramah pemula tentang kebersihan wallet, *seed phrase*, dan penandatanganan yang aman.
- [Bitcoin.org: Secure Your Wallet](https://bitcoin.org/en/secure-your-wallet) — Dasar-dasar praktis mengenai pencadangan, penyimpanan *offline*, dan keamanan fisik.
- [NISTIR 8202: Blockchain Technology Overview](https://csrc.nist.gov/pubs/ir/8202/final) — Latar belakang perlindungan kunci dan asumsi kepercayaan kriptografis.
- **Modul Berikutnya:** [07. Risiko Umum Web3](/id/web3/07-common-web3-risks/)