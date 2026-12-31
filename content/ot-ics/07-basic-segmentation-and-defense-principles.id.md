---
title: "Prinsip Dasar Segmentasi dan Pertahanan"
linkTitle: "07. Dasar Segmentasi & Pertahanan"
weight: 70
description: "Pelajari praktik pertahanan OT dasar yang aman: inventarisasi aset, segmentasi jaringan dan Industrial DMZ, jump host MFA, pemantauan pasif, golden offline backups, dan manajemen perubahan."
level: "Basic"
tags:
  - segmentation
  - idmz
  - jump-host
  - passive-monitoring
  - backups
  - defense
  - basics
---

## Pendahuluan

### Yang Akan Anda Pelajari

- Mengapa **pertahanan berlapis (*defense-in-depth*)** di OT dimulai dengan mengetahui apa yang Anda miliki (**inventarisasi aset**) dan memisahkan zona kritis (**segmentasi jaringan & Industrial DMZ**).
- Bagaimana **jump host yang dilindungi MFA** menghilangkan koneksi langsung vendor dan IT yang berisiko ke dalam jaringan pabrik.
- Bagaimana **pemantauan pasif baca-saja**, **golden offline backups**, dan **manajemen perubahan formal** melindungi keandalan industri tanpa mengganggu operasi yang sedang berjalan.

### Mengapa Ini Penting

Karena lingkungan industri tidak dapat bergantung pada *patching* cepat atau alat *endpoint* yang agresif semata, kontrol arsitektural dan operasional memegang peran utama. Bahkan fasilitas kecil dengan pengendali lawas dapat menurunkan risikonya secara drastis dengan menerapkan enam prinsip pertahanan dasar yang mengutamakan keselamatan.

### Prasyarat

- Menyelesaikan [Modul 3: Dasar-Dasar Purdue Model](/id/ot-ics/03-purdue-model-fundamentals/) dan [Modul 6: Risiko Keamanan Siber Industri](/id/ot-ics/06-industrial-cybersecurity-risks/).

---

## Dasar-Dasar

### Enam Pilar Pertahanan Dasar OT

Setiap program keamanan OT yang efektif—baik untuk stasiun air kecil maupun jaringan manufaktur global—dibangun di atas enam pilar praktis:

1. **Inventarisasi Aset (*Asset Inventory*):** Anda tidak dapat melindungi atau memulihkan perangkat yang tidak Anda ketahui keberadaannya. Pertahankan daftar akurat untuk setiap PLC, RTU, HMI, server, *switch*, dan tautan jarak jauh, termasuk lokasi fisik, pemilik, fungsi, versi *firmware*, serta koneksi jaringannya.
2. **Segmentasi Jaringan & Industrial DMZ (IDMZ):** Pisahkan IT perusahaan (Level 4–5) dari OT industri (Level 0–3) menggunakan *firewall* dan Industrial DMZ (Level 3.5). Terapkan aturan **tidak ada lalu lintas langsung Level 4 → Level 1**, dan segmentasikan area pabrik yang terpisah sehingga masalah pada satu lini tidak dapat menyebar ke semua lini lainnya.
3. **Akses Jarak Jauh Terkendali (*Jump Host* dengan MFA):** Gantikan modem vendor yang selalu aktif dan VPN langsung dengan satu jalur akses jarak jauh yang dimediasi melalui **jump host (bastion)** yang diperkeras (*hardened*) di dalam IDMZ. Wajibkan **akun individual yang unik**, **Multi-Factor Authentication (MFA)**, persetujuan berbatas waktu oleh tim operasi pabrik, dan pencatatan sesi (*session logging*).
4. **Pemantauan Pasif Baca-Saja (*Read-Only Passive Monitoring*):** Alih-alih memindai pengendali yang rapuh secara aktif, salin lalu lintas *switch* melalui port *mirror* satu arah (SPAN) atau *network TAP* perangkat keras ke sensor pemantauan pasif. Langkah ini memberi tim pertahanan visibilitas terhadap aset dan komunikasi yang tidak biasa dengan **nol dampak** pada lalu lintas kendali langsung.
5. **Golden Offline Backups:** Simpan cadangan konfigurasi PLC/RTU, layar HMI, basis data SCADA, dan proyek rekayasa yang terverifikasi serta mutakhir secara **luring (*offline*)** (terputus dari jaringan aktif) sehingga *ransomware* tidak dapat mengenkripsinya—dan uji pemulihannya secara berkala.
6. **Manajemen Perubahan & Kontrol Media:** Wajibkan persetujuan terdokumentasi sebelum mengubah aturan *firewall*, logika pengendali, atau pengaturan perangkat lunak, serta pindai media USB atau laptop sementara yang berwenang di kios pemindaian bersih khusus sebelum menyentuh peralatan OT.

---

## Konsep Inti

### Gambaran Arsitektur OT yang Aman dan Dapat Dipertahankan

```mermaid
flowchart TB
    EXT["Insinyur atau Vendor Jarak Jauh Resmi"] --> MFA["Gerbang MFA & Persetujuan Berbatas Waktu"]
    IT["Pengguna IT Perusahaan (Level 4)"] --> FW1{{"Outer Firewall"}}
    MFA --> FW1

    subgraph IDMZ["Level 3.5: Industrial DMZ"]
        JH["Hardened Jump Host (MFA + Pencatatan Sesi)"]
        HM["Mirror Historian Baca-Saja"]
    end

    FW1 --> JH
    FW1 --> HM
    JH --> FW2{{"Inner Firewall (Hanya Allowlist Ketat)"}}
    HM <-- "Replikasi Satu Arah / Terkontrol" --- FW2

    subgraph OT["Jaringan OT Tersegmentasi (Level 1–3)"]
        L3["Level 3: Historian Utama & Layanan OT"]
        L2["Level 2: HMI / SCADA / EWS"]
        L1["Level 1: PLC & RTU"]
        SW["Switch Jaringan OT"]
        SW --- L3
        SW --- L2
        SW --- L1
    end

    FW2 --> SW
    SW -- "Mirror Satu Arah / TAP" --> MON["Sensor Pemantauan Pasif Baca-Saja"]
    L3 -. "Ekspor Offline Terjadwal" .-> BKP["Golden Offline Backups (Penyimpanan Aman)"]
```

### Memetakan Risiko ke Pertahanan Dasar

| Pendorong Risiko OT (Modul 6) | Kontrol Pertahanan Dasar Utama | Bagaimana Kontrol Mengurangi Risiko Secara Aman |
|---------------------------------|--------------------------------|-------------------------------------------------|
| **Jaringan IT/OT yang datar** | Segmentasi jaringan & IDMZ Level 3.5 | Memblokir koneksi langsung Level 4 → Level 1 dan menghentikan *ransomware* perusahaan agar tidak mencapai pengendali |
| **Akses vendor jarak jauh tanpa segmentasi** | Jump Host IDMZ dengan MFA & akses berbatas waktu | Menghapus jalur langsung internet-ke-PLC, menegakkan akuntabilitas individu, dan menonaktifkan akses saat pemeliharaan selesai |
| **Perangkat tidak dikenal atau terlupakan** | Inventarisasi Aset OT yang Akurat | Mengungkap modem bayangan (*shadow modems*), perangkat lawas, dan dependensi kritis sebelum insiden terjadi |
| **Perangkat lawas rapuh yang tidak dapat dipindai** | Pemantauan jaringan pasif baca-saja | Mendeteksi perangkat liar baru atau jalur komunikasi tak terduga tanpa menyuntikkan paket ke loop kendali langsung |
| **Ransomware atau logika pengendali rusak** | *Golden offline backups* & rencana pemulihan teruji | Menjamin operator dapat membangun ulang HMI dan memulihkan logika pengendali terpercaya dengan cepat tanpa membayar tebusan |
| **Perubahan pabrik yang tidak disengaja atau tidak sah** | Manajemen perubahan formal & kios media portabel | Mencegah kesalahan konfigurasi dan memeriksa berkas pemeliharaan resmi sebelum mencapai sistem OT |

### Memahami "Pemantauan Pasif Baca-Saja" dalam Bahasa Sederhana

Bayangkan pemantauan pasif seperti jendela observasi kaca satu arah yang menghadap ke lantai pabrik:

- **Pemindaian aktif** berjalan masuk ke lantai pabrik dan menepuk bahu setiap pekerja sambil melontarkan pertanyaan bertubi-tubi—yang dapat mengganggu atau membuat peralatan lama bermasalah.
- **Pemantauan pasif** mengamati salinan lalu lintas jaringan secara diam-diam melalui *TAP* satu arah atau port *mirror* pada *switch*. Karena tidak pernah mengirim paket kembali ke jaringan kendali, metode ini tidak dapat mengganggu loop kendali *real-time*, namun tetap dapat memberi peringatan kepada tim pertahanan jika ada laptop tak dikenal terhubung atau jika server IT tiba-tiba mencoba menjangkau PLC.

---

## Contoh Praktis

### Latihan 1: Tinjau dan Perbaiki Tiga Aturan Firewall yang Diusulkan

Sebuah utilitas air kecil sedang menyiapkan Industrial DMZ antara jaringan perusahaan (Level 4) dan jaringan OT pabriknya (Level 1–3). Tinjau setiap aturan *firewall* yang diusulkan di bawah ini dan putuskan apakah akan **Disetujui (*Approve*)**, **Dimodifikasi (*Modify*)**, atau **Ditolak (*Reject*)**:

1. **Aturan 1:** Izinkan `PC Keuangan Perusahaan (Level 4)` → `PLC Pompa Utama (Level 1)` pada port mana pun.
2. **Aturan 2:** Izinkan `Teknisi Vendor (Internet)` → `Jump Host IDMZ (Level 3.5)` menggunakan MFA, hanya saat diaktifkan untuk tiket pemeliharaan yang disetujui, dengan kontrol *firewall* dalam (*inner firewall*) terpisah dari Jump Host ke `Engineering Workstation Level 2`.
3. **Aturan 3:** Izinkan `Historian Utama Level 3` → `Mirror Historian Level 3.5` hanya pada port replikasi tertentu, sehingga analis perusahaan dapat membaca laporan dari Level 3.5 tanpa menyentuh Level 3.

<details>
<summary>Tinjau Keputusan yang Disarankan</summary>

- **Aturan 1 — Tolak (*Reject*):** Lalu lintas langsung Level 4 → Level 1 melanggar prinsip dasar segmentasi dan Industrial DMZ. Bagian keuangan tidak memiliki alasan operasional untuk berkomunikasi dengan pengendali pompa yang sedang bekerja.
- **Aturan 2 — Setujui (*Approve*):** Mengakhiri akses jarak jauh di IDMZ Level 3.5, mewajibkan MFA dan persetujuan operasional berbatas waktu, serta mencegah koneksi eksternal langsung ke perangkat Level 1–2.
- **Aturan 3 — Setujui (*Approve*):** Menggunakan replikasi data bertahap melalui IDMZ dengan pembatasan port berhak istimewa minimal (*least-privilege*) sehingga pengguna bisnis mendapatkan data yang dibutuhkan secara aman.

</details>

### Latihan 2: Prioritaskan Pertahanan 90 Hari Pertama untuk Pabrik Lawas

Bayangkan Anda bergabung dengan pabrik pengemasan makanan berusia 20 tahun yang saat ini belum memiliki program keamanan OT formal dan tidak mampu mengganti PLC-nya selama lima tahun ke depan. Susunlah keempat tindakan ini ke dalam urutan implementasi pemula yang masuk akal:

- (A) Membangun inventarisasi aset yang akurat dan diagram jaringan dari seluruh pengendali pabrik, HMI, *switch*, serta tautan jarak jauh.
- (B) Menghapus tautan internet/seluler vendor langsung dan mengarahkan dukungan jarak jauh melalui *jump host* yang dilindungi MFA.
- (C) Membuat dan memverifikasi *golden offline backups* dari seluruh program PLC dan konfigurasi HMI.
- (D) Memisahkan IT perusahaan dan OT pabrik dengan *firewall* serta IDMZ Level 3.5.

<details>
<summary>Tinjau Prioritas yang Disarankan</summary>

Meskipun jadwal pastinya bergantung pada risiko lokasi, urutan dasar yang praktis adalah:

1. **(A) Inventarisasi Aset & Diagram Jaringan** — Pertama-tama temukan perangkat dan koneksi tersembunyi apa saja yang benar-benar ada.
2. **(C) Golden Offline Backups** — Amankan *baseline* pemulihan yang aman sesegera mungkin sebelum melakukan perubahan jaringan atau konfigurasi apa pun.
3. **(B) Hilangkan Akses Jarak Jauh Langsung (Jump Host MFA)** — Tutup dengan cepat titik masuk eksternal yang memiliki paparan tertinggi.
4. **(D) Segmentasikan IT/OT dengan Firewall & IDMZ** — Bangun batas arsitektur yang tahan lama menggunakan inventaris dan peta komunikasi terverifikasi dari Langkah 1.

</details>

---

## Uji Pemahaman

**1. Mengapa inventarisasi aset OT yang akurat dianggap sebagai titik awal keamanan siber industri?**

<details>
<summary>Lihat Jawaban</summary>

Anda tidak dapat melakukan segmentasi, mencadangkan, memantau, atau memulihkan peralatan yang tidak Anda ketahui keberadaannya. Inventarisasi mengidentifikasi pengendali kritis, mengungkap modem vendor atau jembatan IT yang tidak terdokumentasi, serta memandu aturan *firewall* yang aman.

</details>

**2. Masalah keamanan apa yang diselesaikan oleh *jump host* yang dilindungi MFA di dalam Industrial DMZ?**

<details>
<summary>Lihat Jawaban</summary>

Hal ini menghilangkan koneksi jarak jauh langsung dari internet atau IT perusahaan ke dalam jaringan kendali OT. Seluruh sesi jarak jauh berhenti di IDMZ, mewajibkan autentikasi multi-faktor individual dan persetujuan operasional, serta dapat dipantau dan dicatat.

</details>

**3. Mengapa pemantauan pasif baca-saja umumnya lebih disukai daripada pemindaian aktif yang agresif pada jaringan OT yang sedang aktif?**

<details>
<summary>Lihat Jawaban</summary>

Pemantauan pasif mengamati salinan *mirror* lalu lintas jaringan tanpa mengirim *probe* ke pengendali industri, sehingga memberikan visibilitas terhadap aset dan anomali dengan risiko nol untuk membuat peralatan lawas mogok atau mengganggu loop kendali *real-time*.

</details>

**4. Mengapa "golden backups" logika PLC dan konfigurasi HMI harus disimpan secara luring (*offline*)?**

<details>
<summary>Lihat Jawaban</summary>

Jika cadangan tetap terhubung terus-menerus ke jaringan aktif, *ransomware* atau penyerang yang menyusupi jaringan dapat ikut mengenkripsi atau menghapus cadangan tersebut. Penyimpanan luring melindungi berkas pemulihan terpercaya sehingga fasilitas dapat membangun ulang sistemnya secara aman setelah insiden.

</details>

---

## Bacaan Lanjutan

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Panduan terperinci mengenai segmentasi jaringan OT, arsitektur *defense-in-depth*, akses jarak jauh, pemantauan, dan pemulihan cadangan.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Mencakup rekomendasi dasar keamanan OT dan panduan arsitektur dari CISA.
- **Modul Berikutnya:** [Modul 8: Pengenalan IEC 62443](/id/ot-ics/08-introduction-to-iec-62443/) — Temukan bagaimana standar keamanan siber industri internasional menyusun pertahanan ini ke dalam *Zones*, *Conduits*, dan *Security Levels* yang terstruktur.
