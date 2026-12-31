---
title: "Vuln_Lab01-Bank: BNK Digital Vulnerable Lab"
linkTitle: "Vuln_Lab01-Bank"
weight: 10
description: "Hands-on vulnerable lab OVA: SQL Injection, IDOR, LFI/Path Traversal, FTP Anonymous, SMB Guest Share, PrivEsc via sudo less. Complete with 7 supporting PDF guides for self-training."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/products/vuln-lab01-bank/cover.svg" alt="Vuln_Lab01-Bank Cover" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-price">Rp150.000</span>
      <span class="ol-wb-badge ol-wb-badge-paid">OVA + 7 PDF Guides</span>
      <span class="ol-wb-badge">Debian-based</span>
      <span class="ol-wb-badge">English</span>
    </div>
    <p class="ol-wb-hero-lead">
      OrchidLabs commercial product — ready-to-use vulnerable lab OVA for hands-on web application &amp; system security training (self-train). Contains <strong>6 functional vulnerabilities</strong> designed to be learned end-to-end: from network enumeration to root privilege escalation.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Distribution Format:</strong> OVA + 7 PDF Guides via Private Google Drive</li>
      <li><strong>Personal License:</strong> Rp150.000 — 1 Gmail account for self-training access</li>
      <li><strong>Target Users:</strong> Security students, self-learners, CTF beginners, OSCP prep</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="#order-product">
        Order via Email (Google Drive Access)
      </a>
      <a class="ol-btn ol-btn-secondary" href="#vulnerabilities">
        View Vulnerabilities &amp; Curriculum
      </a>
    </div>
  </div>
</div>

## Product Overview

Many learners struggle to practice real-world vulnerability exploitation because they lack **safe, isolated target environments** and **structured learning paths**. This lab combines a fully functional vulnerable VM with a complete curriculum: scenario worksheets, tiered hints, full walkthrough with remediation, and a professional audit report template — all in one Google Drive folder.

- **Complete Kill Chain:** FTP/SMB enumeration → Web (SQLi → IDOR) → LFI (credential leak) → SSH → PrivEsc → Root. Recommended to solve sequentially for full kill chain experience.
- **Ready-to-Run Locally:** Import OVA into VirtualBox/VMware/Proxmox → configure Host-Only network → start. No cloud, no internet exposure required.
- **Professional Documentation:** 7 PDF guides covering setup, scenario worksheet, tiered hints (3 levels), full walkthrough with root cause analysis &amp; patching code, audit report template, and license/safety disclaimer.

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **CPU** | 1 vCPU | 2 vCPU |
| **RAM** | 1 GB | 2 GB |
| **Storage** | 2 GB free | 4 GB free (for snapshots) |
| **Hypervisor** | VirtualBox 7.0+ / VMware Workstation 17+ / Proxmox VE 8+ | VirtualBox 7.0+ |
| **Host OS** | Windows 10/11, Linux, macOS | Linux (best performance) |

---

## Quick Start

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

## Recommended Learning Flow

1. **Read** `00-START-HERE-Setup-Guide.pdf` — setup environment correctly
2. **Attempt** `03-Lab-Scenario-Worksheet.pdf` — try objectives 1-6 without help
3. **Stuck?** Open `04-Tiered-Hints.pdf` — start Level 1, escalate if needed
4. **Done?** Compare with `05-Walkthrough-and-Remediation.pdf` — learn root cause &amp; patching
5. **Document** in `06-Audit-Report-Template.pdf` — build professional audit portfolio
6. **Review** `07-License-and-Safety-Disclaimer.pdf` — understand usage rights &amp; limits

---

## Safety & Ethics

<div style="background: rgba(239, 68, 68, 0.12); border: 1.5px solid rgba(239, 68, 68, 0.65); border-left: 5px solid #ef4444; border-radius: 10px; padding: 1.5rem; margin: 1.5rem 0; color: var(--text);">

**⚠️ SECURITY WARNING — MUST READ**

1. **THIS VM IS VULNERABLE BY DESIGN** — contains functional SQLi, IDOR, LFI, FTP anon, SMB guest, sudo less escape that **can be exploited**.
2. **NEVER** run this VM on:
   - Networks with internet access (WAN)
   - Production / office / sensitive data networks
   - Cloud without strict firewall &amp; security group deny all egress
3. **ONLY** use **Host-Only** or **Internal Network** mode (total isolation).
4. **ALWAYS** create snapshot `baseline-clean` before starting &amp; restore after completion.
5. User bears **full responsibility** for any loss/incident consequences from use outside isolated environments.

</div>

---

## License (Summary)

| Permitted | Prohibited |
|-----------|------------|
| ✅ Personal self-training | ❌ Redistribution (free or paid) |
| ✅ Snapshots/backups for repeat practice | ❌ Resell / commercialize |
| ✅ Use report template for personal portfolio | ❌ Commercial training/bootcamp without Enterprise License |
| ✅ Reference material for self-study | ❌ Publish detailed exploitation writeups without permission |

**Full License:** See `07-License-and-Safety-Disclaimer.pdf` in download package.

---

## Order Now

## Price: Rp150.000

### Ordering & Google Drive Access Flow:

1. **Email:** `kakakuku8963@gmail.com`
   - Subject: `[ORDER] Vuln_Lab01-Bank`
   - Body: Full name, **Gmail address for Google Drive access registration** (must match login email later)
2. **We reply with:**
   - Payment instructions (QRIS / manual transfer)
   - Estimated processing time (usually < 1 hour during business hours)
3. **After payment verified:**
   - **Your Gmail is registered** to the product's Google Drive access list
   - You receive confirmation: *"Google Drive access activated for your Gmail"*
4. **Download Product:**
   - Access the private Google Drive folder with your registered Gmail
   - Download OVA + 7 PDF guides
   - Verify integrity with `SHA256SUMS.txt`

---

### Post-Purchase Support:
- **Email:** `kakakuku8963@gmail.com` (subject: `[Support] Vuln_Lab01-Bank License`)
- **Scope:** Download issues, hash verification, license key, access activation
- **NOT for:** Walkthrough/hint exploitation (use `04-Tiered-Hints.pdf`)
- **Response:** 1-2 business days (manual, not automated)

---

## Free Tier Products

OrchidLabs provides free materials for introduction:
- **Free Labs** on public GitHub [0rch1dL4bs](https://github.com/0rch1dL4bs)

*Free products use open licenses (CC-BY-NC-SA or similar) — great for trying before buying full commercial version.*

---

## Contact & Links

- **Order Email:** `kakakuku8963@gmail.com`
- **Website:** [orchidlabs.pages.dev](https://orchidlabs.pages.dev)

---

*OrchidLabs — Hands-On Security Training Labs*  
*© 2026 OrchidLabs. All rights reserved.*  
*Product: Vuln_Lab01-Bank | Version: 1.0 | Updated: 2026-12-11*

{{< product-order product="Vuln_Lab01-Bank" code="ORC-LAB01" price="Rp150.000" delivery="Private Google Drive Folder (OVA + 7 PDF Guides + Lifetime v1.x Updates)" >}}