---
title: "OSINT-LAB-03: Lawful SOCMINT Investigation (Synthetic Dataset)"
linkTitle: "OSINT-LAB-03: SOCMINT Lab"
weight: 30
description: "Workshop-oriented SOCMINT lab using 100% fictional profiles and synthetic timestamps: handle correlation, false-positive elimination, UTC temporal histograms, clue-based geolocation reasoning, and confidence calibration."
category: "OSINT & CTI"
tags:
  - "osint"
  - "lab"
  - "socmint"
  - "temporal-analysis"
  - "geolocation"
---

## 1. Lab Objectives

1. Correlate public profiles across platforms using **multiple independent technical bridges** (permanent user IDs, avatar hashes, explicit cross-links) while rejecting handle-only false positives.
2. Build a **24-hour UTC temporal posting histogram** to estimate active vs. dormant operational windows while explicitly listing key assumptions.
3. Practice **clue-based geolocation reasoning** and **confidence calibration** on a fictional scenario without crossing privacy boundaries.

## 2. Required Knowledge

- [01. Profile Analysis, Correlation, Temporal & Geolocation Reasoning](/osint/socmint/01-profile-correlation-temporal-and-geolocation/)
- [02. Platform-Specific Public Collection Guides](/osint/socmint/02-platform-collection-guides/)

## 3. Environment and Prerequisites

- Debian/Ubuntu/Kali Linux with Python 3.10+.
- **Ethical Scope:** 100% fictional profiles (`kestrel_ops_demo`) and synthetic timestamps; zero real individuals are targeted.

## 4. Scenario and Background

A security team auditing a fictional public software project (`kestrel-utils-demo`) found three public accounts sharing the username `kestrel_ops_demo` across `GitHub`, `MicroblogDemo`, and `ForumDemo`, plus 20 public UTC post timestamps and a fictional public harbor photo caption reading *"Morning coffee overlooking Container Berth 4, left-hand traffic signs, sunny shadow pointing southwest at 09:00 local."* Your objective is to separate genuine correlated personas from handle collisions and calibrate confidence transparently.

## 5. Step-by-Step Activities

1. Run the Python correlation and UTC temporal histogram script against the synthetic profile dataset.
2. Identify which pair of accounts shares **≥3 independent corroborating bridges** vs. which account is a **handle-only collision**.
3. Interpret the 4-hour UTC activity buckets to estimate the dormancy trough—and document two alternative hypotheses that could explain the same pattern without a single human timezone.
4. Reason through the fictional geolocation clues (hemisphere/sun azimuth + road markings + port infrastructure) to list what independent verification steps would be required before assigning High Confidence.

## 6. Commands or Scripts

```bash
mkdir -p ~/osint-labs/lab-03-socmint && cd ~/osint-labs/lab-03-socmint

cat << 'EOF' > lab03_socmint_analyzer.py
#!/usr/bin/env python3
from collections import Counter
from datetime import datetime

SYNTHETIC_PROFILES = [
    {
        "platform": "GitHub",
        "user_id": "gh_904211",
        "handle": "kestrel_ops_demo",
        "bio_link": "https://status.kestrel-demo.example",
        "avatar_sha256": "4b227777d4dd1fc6",
    },
    {
        "platform": "MicroblogDemo",
        "user_id": "mb_5520981",
        "handle": "kestrel_ops_demo",
        "bio_link": "https://github.com/kestrel_ops_demo",
        "avatar_sha256": "4b227777d4dd1fc6",
    },
    {
        "platform": "ForumDemo",
        "user_id": "fr_88120",
        "handle": "kestrel_ops_demo",
        "bio_link": "https://unrelated-bakery.example",
        "avatar_sha256": "99aa1100ff22cc33",
    },
]

POST_TIMESTAMPS_UTC = [
    "2026-11-10T01:15:00Z", "2026-11-10T02:40:00Z", "2026-11-10T04:05:00Z", "2026-11-10T07:22:00Z",
    "2026-11-11T01:50:00Z", "2026-11-11T03:10:00Z", "2026-11-11T08:45:00Z", "2026-11-11T11:30:00Z",
    "2026-11-12T02:05:00Z", "2026-11-12T05:18:00Z", "2026-11-12T09:00:00Z", "2026-11-12T12:10:00Z",
    "2026-11-13T01:30:00Z", "2026-11-13T03:55:00Z", "2026-11-13T06:40:00Z", "2026-11-13T10:15:00Z",
    "2026-11-14T02:12:00Z", "2026-11-14T04:50:00Z", "2026-11-14T08:05:00Z", "2026-11-14T11:45:00Z",
]

def main():
    print("=== Profile Correlation Check ===")
    base = SYNTHETIC_PROFILES[0]
    for p in SYNTHETIC_PROFILES[1:]:
        bridges = []
        if p["handle"] == base["handle"]:
            bridges.append("matching_handle")
        if p["avatar_sha256"] == base["avatar_sha256"]:
            bridges.append("identical_avatar_hash")
        if base["handle"] in p["bio_link"]:
            bridges.append("explicit_bio_crosslink")
        conf = "MODERATE-HIGH" if len(bridges) >= 3 else ("LOW (Handle-Only Collision Risk)" if bridges == ["matching_handle"] else "LOW")
        print(f"  {base['platform']}({base['user_id']}) <-> {p['platform']}({p['user_id']}): bridges={bridges} => {conf}")

    print("\n=== UTC Temporal Activity Buckets (4-hour windows) ===")
    buckets = Counter()
    for ts in POST_TIMESTAMPS_UTC:
        hr = datetime.fromisoformat(ts.replace("Z", "+00:00")).hour
        bucket = f"{(hr // 4) * 4:02d}:00-{(hr // 4) * 4 + 3:02d}:59 UTC"
        buckets[bucket] += 1
    for start in range(0, 24, 4):
        lbl = f"{start:02d}:00-{start+3:02d}:59 UTC"
        cnt = buckets[lbl]
        print(f"  {lbl}: {'#' * cnt} ({cnt})")

if __name__ == "__main__":
    main()
EOF

python3 lab03_socmint_analyzer.py
```

## 7. Expected Output

Observed output from executing `lab03_socmint_analyzer.py` locally on Python 3:

```text
=== Profile Correlation Check ===
  GitHub(gh_904211) <-> MicroblogDemo(mb_5520981): bridges=['matching_handle', 'identical_avatar_hash', 'explicit_bio_crosslink'] => MODERATE-HIGH
  GitHub(gh_904211) <-> ForumDemo(fr_88120): bridges=['matching_handle'] => LOW (Handle-Only Collision Risk)

=== UTC Temporal Activity Buckets (4-hour windows) ===
  00:00-03:59 UTC: ######## (8)
  04:00-07:59 UTC: ##### (5)
  08:00-11:59 UTC: ###### (6)
  12:00-15:59 UTC: # (1)
  16:00-19:59 UTC:  (0)
  20:00-23:59 UTC:  (0)
```

## 8. Analysis Questions

1. Why must `ForumDemo(fr_88120)` be excluded from attribution despite having the **exact same username string**?
2. An 8-hour inactivity trough from `16:00–23:59 UTC` aligns with typical nighttime sleep hours in `UTC+7` through `UTC+9`. List **two alternative explanations** (besides residing in UTC+8) that could produce this exact histogram.
3. In the fictional harbor photo clue (*"09:00 local, shadow pointing southwest, left-hand traffic"*), why is visual verification against at least three permanent satellite landmarks still mandatory before reporting coordinates?

## 9. Validation Checklist

- [ ] Permanent platform `user_id` values recorded alongside handles.
- [ ] `fr_88120` formally rejected as a handle-only collision.
- [ ] All 20 timestamps normalized in UTC and binned cleanly across 4-hour intervals.
- [ ] Analytical confidence explicitly calibrated (never claiming "100% proven physical identity").

## 10. Cleanup Instructions

```bash
rm -rf ~/osint-labs/lab-03-socmint
```

## 11. References

- Bellingcat Online Investigation How-To Guides — [https://www.bellingcat.com/category/resources/how-tos/](https://www.bellingcat.com/category/resources/how-tos/)
- SunCalc Solar Shadow Tool — [https://www.suncalc.org/](https://www.suncalc.org/)
- Berkeley Protocol on Digital Open Source Investigations — [https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source](https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source)
