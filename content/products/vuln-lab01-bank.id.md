---
title: "Vuln_Lab01-Bank: BNK Digital Vulnerable Lab"
linkTitle: "Vuln_Lab01-Bank"
weight: 10
description: "Lab rentan siap pakai berbasis OVA: SQL Injection, IDOR, LFI/Path Traversal, FTP Anonymous, SMB Guest Share, dan PrivEsc melalui sudo less. Lengkap dengan 7 panduan PDF pendukung untuk latihan mandiri."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/products/vuln-lab01-bank/cover.svg" alt="Sampul Vuln_Lab01-Bank" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-price">Rp150.000</span>
      <span class="ol-wb-badge ol-wb-badge-paid">OVA + 7 Panduan PDF</span>
      <span class="ol-wb-badge">Berbasis Debian</span>
      <span class="ol-wb-badge">Bahasa Inggris</span>
    </div>
    <p class="ol-wb-hero-lead">
      Produk komersial OrchidLabs &mdash; lab rentan berbasis OVA yang siap pakai untuk latihan praktik keamanan aplikasi web &amp; sistem secara mandiri (<em>self-train</em>). Berisi <strong>6 kerentanan fungsional</strong> yang dirancang untuk dipelajari secara menyeluruh (<em>end-to-end</em>): mulai dari enumerasi jaringan hingga <em>root privilege escalation</em>.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Format Distribusi:</strong> OVA + 7 Panduan PDF melalui Google Drive Pribadi</li>
      <li><strong>Lisensi Personal:</strong> Rp150.000 &mdash; 1 akun Gmail untuk akses latihan mandiri</li>
      <li><strong>Target Pengguna:</strong> Mahasiswa keamanan siber, pembelajar mandiri, pemula CTF, persiapan OSCP</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="#order-product">
        Pesan via Email (Akses Google Drive)
      </a>
      <a class="ol-btn ol-btn-secondary" href="#vulnerabilities">
        Lihat Kerentanan &amp; Kurikulum
      </a>
    </div>
  </div>
</div>

## Ringkasan Produk

Banyak pembelajar kesulitan melatih eksploitasi kerentanan dunia nyata karena tidak memiliki **lingkungan target yang aman dan terisolasi** serta **alur belajar yang terstruktur**. Lab ini menggabungkan VM rentan yang berfungsi penuh dengan kurikulum lengkap: lembar kerja skenario, petunjuk bertingkat, panduan penyelesaian lengkap beserta remediasi, serta templat laporan audit profesional — semuanya dalam satu folder Google Drive.

- **Kill Chain Lengkap:** Enumerasi FTP/SMB &rarr; Web (SQL Injection &rarr; IDOR) &rarr; LFI (kebocoran kredensial) &rarr; SSH &rarr; PrivEsc &rarr; Root. Disarankan diselesaikan secara berurutan untuk pengalaman <em>kill chain</em> yang utuh.
- **Siap Dijalankan Secara Lokal:** Impor OVA ke VirtualBox/VMware/Proxmox &rarr; atur jaringan Host-Only &rarr; jalankan. Tanpa cloud, tanpa paparan ke internet.
- **Dokumentasi Profesional:** 7 panduan PDF yang mencakup instalasi, lembar kerja skenario, petunjuk bertingkat (3 level), panduan lengkap dengan analisis akar masalah &amp; kode perbaikan (<em>patching</em>), templat laporan audit, serta lisensi dan pernyataan keselamatan.

---

## Kebutuhan Sistem

| Komponen | Minimum | Rekomendasi |
|-----------|---------|-------------|
| **CPU** | 1 vCPU | 2 vCPU |
| **RAM** | 1 GB | 2 GB |
| **Penyimpanan** | 2 GB kosong | 4 GB kosong (untuk snapshot) |
| **Hypervisor** | VirtualBox 7.0+ / VMware Workstation 17+ / Proxmox VE 8+ | VirtualBox 7.0+ |
| **OS Host** | Windows 10/11, Linux, macOS | Linux (performa terbaik) |

---

## Panduan Cepat

```bash
# 1. Verify integrity (after download)
sha256sum -c SHA256SUMS.txt

# 2. Import to VirtualBox
# File → Import Appliance → Vuln_Lab01-Bank.ova
# Check: "Generate new MAC addresses", "Import hard drives as VDI"

# 3. Network Configuration (Host-Only - MANDATORY for safety)
# VirtualBox → File → Host Network Manager → Create vboxnet0 (192.168.56.1/24)
# VM Settings → Network → Adapter 1 → Host-Only Adapter → vboxnet0

# 4. Start VM → Login: pisang / rebus
# Check IP: ip a
# From host: ping 192.168.56.xxx

# 5. CREATE SNAPSHOT "baseline-clean" BEFORE STARTING (MANDATORY)
# Machine → Take Snapshot → Name: baseline-clean

# 6. Open 03-Lab-Scenario-Worksheet.pdf → Start Objectives 1-6
```

---

## Alur Belajar yang Disarankan

1. **Baca** `00-START-HERE-Setup-Guide.pdf` &mdash; siapkan lingkungan lab dengan benar
2. **Kerjakan** `03-Lab-Scenario-Worksheet.pdf` &mdash; coba selesaikan objektif 1-6 tanpa bantuan
3. **Buntu?** Buka `04-Tiered-Hints.pdf` &mdash; mulai dari Level 1, naikkan level jika diperlukan
4. **Selesai?** Bandingkan dengan `05-Walkthrough-and-Remediation.pdf` &mdash; pelajari akar masalah &amp; perbaikannya
5. **Dokumentasikan** di `06-Audit-Report-Template.pdf` &mdash; bangun portofolio laporan audit profesional
6. **Tinjau** `07-License-and-Safety-Disclaimer.pdf` &mdash; pahami hak penggunaan &amp; batasannya

---

## Keamanan & Etika

<div style="background: rgba(239, 68, 68, 0.12); border: 1.5px solid rgba(239, 68, 68, 0.65); border-left: 5px solid #ef4444; border-radius: 10px; padding: 1.5rem; margin: 1.5rem 0; color: var(--text);">

**⚠️ PERINGATAN KEAMANAN — WAJIB DIBACA**

1. **VM INI SENGAJA DIBUAT RENTAN** &mdash; berisi SQL Injection, IDOR, LFI, FTP anonymous, SMB guest, dan celah `sudo less` yang fungsional dan **dapat dieksploitasi**.
2. **JANGAN PERNAH** menjalankan VM ini pada:
   - Jaringan dengan akses internet (WAN)
   - Jaringan produksi / kantor / data sensitif
   - Cloud tanpa firewall ketat &amp; security group yang memblokir seluruh trafik keluar (<em>deny all egress</em>)
3. **HANYA** gunakan mode **Host-Only** atau **Internal Network** (isolasi total).
4. **SELALU** buat snapshot `baseline-clean` sebelum memulai &amp; pulihkan (<em>restore</em>) setelah selesai.
5. Pengguna menanggung **tanggung jawab penuh** atas segala kerugian atau konsekuensi insiden akibat penggunaan di luar lingkungan terisolasi.

</div>

---

## Lisensi (Ringkasan)

| Diperbolehkan | Dilarang |
|---------------|----------|
| ✅ Latihan mandiri pribadi | ❌ Redistribusi ulang (gratis maupun berbayar) |
| ✅ Snapshot/backup untuk latihan berulang | ❌ Menjual kembali / mengomersialkan |
| ✅ Menggunakan templat laporan untuk portofolio pribadi | ❌ Pelatihan komersial/bootcamp tanpa Lisensi Enterprise |
| ✅ Materi referensi untuk belajar mandiri | ❌ Memublikasikan writeup eksploitasi mendetail tanpa izin |

**Lisensi Lengkap:** Lihat `07-License-and-Safety-Disclaimer.pdf` di dalam paket unduhan.

---

## Pesan Sekarang

## Harga: Rp150.000

### Alur Pemesanan & Akses Google Drive:

1. **Email:** `kakakuku8963@gmail.com`
   - Subjek: `[ORDER] Vuln_Lab01-Bank`
   - Isi email: Nama lengkap, **alamat Gmail untuk pendaftaran akses Google Drive** (harus sama dengan email login nantinya)
2. **Kami akan membalas dengan:**
   - Instruksi pembayaran (QRIS / transfer manual)
   - Estimasi waktu pemrosesan (biasanya &lt; 1 jam pada jam kerja)
3. **Setelah pembayaran terverifikasi:**
   - **Gmail Anda didaftarkan** ke daftar akses Google Drive produk
   - Anda menerima konfirmasi: *"Akses Google Drive telah diaktifkan untuk Gmail Anda"*
4. **Unduh Produk:**
   - Akses folder Google Drive pribadi dengan Gmail yang telah terdaftar
   - Unduh OVA + 7 panduan PDF
   - Verifikasi integritas file dengan `SHA256SUMS.txt`

---

### Dukungan Pascapembelian:
- **Email:** `kakakuku8963@gmail.com` (subjek: `[Support] Vuln_Lab01-Bank License`)
- **Cakupan:** Kendala unduhan, verifikasi hash, kunci lisensi, aktivasi akses
- **BUKAN untuk:** Panduan/petunjuk eksploitasi (gunakan `04-Tiered-Hints.pdf`)
- **Waktu Respons:** 1-2 hari kerja (manual, bukan otomatis)

---

## Produk Gratis (Free Tier)

OrchidLabs menyediakan materi gratis sebagai pengenalan:
- **Lab Gratis** di GitHub publik [0rch1dL4bs](https://github.com/0rch1dL4bs)

*Produk gratis menggunakan lisensi terbuka (CC-BY-NC-SA atau sejenisnya) &mdash; cocok untuk dicoba sebelum membeli versi komersial lengkap.*

---

## Kontak & Tautan

- **Email Pemesanan:** `kakakuku8963@gmail.com`
- **Situs Web:** [orchidlabs.pages.dev](https://orchidlabs.pages.dev)

---

*OrchidLabs — Lab Pelatihan Keamanan Praktis*  
*© 2026 OrchidLabs. Hak cipta dilindungi.*  
*Produk: Vuln_Lab01-Bank | Versi: 1.0 | Diperbarui: 2026-12-11*

{{< product-order product="Vuln_Lab01-Bank" code="ORC-LAB01" price="Rp150.000" delivery="Folder Google Drive Pribadi (OVA + 7 Panduan PDF + Update v1.x Seumur Hidup)" >}}
