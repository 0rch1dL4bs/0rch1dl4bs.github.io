---
title: "Paket Persiapan LKS ITNSA"
linkTitle: "Paket Persiapan LKS ITNSA"
weight: 20
description: "Panduan simulasi dan praktikum LKS IT Network Systems Administration (ITNSA): Linux Server (Debian 13), High Availability, Firewall nftables, Windows Server AD/IIS, dan Zabbix."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/products/lks-itnsa/cover.svg" alt="Paket Persiapan LKS ITNSA Cover" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-price">Rp 149.000 (Personal) &middot; Rp 450.000 (Sekolah)</span>
      <span class="ol-wb-badge ol-wb-badge-paid">4 Modul ITNSA</span>
      <span class="ol-wb-badge">Debian 13</span>
      <span class="ol-wb-badge">Bahasa Indonesia</span>
    </div>
    <p class="ol-wb-hero-lead">
      Modul praktikum dan skenario latihan terpadu untuk persiapan lomba <strong>LKS bidang IT Network Systems Administration (ITNSA)</strong>. Dirancang untuk melatih kecepatan dan ketepatan konfigurasi infrastruktur enterprise <strong>Linux (Debian 13)</strong>, <strong>Windows Server</strong>, <strong>Firewall &amp; Routing</strong>, hingga <strong>Monitoring Zabbix</strong>.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Format Distribusi:</strong> PDF Panduan Praktikum + Skenario Test Project + Contoh Konfigurasi &amp; Checklist Verifikasi via Google Drive Pribadi</li>
      <li><strong>Lisensi Personal (Siswa):</strong> Rp 149.000 &mdash; akses 1 akun Gmail</li>
      <li><strong>Lisensi Institusi (Sekolah/Guru Pembimbing):</strong> Rp 450.000 &mdash; termasuk skenario simulasi tryout kelas &amp; lembar verifikasi penilaian</li>
      <li><strong>Target Pengguna:</strong> Peserta LKS ITNSA, siswa SMK TKJ/SIJA, dan guru pembimbing jaringan &amp; sistem server</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="#order-product">
        Order via Email (Akses Google Drive)
      </a>
      <a class="ol-btn ol-btn-secondary" href="#silabus-itnsa">
        Lihat Cakupan 4 Modul ITNSA
      </a>
    </div>
  </div>
</div>

## Ringkasan Produk

LKS bidang **ITNSA** menguji kemampuan integrasi jaringan dan administrasi sistem secara menyeluruh dalam batas waktu ketat. Paket ini mengubah kisi-kisi 4 modul ITNSA menjadi **skenario latihan nyata yang runtut dan mudah direplikasi**:

- **Skenario Client-Server Enterprise Utuh:** Meliputi pembagian IP subnet, 2 Firewall router (`nftables` + DHCP), server identitas internal (BIND9 DNS, OpenLDAP, OpenSSL CA), klaster layanan High Availability (Keepalived VIP + HAProxy + Mail Postfix/Dovecot), dan integrasi Windows Server (Active Directory, CA, IIS, File Server).
- **Bonus Modul Monitoring Modern:** Dilengkapi panduan langkah demi langkah instalasi **Zabbix** pada Debian (stack **Apache** maupun **LEMP/Nginx**).
- **Fokus Verifikasi &amp; Troubleshooting:** Membiasakan siswa memeriksa setiap layanan dengan perintah uji cepat agar tidak kehilangan poin penilaian.

## Cakupan 4 Modul LKS ITNSA {#silabus-itnsa}

| Modul | Fokus Kompetensi | Topik Praktikum Utama |
|---|---|---|
| **Modul A &mdash; Troubleshooting &amp; System Integration** | Integrasi layanan lintas OS &amp; diagnosa gangguan | Simulasi skenario *Client-Server Environment*, isolasi masalah jaringan/DNS/TLS, serta verifikasi layanan end-to-end |
| **Modul B &mdash; Network Systems** | Routing, firewall, dan segmentasi trafik | Konfigurasi `nftables` Firewall (2 gateway), inter-subnet routing, DHCP Server, NAT, dan uji konektivitas antar zona |
| **Modul C &mdash; Windows Environment** | Layanan direktori &amp; aplikasi Windows Server | Active Directory Domain Services (AD DS), Certificate Authority (CA), DNS terintegrasi, IIS Web Service, dan File Server |
| **Modul D &mdash; Linux Environment (Debian 13)** | Infrastruktur inti &amp; High Availability Linux | BIND9 DNS (forward &amp; reverse zone), OpenLDAP (`slapd`), OpenSSL CA, Mail Server (`Postfix` + `Dovecot`), `Keepalived` Virtual IP, dan `HAProxy` Load Balancer |
| **Bonus &mdash; Server Monitoring** | Observabilitas infrastruktur server | Panduan instalasi &amp; konfigurasi **Zabbix** di Debian (versi Apache &amp; LEMP/Nginx) |

## Referensi Dokumentasi Teknis Debian 13 (Terseleksi untuk LKS ITNSA)

Seluruh praktikum sisi Linux pada paket ini mengacu pada dokumentasi konfigurasi **[Server World — Debian 13 (Trixie)](https://www.server-world.info/en/note?os=Debian_13)**, dibatasi **khusus pada topik yang relevan dengan LKS ITNSA**:

| Kategori LKS ITNSA | Rujukan Dokumentasi Debian 13 (Server World) |
|---|---|
| **Dasar Sistem, Jaringan &amp; Akses** | [Network Settings](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=3) &middot; [NTP Server (Chrony)](https://www.server-world.info/en/note?os=Debian_13&p=ntp&f=2) &middot; [OpenSSH Server](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=1) |
| **DNS &amp; DHCP Server** | [DNS Server (BIND)](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=1) &middot; [Kea DHCP Server](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=1) |
| **Directory Service &amp; Sertifikat SSL/TLS** | [OpenLDAP Server](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=1) &middot; [SSL Certificates (Self-Sign)](https://www.server-world.info/en/note?os=Debian_13&p=ssl&f=1) |
| **Mail &amp; Web Server** | [Mail Server (Postfix &amp; Dovecot)](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=1) &middot; [Apache2](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=1) &middot; [Nginx](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=1) |
| **Firewall &amp; High Availability** | [Nftables Firewall](https://www.server-world.info/en/note?os=Debian_13&p=nftables&f=1) &middot; [Keepalived (VRRP)](https://www.server-world.info/en/note?os=Debian_13&p=keepalived&f=1) &middot; [HAProxy Load Balancing](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=1) |
| **Monitoring Server** | [Zabbix 7.4 di Debian 13](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=1) |

## Prasyarat Perangkat

- Laptop/PC dengan RAM disarankan **16 GB** (untuk menjalankan multi-VM Linux &amp; Windows Server di VirtualBox, VMware, atau Proxmox).
- Pemahaman dasar terminal Linux — bila belum terbiasa, disarankan memulai dari **[Linux Fundamental](/products/linux-fundamental/)** atau setup lab gratis di **[Virtual Lab Foundation](/workbooks/virtual-lab-foundation/)**.
- Akun **Google / Gmail aktif** untuk login akses folder Google Drive produk.

{{< product-order product="Paket Persiapan LKS ITNSA" code="OL-LKS-ITNSA" price="Rp 149.000 (Personal) / Rp 450.000 (Sekolah)" delivery="Folder Google Drive Pribadi (PDF Panduan + Skenario Test Project + Konfigurasi + Zabbix)" >}}
