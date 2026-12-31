---
title: "Pengenalan IEC 62443"
linkTitle: "08. Pengenalan IEC 62443"
weight: 80
description: "Gambaran umum tingkat pemula mengenai standar ISA/IEC 62443: empat kelompoknya, Zones dan Conduits, Security Levels (SL 1–4), serta bagaimana standar ini melengkapi NIST SP 800-82 Rev. 3."
level: "Basic"
tags:
  - iec-62443
  - nist-800-82
  - zones-and-conduits
  - security-levels
  - standards
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Apa itu rangkaian standar **ISA/IEC 62443** dan mengapa standar ini menjadi kerangka kerja internasional utama untuk keamanan siber Industrial Automation and Control Systems (IACS).
- Struktur **empat kelompok** IEC 62443 (*General*, *Policies & Procedures*, *System*, dan *Component*).
- Blok penyusun arsitektur inti berupa **Zones dan Conduits** serta **Security Levels (SL 1 hingga SL 4)**.
- Bagaimana **ISA/IEC 62443** dan **NIST SP 800-82 Rev. 3** saling melengkapi, bukan saling bersaing.

### Mengapa Ini Penting

Seiring perkembangan Anda di bidang keamanan siber OT/ICS, Anda akan terus mendengar organisasi, vendor peralatan, dan regulator menyebut IEC 62443 serta NIST SP 800-82 Rev. 3. Bahkan di tingkat pemula, memahami bagaimana standar-standar ini membagi tanggung jawab—mulai dari pemilik pabrik hingga produsen PLC—membantu Anda menghubungkan semua materi yang telah dipelajari dari Modul 1 hingga Modul 7 menjadi satu gambaran yang utuh.

### Prasyarat

- Menyelesaikan [Modul 3: Dasar-Dasar Purdue Model](/id/ot-ics/03-purdue-model-fundamentals/) dan [Modul 7: Prinsip Dasar Segmentasi dan Pertahanan](/id/ot-ics/07-basic-segmentation-and-defense-principles/).

---

## Dasar-Dasar

### Apa Itu ISA/IEC 62443?

**ISA/IEC 62443** adalah rangkaian standar keamanan siber internasional yang disusun bersama oleh International Society of Automation (ISA) dan International Electrotechnical Commission (IEC). Standar ini menyediakan pendekatan berbasis risiko yang terstruktur untuk mengamankan Industrial Automation and Control Systems (IACS) di sepanjang seluruh siklus hidupnya.

Alih-alih berfokus pada satu peran saja, IEC 62443 mengakui bahwa keamanan industri adalah **tanggung jawab bersama** di antara tiga pemangku kepentingan utama:

- **Asset Owners (Pemilik Aset):** Perusahaan yang mengoperasikan pabrik, utilitas, atau fasilitas.
- **System Integrators & Maintenance Providers (Integrator Sistem & Penyedia Pemeliharaan):** Tim rekayasa yang merancang, memasang, dan merawat sistem industri.
- **Product Suppliers / Vendors (Pemasok Produk):** Produsen yang membuat PLC, RTU, HMI, *switch* industri, dan perangkat lunak kendali.

### Empat Kelompok IEC 62443

Rangkaian standar ini disusun ke dalam empat kelompok logis (bernomor `62443-1-x` hingga `62443-4-x`):

| Kelompok | Nomor Seri | Area Fokus | Audiens Utama |
|----------|------------|------------|---------------|
| **1. General (Umum)** | `IEC 62443-1-x` | Kosakata bersama, konsep dasar, model, dan metrik keamanan | Semua pemangku kepentingan |
| **2. Policies & Procedures (Kebijakan & Prosedur)** | `IEC 62443-2-x` | Program manajemen, tata kelola, manajemen *patch*, dan persyaratan keamanan untuk mengoperasikan serta memelihara sistem | Pemilik Aset & Penyedia Layanan |
| **3. System (Sistem)** | `IEC 62443-3-x` | Penilaian risiko tingkat sistem, segmentasi arsitektur (*Zones & Conduits*), dan persyaratan keamanan sistem | Pemilik Aset & Integrator Sistem |
| **4. Component (Komponen)** | `IEC 62443-4-x` | Siklus hidup pengembangan produk yang aman dan kapabilitas keamanan teknis yang dibangun ke dalam perangkat industri individual | Pemasok Produk (Vendor) |

---

## Konsep Inti

### Zones dan Conduits

Jika Purdue Model (Modul 3) memberi Anda peta referensi vertikal sebuah fasilitas, konsep **Zones dan Conduits** dari IEC 62443 memberi Anda cara yang fleksibel untuk menerapkan batas keamanan di lingkungan industri dunia nyata mana pun:

- **Zone (Zona):** Pengelompokan logis atau fisik dari aset-aset yang memiliki **persyaratan keamanan yang sama** (misalnya, Zona Kendali Lini Pengemasan, Zona Industrial DMZ, atau Zona Sistem Keselamatan).
- **Conduit (Saluran Terkendali):** Jalur komunikasi terkontrol yang menghubungkan dua zona atau lebih (seperti tautan yang ditegakkan oleh *firewall* antara Industrial DMZ dan Zona Operasi Situs, atau jalur akses jarak jauh terenkripsi). Setiap *conduit* wajib menegakkan secara ketat lalu lintas apa yang diizinkan melintasi batas zona.

```mermaid
flowchart LR
    Z_ENT["Zone: IT Perusahaan (Kepercayaan OT Lebih Rendah)"] <-- "Conduit 1 (Outer Firewall — Hanya Layanan Terfilter)" --> Z_DMZ["Zone: Industrial DMZ (Staging Termediasi)"]
    Z_DMZ <-- "Conduit 2 (Inner Firewall — Allowlist Ketat)" --> Z_OPS["Zone: Pengawasan & Operasi Pabrik (HMI, Historian)"]
    Z_OPS <-- "Conduit 3 (Batas Kendali — Hanya Protokol Kendali)" --> Z_CTRL["Zone: Kendali Proses (PLC & Kendali Lapangan)"]
    Z_CTRL <-- "Conduit 4 (Batas Keselamatan Terbatas)" --> Z_SIS["Zone: Safety Instrumented Systems (Perlindungan Tertinggi)"]
```

### Security Levels (SL 1 hingga SL 4)

Tidak semua zona membutuhkan tingkat perlindungan yang sama—panel pencahayaan gudang yang tidak kritis tidak menghadapi konsekuensi atau profil ancaman yang sama seperti gardu induk listrik atau sistem keselamatan kimia. IEC 62443 mendefinisikan empat **Security Levels (SL 1–SL 4)** berdasarkan sumber daya, keahlian, dan motivasi ancaman yang dihadapi:

| Security Level | Tujuan Perlindungan Konseptual | Profil Ancaman yang Dicakup |
|----------------|--------------------------------|-----------------------------|
| **SL 1** | Perlindungan terhadap pelanggaran tidak disengaja atau kebetulan | Kesalahan manusia yang tidak disengaja atau penyalahgunaan tak terencana (bukan penyerang yang disengaja) |
| **SL 2** | Perlindungan terhadap pelanggaran disengaja menggunakan cara sederhana | Penyerang dengan sumber daya rendah, keahlian IT umum, dan motivasi rendah |
| **SL 3** | Perlindungan terhadap pelanggaran disengaja menggunakan cara canggih | Penyerang dengan sumber daya menengah, **keahlian khusus ICS/OT**, dan motivasi menengah |
| **SL 4** | Perlindungan terhadap pelanggaran disengaja menggunakan cara canggih dan sumber daya luas | Aktor ancaman bersumber daya tinggi, bermotivasi tinggi, dengan keahlian khusus ICS/OT tingkat lanjut |

Dengan menetapkan target *Security Level* pada setiap zona berdasarkan penilaian risiko, organisasi terhindar dari **perlindungan yang kurang (*under-protecting*)** pada zona keselamatan kritis sekaligus **pemborosan biaya (*over-spending*)** pada area pendukung berdampak rendah.

### Bagaimana IEC 62443 Melengkapi NIST SP 800-82 Rev. 3

Pemula sering bertanya apakah suatu organisasi harus memilih **ISA/IEC 62443** atau **NIST SP 800-82 Rev. 3** (*Guide to Operational Technology (OT) Security*). Dalam praktiknya, keduanya bekerja sangat selaras bersama-sama:

| Aspek | ISA/IEC 62443 | NIST SP 800-82 Rev. 3 |
|-------|---------------|-----------------------|
| **Sifat Dokumen** | Rangkaian standar teknis internasional multi-bagian (mendukung kesesuaian formal dan sertifikasi produk/sistem) | Publikasi panduan pemerintah AS yang gratis dan komprehensif, menawarkan saran praktis keamanan OT dan penyesuaian kontrol |
| **Keunggulan Utama** | Mendefinisikan tanggung jawab bersama yang jelas di antara pemilik aset, integrator, dan vendor; memformalkan *Zones*, *Conduits*, dan *Security Levels* | Menjelaskan arsitektur OT, manajemen risiko, praktik *defense-in-depth*, serta cara menyesuaikan kontrol keamanan NIST yang lebih luas secara aman untuk OT |
| **Cara Keduanya Bekerja Bersama** | Digunakan untuk menyusun arsitektur zona, menetapkan persyaratan keamanan saat membeli peralatan vendor baru, dan mengukur kematangan (*maturity*) | Digunakan berdampingan dengan IEC 62443 sebagai panduan operasional dan referensi tata kelola yang mudah diakses untuk mengamankan lingkungan OT |

---

## Contoh Praktis

### Latihan 1: Tinjau Tabel Zone & Conduit Sederhana

Berikut adalah draf **ringkasan Zone & Conduit** untuk instalasi pengolahan air kota kecil. Tinjau tabel tersebut dan temukan **satu kelemahan keamanan utama**:

| ID Conduit | Zona Sumber | Zona Tujuan | Tujuan yang Diizinkan | Mekanisme Perlindungan |
|------------|-------------|-------------|-----------------------|------------------------|
| **C-01** | Zona IT Perusahaan | Zona Industrial DMZ | Pelaporan produksi baca-saja & dukungan jarak jauh MFA | *Outer firewall* + *jump host* MFA |
| **C-02** | Zona Industrial DMZ | Zona Kendali Pengawasan | Sinkronisasi *historian* tereplikasi & pemeliharaan disetujui | *Inner firewall* (*allowlist* ketat) |
| **C-03** | Zona Kendali Pengawasan | Zona Kendali Proses (PLC) | Pemantauan HMI langsung dan pengawasan *setpoint* | *Firewall* industri (hanya lalu lintas kendali) |
| **C-04** | Zona IT Perusahaan | Zona Keselamatan (Penghentian Darurat) | Pemeriksaan status langsung dari dasbor kantor | Rute jaringan tanpa pembatasan |

<details>
<summary>Tinjau Temuan yang Disarankan</summary>

**Kelemahan: Conduit C-04.** Jalur ini menghubungkan **Zona IT Perusahaan** berkepercayaan rendah langsung ke **Zona Keselamatan** berkekritisan tertinggi melalui rute tanpa pembatasan—sepenuhnya melewati Industrial DMZ dan menempatkan sistem keselamatan darurat dalam risiko parah. **C-04 harus dihapus**; jika manajemen memerlukan visibilitas status tingkat tinggi, ringkasan status baca-saja harus mengalir ke atas secara aman melalui *conduit* terkontrol dan dilihat melalui Industrial DMZ.

</details>

### Latihan 2: Cocokkan Pemangku Kepentingan dengan Kelompok IEC 62443

Cocokkan setiap aktivitas dunia nyata berikut dengan kelompok IEC 62443 yang paling relevan (`General`, `Policies & Procedures`, `System`, atau `Component`):

1. Produsen PLC membangun *secure boot* dan pemeriksaan *firmware* bertanda tangan (*signed firmware*) ke dalam model pengendali generasi berikutnya.
2. Perusahaan utilitas menetapkan kebijakan manajemen *patch* tahunan dan program pelatihan keamanan OT bagi staf.
3. Integrator sistem membagi jaringan pabrik baru menjadi lima *Zones* yang dihubungkan oleh *Conduits* yang ditegakkan oleh *firewall*.
4. Analis keamanan pemula mempelajari terminologi standar IACS dan konsep dasar keamanan.

<details>
<summary>Tinjau Pencocokan yang Disarankan</summary>

1. **Component (`62443-4-x`)** — berfokus pada pengembangan produk yang aman dan kapabilitas keamanan tingkat perangkat yang dibangun oleh vendor.
2. **Policies & Procedures (`62443-2-x`)** — mencakup program keamanan organisasi, tata kelola, dan proses pemeliharaan.
3. **System (`62443-3-x`)** — membahas arsitektur tingkat sistem, penilaian risiko, serta *Zones & Conduits*.
4. **General (`62443-1-x`)** — menetapkan kosakata bersama, konsep dasar, dan model untuk semua pihak.

</details>

---

## Uji Pemahaman

**1. Apa empat kelompok utama dalam rangkaian standar ISA/IEC 62443?**

<details>
<summary>Lihat Jawaban</summary>

1. **General** (`62443-1-x`)
2. **Policies & Procedures** (`62443-2-x`)
3. **System** (`62443-3-x`)
4. **Component** (`62443-4-x`)

</details>

**2. Dalam IEC 62443, apa perbedaan antara Zone dan Conduit?**

<details>
<summary>Lihat Jawaban</summary>

**Zone** adalah pengelompokan aset fisik atau logis yang memiliki persyaratan keamanan yang sama. **Conduit** adalah saluran komunikasi terkontrol yang menghubungkan antar-zona dan menegakkan kebijakan keamanan pada lalu lintas yang mengalir di antara keduanya.

</details>

**3. Apa perbedaan utama antara Security Level 1 (SL 1) dan Security Level 3 (SL 3)?**

<details>
<summary>Lihat Jawaban</summary>

**SL 1** melindungi dari penyalahgunaan kebetulan atau tidak disengaja (kesalahan manusia yang tidak disengaja), sedangkan **SL 3** melindungi dari serangan yang disengaja menggunakan cara canggih, sumber daya menengah, dan **keahlian khusus ICS/OT**.

</details>

**4. Bagaimana ISA/IEC 62443 dan NIST SP 800-82 Rev. 3 saling melengkapi?**

<details>
<summary>Lihat Jawaban</summary>

ISA/IEC 62443 menyediakan struktur standar internasional—mendefinisikan peran bagi pemilik aset, integrator, dan vendor bersama *Zones*, *Conduits*, serta *Security Levels*—sedangkan NIST SP 800-82 Rev. 3 menyediakan panduan keamanan OT yang gratis, praktis, dan komprehensif beserta rekomendasi manajemen risiko yang dapat diterapkan organisasi berdampingan dengan IEC 62443.

</details>

---

## Bacaan Lanjutan

- **ISA/IEC 62443 Overview:** [ISA/IEC 62443 Series of Standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) — Gambaran resmi mengenai keempat kelompok, peran pemangku kepentingan, dan program sertifikasi.
- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Panduan keamanan OT publik komprehensif yang melengkapi ISA/IEC 62443.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Materi pelatihan pengantar OT/ICS gratis, buletin peringatan, dan panduan arsitektur.
- **Kembali ke Ikhtisar Domain:** [Dasar-Dasar Keamanan Siber OT / ICS](/id/ot-ics/) — Tinjau kembali kedelapan modul atau jelajahi domain OrchidLabs berikutnya: [Dasar-Dasar AI & LLM](/id/ai-llm/).
