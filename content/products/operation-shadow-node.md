---
title: "Operation Shadow Node (Server Hardening Lab)"
linkTitle: "Operation Shadow Node"
weight: 15
description: "Lightweight Linux Infrastructure Hardening Lab for Incus & Proxmox LXC: attack simulation from Kali Linux, 10 real-world vulnerability remediations, objective Auto-Grader (0-100), and Trainer Guide. Currently available in Bahasa Indonesia."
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
      End-to-end <strong>Linux Infrastructure Hardening Lab</strong> designed to run smoothly on modest laptops using <strong>Incus System Container</strong> and <strong>Proxmox VE LXC</strong> (~200 MB RAM). Includes the <strong>PT NusaGrid Digital</strong> dummy portal, Kali Linux attack verification, <strong>10 real-world vulnerabilities</strong>, and an automated <strong>0–100 Auto-Grader</strong>.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Product Code:</strong> <code>ORC-HARD01</code> (Full Edition — currently in <strong>Bahasa Indonesia</strong>)</li>
      <li><strong>Target Platform:</strong> Debian 12 / Ubuntu 24.04 System Container (Incus &amp; Proxmox VE LXC)</li>
      <li><strong>Delivery:</strong> Private Google Drive Folder activated for your Gmail account</li>
      <li><strong>Try Before Buying:</strong> Free 3-vulnerability Showcase Edition available on GitHub</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="#order-product">
        Order Full Edition (Rp150.000)
      </a>
      <a class="ol-btn ol-btn-secondary" href="https://github.com/0rch1dL4bs/operation-shadow-node-lite" target="_blank" rel="noopener noreferrer">
        Try Free Showcase on GitHub &#8599;
      </a>
      <a class="ol-btn ol-btn-secondary" href="/id/products/operation-shadow-node/">
        Baca Detail Lengkap (Bahasa Indonesia)
      </a>
    </div>
  </div>
</div>

---

## Key Highlights

* **Ultra-Lightweight Lab Architecture:** Runs as an unprivileged **Incus System Container** (~200 MB RAM) alongside Kali Linux in VirtualBox with zero VT-x conflict, and scales cleanly to **Proxmox VE LXC** for classrooms or homelabs.
* **10 Real-World Security Controls:** Covers PAM (`pam_faillock`, `pam_pwquality`), backdoor account removal, exposed unauthenticated **Redis**, anonymous **vsftpd**, `sudoers` GTFOBins PrivEsc, insecure `777` permissions & illegal SUID, cron persistence, OpenSSH hardening, Nginx + `ufw` (*container-safe*), and `rsyslog` + `fail2ban`.
* **Business Continuity Enforcement:** The **Auto-Grader (`audit-hardening.sh`)** verifies both security posture (80 pts) and live service availability (20 pts: PT NusaGrid Digital `HTTP 200 OK` + authenticated local Redis).

## What's Included in the Full Edition

1. **6 Comprehensive Guides (Bahasa Indonesia):** Scenario, Incus & Proxmox VE Setup (+ `.tar.zst` export guide), Kali Red Team Verification, Step-by-Step Hardening Walkthrough, Post-Audit & PoC Report Template, and 2-Day Trainer Guide.
2. **Offline-Ready Dummy Company Portal (`web/`):** PT NusaGrid Digital (`portal.nusagrid.local`) + `/backup/deploy-notes.txt` recon artifact.
3. **Universal Automation Scripts (`scripts/`):** `setup-vulnerable.sh` (with host safety guard) and `audit-hardening.sh` (objective 0–100 grader).

---

{{< product-order product="Operation Shadow Node (Server Hardening Lab)" code="ORC-HARD01" price="Rp150.000" delivery="Private Google Drive Folder (6 Full Guides in Indonesian + Dummy Site + Incus/Proxmox Scripts + Auto-Grader + Trainer Guide)" >}}
