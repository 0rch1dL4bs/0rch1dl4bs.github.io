---
title: "Pengenalan OT dan ICS"
linkTitle: "01. Pengenalan OT & ICS"
weight: 10
description: "Memahami apa itu Operational Technology (OT) dan Industrial Control Systems (ICS), di mana keduanya beroperasi dalam infrastruktur kritis, serta bagaimana insiden siber dapat menimbulkan dampak fisik di dunia nyata."
level: "Basic"
tags:
  - ot
  - ics
  - critical-infrastructure
  - cyber-physical
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Apa yang dimaksud dengan **Operational Technology (OT)** dan **Industrial Control Systems (ICS)** serta bagaimana hubungan di antara keduanya.
- Di mana OT dan ICS hadir dalam infrastruktur kritis sehari-hari seperti pembangkit dan distribusi listrik, pengolahan air, manufaktur, serta sistem HVAC gedung atau penyimpanan dingin (*cold storage*).
- Apa itu **dampak siber-fisik** (*cyber-physical impact*) dan mengapa tindakan digital di dalam jaringan OT dapat memengaruhi peralatan fisik, layanan esensial, serta keselamatan manusia.

### Mengapa Ini Penting

Sebagian besar pemula pertama kali mempelajari keamanan siber dalam konteks Information Technology (IT)—melindungi email, situs web, basis data, dan laptop kantor. Namun, listrik yang menyalakan rumah Anda, air bersih yang mengalir dari keran, dan pendingin yang menjaga keamanan vaksin serta bahan pangan semuanya bergantung pada sistem industri khusus. Memahami apa itu OT dan ICS adalah langkah pertama untuk melindungi tulang punggung digital dari dunia fisik.

### Prasyarat

- Tidak memerlukan latar belakang teknik industri sebelumnya.
- Pemahaman umum tentang konsep dasar IT (komputer, jaringan, dan perangkat lunak) akan sangat membantu.

---

## Dasar-Dasar

### Apa Itu Operational Technology (OT)?

**Operational Technology (OT)** merujuk pada sistem perangkat keras dan perangkat lunak terprogram yang memantau, mendeteksi, atau mengendalikan secara langsung perangkat fisik, proses, dan kejadian di dalam suatu perusahaan atau fasilitas industri.

Jika sistem IT terutama memproses **data** (dokumen, transaksi keuangan, catatan pelanggan), sistem OT berinteraksi langsung dengan **realitas fisik**—mengukur hal-hal seperti suhu, tekanan, laju aliran (*flow rate*), tegangan, atau kecepatan, serta memerintahkan katup (*valve*), pompa, motor, relai, dan pemutus sirkuit (*circuit breaker*) untuk bekerja.

### Apa Itu Industrial Control System (ICS)?

**Industrial Control Systems (ICS)** adalah bagian utama dari OT. Sebuah ICS menggabungkan komponen kendali—seperti sensor lapangan, pengendali otomatis (*controller*), layar operator, dan server pengawas (*supervisory server*)—untuk menjalankan proses industri secara andal dan aman.

Bayangkan hubungannya seperti lingkaran bersarang:

- **OT** adalah payung besar yang mencakup semua teknologi untuk memantau atau mengendalikan operasi fisik (termasuk pabrik industri, sistem otomasi gedung, perangkat medis, dan persinyalan transportasi).
- **ICS** berada di dalam OT dan merujuk secara khusus pada sistem kendali yang digunakan di sektor industri seperti energi, air, minyak dan gas, bahan kimia, serta manufaktur.

### Loop Kendali Umpan Balik (*Feedback Control Loop*)

Inti dari hampir setiap ICS adalah siklus **sense–decide–act** (indra–putuskan–lakukan) yang sederhana dan berlangsung terus-menerus:

1. **Sense (Mengindra):** Sensor mengukur kondisi fisik (misalnya, ketinggian air di dalam tangki penyimpanan).
2. **Decide (Memutuskan):** Pengendali membandingkan hasil pengukuran tersebut dengan nilai target yang disebut **setpoint** (misalnya, menjaga tangki tetap terisi antara 60% hingga 80%).
3. **Act (Bertindak):** Jika permukaan air turun di bawah 60%, pengendali mengirimkan sinyal ke **aktuator** (seperti motor listrik yang menggerakkan pompa) agar menyala hingga ketinggian target tercapai.

---

## Konsep Inti

### Bagaimana Tindakan Siber Menghasilkan Dampak Fisik

Karena sistem OT menjembatani instruksi digital dan peralatan mekanis, sistem ini merupakan **sistem siber-fisik** (*cyber-physical systems*). Perintah perangkat lunak yang dikirim melalui jaringan tidak sekadar memperbarui *spreadsheet*—perintah itu dapat membuka pintu air, memutar turbin, mengubah dosis bahan kimia, atau mematikan unit pendingin.

```mermaid
flowchart LR
    OP["Konsol Operator (Perintah Digital)"] --> CTRL["Pengendali (Logika & Setpoint)"]
    CTRL --> ACT["Aktuator (Katup, Pompa, Pemutus Sirkuit)"]
    ACT --> PROC["Proses Fisik (Air, Listrik, Pendinginan)"]
    PROC --> SENS["Sensor (Level, Tekanan, Suhu)"]
    SENS --> CTRL
    CTRL --> OP
```

### Contoh Infrastruktur Kritis di Dunia Nyata

OT dan ICS bekerja secara senyap di balik berbagai layanan esensial setiap hari. Tabel berikut menggambarkan bagaimana konsep *sense–decide–act* yang sama menggerakkan empat sektor yang sangat berbeda:

| Sektor | Proses Fisik yang Dikendalikan | Input & Output Lapangan yang Umum | Potensi Dampak Siber-Fisik |
|--------|--------------------------------|-----------------------------------|----------------------------|
| **Tenaga Listrik** | Pembangkitan, transmisi, dan distribusi listrik | Sensor tegangan dan frekuensi; pemutus sirkuit gardu induk dan transformator | Pemadaman listrik regional, kerusakan peralatan akibat pemutusan/penyambungan di luar sinkronisasi, gangguan rumah sakit/lalu lintas |
| **Air & Air Limbah** | Pemompaan, penyaringan, disinfeksi kimia, dan pengolahan limbah | Pengukur ketinggian tangki, sensor aliran, penganalisis klorin; pompa masuk dan katup dosis | Hilangnya tekanan air minum, kadar bahan kimia yang tidak aman, tumpahan limbah ke lingkungan |
| **Manufaktur** | Perakitan otomatis, pengemasan, robotika, dan kontrol kualitas | Sensor kedekatan (*proximity*), enkoder robot, pengatur waktu konveyor; lengan robot, mesin pres, dan penggerak konveyor | Penghentian produksi, produk cacat atau tidak aman, cedera fisik pada pekerja lantai pabrik |
| **HVAC & Penyimpanan Dingin** | Pengendalian iklim di gedung, pusat data, gudang pangan, dan penyimpanan farmasi | Probe suhu dan kelembapan; *chiller*, kipas, *damper*, dan unit kompresor | Kerusakan vaksin atau pasokan makanan, ruang server kepanasan, kualitas udara dalam ruangan tidak aman |

### Kategori Dampak Siber-Fisik

Ketika lingkungan OT/ICS terganggu—baik oleh serangan siber, kesalahan konfigurasi, maupun kegagalan peralatan—konsekuensinya jauh melampaui sekadar pencurian berkas:

- **Dampak Keselamatan (*Safety Impact*):** Risiko cedera atau hilangnya nyawa bagi personel pabrik maupun masyarakat sekitar (misalnya, tekanan berlebih pada *boiler* atau penonaktifan alarm).
- **Gangguan Operasional (*Operational Disruption*):** Penghentian paksa lini produksi, utilitas, atau logistik yang memicu kelangkaan berantai di hilir.
- **Kerusakan Peralatan Fisik:** Memaksa mesin bekerja melampaui batas mekanis atau termal yang aman sehingga merusak perangkat keras mahal yang bisa memakan waktu berbulan-bulan untuk diganti.
- **Dampak Lingkungan:** Pelepasan air limbah yang belum diolah, bahan bakar, atau bahan kimia industri secara tidak terkendali.
- **Hilangnya Visibilitas atau Kendali:** Membutakan operator sehingga mereka tidak lagi dapat memercayai pembacaan di layar (**loss of view**) atau tidak lagi dapat mengeluarkan perintah korektif (**loss of control**).

---

## Contoh Praktis

### Latihan 1: Klasifikasikan Sistem sebagai IT atau OT

Sebuah perusahaan pengolahan susu regional mengoperasikan beberapa sistem digital. Klasifikasikan masing-masing sistem berikut sebagai **IT** atau **OT**, lalu jelaskan alasannya:

1. **Pengendali Suhu Pasteurisasi** — memantau suhu susu dan mengatur katup uap untuk menjaga cairan pada suhu 72°C selama 15 detik.
2. **Server Penggajian Perusahaan** — menghitung upah karyawan dan memproses transfer gaji bulanan.
3. **Panel Kendali Pendingin Gudang Penyimpanan Dingin** — mengendalikan kompresor dan memberi peringatan kepada teknisi jika suhu ruang penyimpanan naik di atas 4°C.
4. **Portal Web Pemesanan Pelanggan** — memungkinkan jaringan toko kelontong mengirimkan pesanan pembelian dan mengunduh faktur.

<details>
<summary>Tinjau Klasifikasi yang Disarankan</summary>

1. **OT (ICS):** Mengukur properti fisik (suhu) secara langsung dan menggerakkan katup uap untuk menjamin keamanan pangan.
2. **IT:** Memproses data administratif dan keuangan tanpa pengendalian proses fisik secara langsung.
3. **OT:** Memantau dan mengendalikan mesin pendingin fisik untuk melindungi persediaan barang yang mudah rusak.
4. **IT:** Menangani transaksi bisnis dan data web bagi pelanggan.

</details>

### Latihan 2: Telusuri Rantai Dampak Siber-Fisik

Bayangkan sebuah instalasi pengolahan air kota di mana pihak yang tidak berwenang mengubah pengaturan pengendali sehingga sensor ketinggian tangki penyimpanan diabaikan dan pompa distribusi utama dimatikan saat jam sibuk pagi hari.

Telusuri rantai dampaknya:

- **Kejadian Digital:** Perubahan konfigurasi tidak sah pada sistem kendali.
- **Efek Fisik Langsung:** Pompa berhenti menyalurkan air ke jaringan distribusi kota; tekanan air turun di seluruh kota.
- **Dampak Sekunder bagi Masyarakat:** Warga kehilangan air keran, rumah sakit harus beralih ke cadangan darurat, dan hidran kebakaran kehilangan tekanan yang dibutuhkan untuk pemadaman api darurat.
- **Pelajaran Utama:** Bahkan tanpa merusak perangkat keras, mengganggu proses OT dapat menimbulkan konsekuensi keselamatan publik secara langsung.

---

## Uji Pemahaman

**1. Bagaimana perbedaan mendasar antara Operational Technology (OT) dan Information Technology (IT) di tingkat umum?**

<details>
<summary>Lihat Jawaban</summary>

IT berfokus pada pembuatan, penyimpanan, pengiriman, dan perlindungan informasi digital (seperti email, basis data bisnis, dan aplikasi web). OT berfokus pada pemantauan dan pengendalian peralatan fisik, proses industri, dan kondisi lingkungan (seperti pompa, turbin, lini manufaktur, dan sistem HVAC).

</details>

**2. Apa tiga tahap dasar dalam loop kendali umpan balik tertutup (*closed feedback control loop*) pada ICS?**

<details>
<summary>Lihat Jawaban</summary>

1. **Sense (Mengindra):** Sensor mengukur kondisi fisik (seperti tekanan, aliran, atau suhu).
2. **Decide (Memutuskan):** Pengendali membandingkan hasil pengukuran tersebut dengan *setpoint* yang diinginkan.
3. **Act (Bertindak):** Aktuator (seperti katup, motor, atau relai) menyesuaikan proses fisik agar kembali mendekati *setpoint*.

</details>

**3. Apa perbedaan antara "loss of view" dan "loss of control" di fasilitas industri?**

<details>
<summary>Lihat Jawaban</summary>

**Loss of view** berarti operator tidak lagi dapat melihat secara akurat apa yang sedang terjadi pada proses fisik (misalnya layar membeku atau menampilkan pembacaan sensor palsu). **Loss of control** berarti operator tidak lagi dapat mengeluarkan perintah untuk menyesuaikan, menyalakan, atau menghentikan peralatan fisik secara aman.

</details>

**4. Mengapa pengendali pendingin gudang penyimpanan dingin dianggap sebagai OT meskipun tidak berada di pembangkit listrik atau pabrik?**

<details>
<summary>Lihat Jawaban</summary>

OT lebih luas daripada manufaktur berat atau utilitas; istilah ini mencakup sistem terprogram apa pun yang memantau dan mengendalikan lingkungan atau peralatan fisik. Pengendali pendingin penyimpanan dingin mengindra suhu dan menggerakkan kompresor fisik untuk melindungi barang yang mudah rusak seperti makanan atau obat-obatan.

</details>

---

## Bacaan Lanjutan

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Referensi resmi pemerintah AS mengenai konsep, arsitektur, dan dasar-dasar keamanan OT.
- **CISA Critical Infrastructure Sectors:** [Critical Infrastructure Sectors Overview](https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors) — Gambaran umum sektor-sektor yang bergantung pada OT dan ICS.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Materi pengantar, panduan, dan buletin peringatan dari CISA.
- **Modul Berikutnya:** [Modul 2: IT vs. OT](/id/ot-ics/02-it-versus-ot/) — Pelajari mengapa praktik keamanan IT tidak dapat disalin-tempel begitu saja ke lingkungan industri.
