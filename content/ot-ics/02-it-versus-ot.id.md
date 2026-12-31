---
title: "IT vs. OT"
linkTitle: "02. IT vs. OT"
weight: 20
description: "Membandingkan Information Technology dan Operational Technology dalam hal prioritas keamanan, siklus hidup aset, jadwal patching, batasan real-time, serta keselamatan fisik."
level: "Basic"
tags:
  - it-vs-ot
  - cia-triad
  - safety
  - availability
  - patching
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Mengapa prioritas keamanan IT tradisional (**Confidentiality, Integrity, Availability**) disusun ulang di OT untuk menempatkan **Safety (Keselamatan)** di urutan pertama, diikuti oleh **Availability, Integrity, dan Confidentiality**.
- Bagaimana siklus hidup perangkat keras, jadwal *patching*, dan kebutuhan operasional *real-time* berbeda secara drastis antara jaringan kantor dan pabrik industri.
- Mengapa kebiasaan standar IT—seperti *reboot* otomatis, pemindaian kerentanan agresif, atau *patching* bulanan langsung—dapat mengganggu atau membahayakan lingkungan OT.

### Mengapa Ini Penting

Salah satu kesalahan paling umum yang dilakukan pendatang baru saat memasuki keamanan siber OT adalah memperlakukan pengendali pabrik dan server jaringan listrik seperti laptop perusahaan biasa. Karantina antivirus otomatis atau *reboot* mendadak yang hanya menjadi gangguan kecil di kantor dapat menghentikan lini produksi 24/7 atau membuat operator buta terhadap proses yang berbahaya. Memahami perbedaan IT vs. OT mencegah tim keamanan yang berniat baik justru memicu gangguan operasional sendiri.

### Prasyarat

- Menyelesaikan [Modul 1: Pengenalan OT dan ICS](/id/ot-ics/01-introduction-to-ot-and-ics/).
- Pemahaman dasar mengenai CIA Triad dari domain [Cybersecurity](/id/cybersecurity/).

---

## Dasar-Dasar

### Menggeser Urutan Prioritas Keamanan

Dalam keamanan IT tradisional, tim umumnya memprioritaskan **CIA Triad** dengan urutan berikut:

1. **Confidentiality (Kerahasiaan):** Mencegah pengungkapan tidak sah atas data sensitif (catatan pelanggan, kata sandi, kekayaan intelektual).
2. **Integrity (Integritas):** Memastikan data tidak dimanipulasi atau rusak.
3. **Availability (Ketersediaan):** Menjaga sistem dan aplikasi tetap dapat diakses saat dibutuhkan.

Di lingkungan OT/ICS, realitas fisik mengubah hierarki tersebut. **Keselamatan manusia dan lingkungan** berada di atas segalanya. Berikutnya adalah **Availability** (menjaga proses fisik esensial tetap berjalan terus-menerus) dan **Integrity** (memastikan pembacaan sensor dan perintah kendali dapat dipercaya sehingga mesin bekerja secara akurat), sementara **Confidentiality** umumnya berada di peringkat lebih bawah karena nilai sensor mentah seperti "suhu tangki = 42°C" jarang bersifat rahasia negara—meski kekayaan intelektual (resep produksi, desain pabrik) dan kredensial tetap wajib dilindungi.

### Perilaku *Real-Time* dan Deterministik

Jaringan IT kantor dirancang untuk **throughput tinggi** dan dapat dengan mudah menoleransi jeda singkat. Jika sebuah halaman web membutuhkan waktu dua detik lebih lama untuk dimuat atau email tiba terlambat 30 detik, tidak ada kerugian fisik yang terjadi.

Loop kendali industri membutuhkan respons yang **deterministik dan *real-time***. Relai proteksi di gardu induk listrik atau robot pengemasan berkecepatan tinggi mengharapkan sinyal dalam jendela milidetik yang dapat diprediksi. *Jitter* jaringan yang tidak terduga, paket kendali yang hilang, atau lonjakan CPU akibat perangkat lunak keamanan yang berat dapat menyebabkan peralatan *trip* (berhenti otomatis) atau gagal melewati pemeriksaan keselamatan.

---

## Konsep Inti

### Piramida Prioritas: IT vs. OT

```mermaid
flowchart TB
    subgraph IT["Urutan Prioritas IT Umum"]
        direction TB
        IT1["1. Confidentiality (Lindungi Data)"]
        IT2["2. Integrity (Jaga Keandalan Data)"]
        IT3["3. Availability (Jaga Aplikasi Tetap Online)"]
        IT1 --> IT2 --> IT3
    end

    subgraph OT["Urutan Prioritas OT Umum"]
        direction TB
        OT0["0. Physical Safety (Manusia & Lingkungan Utama)"]
        OT1["1. Availability (Operasi Berkelanjutan)"]
        OT2["2. Integrity (Sinyal & Perintah Akurat)"]
        OT3["3. Confidentiality (Lindungi Kredensial & IP)"]
        OT0 --> OT1 --> OT2 --> OT3
    end
```

### Perbandingan Berdampingan: IT vs. OT

| Dimensi | Information Technology (IT) | Operational Technology (OT / ICS) |
|---------|-----------------------------|-----------------------------------|
| **Misi Utama** | Memproses, menyimpan, dan mengomunikasikan data bisnis | Memantau dan mengendalikan proses fisik secara aman dan andal |
| **Prioritas Keamanan** | Confidentiality → Integrity → Availability | **Safety** → Availability → Integrity → Confidentiality |
| **Siklus Hidup Aset Umum** | 3–5 tahun (pembaruan perangkat keras berkala) | 15–25+ tahun (peralatan modal yang dirancang untuk beroperasi puluhan tahun) |
| **Ritme Patching** | Sering (pembaruan bulanan atau mingguan otomatis) | Jarang; memerlukan validasi vendor dan jendela pemeliharaan terjadwal (kuartalan, semesteran, atau saat *turnaround* tahunan) |
| **Toleransi Reboot** | Tinggi; sistem sering kali dapat melakukan *reboot* semalaman atau *failover* otomatis | Sangat rendah; me-*reboot* pengendali dapat menghentikan proses berkelanjutan atau memerlukan prosedur penghentian aman |
| **Kebutuhan Waktu (*Timing*)** | Non-*real-time*; lonjakan latensi sesaat biasanya dapat diterima | *Real-time* / deterministik; latensi rendah yang konsisten sangat krusial bagi loop kendali |
| **Konsekuensi Kegagalan** | Kerugian finansial, kebocoran data, penurunan produktivitas sementara | Kerusakan peralatan, gangguan layanan (listrik/air), pencemaran lingkungan, atau cedera fisik |
| **Pengujian Keamanan** | Pemindaian kerentanan aktif dan pemeriksaan otomatis rutin adalah hal wajar | Pemindaian aktif yang agresif dapat merusak/mematikan perangkat lawas (*legacy*); pengamatan pasif dan pengujian lab luring (*offline*) lebih diutamakan |
| **Sistem Operasi** | Windows, Linux, macOS standar yang mendekati versi terkini | Campuran *firmware* proprietary, *embedded real-time OS* (RTOS), dan versi OS lawas berumur panjang yang terikat perangkat lunak vendor |

### Mengapa *Patching* Berbeda di Lingkungan OT

Di dunia IT, membiarkan kerentanan yang sudah diketahui tanpa *patch* selama enam bulan biasanya tidak dapat diterima. Di OT, *patching* tidak dapat dilakukan tergesa-gesa tanpa peninjauan teknik yang cermat karena:

1. **Sertifikasi Vendor:** Memasang *patch* sistem operasi yang belum disetujui pada *workstation* industri dapat merusak perangkat lunak kendali dari vendor atau menggugurkan garansi dukungan peralatan.
2. **Jendela Pemeliharaan yang Terbatas:** Kilang minyak, instalasi pengolahan air, atau pendingin rumah sakit tidak bisa begitu saja dimulai ulang pada pukul 02.00 Selasa dini hari. Pembaruan besar sering kali harus menunggu jadwal penghentian pemeliharaan terencana.
3. **Kontrol Kompensasi (*Compensating Controls*):** Karena *patching* langsung sering kali mustahil dilakukan, tim pertahanan OT sangat mengandalkan **kontrol kompensasi**—seperti segmentasi jaringan, kontrol akses yang ketat, *application allowlisting*, dan pemantauan—untuk menurunkan risiko sampai jendela pemeliharaan yang aman tiba.

---

## Contoh Praktis

### Latihan 1: Skenario Keputusan *Patching* IT vs. OT

Bandingkan bagaimana tim keamanan seharusnya menangani pembaruan sistem operasi kritis yang sama pada dua mesin berbeda:

- **Mesin A (Laptop Keuangan Perusahaan):** Digunakan oleh akuntan untuk mengakses email *cloud* dan *spreadsheet*.
- **Mesin B (Workstation Operator Instalasi Air):** Menampilkan tekanan pompa secara langsung dan alarm dosis bahan kimia untuk fasilitas pengolahan air kota yang beroperasi 24/7.

**Alur Pengambilan Keputusan:**

| Langkah Keputusan | Mesin A (Laptop IT) | Mesin B (Workstation Operator OT) |
|-------------------|---------------------|-----------------------------------|
| **Pengujian** | Validasi singkat pada grup uji coba (*pilot*) IT | Verifikasi persetujuan vendor dan uji terlebih dahulu di lingkungan *staging*/lab yang terisolasi |
| **Penjadwalan** | Terapkan otomatis pada siklus *patch* mingguan berikutnya | Jadwalkan pada jendela pemeliharaan terencana dengan persetujuan tim operasi dan konsol operator cadangan yang siap |
| **Rencana Pemulihan (*Rollback*)** | Cadangan standar IT / *re-image* | Cadangan *image* luring (*offline*) yang terverifikasi dan prosedur *rollback* cepat yang terdokumentasi |
| **Perlindungan Sementara** | Biasanya tidak diperlukan lebih dari beberapa hari | Terapkan kontrol kompensasi segera (batasi akses jaringan, blokir media USB, pantau koneksi) |

### Latihan 2: Kenali Kebiasaan IT yang Berisiko di Pabrik OT

Seorang administrator IT yang antusias diminta membantu mengaudit lantai manufaktur untuk pertama kalinya dan mengusulkan tiga tindakan:

1. Menjalankan pemindai port jaringan berkecepatan tinggi secara agresif ke seluruh subnet pengendali pabrik saat jam produksi siang hari.
2. Mengaktifkan pembaruan Windows otomatis dengan *reboot* paksa pukul 03.00 pagi pada layar pemantauan lini produksi.
3. Menginventarisasi seluruh aset ruang kendali dengan meninjau tabel *switch* jaringan dan meminta diagram arsitektur yang sudah ada kepada insinyur pabrik.

Tindakan mana yang berisiko, dan mana yang aman?

<details>
<summary>Tinjau Evaluasi yang Disarankan</summary>

- **Tindakan 1 (Berisiko):** Pengendali industri lawas memiliki daya pemrosesan terbatas dan *network stack* yang rapuh; pemindaian aktif yang agresif dapat membekukan pengendali atau menghentikan produksi.
- **Tindakan 2 (Berisiko):** *Reboot* otomatis yang tidak terencana dapat menyebabkan *loss of view* mendadak pada lini 24/7 atau merusak perangkat lunak vendor yang belum divalidasi.
- **Tindakan 3 (Aman):** Mengumpulkan informasi aset secara kolaboratif dari diagram yang ada, tabel konfigurasi *switch*, dan insinyur pabrik menghindari gangguan terhadap operasi yang sedang berjalan.

</details>

---

## Uji Pemahaman

**1. Faktor apa yang berada di posisi paling atas dalam prioritas keamanan siber OT, bahkan di atas Availability?**

<details>
<summary>Lihat Jawaban</summary>

**Keselamatan fisik (*physical safety*)** (melindungi nyawa manusia, keselamatan pekerja, dan lingkungan sekitar). Langkah keamanan tidak boleh mengorbankan sistem keselamatan fasilitas atau kemampuan penghentian darurat secara aman.

</details>

**2. Kira-kira berapa lama aset industri OT biasanya tetap beroperasi dibandingkan aset IT perusahaan?**

<details>
<summary>Lihat Jawaban</summary>

Aset IT perusahaan umumnya memiliki siklus hidup **3–5 tahun**, sedangkan peralatan OT/ICS sering kali tetap beroperasi selama **15–25 tahun** (dan terkadang lebih lama).

</details>

**3. Mengapa tim OT sering mengandalkan "kontrol kompensasi" alih-alih *patching* langsung?**

<details>
<summary>Lihat Jawaban</summary>

Sistem industri sering berjalan terus-menerus, membutuhkan validasi vendor sebelum *patch* dipasang, atau menjalankan *firmware* lawas yang tidak lagi mendapatkan pembaruan. Kontrol kompensasi—seperti segmentasi jaringan, pembatasan akses jarak jauh, dan pemantauan—melindungi sistem yang rentan tanpa memaksakan *reboot* atau *downtime* yang tidak aman.

</details>

**4. Mengapa jeda singkat atau *reboot* mendadak yang tergolong sepele di jaringan IT dapat berdampak serius di jaringan OT?**

<details>
<summary>Lihat Jawaban</summary>

Proses OT berjalan di bawah batasan *real-time* dan deterministik. Kehilangan sinyal kendali atau kehilangan layar operator di tengah proses fisik yang aktif dapat membuat peralatan *trip* dan berhenti, merusak *batch* produksi, merusak mesin, atau membuat operator tidak mampu merespons alarm.

</details>

---

## Bacaan Lanjutan

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Menyajikan perbandingan menyeluruh antara karakteristik IT dan OT, kebutuhan performa, serta prioritas keamanan.
- **CISA ICS Guidance:** [Industrial Control Systems (ICS) Resources](https://www.cisa.gov/topics/industrial-control-systems) — Panduan praktis untuk mempertahankan lingkungan industri secara aman.
- **Modul Berikutnya:** [Modul 3: Dasar-Dasar Purdue Model](/id/ot-ics/03-purdue-model-fundamentals/) — Pelajari bagaimana organisasi menyusun jaringan IT dan OT ke dalam lapisan arsitektur yang jelas.
