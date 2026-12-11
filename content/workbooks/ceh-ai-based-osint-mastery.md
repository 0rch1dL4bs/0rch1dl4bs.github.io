---
title: "CEH Mastery: AI-Assisted OSINT (2026)"
linkTitle: "CEH Mastery: AI-Assisted OSINT"
weight: 20
description: "Free interactive FlipHTML5 workbook (Part 1 & Part 2, 555 pages) by Prof. Onno W. Purbo covering CEH-aligned, local-first, evidence-driven OSINT with Kali Linux, Python, and Ollama (CC BY 4.0)."
---

<div class="ol-wb-hero">
  <div class="ol-wb-hero-cover">
    <img src="/workbooks/ceh-ai-based-osint-mastery/cover.jpg" alt="CEH Mastery: AI-Assisted OSINT — Prof. Onno W. Purbo Cover" />
  </div>
  <div class="ol-wb-hero-info">
    <div class="ol-wb-badges">
      <span class="ol-wb-badge ol-wb-badge-free">Free Flipbook</span>
      <span class="ol-wb-badge">CC BY 4.0</span>
      <span class="ol-wb-badge">555 Pages &middot; 2 Parts</span>
      <span class="ol-wb-badge">Bahasa Indonesia</span>
    </div>
    <p class="ol-wb-hero-lead">
      <strong>CEH Mastery: AI-Assisted OSINT</strong> is an open-access technical workbook authored by <strong>Prof. Onno W. Purbo</strong> (ITTS / XecureIT / OnnoCenter, 2026). It teaches local-first, evidence-driven Open Source Intelligence aligned with ethical hacking discipline using <strong>Kali Linux, Python, and Ollama</strong>.
    </p>
    <ul class="ol-wb-specs">
      <li><strong>Original Author:</strong> Prof. Onno W. Purbo (ITTS / XecureIT / OnnoCenter)</li>
      <li><strong>License:</strong> <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer">Creative Commons Attribution 4.0 International (CC BY 4.0)</a></li>
      <li><strong>Format:</strong> Interactive FlipHTML5 Reader &mdash; Part 1 (277 pages) &amp; Part 2 (281 pages)</li>
      <li><strong>Core Stack:</strong> Kali Linux, Python, Local LLM (Ollama), RAG, Passive OSINT Tooling</li>
    </ul>
    <div class="ol-wb-actions">
      <a class="ol-btn ol-btn-primary" href="https://online.fliphtml5.com/orchidlabs-book/ceh-ai-based-osint-mastery/" target="_blank" rel="noopener noreferrer">
        Read Part 1 on FlipHTML5 &#8599;
      </a>
      <a class="ol-btn ol-btn-secondary" href="https://online.fliphtml5.com/orchidlabs-book/ai-based-osint-mastery-part-2/" target="_blank" rel="noopener noreferrer">
        Read Part 2 on FlipHTML5 &#8599;
      </a>
    </div>
  </div>
</div>

## Interactive Flipbook Reader (Part 1 &amp; Part 2)

Read both volumes directly below. Use the tabs to switch smoothly between **Part 1 (Chapters 1&ndash;6)** and **Part 2 (Chapters 6&ndash;10 &amp; Appendices A&ndash;H)**. Both volumes preserve the original cover and CC BY 4.0 license page.

<div class="ol-flipbook-shell" id="ol-flipbook-osint">
  <div class="ol-flipbook-bar">
    <div class="ol-flipbook-tabs" role="tablist" aria-label="CEH Mastery OSINT volume selector">
      <button class="ol-flipbook-tab is-active" type="button" role="tab" aria-selected="true" data-viewer="part1">
        Part 1 (Pages 1&ndash;277 &middot; Ch. 1&ndash;6)
      </button>
      <button class="ol-flipbook-tab" type="button" role="tab" aria-selected="false" data-viewer="part2">
        Part 2 (Pages 278&ndash;555 &middot; Ch. 6&ndash;10 &amp; Appendices)
      </button>
    </div>
    <div class="ol-flipbook-links">
      <a id="ol-flipbook-osint-ext" href="https://online.fliphtml5.com/orchidlabs-book/ceh-ai-based-osint-mastery/" target="_blank" rel="noopener noreferrer">
        Open Part 1 Fullscreen &#8599;
      </a>
    </div>
  </div>
  <div class="ol-flipbook-stage">
    <iframe
      id="ol-flipbook-osint-frame"
      src="https://online.fliphtml5.com/orchidlabs-book/ceh-ai-based-osint-mastery/"
      title="CEH Mastery: AI-Assisted OSINT Interactive Flipbook"
      loading="lazy"
      allowfullscreen="true"
      webkitallowfullscreen="true"
      mozallowfullscreen="true"
    ></iframe>
  </div>
  <div class="ol-flipbook-note">
    If the embedded reader is blocked by your browser or network policy, open <a href="https://online.fliphtml5.com/orchidlabs-book/ceh-ai-based-osint-mastery/" target="_blank" rel="noopener noreferrer">Part 1 on FlipHTML5</a> or <a href="https://online.fliphtml5.com/orchidlabs-book/ai-based-osint-mastery-part-2/" target="_blank" rel="noopener noreferrer">Part 2 on FlipHTML5</a> in a new tab.
  </div>
</div>

<script>
(() => {
  const shell = document.getElementById("ol-flipbook-osint");
  if (!shell) return;
  const frame = document.getElementById("ol-flipbook-osint-frame");
  const extLink = document.getElementById("ol-flipbook-osint-ext");
  const tabs = shell.querySelectorAll(".ol-flipbook-tab");
  const SOURCES = {
    part1: {
      src: "https://online.fliphtml5.com/orchidlabs-book/ceh-ai-based-osint-mastery/",
      href: "https://online.fliphtml5.com/orchidlabs-book/ceh-ai-based-osint-mastery/",
      label: "Open Part 1 Fullscreen \u2197"
    },
    part2: {
      src: "https://online.fliphtml5.com/orchidlabs-book/ai-based-osint-mastery-part-2/",
      href: "https://online.fliphtml5.com/orchidlabs-book/ai-based-osint-mastery-part-2/",
      label: "Open Part 2 Fullscreen \u2197"
    }
  };
  tabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      const cfg = SOURCES[btn.dataset.viewer];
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

## Book Structure &amp; Chapter Overview

| Part | Chapter / Appendix | Core Focus |
| :---: | :--- | :--- |
| **Part 1** | **BAB 1 &ndash; BAB 3** | Foundations of AI-Assisted OSINT, Reproducible OSINT Workstation, Scope &amp; Passive Evidence Collection |
| **Part 1** | **BAB 4 &ndash; BAB 6** | External Attack Surface Mapping, Ethical Search Engine &amp; Web Collection, Organization &amp; Identity OSINT Without Doxxing |
| **Part 2** | **BAB 7 &ndash; BAB 8** | IP, ASN, BGP, RPKI, DNS &amp; Infrastructure Intelligence; Safe Dark-Web &amp; Exposure Intelligence |
| **Part 2** | **BAB 9 &ndash; BAB 10** | Local AI (Ollama) for Extraction, Correlation, RAG &amp; Bounded Agents; Capstone Professional Intelligence Report |
| **Part 2** | **Lampiran A &ndash; H** | Command Cheat Sheet, Python Script Library, Prompt Library, JSON Schema, Tool &amp; License Matrix, CEH Mapping, Ethical/Legal Checklist |

## Related OrchidLabs Learning Paths

Pair this reference workbook with OrchidLabs' structured beginner tracks:

- **[OSINT Basics](/osint/)** &mdash; Core OSINT fundamentals, domain/IP intelligence, and legal/ethical guardrails.
- **[AI &amp; LLM Basics](/ai-llm/)** &mdash; Running local models safely with Ollama (`05. Introduction to Ollama`).
- **[Virtual Lab Foundation](/workbooks/virtual-lab-foundation/)** &mdash; Build the 3-VM Debian/Ubuntu/Kali lab environment before practicing.

---

## Original Author &amp; License Attribution

- **Original Title:** *CEH Mastery: AI-Assisted OSINT &mdash; CEH-Aligned, Local-First, Evidence-Driven, dan Open Source dengan Kali Linux, Python, serta Ollama (2026)*
- **Original Author:** **Prof. Onno W. Purbo** (Institut Teknologi Tangerang Selatan / XecureIT / OnnoCenter)
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- **Sharing Notice:** Hosted on OrchidLabs as a **100% free interactive FlipHTML5 workbook** without altering the original authorship or copyright notice. Split into Part 1 &amp; Part 2 solely to comply with FlipHTML5 per-file page limits while preserving cover and license attribution in both parts.
