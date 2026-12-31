---
title: "Konsep PLC, RTU, dan SCADA"
linkTitle: "04. Konsep PLC, RTU & SCADA"
weight: 40
description: "Panduan berbahasa sederhana mengenai komponen inti Industrial Control System: sensor, aktuator, PLC, RTU, HMI, server SCADA, dan Data Historian."
level: "Basic"
tags:
  - plc
  - rtu
  - scada
  - hmi
  - historian
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Tujuan dalam bahasa sederhana dari enam blok penyusun dasar ICS: **Sensor & Aktuator**, **PLC**, **RTU**, **HMI**, **Server SCADA**, dan **Data Historian**.
- Bagaimana perangkat-perangkat ini bekerja sama di seluruh Purdue Level 0 hingga Level 3.
- Perbedaan praktis antara **PLC** dan **RTU**, serta antara **HMI** lokal dan sistem **SCADA** area luas.

### Mengapa Ini Penting

Laporan keamanan siber industri, buletin peringatan CISA, dan diagram arsitektur dipenuhi akronim seperti PLC, RTU, HMI, dan SCADA. Jika Anda memahami fungsi nyata setiap komponen—serta apa yang terjadi apabila komponen tersebut berhenti bekerja atau dimanipulasi—Anda dapat membaca diagram arsitektur industri dengan percaya diri dan memahami di mana kontrol pertahanan seharusnya ditempatkan.

### Prasyarat

- Menyelesaikan [Modul 3: Dasar-Dasar Purdue Model](/id/ot-ics/03-purdue-model-fundamentals/).

---

## Dasar-Dasar

### Dari Lantai Pabrik ke Ruang Kendali

Sebuah sistem kendali industri dapat dipahami dengan membandingkannya dengan tubuh manusia:

- **Sensor** adalah indra (mata dan saraf) yang merasakan suhu, tekanan, ketinggian, atau gerakan.
- **Aktuator** adalah otot (katup, motor, sakelar) yang secara fisik bergerak atau mengubah sesuatu.
- **PLC dan RTU** adalah refleks lokal dan sumsum tulang belakang—komputer industri tangguh yang terus membaca sensor dan menggerakkan aktuator secara otomatis.
- **HMI dan SCADA** adalah dasbor dan pusat kendali—memberikan visibilitas dan kendali pengawasan kepada operator manusia atas satu mesin atau seluruh wilayah.
- **Data Historian** adalah memori jangka panjang—mencatat pengukuran berstempel waktu untuk analisis tren, pemecahan masalah, dan kepatuhan regulasi.

### Peran Komponen dalam Bahasa Sederhana

1. **Sensor & Aktuator (Level 0):**
   - **Sensor** mengukur kondisi fisik (seperti tekanan air, suhu, laju aliran, atau arus listrik) dan mengubahnya menjadi sinyal listrik atau digital.
   - **Aktuator** menerima sinyal dari pengendali dan melakukan tindakan fisik (membuka katup, menyalakan pompa, menyesuaikan kecepatan kipas, atau memutus sirkuit).

2. **Programmable Logic Controller — PLC (Level 1):**
   - Komputer industri yang diperkuat (*ruggedized*) dan dibuat untuk berjalan terus-menerus di lingkungan berat (panas, debu, getaran).
   - PLC berulang kali menjalankan loop cepat dan sederhana yang disebut **scan cycle**: membaca input sensor → mengevaluasi aturan kendali yang telah diprogram → memperbarui output aktuator.
   - PLC unggul dalam kendali lokal yang cepat dan andal di dalam pabrik, instalasi pengolahan, atau unit mesin (*machinery skid*).

3. **Remote Terminal Unit — RTU (Level 1):**
   - Perangkat tangguh berbasis mikroprosesor yang, seperti PLC, terhubung dengan sensor dan aktuator lapangan.
   - Secara historis, RTU dirancang khusus untuk **lokasi terpencil yang tersebar secara geografis** (seperti stasiun pompa air terpencil, jaringan pipa minyak, atau gardu induk listrik pedesaan) di mana daya mungkin bergantung pada baterai atau panel surya dan komunikasi melewati tautan radio, seluler, atau satelit.
   - RTU dan PLC modern memiliki banyak fitur yang saling tumpang tindih, sehingga pemilihannya sering bergantung pada kebutuhan komunikasi, lingkungan, dan standar lokasi yang sudah ada.

4. **Human-Machine Interface — HMI (Level 2):**
   - Layar grafis atau *workstation* operator (sering berupa layar sentuh yang dipasang di dekat mesin atau monitor di ruang kendali lokal).
   - HMI memvisualisasikan data proses secara langsung (ketinggian tangki, status motor, alarm) dan memungkinkan operator menyesuaikan *setpoint*, menyalakan/mematikan peralatan, atau mengonfirmasi peringatan.

5. **Supervisory Control and Data Acquisition — SCADA (Level 2):**
   - Bukan sekadar satu perangkat, melainkan **sistem pengawasan** (server pusat, tautan komunikasi, dan konsol operator) yang memantau dan mengoordinasikan banyak PLC dan RTU di fasilitas besar atau wilayah geografis yang luas.
   - Perusahaan air minum kota, misalnya, menggunakan SCADA untuk mengawasi puluhan stasiun pompa jarak jauh, waduk, dan bak pengolahan dari satu pusat kendali terpusat.

6. **Data Historian (Level 3):**
   - Basis data deret waktu (*time-series database*) khusus yang dirancang untuk menyimpan aliran besar pengukuran industri secara efisien (misalnya mencatat tekanan setiap detik di ribuan sensor selama bertahun-tahun).
   - Insinyur menggunakan *historian* untuk menganalisis efisiensi, menyelidiki insiden, memprediksi keausan peralatan, serta memenuhi aturan pelaporan keselamatan atau lingkungan.

---

## Konsep Inti

### Bagaimana Komponen ICS Terhubung

```mermaid
flowchart TB
    HIST["Data Historian (Level 3 — Penyimpanan Time-Series Jangka Panjang)"]
    SCADA["Server SCADA (Level 2 — Kendali Pengawasan Pusat)"]
    HMI["HMI Lokal (Level 2 — Layar Operator & Alarm)"]
    PLC["PLC (Level 1 — Otomasi Pabrik Lokal)"]
    RTU["RTU (Level 1 — Telemetri & Kendali Lokasi Terpencil)"]
    FIELD1["Sensor & Aktuator Lokal (Level 0 — Katup, Motor)"]
    FIELD2["Sensor & Aktuator Terpencil (Level 0 — Stasiun Pompa)"]

    HIST <--> SCADA
    SCADA <--> HMI
    SCADA <--> PLC
    SCADA <--> RTU
    HMI <--> PLC
    PLC <--> FIELD1
    RTU <--> FIELD2
```

### Tabel Perbandingan Cepat

| Komponen | Level Purdue | Fungsi Inti | Lokasi Umum | Contoh |
|----------|--------------|-------------|-------------|--------|
| **Sensor** | Level 0 | Mengukur variabel fisik | Langsung pada pipa, tangki, jalur, atau bus listrik | Pengukur ketinggian tangki, probe suhu |
| **Aktuator** | Level 0 | Melakukan tindakan fisik | Langsung pada mesin atau perpipaan | Katup masuk bermotor, penggerak konveyor |
| **PLC** | Level 1 | Loop kendali lokal yang cepat dan andal | Panel listrik di lantai pabrik atau unit instalasi | Pengendali yang mengatur konveyor pembotolan |
| **RTU** | Level 1 | Pemantauan lapangan jarak jauh, kendali, dan telemetri area luas | Stasiun terpencil tanpa awak (pipa, gardu induk, sumur) | Pengendali bertenaga surya di sumur air terpencil |
| **HMI** | Level 2 | Antarmuka visual untuk operator manusia | Panel kendali dekat peralatan atau ruang kendali lokal | Layar sentuh yang menampilkan suhu *boiler* dan alarm |
| **Server SCADA** | Level 2 | Mengumpulkan data dan mengirim perintah pengawasan lintas banyak lokasi | Pusat operasi / kendali distribusi (*dispatch*) | Sistem *dispatch* utilitas yang memantau 40 gardu induk |
| **Data Historian** | Level 3 | Menyimpan data operasional historis berbasis deret waktu | Ruang server operasi pabrik | Basis data yang mencatat suhu turbin selama 5 tahun |

### Sekilas Perbandingan PLC vs. RTU

Pemula sering bertanya mengapa PLC dan RTU sama-sama ada. Berikut perbedaan konseptualnya:

| Karakteristik | PLC | RTU |
|---------------|-----|-----|
| **Keunggulan Utama** | Otomasi proses dan mesin lokal berkecepatan tinggi | Telemetri dan komunikasi andal melintasi area geografis yang luas |
| **Lingkungan Umum** | Pabrik, instalasi pengolahan, selungkup industri terkendali | Kabinet luar ruangan, jalur pipa terpencil, gardu induk tanpa awak |
| **Fokus Komunikasi** | Jaringan industri lokal di dalam satu lokasi | Radio, seluler, satelit, gelombang mikro, atau tautan area luas sewaan |
| **Profil Daya** | Biasanya daya AC/DC pabrik yang kontinu | Sering dirancang untuk konsumsi daya rendah, cadangan baterai, atau tenaga surya |

---

## Contoh Praktis

### Latihan 1: Identifikasi Komponen pada Sistem Air Kota

Bacalah deskripsi singkat jaringan air kota berikut dan cocokkan setiap bagian bertanda huruf dengan komponen ICS yang tepat (`Sensor`, `Aktuator`, `PLC`, `RTU`, `HMI`, `SCADA`, atau `Data Historian`):

> Di waduk penyimpanan air di lereng bukit terpencil 15 kilometer di luar kota, sebuah **(A) pemancar pelampung ketinggian air** mengukur seberapa penuh tangki tersebut. Alat itu melapor ke **(B) pengendali lapangan bertenaga surya dengan tautan radio**. Ketika ketinggian waduk menurun, **(C) server dispatch pusat kota** mengirimkan permintaan pengawasan untuk mulai mengisi. Di dalam instalasi pengolahan utama, sebuah **(D) pengendali panel yang tangguh** menyalakan **(E) pompa masuk yang digerakkan listrik** sementara seorang operator memantau laju aliran secara langsung pada **(F) layar sentuh ruang kendali**. Setiap sepuluh detik, seluruh pembacaan aliran dan tekanan diarsipkan di dalam **(G) server time-series kepatuhan** untuk audit lingkungan.

<details>
<summary>Tinjau Jawaban yang Disarankan</summary>

- **(A) Sensor** — mengukur ketinggian air fisik.
- **(B) RTU** — pengendali jarak jauh bertenaga surya yang dirancang untuk telemetri radio area luas.
- **(C) Server SCADA** — sistem pengawasan pusat yang mengoordinasikan lokasi jauh dan instalasi pengolahan.
- **(D) PLC** — pengendali lokal yang tangguh untuk mengelola peralatan di dalam instalasi pengolahan.
- **(E) Aktuator** — pompa fisik yang digerakkan oleh pengendali untuk mengalirkan air.
- **(F) HMI** — antarmuka grafis yang memberi operator visibilitas dan kendali.
- **(G) Data Historian** — basis data deret waktu yang mengarsipkan catatan operasional jangka panjang.

</details>

### Latihan 2: Nilai Dampak Kegagalan Satu Komponen

Misalkan **Data Historian (Level 3)** mengalami *offline* untuk pemeliharaan selama dua jam, sementara seluruh **PLC (Level 1)** dan **HMI (Level 2)** tetap sehat.

Apakah pabrik fisik langsung berhenti beroperasi? Mengapa ya atau mengapa tidak?

<details>
<summary>Tinjau Alasan yang Disarankan</summary>

**Tidak.** Dalam ICS yang dirancang dengan baik, loop kendali otomatis berjalan secara lokal di PLC/RTU Level 1, dan operator tetap memiliki visibilitas langsung melalui HMI Level 2. Hilangnya Data Historian Level 3 hanya menjeda sementara pengarsipan tren historis dan pelaporan bisnis, tetapi proses fisik tetap dapat berjalan dengan aman. Ketahanan berlapis ini merupakan alasan utama mengapa fungsi kendali tetap ditempatkan di Level 1 dan tidak bergantung pada server di level yang lebih tinggi.

</details>

---

## Uji Pemahaman

**1. Apa siklus berulang dasar yang dijalankan oleh sebuah PLC?**

<details>
<summary>Lihat Jawaban</summary>

PLC terus-menerus menjalankan **scan cycle**: membaca input dari sensor, mengevaluasi logika kendali yang telah diprogram, dan memperbarui output ke aktuator.

</details>

**2. Bagaimana perbedaan HMI dengan sistem SCADA?**

<details>
<summary>Lihat Jawaban</summary>

**HMI (Human-Machine Interface)** adalah layar atau antarmuka lokal yang digunakan operator untuk melihat dan berinteraksi dengan satu mesin atau area proses. **SCADA (Supervisory Control and Data Acquisition)** adalah arsitektur pengawasan yang lebih luas—menggabungkan server, komunikasi, dan antarmuka operator—yang memantau dan mengoordinasikan berbagai PLC, RTU, serta lokasi di seluruh fasilitas besar atau wilayah geografis yang luas.

</details>

**3. Mengapa RTU umum dipilih untuk katup jalur pipa terpencil atau sumur air pedesaan?**

<details>
<summary>Lihat Jawaban</summary>

RTU dirancang khusus untuk lokasi yang keras, tanpa awak, dan tersebar secara geografis—menawarkan komunikasi telemetri area luas (seperti radio, seluler, atau satelit) serta operasi berdaya rendah atau baterai/tenaga surya.

</details>

**4. Apa peran Data Historian, dan mengapa komponen ini bernilai bagi insinyur maupun tim perusahaan?**

<details>
<summary>Lihat Jawaban</summary>

Data Historian mencatat pengukuran operasional berstempel waktu selama berbulan-bulan atau bertahun-tahun. Insinyur menggunakannya untuk analisis tren, pemecahan masalah, dan pemeliharaan prediktif, sementara tim perusahaan menggunakan data *historian* yang direplikasi untuk pelaporan produksi dan kepatuhan regulasi tanpa melakukan *query* langsung ke pengendali Level 1 yang sedang aktif.

</details>

---

## Bacaan Lanjutan

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Menjelaskan arsitektur SCADA, DCS, PLC, RTU, HMI, dan Historian secara mendetail.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Ringkasan pengantar gratis dan buletin peringatan yang membahas komponen umum ICS.
- **Modul Berikutnya:** [Modul 5: Dasar-Dasar Jaringan Industri](/id/ot-ics/05-industrial-network-fundamentals/) — Pelajari bagaimana perangkat-perangkat ini berkomunikasi dan mengapa protokol industri lawas menghadirkan tantangan keamanan yang unik.
