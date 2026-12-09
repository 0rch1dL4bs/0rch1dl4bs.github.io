---
title: "Public Profile Analysis, Correlation, Temporal & Geolocation Reasoning"
linkTitle: "01. Profile, Temporal & Geo Analysis"
weight: 10
description: "Lawful SOCMINT methodology covering public profile triage, username correlation without false positives, UTC temporal analysis, clue-based geolocation, social network mapping, evidence preservation, and confidence grading."
category: "OSINT & CTI"
tags:
  - "osint"
  - "socmint"
  - "geolocation"
  - "temporal-analysis"
  - "correlation"
---

## Learning Objectives

- Perform structured **public profile analysis** and **cross-platform username correlation** while rigorously eliminating common handle-collision false positives.
- Conduct **temporal analysis** (UTC normalization, activity histograms, sleep-window estimation) and **geolocation reasoning** from public visual and contextual clues.
- Construct **social relationship graphs**, preserve volatile posts with verifiable attribution, and clearly separate **verified facts** from **analytical assumptions**.

> **Ethical & Legal Scope:** All SOCMINT techniques in this module apply strictly to **publicly visible information** in lawful corporate threat intelligence, impersonation defense, disinformation analysis, or authorized investigations. Account takeover, credential theft, pretexting/social engineering, stalking, and doxxing are strictly prohibited.

---

## 1. Public Profile Analysis & Username Correlation

When analyzing a public persona (e.g., a threat-actor alias advertising exploits or a brand-impersonation account):

### Structured Profile Attributes
- **Immutable Platform Identifiers:** Always record the permanent numeric **User ID** (not only the mutable `@handle`, which can be renamed in seconds!).
- **Temporal Metadata:** Account creation date, first public post date, sudden shifts in language or topic (often indicating a hijacked or purchased account).
- **Content & Stylometric Cues:** Bio links, PGP keys, public repositories, recurring typos, idiomatic phrasing, and cross-posted media hashes.

### Avoiding False-Positive Username Correlation
A common rookie error is running a username checker (`WhatsMyName` / `Sherlock`) and assuming every matching handle belongs to the same person.
- **Common Handles Collide Constantly:** Handles like `alex_dev`, `cyberwolf`, or `j_smith99` belong to dozens of unrelated individuals worldwide.
- **Corroboration Threshold:** Never link Account A and Account B based on handle similarity alone. Require **at least two independent corroborating bridges**—for example:
  1. Direct bidirectional link (Account A's bio explicitly links to Account B's URL, and vice versa),
  2. Identical unique avatar image + matching rare handle + overlapping public project/domain references,
  3. Consistent posting timezone + identical unique cryptographic key (PGP/SSH/Ethereum public key).

---

## 2. Temporal Analysis (Activity & Timezone Estimation)

Public posts carry UTC timestamps (or relative dates that should be recorded alongside exact capture UTC time). Aggregating timestamps across **at least 30–50 organic posts** (excluding scheduled marketing bots) reveals operational rhythms:

- **Sleep-Window Estimation:** Plotting posting frequency by hour-of-day (00:00–23:59 UTC) often shows a consistent 6–8 hour trough corresponding to local nighttime (e.g., an inactivity trough from `16:00–23:00 UTC` aligns roughly with `00:00–07:00 UTC+8`—though shift workers, automated schedulers, and multi-operator group accounts break this assumption!).
- **Event Correlation:** Aligning public posting times against external public events (e.g., software release announcements, domain registration timestamps in CT logs) tests hypotheses without speculating about private identity.

---

## 3. Geolocation Analysis (Chronolocation & Visual Verification)

**Geolocation** verifies *where* a public image or video was captured using observable physical evidence—critical for verifying crisis reporting, supply-chain disruption claims, or public media authenticity:

```mermaid
flowchart LR
    IMG["Public Image / Video"] --> META["1. Context & Clue Extraction<br/>Signage · Language · Road Markings · Architecture · Vegetation"]
    META --> REV["2. Reverse Image Search<br/>Check Prior Reuse / Manipulation"]
    REV --> SAT["3. Open Map & Satellite Match<br/>OpenStreetMap · Sentinel-2 · Street Imagery"]
    SAT --> SUN["4. Shadow / Weather Check (Chronolocation)<br/>Sun Azimuth (SunCalc) + Historical Weather"]
    SUN --> VER["5. Verified Coordinates + Confidence Level"]
```

### Verification Discipline
- **Never Rely on EXIF GPS Alone:** Most social platforms strip EXIF metadata automatically—and when EXIF GPS *is* present, it is trivially spoofable. Always corroborate coordinates visually against road geometry, building rooflines, and landmarks on open satellite imagery.
- **Triangulate Multiple Features:** Confirm at least **3 independent permanent spatial landmarks** (intersection angle, building facade window count, utility pole/bridge structure) before claiming High-Confidence geolocation.

---

## 4. Social Relationship & Network Mapping

Mapping public interactions (replies, retweets/reposts, GitHub co-commits, shared public channel forwards, common follower clusters) highlights coordinated networks and community structure:
- **Graph Entities & Edges:** Nodes = Accounts / Domains / Channels; Edges = `replied_to`, `forwarded_from`, `co_authored_repo`, `links_to_domain` (weighted by interaction frequency and timestamp range).
- **Analytical Caution:** A single public reply or follow is a **weak edge** (`Low` significance). Focus on **reciprocal, repeated, or unique shared-artifact links** (e.g., two accounts consistently promoting the exact same newly registered lookalike domain within minutes of each other).

---

## 5. Evidence Preservation, Attribution & Confidence Assessment

| Epistemic Category | Example in a SOCMINT Investigation |
| :--- | :--- |
| **Verified Fact** | Public GitHub profile `kestrel-ops-demo` published commit `a91f...` at `2026-11-12T04:18:02Z` referencing `status.kestrel-demo.example` (archived & SHA-256 hashed). |
| **Observation** | 84% of 45 public posts from `@kestrel_ops_demo` occur between `01:00–13:00 UTC`. |
| **Assumption** | Posts are authored manually by a single operator rather than a scheduled posting queue or distributed team. |
| **Analytical Judgment** | *We assess with **Moderate Confidence** that `@kestrel_ops_demo` and GitHub account `kestrel-ops-demo` are operated by the same entity, based on mutual bio cross-links and synchronized domain announcements; timezone indicators suggest (Low–Moderate Confidence) operation within UTC+7 to UTC+9.* |

---

## 6. Common Mistakes, OPSEC & Limitations

- **Common Mistakes:** Falling for parody/impersonation accounts; forgetting to capture permanent numeric User IDs; forgetting to archive posts before deletion; overstating timezone inference as physical residency proof.
- **OPSEC:** Never browse target profiles while signed into personal or corporate accounts (many platforms display *"viewed by"* notifications or feed algorithmic *"People You May Know"* suggestions to the target!).
- **Limitations:** Platform algorithms, private/locked accounts, bot-scheduled posts, VPNs, and generative AI personas create significant blind spots. Always state collection gaps transparently.

---

## 7. Further Reading & References

- Bellingcat Online Investigation Guides & Geolocation Casebooks — [https://www.bellingcat.com/category/resources/how-tos/](https://www.bellingcat.com/category/resources/how-tos/)
- Berkeley Protocol on Digital Open Source Investigations — [https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source](https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source)
- SunCalc (Solar Position & Shadow Direction Tool) — [https://www.suncalc.org/](https://www.suncalc.org/)
- Practice hands-on in [OSINT-LAB-03: SOCMINT Investigation](/osint/labs/osint-lab-03-socmint-investigation/).
