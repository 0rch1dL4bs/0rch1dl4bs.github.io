---
title: "Risiko Keamanan Siber Industri"
linkTitle: "06. Risiko Keamanan Siber Industri"
weight: 60
description: "Memahami pendorong risiko utama di lingkungan OT/ICS, termasuk konvergensi IT/OT, akses vendor jarak jauh tanpa segmentasi, sistem lawas, media portabel, pivot phishing, serta dampak keselamatan."
level: "Basic"
tags:
  - ot-risks
  - convergence
  - remote-access
  - ransomware
  - safety
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Enam pendorong risiko paling umum yang memaparkan sistem kendali industri terhadap insiden siber.
- Bagaimana ancaman yang bermula di komputer IT perusahaan biasa—seperti email *phishing* atau *ransomware*—dapat melakukan *pivot* ke lingkungan OT dan mengganggu operasi fisik.
- Mengapa klaim "kami terisolasi sepenuhnya (*air-gapped*)" jarang sepenuhnya benar di fasilitas modern, serta bagaimana jalur pemeliharaan sehari-hari (seperti dukungan vendor dan diska lepas USB) menjembatani jaringan.

### Mengapa Ini Penting

Banyak gangguan industri berskala besar tidak membutuhkan serangan eksotis ala film terhadap pengendali yang tidak dikenal. Sebaliknya, insiden sering kali berawal dari kelemahan yang familier: kata sandi perusahaan yang dicuri, koneksi dukungan jarak jauh yang terbuka, diska lepas USB terinfeksi yang dicolokkan ke laptop teknik, atau jaringan datar (*flat network*) yang menghubungkan IT perusahaan dengan operasi pabrik. Mengenali jalur risiko ini sangat penting sebelum merancang pertahanan.

### Prasyarat

- Menyelesaikan [Modul 3: Dasar-Dasar Purdue Model](/id/ot-ics/03-purdue-model-fundamentals/) hingga [Modul 5: Dasar-Dasar Jaringan Industri](/id/ot-ics/05-industrial-network-fundamentals/).

---

## Dasar-Dasar

### Mitos *Air Gap* yang Sempurna

Selama puluhan tahun, operator industri mengandalkan **air gap**—keyakinan bahwa jaringan pabrik mereka tidak memiliki koneksi ke dunia luar. Meskipun beberapa fasilitas yang sangat sensitif masih mempertahankan isolasi fisik yang ketat, sebagian besar lokasi industri modern memiliki berbagai jembatan ke jaringan eksternal, baik yang terencana maupun tidak terencana:

- Sistem bisnis yang menarik data produksi secara langsung dari server pabrik.
- Vendor peralatan yang masuk dari jarak jauh untuk memecahkan masalah turbin, *chiller*, atau lini pengemasan.
- Teknisi yang membawa laptop atau diska lepas USB dari rumah atau kantor ke lantai pabrik.
- Modem seluler atau titik akses Wi-Fi yang dipasang di dalam kabinet mesin vendor tanpa visibilitas tim IT/OT pusat.

### Risiko Sama dengan Ancaman Ditambah Paparan Ditambah Konsekuensi Fisik

Dalam keamanan OT, risiko tidak hanya dinilai dari seberapa besar kemungkinan terjadinya penyusupan, tetapi juga oleh **apa yang terjadi secara fisik jika suatu sistem gagal atau dimanipulasi**. Bahkan infeksi *ransomware* dasar yang hanya mengenkripsi server penjadwalan Level 3 atau sistem penagihan perusahaan dapat memaksa perusahaan menghentikan produksi fisik secara aman hingga operator yakin sistem kendali tetap dapat dipercaya.

---

## Konsep Inti

### Jalur Umum Masuk ke Lingkungan OT

```mermaid
flowchart LR
    PHISH["Phishing Perusahaan / PC IT Terkompromi (Level 4)"] --> PIVOT["Batas Lemah atau Tidak Ada (Jaringan Datar)"]
    VENDOR["Akses Vendor Jarak Jauh Tanpa Segmentasi (Akun Bersama / VPN Langsung)"] --> PIVOT
    USB["Laptop Sementara atau Diska USB (Media Pemeliharaan)"] --> OTNET["Jaringan Kendali OT (Level 1–3)"]
    PIVOT --> OTNET
    LEGACY["Perangkat Lawas Tidak Dapat Di-patch (Protokol Tanpa Autentikasi)"] --- OTNET
    OTNET --> IMPACT["Gangguan Operasional atau Risiko Keselamatan Fisik"]
```

### Enam Pendorong Risiko OT Utama

| Pendorong Risiko | Artinya | Mengapa Menimbulkan Risiko di OT |
|------------------|---------|----------------------------------|
| **1. Konvergensi IT/OT** | Menghubungkan sistem pabrik yang sebelumnya terisolasi ke jaringan perusahaan, dasbor *cloud*, dan analitik bisnis demi efisiensi. | Memperluas permukaan serangan secara drastis; ancaman yang umum di IT perusahaan (*phishing*, *malware* komoditas, *ransomware*) kini memiliki jalur potensial menuju operasi industri. |
| **2. Akses Vendor Jarak Jauh Tanpa Segmentasi** | Mengizinkan produsen peralatan atau kontraktor terhubung langsung dari internet ke perangkat Level 1–2 (sering melalui kata sandi bersama atau modem seluler yang selalu aktif). | Jika kredensial vendor dicuri atau laptop kontraktor disusupi, penyerang memperoleh akses langsung berhak istimewa tinggi ke lantai pabrik tanpa melewati kontrol keamanan pusat. |
| **3. Sistem Lawas yang Tidak Dapat Di-*patch*** | Menjalankan pengendali, HMI, atau sistem operasi berusia 15 hingga 25 tahun yang tidak lagi menerima pembaruan keamanan atau tidak mudah di-*reboot*. | Kerentanan yang diketahui tetap terbuka bertahun-tahun; dikombinasikan dengan protokol industri tanpa autentikasi, penyerang yang mencapai subnet OT hanya menghadapi sedikit hambatan di tingkat *host*. |
| **4. Media Portabel & Aset Sementara** | Menggunakan diska lepas USB, kartu SD, atau laptop teknisi yang berpindah-pindah untuk memindahkan pembaruan *firmware*, resep produksi, atau log diagnostik melintasi zona terpisah. | Sepenuhnya melewati *firewall* jaringan—*malware* dapat "berjalan" secara fisik melintasi *air gap* langsung menuju Engineering Workstation atau HMI. |
| **5. Pivot Phishing dari IT Perusahaan** | Penyerang menyusupi email atau laptop pengguna perusahaan (Level 4) lalu menggunakan kata sandi yang dipakai ulang, akun direktori bersama, atau aturan *firewall* yang terbuka untuk bergerak secara lateral ke OT. | IT perusahaan sangat terpapar ancaman internet; ketika sistem identitas atau jaringan dipakai bersama dengan OT, satu klik *phishing* kantor biasa dapat meningkat menjadi penghentian seluruh pabrik. |
| **6. Skenario Dampak Keselamatan (*Safety-Impact*)** | Kejadian siber apa pun yang membutakan operator (*loss of view*), memblokir perintah darurat (*loss of control*), atau mengubah batas proses melampaui toleransi aman. | Berbeda dengan gangguan IT yang menyebabkan kerugian finansial sementara, skenario dampak keselamatan mengancam peralatan fisik, pengamanan lingkungan, utilitas publik esensial, dan nyawa manusia. |

### Dampak Operasional Tidak Langsung vs. Langsung

Penting untuk mengenali dua cara berbeda insiden siber mengganggu lokasi industri:

1. **Gangguan Tidak Langsung (Limpahan IT-ke-OT):** *Ransomware* menyerang IT perusahaan (penagihan, *dispatch*, ERP, atau email). Meskipun PLC Level 1 tidak tersentuh, pimpinan dapat secara proaktif menghentikan operasi fisik karena tidak dapat memverifikasi inventaris dengan aman, menugaskan kru, atau memastikan serangan tidak akan menyebar lebih jauh.
2. **Manipulasi OT Langsung:** Penyerang menjangkau sistem Level 2 atau Level 1 (seperti HMI, Engineering Workstation, atau pengendali) lalu secara sengaja menghentikan peralatan, mengubah *setpoint*, atau menekan alarm operator.

---

## Contoh Praktis

### Latihan 1: Identifikasi Pendorong Risiko dalam Audit Pabrik yang Realistis

Saat melakukan peninjauan keamanan tingkat pemula di gudang penyimpanan dingin regional, Anda menemukan empat temuan berikut. Cocokkan masing-masing temuan dengan pendorong risiko utamanya dari tabel di atas:

1. **Temuan A:** Kontraktor pendingin terhubung melalui modem seluler yang selalu aktif dan dicolokkan langsung ke kabinet PLC kompresor utama menggunakan satu nama pengguna bersama untuk semua teknisi.
2. **Temuan B:** Operator pabrik rutin menyalin log suhu mingguan dari HMI Level 2 ke diska USB pribadi lalu mencolokkannya ke PC kantor untuk mengirim *spreadsheet* melalui email ke manajemen.
3. **Temuan C:** HMI utama menjalankan sistem operasi yang sudah berakhir masa dukungannya (*end-of-life*) dan tidak lagi diperbarui vendor, serta berada pada subnet yang persis sama dengan PC akuntansi perusahaan.
4. **Temuan D:** Seorang penyelia menggunakan nama pengguna dan kata sandi domain yang sama untuk memeriksa email perusahaan di laptop kantornya dan untuk masuk ke server kendali pengawasan pabrik.

<details>
<summary>Tinjau Klasifikasi yang Disarankan</summary>

- **Temuan A:** **Akses Vendor Jarak Jauh Tanpa Segmentasi** — melewati kontrol perimeter dan mengandalkan kredensial bersama langsung ke Level 1.
- **Temuan B:** **Media Portabel & Aset Sementara** — menciptakan jembatan *malware* fisik dua arah antara PC kantor yang terhubung ke internet dan HMI Level 2.
- **Temuan C:** **Sistem Lawas yang Tidak Dapat Di-patch** dikombinasikan dengan **Konvergensi IT/OT (jaringan datar)** — memaparkan *workstation* OT yang tidak dapat di-*patch* secara langsung terhadap ancaman IT perusahaan.
- **Temuan D:** **Pivot Phishing dari IT Perusahaan** — kredensial bersama memungkinkan penyerang yang berhasil mem-*phishing* akun perusahaan melakukan autentikasi langsung ke sistem pengawasan OT.

</details>

### Latihan 2: Analisis Skenario Dampak Keselamatan

Sebuah fasilitas pencampuran bahan kimia bergantung pada pengendali otomatis untuk menjaga bejana reaksi di bawah 95°C dengan mengalirkan air dingin. Pertimbangkan dua kemungkinan mode kegagalan akibat insiden siber:

- **Skenario 1:** Layar HMI operator membeku pada pembacaan yang tampak normal yaitu "72°C" sementara suhu sebenarnya naik melewati 95°C.
- **Skenario 2:** Pompa pendingin terus bekerja normal, tetapi server penagihan Level 3 terenkripsi dan tidak dapat mencetak label pengiriman.

Skenario mana yang merupakan **skenario dampak keselamatan** langsung, dan mengapa?

<details>
<summary>Tinjau Alasan yang Disarankan</summary>

**Skenario 1** adalah **skenario dampak keselamatan** langsung yang melibatkan **loss of view**. Karena operator melihat pembacaan normal yang menyesatkan, mereka tidak mengetahui bejana mengalami panas berlebih dan mungkin gagal melakukan intervensi tepat waktu—sehingga sepenuhnya bergantung pada katup pelepas tekanan fisik independen atau Safety Instrumented System (SIS) untuk mencegah kecelakaan. **Skenario 2** merupakan gangguan bisnis/operasional yang memengaruhi logistik pengiriman alih-alih keselamatan proses fisik secara langsung.

</details>

---

## Uji Pemahaman

**1. Mengapa klaim tradisional "pabrik kami sepenuhnya terisolasi (*air-gapped*)" sering kali tidak akurat dalam praktik?**

<details>
<summary>Lihat Jawaban</summary>

Bahkan fasilitas tanpa kabel langsung ke jaringan perusahaan sering memiliki jalur tidak langsung atau sementara—seperti modem dukungan jarak jauh vendor, laptop kontraktor, diska lepas USB yang digunakan untuk pembaruan atau ekspor log, atau tautan nirkabel—yang menjembatani lingkungan eksternal ke jaringan OT.

</details>

**2. Bagaimana email *phishing* perusahaan biasa pada akhirnya dapat menghentikan operasional fasilitas industri?**

<details>
<summary>Lihat Jawaban</summary>

Jika IT perusahaan dan OT berbagi jaringan, *firewall* mengizinkan akses yang terlalu luas, atau karyawan menggunakan ulang kredensial di IT dan OT, penyerang yang menyusupi PC perusahaan Level 4 dapat melakukan *pivot* ke sistem OT. Bahkan tanpa menyeberang ke Level 1, gangguan *ransomware* besar pada IT dapat memaksa operator menjeda operasi fisik sebagai langkah pencegahan.

</details>

**3. Mengapa akses jarak jauh vendor yang selalu aktif dan tanpa segmentasi merupakan risiko OT berprioritas tinggi?**

<details>
<summary>Lihat Jawaban</summary>

Akses tersebut melewati batas keamanan pusat (seperti Industrial DMZ), sering kali tidak memiliki autentikasi multi-faktor atau pencatatan sesi, dan memberikan jalur langsung kepada pihak ketiga eksternal—atau siapa pun yang menyusupi vendor tersebut—menuju peralatan pabrik yang kritis.

</details>

**4. Mengapa media portabel (diska USB) dan laptop teknisi yang berpindah-pindah memerlukan kontrol ketat di OT?**

<details>
<summary>Lihat Jawaban</summary>

Karena keduanya secara fisik melewati *firewall* dan segmentasi jaringan. Laptop atau diska USB yang terpapar *malware* di kantor atau hotel dapat membawa ancaman tersebut langsung ke Engineering Workstation atau HMI saat dicolokkan di lantai pabrik.

</details>

---

## Bacaan Lanjutan

- **CISA ICS Advisories:** [CISA Industrial Control Systems Advisories](https://www.cisa.gov/news-events/ics-advisories) — Pemberitahuan publik dunia nyata yang menunjukkan risiko umum OT dan mitigasi dari vendor.
- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Merangkum sumber ancaman, kerentanan, dan skenario risiko OT di berbagai infrastruktur kritis.
- **Modul Berikutnya:** [Modul 7: Prinsip Dasar Segmentasi dan Pertahanan](/id/ot-ics/07-basic-segmentation-and-defense-principles/) — Pelajari praktik pertahanan dasar yang aman dan langsung menangani keenam pendorong risiko ini.
