---
title: "Virtual Lab Foundation"
linkTitle: "Virtual Lab Foundation"
weight: 10
description: "Buku kerja A4 siap cetak (70 halaman, 10 Lab Praktik) dan flipbook interaktif untuk membangun lab VirtualBox 3-VM dengan Debian 13, Ubuntu Server 24.04 LTS, dan Kali Linux 2026."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/workbooks/virtual-lab-foundation/cover.jpg" alt="Sampul Virtual Lab Foundation — OrchidLabs LAB Series" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-free">Unduh Gratis</span>
      <span class="ol-wb-badge">Versi 1.0 &middot; 2026</span>
      <span class="ol-wb-badge">70 Halaman &middot; Cetak A4</span>
      <span class="ol-wb-badge">Bahasa Indonesia</span>
    </div>
    <p class="ol-wb-hero-lead">
      <strong>Virtual Lab Foundation</strong> adalah buku kerja pembuka dari <strong>OrchidLabs LAB Series</strong> karya <strong>Wahyu Budi S.</strong> Buku ini memandu pemula langkah demi langkah membangun laboratorium 3-VM yang bersih dan terisolasi di <strong>Oracle VirtualBox</strong> lengkap dengan 60+ tangkapan layar terverifikasi, tabel verifikasi jaringan, alur kerja snapshot, dan panduan pemecahan masalah.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Format:</strong> PDF A4 Siap Cetak (3.6 MB) &amp; Flipbook Interaktif</li>
      <li><strong>Cakupan:</strong> 10 Lab Praktik Berurutan (LAB 01 &ndash; LAB 10)</li>
      <li><strong>Stack Target:</strong> Oracle VirtualBox, Debian 13 (Trixie), Ubuntu Server 24.04 LTS, Kali Linux 2026</li>
      <li><strong>Target Pembaca:</strong> Pelajar, Pemula IT, Sysadmin, dan Pembelajar Keamanan Siber</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="/workbooks/virtual-lab-foundation/Virtual-Lab-Foundation-A4-Print-v1.0.pdf" download>
        Unduh PDF Lengkap (70 Halaman)
      </a>
      <a class="ol-btn ol-btn-secondary" href="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1" target="_blank" rel="noopener noreferrer">
        Baca Flipbook Lengkap (FlipHTML5) &#8599;
      </a>
      <a class="ol-btn ol-btn-secondary" href="/workbooks/virtual-lab-foundation/flipbook/" target="_blank" rel="noopener noreferrer">
        Contoh Flipbook Lokal &#8599;
      </a>
    </div>
  </div>
</div>

## Pembaca Flipbook Interaktif

Buka halaman demi halaman buku kerja ini langsung di peramban Anda di bawah ini. Beralihlah antara **Flipbook Lengkap 70 Halaman (FlipHTML5)** dan **Pratinjau Cepat 10 Halaman Self-Hosted (Sampul &ndash; LAB 01)** kapan saja.

<div class="ol-flipbook-shell" id="ol-flipbook-shell">
  <div class="ol-flipbook-bar">
    <div class="ol-flipbook-tabs" role="tablist" aria-label="Mode penampil flipbook">
      <button class="ol-flipbook-tab is-active" type="button" role="tab" aria-selected="true" data-viewer="full">
        Flipbook Lengkap (FlipHTML5 &middot; 70 Halaman)
      </button>
      <button class="ol-flipbook-tab" type="button" role="tab" aria-selected="false" data-viewer="sample">
        Pratinjau Cepat (Self-Hosted &middot; 10 Halaman)
      </button>
    </div>
    <div class="ol-flipbook-links">
      <a id="ol-flipbook-ext" href="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1" target="_blank" rel="noopener noreferrer">
        Buka Layar Penuh &#8599;
      </a>
    </div>
  </div>
  <div class="ol-flipbook-stage">
    <iframe
      id="ol-flipbook-frame"
      src="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1"
      title="Flipbook Interaktif Virtual Lab Foundation"
      loading="lazy"
      allowfullscreen="true"
      webkitallowfullscreen="true"
      mozallowfullscreen="true"
    ></iframe>
  </div>
  <div class="ol-flipbook-note">
    Jika bingkai eksternal FlipHTML5 diblokir oleh peramban atau kebijakan jaringan Anda, beralihlah ke tab <strong>Pratinjau Cepat (Self-Hosted)</strong> di atas, buka <a href="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1" target="_blank" rel="noopener noreferrer">FlipHTML5 di tab baru</a>, atau <a href="/workbooks/virtual-lab-foundation/Virtual-Lab-Foundation-A4-Print-v1.0.pdf" download>unduh PDF A4 lengkap</a>.
  </div>
</div>

<script>
(() => {
  const shell = document.getElementById("ol-flipbook-shell");
  if (!shell) return;
  const frame = document.getElementById("ol-flipbook-frame");
  const extLink = document.getElementById("ol-flipbook-ext");
  const tabs = shell.querySelectorAll(".ol-flipbook-tab");
  const SOURCES = {
    full: {
      src: "https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1",
      href: "https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1",
      label: "Buka di FlipHTML5 \u2197"
    },
    sample: {
      src: "/workbooks/virtual-lab-foundation/flipbook/",
      href: "/workbooks/virtual-lab-foundation/flipbook/",
      label: "Buka Pratinjau Layar Penuh \u2197"
    }
  };
  tabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      const key = btn.dataset.viewer;
      const cfg = SOURCES[key];
      if (!cfg) return;
      tabs.forEach((t) => {
        const active = t === btn;
        t.classList.toggle("is-active", active);
        t.setAttribute("aria-selected", active ? "true" : "false");
      });
      if (frame.getAttribute("src") !== cfg.src) {
        frame.setAttribute("src", cfg.src);
      }
      extLink.setAttribute("href", cfg.href);
      extLink.textContent = cfg.label;
    });
  });
})();
</script>

## Arsitektur Lab 3-VM Standar

Dengan menyelesaikan seluruh 10 lab, Anda membangun topologi VirtualBox 3-mesin yang konsisten dan terhubung melalui jaringan **Host-Only (`vboxnet0`)** untuk komunikasi antar-VM yang terisolasi serta **NAT** untuk pembaruan paket internet yang aman:

| Nama VM | Sistem Operasi | Peran Utama | Adapter Jaringan |
|---|---|---|---|
| `LAB-DEB13` | Debian 13 (Trixie) | Server Linux &amp; Fondasi Command-Line | Adapter 1: Host-Only (`vboxnet0`) &middot; Adapter 2: NAT |
| `LAB-UBU24` | Ubuntu Server 24.04 LTS | Hosting Aplikasi, Docker &amp; Layanan | Adapter 1: Host-Only (`vboxnet0`) &middot; Adapter 2: NAT |
| `LAB-KALI2026` | Kali Linux 2026 (VM Siap Pakai) | Workstation Pengujian Keamanan &amp; Analisis | Adapter 1: Host-Only (`vboxnet0`) &middot; Adapter 2: NAT |

## Daftar Isi (LAB 01 &ndash; LAB 10)

| Lab | Judul | Hasil Praktis |
|---|---|---|
| **LAB 01** | Persiapan Virtual Lab | Spesifikasi host, struktur folder (`vlab`), dan persiapan ISO/image terverifikasi |
| **LAB 02** | Konfigurasi Oracle VirtualBox | Penyiapan VirtualBox, Extension Pack, jaringan Host-Only (`vboxnet0`), dan DHCP |
| **LAB 03** | Membuat Virtual Machine Debian 13 | Pembuatan VM, penentuan CPU/RAM, virtual disk, penyimpanan, dan konfigurasi dual-NIC |
| **LAB 04** | Instalasi Debian 13 Server | Instalasi Debian 13 lengkap, partisi, penyiapan SSH, dan verifikasi login |
| **LAB 05** | Membuat Virtual Machine Ubuntu Server 24.04 LTS | Perangkat keras VM, disk, pemasangan ISO, dan penyediaan adapter jaringan |
| **LAB 06** | Instalasi Ubuntu Server 24.04 LTS | Instalasi Subiquity, konfigurasi OpenSSH server, dan verifikasi CLI |
| **LAB 07** | Import Kali Linux 2026 VirtualBox Image | Ekstraksi dan pendaftaran VM Kali siap pakai dengan pengaturan jaringan yang selaras |
| **LAB 08** | Verifikasi Seluruh Virtual Machine | Konektivitas antar-VM, pemeriksaan hostname, jangkauan internet, dan `apt update` |
| **LAB 09** | Snapshot dan Backup Virtual Machine | Pembuatan snapshot `Fresh Install` yang bersih dan cadangan folder `vlab` terstruktur |
| **LAB 10** | Final Validation Virtual Lab | Validasi kesiapan lab ujung-ke-ujung pada ketiga VM sebelum kelas lanjutan |

## Prasyarat yang Disarankan

- **Mesin Host:** Windows 10/11 atau Linux dengan virtualisasi perangkat keras (`Intel VT-x` / `AMD-V`) aktif di BIOS/UEFI.
- **Memori &amp; Penyimpanan:** Minimal 8 GB RAM (disarankan 16 GB) dan minimal 60 GB ruang disk kosong (disarankan SSD).
- **Perangkat Lunak:** Oracle VirtualBox + VirtualBox Extension Pack.

## Lanjutkan Belajar di OrchidLabs

Setelah laboratorium virtual Anda siap, langsung manfaatkan VM baru Anda bersama kurikulum online gratis OrchidLabs:

- Mulai berlatih dasar-dasar shell di **[Dasar-Dasar Linux](/id/linux/)** menggunakan `LAB-DEB13`.
- Jelajahi pengalamatan IP, routing, dan VLAN di **[Jaringan Komputer](/id/networking/)**.
- Pelajari konsep pertahanan inti di **[Dasar-Dasar Keamanan Siber](/id/cybersecurity/)**.
