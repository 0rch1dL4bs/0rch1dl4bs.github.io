---
title: "Dasar-Dasar Jaringan Industri"
linkTitle: "05. Dasar-Dasar Jaringan Industri"
weight: 50
description: "Pelajari bagaimana jaringan OT berbeda dari LAN kantor, bagaimana komunikasi industri berevolusi dari tautan serial ke Ethernet, serta apa fungsi Modbus, DNP3, dan OPC UA di tingkat konseptual."
level: "Basic"
tags:
  - industrial-networks
  - modbus
  - dnp3
  - opc-ua
  - protocols
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Bagaimana jaringan OT industri berbeda dari jaringan kantor standar perusahaan dalam hal tata letak, pola lalu lintas, dan lingkungan fisik.
- Bagaimana komunikasi industri berevolusi dari **pengkabelan serial *point-to-point*** yang terisolasi menuju **jaringan berbasis Ethernet dan IP**.
- Apa yang dilakukan protokol industri yang banyak digunakan—**Modbus**, **DNP3**, dan **OPC UA**—di tingkat tinggi, serta mengapa protokol industri yang lebih tua tidak memiliki autentikasi dan enkripsi bawaan.

### Mengapa Ini Penting

Di LAN kantor, protokol seperti HTTPS dan SSH mengenkripsi lalu lintas dan memverifikasi identitas pengguna secara *default*. Di lantai pabrik industri, banyak protokol lawas diciptakan puluhan tahun lalu ketika pabrik terisolasi secara fisik dan daya komputasi masih sangat kecil. Memahami bagaimana jaringan industri berevolusi menjelaskan mengapa lalu lintas kendali lawas sering dikirim dalam bentuk teks polos (*clear text*) dan mengapa segmentasi jaringan yang kuat di sekitar perangkat tersebut sangat penting.

### Prasyarat

- Menyelesaikan [Modul 4: Konsep PLC, RTU, dan SCADA](/id/ot-ics/04-plc-rtu-and-scada-concepts/).
- Pemahaman dasar mengenai Ethernet dan jaringan IP dari domain [Networking](/id/networking/).

---

## Dasar-Dasar

### Bagaimana Jaringan OT Berbeda dari Jaringan Kantor

Meskipun pabrik modern menggunakan banyak kabel Ethernet dan *switch* jaringan yang familier, jaringan industri berperilaku sangat berbeda dari LAN kantor:

- **Lalu Lintas yang Dapat Diprediksi dan Berulang:** Pengguna kantor terus-menerus membuka situs web baru, mengikuti panggilan video, dan menghubungkan perangkat baru. Jaringan OT biasanya membawa *polling* dan telemetri yang stabil dan berulang di antara sekumpulan pengendali, HMI, dan server yang tetap dari hari ke hari.
- **Perangkat Keras Tangguh (*Ruggedized*):** *Switch* dan kabel industri dirancang untuk bertahan dalam suhu ekstrem, interferensi elektromagnetik dari motor besar, debu, dan getaran—sering kali menggunakan serat optik atau topologi cincin redundan (*redundant ring*) sehingga satu kabel putus tidak menghentikan proses.
- **Waktu Deterministik:** Mengirimkan pesan kendali kecil secara andal dan tepat waktu jauh lebih penting daripada mengalirkan video berkecepatan gigabit.
- **Topologi Berumur Panjang:** Perangkat jarang bergabung atau keluar secara spontan; kemunculan laptop baru yang tak terduga atau koneksi liar pada subnet kendali merupakan tanda peringatan langsung.

### Evolusi dari Serial ke Ethernet

Untuk memahami protokol industri saat ini, ada baiknya melihat bagaimana protokol tersebut berevolusi dalam tiga era besar:

1. **Tautan Serial Khusus (1970-an–1990-an):** PLC dan RTU awal berkomunikasi melalui pengkabelan serial tembaga khusus (seperti RS-232 atau RS-485). Setiap tautan terisolasi secara fisik di dalam pabrik atau melalui jalur radio/sewaan khusus. Keamanan hampir sepenuhnya bergantung pada kunci fisik ("terisolasi atau *air-gapped* sejak desain").
2. **Enkapsulasi Ethernet & TCP/IP (1990-an–2000-an):** Untuk menyederhanakan pengkabelan, meningkatkan kecepatan, dan menghubungkan lantai pabrik ke server pabrik, vendor mengadaptasi protokol serial yang ada agar berjalan di atas jaringan Ethernet dan TCP/IP standar. Namun, banyak dari protokol adaptasi ini membawa serta desain asli mereka yang "memercayai setiap perintah di kabel" tanpa menambahkan pemeriksaan login atau enkripsi.
3. **Jaringan Industri Modern yang Sadar Keamanan (2000-an–Sekarang):** Ketika pabrik terhubung ke sistem perusahaan dan alat dukungan jarak jauh, standar yang lebih baru (seperti OPC UA dan profil aman dari protokol yang ada) memperkenalkan autentikasi bawaan, sertifikat digital, dan enkripsi. Meski demikian, karena perangkat industri bertahan 15–25 tahun, protokol lawas dan modern umumnya hidup berdampingan di fasilitas yang sama.

---

## Konsep Inti

### Evolusi Komunikasi Industri

```mermaid
flowchart LR
    S1["Era 1: Kabel Serial Terisolasi (RS-232 / RS-485 — Isolasi Fisik)"] --> S2["Era 2: Protokol Lawas di Ethernet (Kecepatan TCP/IP — Keamanan Bawaan Terbatas)"]
    S2 --> S3["Era 3: Protokol Aman Modern (Enkripsi, Sertifikat & Akses Berbasis Peran)"]
```

### Gambaran Konseptual Protokol Industri Umum

Anda tidak perlu menghafal struktur paket tingkat rendah untuk memahami cara kerja protokol industri utama. Pada tingkat pemula, fokuslah pada **di mana setiap protokol digunakan**, **tugas apa yang dilakukannya**, dan **postur keamanannya**:

| Protokol | Sektor Umum | Tujuan Tingkat Tinggi | Keamanan Bawaan (Konseptual) |
|----------|-------------|-----------------------|------------------------------|
| **Modbus** | Manufaktur, air/air limbah, HVAC gedung, otomasi umum | Komunikasi *request-and-response* sederhana yang memungkinkan sistem pengawasan atau HMI membaca nilai sensor dan mengirim perintah dasar ke PLC serta perangkat lapangan. | Modbus klasik (serial dan TCP standar) **tidak memiliki autentikasi atau enkripsi bawaan**; perangkat mana pun yang dapat menjangkau pengendali melalui jaringan berpotensi mengirim perintah kecuali diblokir oleh kontrol jaringan. |
| **DNP3** (Distributed Network Protocol 3) | Utilitas listrik, utilitas air, minyak dan gas (SCADA area luas) | Dirancang untuk telemetri SCADA yang andal melalui tautan jarak jauh yang bising atau lambat—mendukung kejadian berstempel waktu dan pelaporan ter-*buffer* jika tautan jarak jauh terputus sementara. | Penerapan lawas sering berjalan tanpa autentikasi; ekstensi **DNP3 Secure Authentication** yang lebih baru sudah tersedia, meskipun banyak RTU lapangan lama masih memerlukan perlindungan jaringan eksternal (seperti terowongan VPN terenkripsi). |
| **OPC UA** (OPC Unified Architecture) | Manufaktur modern, integrasi pabrik-ke-perusahaan, IIoT | Standar independen platform untuk bertukar data industri terstruktur secara andal antara PLC, HMI, *historian*, dan perangkat lunak operasi tingkat lebih tinggi. | **Security-by-design:** mendukung sertifikat digital, autentikasi timbal balik (*mutual authentication*), penandatanganan pesan, dan enkripsi—asalkan administrator benar-benar mengaktifkan dan mengonfigurasi fitur tersebut dengan tepat. |

### Mengapa Protokol Industri Lawas Tidak Memiliki Autentikasi Bawaan

Pemula sering bertanya-tanya: *"Mengapa insinyur tidak menambahkan kata sandi dan enkripsi ke protokol seperti Modbus sejak awal?"* Ada empat alasan historis yang praktis:

1. **Asumsi Isolasi Fisik:** Saat protokol ini dibuat pada akhir 1970-an dan 1980-an, pabrik tidak terhubung ke internet atau jaringan email perusahaan. Siapa pun yang bisa mencolokkan kabel serial sudah berada secara fisik di dalam pabrik yang terkunci.
2. **Batasan Perangkat Keras yang Ketat:** Pengendali awal memiliki prosesor kecil dan memori minimal—jauh dari cukup untuk menjalankan kriptografi modern tanpa memperlambat loop kendali *real-time*.
3. **Keandalan dan Kesederhanaan Utama:** Langkah *handshake* tambahan atau sertifikat keamanan yang kedaluwarsa berisiko memblokir perintah darurat operator saat kondisi kritis.
4. **Umur Panjang Operasional:** Begitu jutaan perangkat distandarkan pada suatu protokol, mengganti setiap pengendali di seluruh infrastruktur kritis global menjadi transisi lintas puluhan tahun.

> **Poin Pertahanan Utama:** Karena banyak protokol industri lawas secara inheren memercayai siapa pun yang dapat menjangkaunya di jaringan, **siapa yang diizinkan menjangkau jaringan tersebut** menjadi garis pertahanan utama Anda.

---

## Contoh Praktis

### Latihan 1: Cocokkan Protokol dengan Skenario Operasional

Pilih protokol (**Modbus**, **DNP3**, atau **OPC UA**) yang paling sesuai dengan setiap skenario di bawah ini:

1. **Skenario A:** Sebuah perusahaan utilitas listrik regional mengoperasikan 60 gardu induk pedesaan tanpa awak yang terhubung melalui tautan seluler dan radio yang sesekali mengalami gangguan singkat; pusat *dispatch* memerlukan log kejadian berstempel waktu yang di-*buffer* hingga tautan pulih.
2. **Skenario B:** Sebuah pabrik pintar modern ingin berbagi data performa mesin terstruktur secara aman—dengan autentikasi timbal balik dan enkripsi—antara sistem lini perakitan baru dan platform operasi Level 3.
3. **Skenario C:** Sebuah sistem HVAC gedung dan pendorong air berusia 20 tahun menggunakan protokol *polling* yang sederhana dan ringan untuk membaca probe suhu serta menyalakan/mematikan pompa melalui jaringan pabrik lokal.

<details>
<summary>Tinjau Pencocokan yang Disarankan</summary>

1. **DNP3** — Dibangun khusus untuk telemetri SCADA utilitas area luas pada tautan yang tidak sempurna, lengkap dengan stempel waktu dan *buffering* kejadian.
2. **OPC UA** — Standar industri modern independen platform yang dirancang untuk pertukaran data terstruktur dengan autentikasi dan enkripsi bawaan.
3. **Modbus** — Protokol *request-response* klasik dan ringan yang banyak ditemukan pada HVAC lawas, sistem air, dan peralatan industri umum.

</details>

### Latihan 2: Identifikasi Risiko Tersembunyi dalam Peningkatan Sistem Lawas

Sebuah pabrik manufaktur mengganti kabel serial lama antara HMI dan PLC dengan konverter serial-ke-Ethernet, lalu mencolokkan kedua perangkat tersebut ke *switch* utama kantor perusahaan agar teknisi tidak perlu menarik kabel khusus baru.

Risiko keamanan apa yang baru saja ditimbulkan?

<details>
<summary>Tinjau Penjelasan yang Disarankan</summary>

Sebelumnya, protokol serial lawas tersebut dilindungi oleh **isolasi fisik**—hanya perangkat yang terhubung langsung ke bus serial itu yang dapat mengirim perintah. Dengan menempatkan protokol tanpa autentikasi tersebut di *switch* kantor perusahaan bersama, setiap laptop, printer, atau host yang disusupi di LAN kantor kini berpotensi menjangkau PLC dan mengeluarkan perintah tidak sah. Konverter tersebut seharusnya terhubung ke jaringan OT khusus yang tersegmentasi dan terpisah dari IT perusahaan.

</details>

---

## Uji Pemahaman

**1. Bagaimana perbandingan pola lalu lintas umum di jaringan OT dibandingkan dengan jaringan kantor perusahaan?**

<details>
<summary>Lihat Jawaban</summary>

Jaringan kantor memiliki lalu lintas yang sangat bervariasi dan digerakkan oleh pengguna (penjelajahan web, email, koneksi dinamis). Jaringan OT biasanya memiliki lalu lintas *polling* dan kendali mesin-ke-mesin yang dapat diprediksi serta berulang di antara inventaris perangkat industri yang stabil dan sudah diketahui.

</details>

**2. Mengapa protokol industri awal seperti Modbus klasik tidak menyertakan autentikasi dan enkripsi bawaan?**

<details>
<summary>Lihat Jawaban</summary>

Protokol tersebut dirancang puluhan tahun lalu untuk jaringan serial yang terisolasi secara fisik dengan sumber daya prosesor dan memori yang sangat terbatas, di mana kesederhanaan, keandalan, dan latensi rendah menjadi tujuan desain utama.

</details>

**3. Apa yang membuat OPC UA sangat berbeda dari protokol industri lawas klasik dari sisi keamanan?**

<details>
<summary>Lihat Jawaban</summary>

OPC UA dirancang dengan keamanan modern yang tertanam di dalam standarnya—mendukung autentikasi timbal balik, sertifikat digital, penandatanganan pesan, dan enkripsi bila dikonfigurasi dengan benar.

</details>

**4. Jika organisasi tidak dapat segera mengganti pengendali lawas yang menggunakan protokol tanpa autentikasi, apa pengaman arsitektur yang paling penting?**

<details>
<summary>Lihat Jawaban</summary>

Mengisolasi dan melakukan segmentasi pengendali tersebut ke dalam jaringan OT khusus di balik *firewall* dan Industrial DMZ sehingga hanya sistem OT lokal yang diizinkan secara eksplisit (seperti HMI atau server SCADA pasangannya) yang dapat berkomunikasi dengannya.

</details>

---

## Bacaan Lanjutan

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Membahas topologi jaringan industri, transisi serial-ke-Ethernet, serta pertimbangan keamanan protokol.
- **OPC Foundation:** [OPC UA Overview](https://opcfoundation.org/about/opc-technologies/opc-ua/) — Pengenalan tingkat tinggi mengenai OPC Unified Architecture dan model keamanannya.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Buletin peringatan dan panduan dalam mengamankan jaringan industri.
- **Modul Berikutnya:** [Modul 6: Risiko Keamanan Siber Industri](/id/ot-ics/06-industrial-cybersecurity-risks/) — Tinjau cara-cara paling umum di dunia nyata bagaimana ancaman memasuki lingkungan OT.
