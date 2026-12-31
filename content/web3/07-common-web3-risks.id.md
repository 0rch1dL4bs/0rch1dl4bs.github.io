---
title: "Risiko Umum Web3"
linkTitle: "07. Risiko Umum Web3"
weight: 70
description: "Kesadaran pengguna tingkat tinggi mengenai ancaman Web3 yang umum: phishing dan dukungan palsu, persetujuan wallet berbahaya, token penipuan dan rug pull, kebangkrutan bursa, bug smart contract, serta risiko bridge."
level: "Basic"
tags:
  - web3
  - risk-awareness
  - phishing
  - scams
  - security
  - basics
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Bagaimana **situs phishing dan dukungan teknis palsu** menargetkan pengguna Web3.
- Mengapa **persetujuan wallet (*wallet approval*) berbahaya** dapat menguras aset tanpa mencuri *seed phrase* Anda.
- Seperti apa **rug pull dan token penipuan** dari sudut pandang pengguna.
- Risiko struktural di luar penipuan: **kebangkrutan bursa (risiko *custodial*)**, **bug Smart Contract**, dan **risiko *cross-chain bridge***.

### Mengapa Ini Penting
Karena transaksi cryptocurrency berlangsung cepat, global, dan tidak dapat dibatalkan, Web3 menarik banyak rekayasa sosial (*social engineering*) dan penipuan finansial — di samping risiko perangkat lunak dan operasional yang nyata. Mengetahui kategori risiko utama pada tingkat tinggi membantu Anda berhenti sejenak, mengenali tanda peringatan sejak dini, dan melindungi diri atau memberi saran kepada rekan kerja dengan aman.

### Prasyarat
- [06. Keamanan Dasar Blockchain](/id/web3/06-basic-blockchain-security/)

---

## Konsep Dasar

Risiko Web3 terbagi menjadi dua kelompok besar:

1. **Rekayasa Sosial & Penipuan (Risiko yang Menargetkan Manusia):** Penyerang menipu pengguna agar membocorkan rahasia, menandatangani izin berbahaya, atau membeli aset penipuan yang tidak bernilai.
2. **Risiko Platform & Teknologi (Risiko Sistemik):** Bahkan tanpa ada penipu yang mengirimi Anda pesan secara terang-terangan, dana dapat hilang akibat kustodian yang bangkrut, cacat perangkat lunak yang tidak disengaja pada Smart Contract, atau kegagalan infrastruktur yang menghubungkan dua blockchain.

Memahami kedua kategori ini mencegah Anda berasumsi bahwa "menghindari penipuan yang jelas" adalah satu-satunya risiko yang perlu diwaspadai.

---

## Konsep Inti

### Lanskap Risiko Web3 yang Umum Dihadapi Pengguna

```mermaid
flowchart TD
    R["Risiko Umum Pengguna Web3"] --> H["Rekayasa Sosial & Penipuan"]
    R --> S["Risiko Platform & Teknis"]

    H --> H1["Situs Phishing & Dukungan Palsu"]
    H --> H2["Persetujuan Wallet Berbahaya"]
    H --> H3["Rug Pull & Token Penipuan"]

    S --> S1["Kebangkrutan Bursa (Risiko Custodial)"]
    S --> S2["Bug Smart Contract"]
    S --> S3["Risiko Cross-Chain Bridge"]
```

### Ringkasan Kategori Risiko Utama

| Kategori Risiko | Apa Itu (Bahasa Sederhana) | Tanda Peringatan Umum | Pertahanan Utama Pengguna |
|---|---|---|---|
| **Situs Phishing & Dukungan Palsu** | Situs web tiruan, iklan pencarian palsu, atau "agen dukungan" Discord/Telegram/X palsu yang meminta Anda "memvalidasi" atau "menyinkronkan" wallet | DM yang tidak diminta, rasa urgensi ("akun akan dibekukan"), permintaan *seed phrase* Anda | Tandai situs resmi; abaikan DM yang tidak diminta; jangan pernah membagikan *seed phrase* Anda |
| **Persetujuan Wallet Berbahaya** | Situs penipuan ("*wallet drainer*") yang menyamar sebagai *airdrop* atau hadiah gratis dan memicu Anda menandatangani transfer atau *token approval* | Janji token gratis yang belum diklaim; *prompt* wallet menampilkan permintaan `Approve` atau `Sign` yang asing | Jangan pernah menghubungkan wallet utama Anda ke situs hadiah yang tidak terverifikasi; baca setiap *prompt* dengan saksama |
| **Rug Pull & Token Penipuan** | Proyek curang yang digembar-gemborkan secara online yang pembuatnya tiba-tiba meninggalkan proyek atau menarik likuiditas, menyisakan token tidak bernilai bagi pembeli | *Hype* anonim, jaminan imbal hasil tinggi, FOMO intens ("bertindak dalam 10 menit"), token tak dikenal tiba-tiba muncul di wallet Anda | Bersikap skeptis terhadap jaminan imbal hasil; abaikan token asing acak yang muncul di wallet Anda |
| **Kebangkrutan Bursa (Risiko Custodial)** | Bursa terpusat atau platform peminjaman salah mengelola dana, diretas, atau mengajukan pailit — membekukan penarikan pelanggan | Platform menawarkan bunga/imbal hasil sangat tinggi, kurangnya transparansi cadangan, penundaan penarikan | Pahami bahwa saldo *custodial* adalah janji utang (IOU); hindari menyimpan lebih banyak dana di bursa daripada yang dibutuhkan untuk penggunaan aktif |
| **Bug Smart Contract** | Kesalahan pemrograman yang tidak disengaja dalam aturan aplikasi *on-chain* yang menyebabkan dana terkunci atau hilang | Protokol baru atau belum diaudit yang menjanjikan imbal hasil luar biasa; aplikasi rumit yang tidak terverifikasi | Sadari bahwa "berada di blockchain" tidak berarti "bebas *bug*"; jangan pernah mempertaruhkan dana yang tidak siap Anda tanggung kehilangannya |
| **Risiko Cross-Chain Bridge** | Layanan yang mengunci token di satu blockchain dan menerbitkan padanannya di blockchain lain menyimpan kumpulan nilai besar dan memiliki koordinasi lintas rantai yang rumit, menjadikannya titik kegagalan berdampak tinggi | Memindahkan dana besar melalui *bridge* yang tidak jelas atau baru tanpa memahami model keamanannya | Gunakan jalur jaringan resmi yang sudah mapan saat melakukan *bridging*, dan minimalkan perpindahan lintas rantai yang tidak perlu |

### Nuansa Penting: Token "Gratis" yang Tidak Diminta di Wallet Anda

Karena siapa saja dapat mengirim token ke alamat publik mana pun, penipu secara rutin mengirimkan token atau NFT palsu langsung ke ribuan wallet. Deskripsinya sering kali menyertakan tautan situs web yang mengklaim Anda bisa "mengklaim hadiah $500" dengan mengunjungi situs tersebut dan menghubungkan wallet Anda.

- Sekadar **melihat** token tak dikenal berada di wallet Anda tidak berbahaya — hal itu tidak dapat membahayakan Anda dengan sendirinya.
- Bahaya baru dimulai jika Anda **mengunjungi tautan yang diiklankan** atau mencoba berinteraksi/menyetujui token penipuan tersebut. Respons paling aman hanyalah **mengabaikan dan menyembunyikan** token yang tidak diminta.

---

## Contoh Praktis

### Panduan: Mengevaluasi Tiga Skenario Risiko Web3 Sehari-hari

Berlatihlah mengenali kategori risiko dan respons aman pada setiap skenario berikut:

**Skenario A — DM "Dukungan" yang Ramah**
> Anda mengajukan pertanyaan di obrolan proyek publik mengenai mengapa suatu transaksi lambat. Dua menit kemudian, akun bernama `Official_Support_Desk` mengirimi Anda pesan pribadi berisi tautan ke "Portal Sinkronisasi Wallet" dan meminta Anda memasukkan frasa 12 kata untuk menyelesaikan transaksi yang macet.

- **Risiko yang Teridentifikasi:** Dukungan palsu / *phishing* *seed phrase*.
- **Respons Aman:** Segera blokir dan laporkan akun tersebut. Dukungan resmi tidak pernah memulai DM pribadi untuk meminta *seed phrase*, dan tidak ada situs web yang membutuhkan frasa pemulihan Anda untuk memeriksa transaksi publik.

**Skenario B — Unggahan Media Sosial "Klaim Mendesak"**
> Sebuah unggahan viral dari akun balasan mengklaim wallet Anda berhak atas *airdrop* token berbatas waktu yang berakhir dalam 15 menit. Mengklik tautan tersebut membuka halaman yang meminta Anda menghubungkan wallet dan mengklik "Approve" pada *pop-up* izin token yang tak terduga.

- **Risiko yang Teridentifikasi:** Persetujuan wallet berbahaya (*phishing* / *wallet drainer*).
- **Respons Aman:** Tolak *prompt* tersebut dan tutup tabnya. Urgensi buatan yang dipadukan dengan tawaran uang gratis adalah salah satu indikator *phishing* paling kuat di Web3.

**Skenario C — Platform Custodial Berimbal Hasil Tinggi**
> Sebuah aplikasi kripto terpusat mengiklankan "jaminan imbal hasil tahunan 18%" jika Anda menyetorkan stablecoin Anda ke akun terkelola mereka, tanpa menjelaskan secara jelas bagaimana imbal hasil tersebut dihasilkan atau diaudit.

- **Risiko yang Teridentifikasi:** Kebangkrutan *custodial* / risiko pihak lawan (*counterparty risk*).
- **Respons Aman:** Perlakukan jaminan imbal hasil tinggi sebagai tanda peringatan besar. Saat Anda menyetor dana ke layanan *custodial*, Anda menanggung risiko bahwa perusahaan tersebut dapat gagal atau membekukan penarikan.

---

## Uji Pemahaman

1. **Bisakah penipu mencuri token dari wallet Anda meskipun mereka tidak pernah melihat seed phrase 12 kata Anda?**

<details>
<summary>Tampilkan Jawaban</summary>

Ya. Jika Anda tertipu untuk menandatangani **token approval berbahaya** atau *prompt* transfer di situs *phishing*, blockchain memperlakukan tanda tangan Anda sebagai otorisasi yang sah untuk memindahkan token-token tertentu tersebut.

</details>

2. **Sebuah token tak dikenal tiba-tiba muncul di wallet Anda dengan pesan bertuliskan "Visit claim-bonus.example to redeem $1,000." Apa yang harus Anda lakukan?**

<details>
<summary>Tampilkan Jawaban</summary>

**Abaikan sepenuhnya** dan jangan kunjungi tautan tersebut atau berinteraksi dengan token itu. Alamat publik dapat menerima token *spam* yang tidak diminta kapan saja, dan token tersebut tidak dapat membahayakan wallet Anda kecuali Anda mengunjungi situs *phishing* atau menandatangani transaksi.

</details>

3. **Apa itu "risiko custodial" saat menggunakan bursa cryptocurrency terpusat?**

<details>
<summary>Tampilkan Jawaban</summary>

Risiko *custodial* adalah kemungkinan bahwa perusahaan yang memegang *private key* atas nama Anda menjadi bangkrut, mengalami peretasan keamanan, atau membekukan penarikan — membuat Anda tidak dapat mengakses saldo yang Anda setorkan.

</details>

4. **Mengapa bug Smart Contract dan cross-chain bridge tetap menimbulkan risiko meskipun Anda tidak pernah terjebak penipuan phishing?**

<details>
<summary>Tampilkan Jawaban</summary>

Smart Contract ditulis oleh manusia dan dapat mengandung cacat yang mengunci atau mengekspos dana, dan *cross-chain bridge* mengoordinasikan transfer aset yang kompleks di antara jaringan terpisah sekaligus memusatkan kumpulan nilai yang besar. Keduanya menghadirkan risiko teknis terlepas dari *phishing* terhadap pengguna.

</details>

---

## Bacaan Lanjutan

- [Ethereum.org: Common Crypto Scams and How to Avoid Them](https://ethereum.org/en/security/#common-scams) — Rincian jelas mengenai *phishing*, dukungan palsu, dan jebakan persetujuan (*approval*).
- [CISA: Recognizing and Reporting Phishing](https://www.cisa.gov/secure-our-world/recognize-and-report-phishing) — Prinsip inti anti-*phishing* yang berlaku langsung pada domain Web3 dan saluran sosial.
- [NISTIR 8202: Blockchain Technology Overview (Keterbatasan & Kesalahpahaman)](https://csrc.nist.gov/pubs/ir/8202/final) — Tinjauan seimbang mengenai risiko operasional dan arsitektural dalam sistem blockchain.
- **Modul Berikutnya:** [08. Dampak Kripto dan Blockchain](/id/web3/08-impact-of-crypto-and-blockchain/)