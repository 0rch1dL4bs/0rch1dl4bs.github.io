---
title: "Dasar-Dasar OSINT"
linkTitle: "OSINT"
weight: 80
description: "Panduan pengantar Open-Source Intelligence (OSINT): sumber informasi publik, literasi pencarian, konsep domain dan media sosial, alat dasar, serta batasan hukum dan etika."
level: "Basic"
tags:
  - osint
  - fundamentals
  - privacy
  - cybersecurity
---

## Ikhtisar

**Open-Source Intelligence (OSINT)** adalah praktik mengumpulkan, memverifikasi, dan menganalisis **informasi yang tersedia secara publik** untuk menjawab pertanyaan tertentu atau mendukung pengambilan keputusan. Meskipun mengandung kata "intelijen", OSINT tidak melibatkan peretasan, pembobolan sistem privat, atau melewati autentikasi. Praktik ini sepenuhnya bergantung pada informasi yang telah disediakan secara terbuka oleh individu, organisasi, pemerintah, dan registri teknis.

Di OrchidLabs, jalur OSINT bersifat **Dasar** secara ketat. Jalur ini dirancang untuk membantu pemula memahami bagaimana informasi publik hadir di seluruh web, bagaimana tim pertahanan mengaudit eksposur publik mereka sendiri, bagaimana jurnalis dan analis memverifikasi klaim publik, serta di mana letak batasan hukum dan etika. Alur kerja investigasi multi-langkah tingkat lanjut, pengintaian (*reconnaissance*) aktif, dan perkakas ofensif sengaja berada di luar cakupan jalur ini.

## Jalur Pembelajaran

Ikuti delapan modul di bawah ini secara berurutan. Setiap pelajaran dibangun di atas pelajaran sebelumnya menggunakan konsep pasif yang aman dan contoh yang ramah pemula.

| # | Modul | Fokus | Tingkat |
|---|---|---|---|
| 1 | [Dasar-Dasar OSINT](/id/osint/01-osint-fundamentals/) | Apa itu OSINT, data publik mentah vs. intelijen terverifikasi, penggunaan untuk pertahanan dan jurnalisme, serta batas pasif vs. aktif | Basic |
| 2 | [Sumber Informasi](/id/osint/02-information-sources/) | Kategori sumber publik—registri, arsip, basis data teknis, dokumen korporat, dan platform web—serta keandalan dasar sumber | Basic |
| 3 | [Teknik Pencarian](/id/osint/03-search-techniques/) | Literasi mesin pencari praktis menggunakan operator yang didukung saat ini untuk menemukan dokumentasi publik dan mengaudit eksposur Anda sendiri | Basic |
| 4 | [Konsep Intelijen Domain dan IP](/id/osint/04-domain-and-ip-intelligence-concepts/) | Ikhtisar konseptual catatan DNS, data registrasi RDAP/WHOIS, alamat IP, ASN, dan log Certificate Transparency | Basic |
| 5 | [Konsep Intelijen Media Sosial](/id/osint/05-social-media-intelligence-concepts/) | Pengantar SOCMINT: profil publik, nama pengguna, stempel waktu, metadata gambar (EXIF), dasar verifikasi, dan privasi | Basic |
| 6 | [Data Publik dan Jejak Digital](/id/osint/06-public-data-and-digital-footprints/) | Jejak digital pribadi dan organisasi, bagaimana berbagi berlebihan memungkinkan rekayasa sosial, dan audit mandiri eksposur Anda | Basic |
| 7 | [Alat Dasar OSINT dan Fungsinya](/id/osint/07-basic-osint-tools-and-purposes/) | Direktori terkategori alat OSINT terkenal dan kegunaannya masing-masing, berfokus pada tujuan alih-alih alur kerja tingkat lanjut | Basic |
| 8 | [Pertimbangan Hukum dan Etika](/id/osint/08-legal-and-ethical-considerations/) | Pengumpulan pasif yang sah vs. akses tidak sah, undang-undang privasi, menghindari pelecehan atau doxxing, dan dokumentasi yang bertanggung jawab | Basic |

## Cara Menggunakan Jalur Ini

- **Mulai dari konsep sebelum alat:** Memahami *dari mana* data publik berasal dan *mengapa* data itu ada jauh lebih berguna daripada menghafal nama-nama alat.
- **Berlatih hanya pada target yang aman:** Setiap contoh praktis di jalur ini menggunakan domain dokumentasi yang dicadangkan (seperti `example.com` menurut RFC 2606), dokumentasi edukasi publik, atau akun dan aset Anda sendiri.
- **Utamakan etika:** Hanya karena suatu informasi muncul di internet, tidak berarti mengumpulkan, menerbitkan ulang, atau bertindak berdasarkan informasi tersebut bersifat legal atau etis. Modul 8 membahas batasan ini secara rinci.

## Domain OrchidLabs Terkait

- **[Networking](/id/networking/):** Latar belakang yang membantu untuk memahami DNS, alamat IP, dan cara kerja perutean internet publik.
- **[Cybersecurity](/id/cybersecurity/):** Menghubungkan eksposur publik dan jejak digital secara langsung dengan manajemen risiko, kesadaran rekayasa sosial, dan kontrol defensif.