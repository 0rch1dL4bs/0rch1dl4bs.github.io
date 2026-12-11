---
title: "Virtual Lab Foundation"
linkTitle: "Virtual Lab Foundation"
weight: 10
description: "Print-ready A4 workbook (70 pages, 10 Hands-on Labs) and interactive flipbook for building a 3-VM VirtualBox lab with Debian 13, Ubuntu Server 24.04 LTS, and Kali Linux 2026."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/workbooks/virtual-lab-foundation/cover.jpg" alt="Virtual Lab Foundation — OrchidLabs LAB Series Cover" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-free">Free Download</span>
      <span class="ol-wb-badge">Version 1.0 &middot; 2026</span>
      <span class="ol-wb-badge">70 Pages &middot; Print A4</span>
      <span class="ol-wb-badge">Bahasa Indonesia</span>
    </div>
    <p class="ol-wb-hero-lead">
      <strong>Virtual Lab Foundation</strong> is the opening workbook of the <strong>OrchidLabs LAB Series</strong> by <strong>Wahyu Budi S.</strong> It walks beginners step by step through building a clean, isolated 3-VM laboratory on <strong>Oracle VirtualBox</strong> with 60+ verified screenshots, network verification tables, snapshot workflows, and troubleshooting guides.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Format:</strong> Print-Ready A4 PDF (3.6 MB) &amp; Interactive Flipbook</li>
      <li><strong>Scope:</strong> 10 Sequential Hands-on Labs (LAB 01 &ndash; LAB 10)</li>
      <li><strong>Target Stack:</strong> Oracle VirtualBox, Debian 13 (Trixie), Ubuntu Server 24.04 LTS, Kali Linux 2026</li>
      <li><strong>Audience:</strong> Students, IT Beginners, Sysadmins, and Cybersecurity Learners</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="/workbooks/virtual-lab-foundation/Virtual-Lab-Foundation-A4-Print-v1.0.pdf" download>
        Download Full PDF (70 Pages)
      </a>
      <a class="ol-btn ol-btn-secondary" href="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1" target="_blank" rel="noopener noreferrer">
        Read Full Flipbook (FlipHTML5) &#8599;
      </a>
      <a class="ol-btn ol-btn-secondary" href="/workbooks/virtual-lab-foundation/flipbook/" target="_blank" rel="noopener noreferrer">
        Local Sample Flipbook &#8599;
      </a>
    </div>
  </div>
</div>

## Interactive Flipbook Reader

Flip through the workbook directly inside your browser below. Switch between the **Full 70-Page Flipbook (FlipHTML5)** and the **Self-Hosted 10-Page Quick Preview (Cover &ndash; LAB 01)** at any time.

<div class="ol-flipbook-shell" id="ol-flipbook-shell">
  <div class="ol-flipbook-bar">
    <div class="ol-flipbook-tabs" role="tablist" aria-label="Flipbook viewer mode">
      <button class="ol-flipbook-tab is-active" type="button" role="tab" aria-selected="true" data-viewer="full">
        Full Flipbook (FlipHTML5 &middot; 70 Pages)
      </button>
      <button class="ol-flipbook-tab" type="button" role="tab" aria-selected="false" data-viewer="sample">
        Quick Preview (Self-Hosted &middot; 10 Pages)
      </button>
    </div>
    <div class="ol-flipbook-links">
      <a id="ol-flipbook-ext" href="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1" target="_blank" rel="noopener noreferrer">
        Open Fullscreen &#8599;
      </a>
    </div>
  </div>
  <div class="ol-flipbook-stage">
    <iframe
      id="ol-flipbook-frame"
      src="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1"
      title="Virtual Lab Foundation Interactive Flipbook"
      loading="lazy"
      allowfullscreen="true"
      webkitallowfullscreen="true"
      mozallowfullscreen="true"
    ></iframe>
  </div>
  <div class="ol-flipbook-note">
    If the external FlipHTML5 frame is blocked by your browser or network policy, switch to the <strong>Quick Preview (Self-Hosted)</strong> tab above, open <a href="https://online.fliphtml5.com/orchidlabs-book/virtual-lab-foundation/#p=1" target="_blank" rel="noopener noreferrer">FlipHTML5 in a new tab</a>, or <a href="/workbooks/virtual-lab-foundation/Virtual-Lab-Foundation-A4-Print-v1.0.pdf" download>download the full A4 PDF</a>.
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
      label: "Open on FlipHTML5 \u2197"
    },
    sample: {
      src: "/workbooks/virtual-lab-foundation/flipbook/",
      href: "/workbooks/virtual-lab-foundation/flipbook/",
      label: "Open Fullscreen Preview \u2197"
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

## Standard 3-VM Lab Architecture

By completing all 10 labs, you build a consistent 3-machine VirtualBox topology connected through both **Host-Only (`vboxnet0`)** for isolated inter-VM communication and **NAT** for safe internet package updates:

| VM Name | Operating System | Primary Role | Network Adapters |
|---|---|---|---|
| `LAB-DEB13` | Debian 13 (Trixie) | Linux Server &amp; Command-Line Foundation | Adapter 1: Host-Only (`vboxnet0`) &middot; Adapter 2: NAT |
| `LAB-UBU24` | Ubuntu Server 24.04 LTS | Application, Docker &amp; Service Hosting | Adapter 1: Host-Only (`vboxnet0`) &middot; Adapter 2: NAT |
| `LAB-KALI2026` | Kali Linux 2026 (Pre-built VM) | Security Testing &amp; Analysis Workstation | Adapter 1: Host-Only (`vboxnet0`) &middot; Adapter 2: NAT |

## Table of Contents (LAB 01 &ndash; LAB 10)

| Lab | Title | Practical Outcomes |
|---|---|---|
| **LAB 01** | Persiapan Virtual Lab | Host specifications, folder layout (`vlab`), and verified ISO/image preparation |
| **LAB 02** | Konfigurasi Oracle VirtualBox | VirtualBox setup, Extension Pack, Host-Only network (`vboxnet0`), and DHCP |
| **LAB 03** | Membuat Virtual Machine Debian 13 | VM creation, CPU/RAM sizing, virtual disk, storage, and dual-NIC configuration |
| **LAB 04** | Instalasi Debian 13 Server | Complete Debian 13 installation, partitioning, SSH setup, and login verification |
| **LAB 05** | Membuat Virtual Machine Ubuntu Server 24.04 LTS | VM hardware, disk, ISO mounting, and network adapter provisioning |
| **LAB 06** | Instalasi Ubuntu Server 24.04 LTS | Subiquity installation, OpenSSH server configuration, and CLI verification |
| **LAB 07** | Import Kali Linux 2026 VirtualBox Image | Extracting and registering the pre-built Kali VM with matched network settings |
| **LAB 08** | Verifikasi Seluruh Virtual Machine | Cross-VM connectivity, hostname checks, internet reachability, and `apt update` |
| **LAB 09** | Snapshot dan Backup Virtual Machine | Creating clean `Fresh Install` snapshots and structured `vlab` folder backups |
| **LAB 10** | Final Validation Virtual Lab | End-to-end lab readiness validation across all three VMs before advanced courses |

## Recommended Prerequisites

- **Host Machine:** Windows 10/11 or Linux with hardware virtualization (`Intel VT-x` / `AMD-V`) enabled in BIOS/UEFI.
- **Memory &amp; Storage:** Minimum 8 GB RAM (16 GB recommended) and at least 60 GB free disk space (SSD recommended).
- **Software:** Oracle VirtualBox + VirtualBox Extension Pack.

## Continue Learning on OrchidLabs

Once your virtual lab is ready, put your new VMs straight to work with OrchidLabs' free online curriculum:

- Start practicing shell essentials in **[Linux Fundamentals](/linux/)** using `LAB-DEB13`.
- Explore IP addressing, routing, and VLANs in **[Networking](/networking/)**.
- Learn core defense concepts in **[Cybersecurity Fundamentals](/cybersecurity/)**.
