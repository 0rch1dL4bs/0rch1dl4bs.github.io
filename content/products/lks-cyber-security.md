---
title: "Paket Persiapan LKS Cyber Security"
linkTitle: "Paket Persiapan LKS Cyber Security"
weight: 10
description: "Paket pembelajaran LKS Cyber Security: Infrastructure Hardening (Debian 13 & Windows Server), studi kasus Attack-Defense Nusantara Energy, dan Jeopardy CTF Lab Kit (Docker + PCAP)."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/products/lks-cyber-security/cover.svg" alt="Paket Persiapan LKS Cyber Security Cover" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-price">Rp 149.000 (Personal) &middot; Rp 450.000 (Sekolah)</span>
      <span class="ol-wb-badge ol-wb-badge-paid">PDF + Lab Kit Docker/PCAP</span>
      <span class="ol-wb-badge">Debian 13</span>
      <span class="ol-wb-badge">Bahasa Indonesia</span>
    </div>
    <p class="ol-wb-hero-lead">
      Paket pelatihan mandiri dan pembimbingan siswa untuk persiapan lomba <strong>LKS bidang Cyber Security</strong>. Menyajikan panduan praktis <strong>Infrastructure Hardening</strong> (Linux Debian 13 &amp; Windows Server), skenario <strong>Attack-Defense</strong> (<em>Nusantara Energy</em>), serta paket lab <strong>Jeopardy CTF</strong> siap dijalankan secara lokal.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Format Distribusi:</strong> PDF Panduan + Lab Kit (Docker Compose, PCAP, File Challenge, &amp; Rubrik Penilaian) via Google Drive Pribadi</li>
      <li><strong>Lisensi Personal (Siswa):</strong> Rp 149.000 &mdash; akses 1 akun Gmail untuk belajar mandiri</li>
      <li><strong>Lisensi Institusi (Sekolah/Guru Pembimbing):</strong> Rp 450.000 &mdash; termasuk panduan instruktur, kunci flag, skrip reset lab, &amp; hak pakai lab sekolah</li>
      <li><strong>Target Pengguna:</strong> Calon peserta LKS, siswa SMK TKJ/SIJA/RPL, dan guru pembimbing</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="#order-product">
        Order via Email (Akses Google Drive)
      </a>
      <a class="ol-btn ol-btn-secondary" href="#isi-paket">
        Lihat Isi Paket &amp; Silabus
      </a>
    </div>
  </div>
</div>

## Ringkasan Produk

Banyak peserta kesulitan berlatih LKS Cyber Security karena tidak memiliki **server target lokal** dan **panduan hardening terstruktur**. Paket ini menyatukan materi ajar, lab simulasi, dan rubrik penilaian dalam satu folder Google Drive yang rapi:

- **Mencakup 2 Sesi Utama LKS:** **Sesi 1 (Infrastructure Hardening &amp; Attack-Defense)** dan **Sesi 2 (Jeopardy CTF: Web Exploitation, Forensics, Cryptography, Binary/Reverse, &amp; General)**.
- **Lab Siap Jalankan di Lokal:** Dilengkapi lab Docker Web Exploitation (`docker compose up -d`) untuk **SQLi, XSS, IDOR, SSTI, SSRF**, file trafik jaringan `.pcap`, skenario hardening **Nusantara Energy**, serta opsi image container LXC.
- **Tersedia Jalur Guru Pembimbing:** Paket sekolah memisahkan soal peserta dengan **Kunci Flag, PoC Pengujian, dan Checklist Penilaian** agar mudah dipakai untuk seleksi/tryout internal sekolah.

## Isi Paket &amp; Silabus Pembelajaran {#isi-paket}

| Modul | Materi &amp; Praktikum | File &amp; Aset di Google Drive |
|---|---|---|
| **Modul 1 &mdash; Hardening Linux Server (Debian 13 / Ubuntu)** | Hardening cepat 30 menit &amp; mendalam pada server Debian 13 / Ubuntu: SSH (`PermitRootLogin`, `AllowUsers`, SSH Keys), PAM (`pwquality`/`faillock`), `vsftpd`, Samba (`smb.conf`), Apache/Nginx + WAF `ModSecurity`, `nftables`/`ufw`, `Fail2Ban`, `Auditd`, &amp; perbaikan celah LFI PHP | PDF Panduan Hardening + Checklist + PoC Uji Serangan |
| **Modul 2 &mdash; Hardening Windows Server** | Konfigurasi dasar Active Directory, GPO Local/AD Policy, Privileged Access Management (PAM), layanan jaringan, antivirus, dan logging | PDF Panduan Windows Server + Spreadsheet PoC &amp; Verifikasi |
| **Modul 3 &mdash; Simulasi Attack-Defense (Nusantara Energy)** | Skenario studi kasus perusahaan *Nusantara Energy*: audit layanan rentan (`SSH`, `FTP`, `SMB`, Web), penutupan celah, dan pelaporan audit | Skrip `install.sh`, konfigurasi layanan, aset web, soal cerita hardening, &amp; *scoreboard* Flag A&amp;D |
| **Modul 4 &mdash; Jeopardy CTF: Web Exploitation** | 5 lab berbasis Docker + 10 tantangan web dasar (`robots.txt`, client-side JS, secret admin, dll.): **SQL Injection, XSS, IDOR, SSTI, SSRF** | Folder `ctf-web` (`docker-compose.yml` + `reset-all.sh`) &amp; Server Soal Web |
| **Modul 5 &mdash; Forensics, Crypto &amp; Binary CTF** | Analisis paket Wireshark (`dns_tunnel.pcap`, `challenge.pcap`, `ipserver.pcap`), steganografi gambar, kriptografi klasik/Python, serta dasar analisis binary C (`binary.c`, `halo.c`) | Kumpulan file PCAP, gambar tantangan, skrip Python/C, &amp; pembahasan (Write-up) |

## Referensi Dokumentasi Teknis Debian 13 (Terseleksi untuk LKS Cyber Security)

Untuk seluruh materi instalasi &amp; hardening layanan Linux pada **Debian 13 (Trixie)**, panduan ini merujuk pada **[Server World — Debian 13](https://www.server-world.info/en/note?os=Debian_13)** khusus pada topik yang berhubungan dengan LKS Cyber Security:

| Aspek LKS Cyber Security | Rujukan Dokumentasi Debian 13 (Server World) |
|---|---|
| **PAM, Autentikasi &amp; Proteksi Login** | [SSH Keys Authentication](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=4) &middot; [PAM Pwquality](https://www.server-world.info/en/note?os=Debian_13&p=pam&f=1) &middot; [PAM Faillock](https://www.server-world.info/en/note?os=Debian_13&p=pam&f=2) &middot; [Fail2Ban](https://www.server-world.info/en/note?os=Debian_13&p=fail2ban) |
| **Hardening Layanan Jaringan &amp; Web** | [Vsftpd over SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=5) &middot; [Samba Limited Share](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=2) &middot; [Apache2 ModSecurity (WAF)](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=14) &middot; [Nginx SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=3) &middot; [MariaDB SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=2) |
| **Firewall, MAC &amp; Audit Logging** | [Nftables](https://www.server-world.info/en/note?os=Debian_13&p=nftables&f=1) &middot; [UFW](https://www.server-world.info/en/note?os=Debian_13&p=ufw&f=1) &middot; [AppArmor](https://www.server-world.info/en/note?os=Debian_13&p=apparmor&f=1) &middot; [Auditd](https://www.server-world.info/en/note?os=Debian_13&p=audit&f=1) &middot; [Rsyslog](https://www.server-world.info/en/note?os=Debian_13&p=rsyslog) &middot; [Journald](https://www.server-world.info/en/note?os=Debian_13&p=journald) |
| **Security Audit &amp; Lab Container** | [Lynis Audit](https://www.server-world.info/en/note?os=Debian_13&p=lynis) &middot; [OpenSCAP Audit](https://www.server-world.info/en/note?os=Debian_13&p=openscap) &middot; [Docker di Debian 13](https://www.server-world.info/en/note?os=Debian_13&p=docker&f=1) |

## Prasyarat Perangkat

- Laptop/PC dengan RAM minimal **8 GB** (disarankan **16 GB** jika menjalankan beberapa VM/container sekaligus).
- **Docker / Docker Compose** (untuk lab Web CTF) dan **Oracle VirtualBox / Proxmox** (untuk simulasi VM hardening) — panduan dasar VM tersedia gratis di **[Virtual Lab Foundation](/workbooks/virtual-lab-foundation/)**.
- Akun **Google / Gmail aktif** sebagai akun login akses folder Google Drive produk.

{{< product-order product="Paket Persiapan LKS Cyber Security" code="OL-LKS-CYB" price="Rp 149.000 (Personal) / Rp 450.000 (Sekolah)" delivery="Folder Google Drive Pribadi (PDF Modul + Lab Kit Docker/PCAP + Update Versi)" >}}
