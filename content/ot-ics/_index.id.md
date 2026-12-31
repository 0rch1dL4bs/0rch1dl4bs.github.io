---
title: "Dasar-Dasar Keamanan Siber OT / ICS"
linkTitle: "OT/ICS"
weight: 50
description: "Pengantar ramah pemula mengenai Operational Technology (OT), Industrial Control Systems (ICS), prioritas IT vs. OT, Purdue Model, arsitektur industri, risiko, pertahanan dasar, dan IEC 62443."
level: "Basic"
tags:
  - ot
  - ics
  - scada
  - purdue-model
  - iec-62443
  - basics
---

## Ikhtisar

Masyarakat modern bergantung pada proses fisik yang dikendalikan oleh komputer: membangkitkan listrik, mengolah air minum, mengendalikan lini perakitan pabrik, serta mengatur suhu di rumah sakit dan fasilitas penyimpanan dingin (*cold-storage*). Perangkat keras dan perangkat lunak yang memantau serta mengendalikan proses fisik tersebut termasuk ke dalam **Operational Technology (OT)** dan **Industrial Control Systems (ICS)**.

Mengamankan lingkungan industri membutuhkan pola pikir yang berbeda dibandingkan mengamankan laptop kantor atau server web. Di sebuah pabrik industri, **keselamatan manusia dan keandalan fisik menjadi prioritas utama**, peralatan sering kali beroperasi selama 15 hingga 25 tahun, dan *reboot* yang tidak terencana dapat menghentikan produksi atau menimbulkan bahaya fisik.

Domain ini memperkenalkan keamanan siber OT/ICS dari dasar dengan bahasa yang sederhana. Setiap modul tetap berada secara ketat pada tingkat konseptual dan arsitektural **Basic**—berfokus pada bagaimana lingkungan industri ditata, mengapa lingkungan tersebut unik dan menantang untuk dipertahankan, serta kontrol keamanan dasar apa yang dapat mengurangi risiko secara aman.

---

## Modul Pembelajaran

Ikuti modul secara berurutan dari Modul 1 hingga Modul 8:

| # | Modul | Area Fokus | Tingkat |
|---|-------|------------|---------|
| 1 | [Pengenalan OT dan ICS](/id/ot-ics/01-introduction-to-ot-and-ics/) | Apa itu OT dan ICS, contoh infrastruktur kritis, dan dampak siber-fisik | Basic |
| 2 | [IT vs. OT](/id/ot-ics/02-it-versus-ot/) | CIA vs. Safety-Availability-Integrity-Confidentiality, siklus hidup, *patching*, dan batasan *real-time* | Basic |
| 3 | [Dasar-Dasar Purdue Model](/id/ot-ics/03-purdue-model-fundamentals/) | Purdue Enterprise Reference Architecture Level 0–5 dan Level 3.5 Industrial DMZ | Basic |
| 4 | [Konsep PLC, RTU, dan SCADA](/id/ot-ics/04-plc-rtu-and-scada-concepts/) | Peran berbahasa sederhana dari sensor, aktuator, PLC, RTU, HMI, server SCADA, dan *historian* | Basic |
| 5 | [Dasar-Dasar Jaringan Industri](/id/ot-ics/05-industrial-network-fundamentals/) | Perbedaan jaringan OT dengan LAN kantor, evolusi serial-ke-Ethernet, serta konsep Modbus, DNP3, dan OPC UA | Basic |
| 6 | [Risiko Keamanan Siber Industri](/id/ot-ics/06-industrial-cybersecurity-risks/) | Konvergensi IT/OT, akses vendor jarak jauh, sistem lawas, media portabel, pivot *phishing*, dan risiko keselamatan | Basic |
| 7 | [Prinsip Dasar Segmentasi dan Pertahanan](/id/ot-ics/07-basic-segmentation-and-defense-principles/) | Inventarisasi aset, Industrial DMZ, *jump host* MFA, pemantauan pasif, cadangan luring (*offline*), dan manajemen perubahan | Basic |
| 8 | [Pengenalan IEC 62443](/id/ot-ics/08-introduction-to-iec-62443/) | Empat kelompok IEC 62443, *Zones* dan *Conduits*, *Security Levels* (SL 1–4), dan NIST SP 800-82 Rev. 3 | Basic |

---

## Cakupan dan Prasyarat

- **Target Audiens:** Pemula IT, mahasiswa jaringan, calon analis keamanan siber, dan insinyur yang mencari fondasi konseptual yang jelas dalam keamanan industri.
- **Latar Belakang yang Membantu:** Pemahaman dasar tentang jaringan komputer (alamat IP, *switch*, *firewall*) dan gagasan keamanan dasar (seperti CIA Triad). Tinjau bagian [Networking](/id/networking/) dan [Cybersecurity](/id/cybersecurity/) kapan saja jika Anda ingin penyegaran materi.
- **Cakupan Sengaja Bersifat Dasar:** Jalur pembelajaran ini berfokus pada arsitektur, kosakata, kesadaran risiko, dan prinsip pertahanan yang aman. Materi ini sengaja tetap konseptual dan tidak membahas topik ofensif tingkat lanjut, analisis paket tingkat rendah, penulisan aturan deteksi intrusi, maupun pemrograman pengendali industri.

---

## Kerangka Referensi Otoritatif

Di seluruh domain ini, konsep yang dibahas selaras dengan panduan publik yang diakui secara luas:

- [NIST SP 800-82 Rev. 3 — Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- [CISA Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems)
- [ISA/IEC 62443 Series of Standards Overview](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)

Siap memulai? Mulailah dengan [Modul 1: Pengenalan OT dan ICS](/id/ot-ics/01-introduction-to-ot-and-ics/).
