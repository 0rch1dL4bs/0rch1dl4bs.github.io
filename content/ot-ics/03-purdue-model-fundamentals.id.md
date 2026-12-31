---
title: "Dasar-Dasar Purdue Model"
linkTitle: "03. Dasar-Dasar Purdue Model"
weight: 30
description: "Pelajari bagaimana Purdue Enterprise Reference Architecture menyusun sistem IT perusahaan dan sistem OT industri ke dalam Level 0 hingga Level 5 beserta Level 3.5 Industrial DMZ."
level: "Basic"
tags:
  - purdue-model
  - pera
  - idmz
  - architecture
  - segmentation
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Apa itu **Purdue Model** (secara resmi bernama *Purdue Enterprise Reference Architecture*, atau PERA) dan mengapa tim keamanan industri menggunakannya sebagai cetak biru bersama.
- Peran setiap lapisan mulai dari **Level 0** (proses fisik) hingga **Level 5** (jaringan perusahaan).
- Mengapa **Level 3.5 — Industrial DMZ (IDMZ)** berfungsi sebagai batas keamanan krusial antara IT perusahaan dan OT pabrik.

### Mengapa Ini Penting

Ketika tim IT, insinyur pabrik, dan analis keamanan membahas sebuah lokasi industri, semua pihak membutuhkan peta yang sama. Tanpa model yang terstruktur, jaringan cenderung menjadi "datar" (*flat*)—artinya laptop kantor yang terinfeksi email *phishing* dapat langsung menjangkau pengendali pabrik di lantai produksi. Purdue Model memberi organisasi hierarki arsitektur yang jelas sehingga sistem dengan tingkat kepercayaan dan kekritisan fisik yang serupa tetap dikelompokkan bersama serta dipisahkan secara tepat.

### Prasyarat

- Menyelesaikan [Modul 1: Pengenalan OT dan ICS](/id/ot-ics/01-introduction-to-ot-and-ics/) dan [Modul 2: IT vs. OT](/id/ot-ics/02-it-versus-ot/).
- Pemahaman dasar mengenai konsep jaringan seperti subnet dan *firewall* (lihat [Networking](/id/networking/)).

---

## Dasar-Dasar

### Asal Usul dan Tujuan Purdue Model

Purdue Model dikembangkan pada awal tahun 1990-an di Purdue University untuk menggambarkan bagaimana perusahaan manufaktur menyusun sistem kendali dan sistem bisnis mereka. Seiring waktu, praktisi keamanan siber dan berbagai standar (termasuk ISA-95 dan ISA/IEC 62443) mengadopsinya sebagai arsitektur referensi praktis untuk melakukan segmentasi jaringan industri.

Model ini membagi sebuah fasilitas menjadi dua zona besar yang dipisahkan oleh zona penyangga:

- **Enterprise Zone (Level 4–5):** Jaringan IT perusahaan yang menangani operasi bisnis, email, sistem ERP, dan konektivitas internet.
- **Industrial DMZ (Level 3.5):** Zona perantara yang dikendalikan secara ketat tempat data dipertukarkan dengan aman antara IT dan OT tanpa mengizinkan koneksi langsung melintasi batas.
- **Control / Manufacturing Zone (Level 0–3):** Lingkungan OT industri tempat operasi pabrik, kendali pengawasan, pengendali otomatis, dan mesin fisik berada.

### Aturan Emas Segmentasi Purdue

Dalam jaringan Purdue yang dirancang dengan baik, **lalu lintas tidak pernah melewati Industrial DMZ secara langsung (bypass)**. Sistem perusahaan di Level 4 atau Level 5 tidak boleh berkomunikasi langsung dengan pengendali di Level 1 atau perangkat lapangan di Level 0. Sebagai gantinya, data bisnis yang dibutuhkan (seperti total produksi atau jadwal pemeliharaan) disiapkan di Level 3.5 sehingga IT dan OT hanya berinteraksi melalui layanan yang terkontrol ketat dan dipantau.

---

## Konsep Inti

### Diagram Arsitektur Purdue Model (Level 0–5 + Level 3.5 IDMZ)

```mermaid
flowchart TB
    subgraph ENT["Enterprise Zone (IT Perusahaan)"]
        L5["Level 5: Jaringan Perusahaan & Tepi Internet (WAN, VPN, Layanan Korporat)"]
        L4["Level 4: Perencanaan Bisnis & Logistik (ERP, Email, Workstation Kantor)"]
        L5 <--> L4
    end

    FW_IT{{"Outer Firewall (Kebijakan IT ke IDMZ)"}}

    subgraph DMZ["Level 3.5: Industrial DMZ (Batas Keamanan)"]
        L35["Layanan Staging Bersama (Mirror Historian, Repositori Patch, Jump Host MFA)"]
    end

    FW_OT{{"Inner Firewall (Kebijakan IDMZ ke OT)"}}

    subgraph OT["Zona OT / Kendali Industri"]
        L3["Level 3: Operasi & Kendali Situs (Historian, Staging Patch, Layanan Domain OT)"]
        L2["Level 2: Kendali Pengawasan Area (HMI, Server SCADA, Engineering Workstation)"]
        L1["Level 1: Kendali Dasar (PLC, RTU, Pengendali Keselamatan)"]
        L0["Level 0: Proses Fisik (Sensor, Aktuator, Katup, Motor, Pompa)"]
        L3 <--> L2
        L2 <--> L1
        L1 <--> L0
    end

    L4 <--> FW_IT
    FW_IT <--> L35
    L35 <--> FW_OT
    FW_OT <--> L3
```

### Rincian Setiap Level Purdue

| Level | Nama | Peran Utama | Perangkat & Sistem yang Umum |
|-------|------|-------------|------------------------------|
| **Level 5** | Enterprise Network | Menghubungkan organisasi ke internet, layanan *cloud*, dan lokasi perusahaan jarak jauh | *Router* perimeter, *gateway* VPN perusahaan, *firewall* eksternal, antarmuka *cloud* |
| **Level 4** | Business Planning & Logistics | Menjalankan operasi bisnis harian, keuangan, email, dan penjadwalan produksi | Server ERP, server email, *file share* perusahaan, laptop dan desktop kantor |
| **Level 3.5** | Industrial DMZ (IDMZ) | Zona penyangga keamanan yang mengakhiri koneksi antara IT dan OT; menghilangkan tautan langsung IT-ke-OT | *Data Historian* tereplikasi, *mirror* pembaruan *patch*/antivirus, *jump host* MFA (*bastion*), broker akses jarak jauh |
| **Level 3** | Site Operations & Control | Mengoordinasikan operasi seluruh pabrik, pelaporan, penjadwalan, dan manajemen infrastruktur OT | *Data Historian* utama, Manufacturing Execution Systems (MES), server direktori/waktu OT, server cadangan |
| **Level 2** | Area Supervisory Control | Memungkinkan operator manusia dan insinyur memantau serta mengawasi area pabrik tertentu | Human-Machine Interface (HMI), server SCADA, server alarm, Engineering Workstation (EWS) |
| **Level 1** | Basic Control | Menjalankan logika *real-time* otomatis untuk membaca sensor dan mengendalikan peralatan fisik | Programmable Logic Controller (PLC), Remote Terminal Unit (RTU), Safety Instrumented System (SIS) |
| **Level 0** | Physical Process | Mesin fisik dan instrumentasi lapangan yang melakukan kerja nyata di dunia fisik | Sensor suhu/tekanan, pengukur aliran, katup, pompa, motor, pemutus sirkuit |

### Catatan tentang Sistem Keselamatan dan Lingkungan Modern

- **Safety Instrumented Systems (SIS):** Pengendali keselamatan khusus sering kali berada secara logis berdampingan dengan Level 1 dan Level 0, dirancang untuk menghentikan proses berbahaya secara independen meskipun sistem kendali normal di Level 1–2 gagal atau disusupi.
- **Evolusi Cloud dan IIoT:** Pabrik modern terkadang menghubungkan sensor Industrial Internet of Things (IIoT) ke analitik *cloud*. Meskipun teknologi *cloud* digunakan, prinsip Purdue tetap bernilai: jangan pernah membiarkan *endpoint cloud* atau jaringan perusahaan berbicara langsung dengan pengendali Level 1 yang kritis bagi keselamatan—arahkan telemetri melalui *gateway* terkontrol dan batas DMZ.

---

## Contoh Praktis

### Latihan 1: Petakan Aset Fasilitas ke Level Purdue

Anda sedang meninjau daftar inventaris untuk pabrik pembotolan minuman. Tetapkan setiap aset ke level Purdue yang sesuai (`Level 0`, `Level 1`, `Level 2`, `Level 3`, `Level 3.5`, atau `Level 4`):

1. **Sensor optik pengisian botol** yang terpasang langsung pada sabuk konveyor pembotolan.
2. **Programmable Logic Controller (PLC) Lini 1** yang memicu katup pengisi saat botol tiba.
3. **Panel HMI layar sentuh** di samping lini pembotolan yang menampilkan jumlah botol per menit dan alarm gangguan secara langsung.
4. **Data Historian seluruh pabrik** yang mengarsipkan tren produksi dari kelima lini pembotolan.
5. **Mirror Historian baca-saja (*read-only*)** yang diakses analis bisnis dari kantor perusahaan.
6. **Server ERP perusahaan** yang digunakan manajer rantai pasok untuk memesan botol kaca dan label.

<details>
<summary>Tinjau Pemetaan yang Disarankan</summary>

| Aset | Level Purdue | Alasan |
|------|--------------|--------|
| Sensor optik pengisian botol | **Level 0** | Sensor lapangan fisik yang berinteraksi langsung dengan proses pembotolan |
| PLC Lini 1 | **Level 1** | Pengendali otomatis yang menjalankan logika kendali dasar secara *real-time* |
| Panel HMI layar sentuh | **Level 2** | Antarmuka pengawasan area yang digunakan operator untuk memantau dan menyesuaikan lini |
| Data Historian seluruh pabrik | **Level 3** | Server operasi tingkat situs yang mengumpulkan data dari beberapa area pabrik |
| Mirror Historian baca-saja | **Level 3.5 (IDMZ)** | Server *staging* perantara yang memungkinkan pelaporan IT tanpa akses langsung ke Level 3 |
| Server ERP perusahaan | **Level 4** | Aplikasi perencanaan bisnis dan logistik di lingkungan IT perusahaan |

</details>

### Latihan 2: Identifikasi Pelanggaran Arsitektur

Seorang manajer pabrik meminta tim jaringan membuka satu aturan *firewall* yang mengizinkan laptop kantor perusahaannya (Level 4) terhubung langsung ke PLC pabrik (Level 1) agar ia dapat memeriksa status mesin dari mejanya.

Mengapa hal ini melanggar Purdue Model, dan apa alternatif yang lebih aman?

<details>
<summary>Tinjau Solusi yang Disarankan</summary>

- **Pelanggaran:** Mengizinkan lalu lintas langsung Level 4 → Level 1 sepenuhnya melewati Level 3.5, Level 3, dan Level 2. Jika laptop kantor manajer disusupi oleh *phishing* atau *ransomware*, penyerang langsung memperoleh jalur jaringan langsung ke pengendali yang sedang beroperasi.
- **Alternatif Lebih Aman:** Biarkan *historian* utama di Level 3 mereplikasi metrik status baca-saja ke dasbor atau *mirror historian* di dalam **Level 3.5 Industrial DMZ**. Manajer dapat melihat status produksi secara aman dari Level 4 tanpa pernah menyentuh jaringan kendali OT.

</details>

---

## Uji Pemahaman

**1. Apa tujuan utama Level 3.5 (Industrial DMZ) dalam Purdue Model?**

<details>
<summary>Lihat Jawaban</summary>

Level 3.5 berfungsi sebagai zona penyangga yang dikendalikan secara ketat antara IT perusahaan (Level 4–5) dan OT industri (Level 0–3). Zona ini mengakhiri koneksi dari kedua sisi sehingga pertukaran data dan akses administratif dapat dimediasi dengan aman tanpa mengizinkan lalu lintas langsung IT-ke-OT.

</details>

**2. Level Purdue manakah yang berisi sensor fisik, katup, motor, dan pompa?**

<details>
<summary>Lihat Jawaban</summary>

**Level 0 (Physical Process)** berisi mesin fisik, sensor, dan aktuator yang menjalankan kerja industri sebenarnya.

</details>

**3. Di mana posisi umum HMI dan server SCADA dalam Purdue Model?**

<details>
<summary>Lihat Jawaban</summary>

**Level 2 (Area Supervisory Control)**, tempat operator memantau proses, mengonfirmasi alarm (*acknowledge*), dan memberikan penyesuaian pengawasan.

</details>

**4. Mengapa berbahaya jika server ERP perusahaan (Level 4) melakukan *query* langsung ke PLC (Level 1)?**

<details>
<summary>Lihat Jawaban</summary>

Konektivitas langsung Level 4 → Level 1 memaparkan perangkat keras kendali *real-time* yang sensitif terhadap ancaman yang berasal dari jaringan IT perusahaan yang berisiko lebih tinggi (seperti *phishing* atau *malware*) dan dapat membebani pengendali yang rapuh dengan lalu lintas perusahaan yang tidak terduga.

</details>

---

## Bacaan Lanjutan

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Membahas arsitektur referensi OT, segmentasi, dan prinsip perancangan Industrial DMZ.
- **ISA/IEC 62443 Overview:** [ISA/IEC 62443 Series of Standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) — Menunjukkan bagaimana konsep Purdue dipetakan ke *Zones* dan *Conduits* keamanan modern.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Panduan arsitektur dan pertahanan bagi operator infrastruktur kritis.
- **Modul Berikutnya:** [Modul 4: Konsep PLC, RTU, dan SCADA](/id/ot-ics/04-plc-rtu-and-scada-concepts/) — Kenali perangkat inti industri yang berada di dalam Level 0 hingga Level 3.
