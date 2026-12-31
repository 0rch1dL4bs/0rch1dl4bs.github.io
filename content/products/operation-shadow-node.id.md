---
title: "Operation Shadow Node (Server Hardening Lab)"
linkTitle: "Operation Shadow Node"
weight: 15
description: "Hands-on Linux Infrastructure Hardening Lab berbasis Incus & Proxmox LXC: simulasi serangan dari Kali Linux, remediasi 10 celah server nyata 2026, Auto-Grader 0-100, & Trainer Guide."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/products/operation-shadow-node/cover.jpg" alt="Operation Shadow Node Cover" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-price">Rp150.000</span>
      <span class="ol-wb-badge ol-wb-badge-paid">Full Lab Kit + Scripts</span>
      <span class="ol-wb-badge">Incus &amp; Proxmox LXC</span>
      <span class="ol-wb-badge">Bahasa Indonesia</span>
    </div>
    <p class="ol-wb-hero-lead">
      Lab praktik <strong>Linux Server Hardening</strong> yang dirancang super ringan berbasis <strong>Incus System Container</strong> dan <strong>Proxmox VE LXC</strong> — berjalan lancar bahkan di laptop standar (dual-core, RAM 8 GB). Lengkap dengan skenario perusahaan dummy <strong>PT NusaGrid Digital</strong>, panduan uji serangan dari Kali Linux, remediasi <strong>10 kerentanan nyata</strong>, serta <strong>Auto-Grader objektif (0–100)</strong>.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Kode Produk:</strong> <code>ORC-HARD01</code> (Full Edition — Bahasa Indonesia)</li>
      <li><strong>Platform Target:</strong> Debian 12 / Ubuntu 24.04 System Container (Incus &amp; Proxmox VE LXC, tanpa VM berat)</li>
      <li><strong>Distribusi:</strong> Akses Folder Google Drive Pribadi via Gmail terdaftar</li>
      <li><strong>Cocok Untuk:</strong> Sysadmin, DevOps pemula, Mahasiswa IT, Junior Blue Team, Homelab Proxmox, &amp; Trainer</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="#order-product">
        Order Full Edition (Rp150.000)
      </a>
      <a class="ol-btn ol-btn-secondary" href="https://github.com/0rch1dL4bs/operation-shadow-node-lite" target="_blank" rel="noopener noreferrer">
        Coba Lab Gratis di GitHub &#8599;
      </a>
    </div>
  </div>
</div>

---

## Mengapa Operation Shadow Node Berbeda?

Banyak materi keamanan Linux hanya berhenti di teori PDF atau mensyaratkan VM berat yang membuat laptop standar melambat. **Operation Shadow Node** membawa pengalaman praktik nyata (*Attack → Remediate → Verify → Grade*) dalam format **System Container (~200 MB RAM)**:

* **Bisa Dicoba Gratis Terlebih Dahulu:** Versi *Showcase (Lite)* tersedia gratis di GitHub ([0rch1dL4bs/operation-shadow-node-lite](https://github.com/0rch1dL4bs/operation-shadow-node-lite)) berisi 3 kerentanan inti dan situs dummy PT NusaGrid Digital.
* **Siap Laptop & Siap Server Proxmox:** Satu skrip provisioning universal berjalan di **Incus Container** (laptop) sekaligus **Proxmox VE LXC Unprivileged** (server lab / homelab), lengkap dengan panduan konversi export ke `.tar.zst` dan cloning multi-peserta.
* **Aturan *Business Continuity* Nyata:** Hardening tidak boleh mematikan bisnis—situs web **PT NusaGrid Digital** (`HTTP 200 OK`) dan **Redis lokal** (`127.0.0.1` dengan autentikasi) wajib tetap hidup dan diverifikasi oleh *Auto-Grader*.

---

## 10 Kerentanan Nyata yang Dipelajari & Diamankan

| ID | Domain Keamanan | Kerentanan Awal (*Vulnerable*) | Target Hardening |
| :-: | :--- | :--- | :--- |
| **V-01** | **PAM** | Tidak ada batas *brute-force* & password lemah | Konfigurasi `pam_faillock` & `pam_pwquality` (`minlen=12`) |
| **V-02** | **Access Control** | Akun *backdoor* ilegal `svc_backup` aktif | Audit `/etc/passwd` & hapus akun tak sah |
| **V-03** | **Exposed Service** | **Redis (`0.0.0.0:6379`)** tanpa password *(tren RCE Redis)* | Bind `127.0.0.1`, `protected-mode yes`, `requirepass`, disable perintah berbahaya |
| **V-04** | **Dangerous Service** | **vsftpd (Port 21)** aktif dengan `anonymous_enable=YES` | Matikan & hapus layanan `vsftpd` |
| **V-05** | **Linux Misconfig** | `sudoers` memberi `NOPASSWD: /usr/bin/find` (*GTFOBins*) | Hapus aturan berbahaya & terapkan *least privilege* |
| **V-06** | **Linux Misconfig** | Permission webroot & script cron `777` + binary **SUID** ilegal | Perbaiki `chown`/`chmod` & hapus SUID ilegal |
| **V-07** | **Persistence** | *Cron job* mencurigakan `/etc/cron.d/sys_health` | Audit & bersihkan jalur persistensi |
| **V-08** | **Network / SSH** | `PermitRootLogin yes` & `PasswordAuthentication yes` | Drop-in `01-hardening.conf` (No Root, Key-only, `MaxAuthTries 3`) |
| **V-09** | **Network / Web** | Firewall `ufw` mati, versi Nginx bocor, `/backup/` terbuka | Aktifkan `ufw` (*container-safe*), `server_tokens off`, blokir `/backup/` |
| **V-10** | **Logging & Defense** | `rsyslog` nonaktif, tanpa `sudo.log`, tanpa `fail2ban` | Aktifkan `rsyslog`, log khusus `sudo`, & `fail2ban` SSH auto-ban |

---

## Apa Saja Isi Paket Full Edition?

1. **6 Modul Panduan Lengkap (Markdown Siap Baca & Cetak):**
   * `01-scenario.md` — Skenario PT NusaGrid Digital & peta 10 kerentanan.
   * `02-lab-setup-incus-proxmox.md` — Panduan setup Incus Container, koneksi Kali Linux (VirtualBox), Proxmox VE LXC, & konversi export `.tar.zst`.
   * `03-redteam-verification-redsec.md` — Panduan uji serangan (*Before Hardening*) dari Kali Linux (`nmap`, `curl`, `redis-cli`, `ftp`, `hydra`, `sudo` PrivEsc).
   * `04-hardening-walkthrough.md` — Panduan remediasi *step-by-step* lengkap dengan validasi sintaks (`sshd -t`, `nginx -t`, `visudo -c`).
   * `05-post-hardening-audit-and-poc.md` — Verifikasi ulang (*After Hardening*) + **Template Laporan PoC** profesional.
   * `06-trainer-guide.md` — Panduan Trainer/Bootcamp 2 Hari × 5 Jam, rubrik penilaian (*70% Measurement + 30% Judgement*), dan *troubleshooting*.
2. **Situs Dummy Offline-Friendly (`web/`):** Halaman portal operasional **PT NusaGrid Digital** (`portal.nusagrid.local`) + artefak recon `/backup/deploy-notes.txt`.
3. **Skrip Otomatisasi Universal (`scripts/`):**
   * `setup-vulnerable.sh` — Membangun target *vulnerable* otomatis di Debian 12 / Ubuntu 24.04 container (dilengkapi *safety guard* agar tidak sengaja jalan di host).
   * `audit-hardening.sh` — **Auto-Grader objektif** dengan skor `0–100` (80 poin kontrol keamanan + 20 poin *Business Continuity*).

---

## Persyaratan Minimum

* **Laptop / PC:** Prosesor *dual-core* (misal Intel Core i5 generasi lama), RAM minimal 8 GB, OS Linux (Pop!_OS / Ubuntu / Debian) dengan **Incus** — **atau** server **Proxmox VE 8.x/9.x**.
* **Mesin Penguji (Opsional tapi Disarankan):** Kali Linux (di VirtualBox / VM lain) untuk menjalankan fase *Red Team Verification*.

---

{{< product-order product="Operation Shadow Node (Server Hardening Lab)" code="ORC-HARD01" price="Rp150.000" delivery="Folder Google Drive Pribadi (6 Panduan Lengkap + Situs Dummy + Skrip Incus/Proxmox + Auto-Grader + Trainer Guide)" >}}
