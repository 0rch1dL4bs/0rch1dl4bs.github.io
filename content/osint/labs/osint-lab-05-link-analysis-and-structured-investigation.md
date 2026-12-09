---
title: "OSINT-LAB-05: Link Analysis, ACH Matrix & Structured Investigation"
linkTitle: "OSINT-LAB-05: Link Analysis & ACH"
weight: 50
description: "Workshop-oriented analytical lab: extract entities, build a UTC timeline, score an Analysis of Competing Hypotheses (ACH) matrix programmatically, conduct a Key Assumptions Check, and draft a BLUF report."
category: "OSINT & CTI"
tags:
  - "osint"
  - "lab"
  - "ach"
  - "link-analysis"
  - "key-assumptions"
  - "reporting"
---

## 1. Lab Objectives

1. Identify typed entities and labeled, time-bounded relationships from multi-source evidence.
2. Construct a UTC-normalized timeline revealing operational staging sequence.
3. Score a complete **Analysis of Competing Hypotheses (ACH)** matrix focused on **inconsistency counts** (`I` / `II`) and perform a **Key Assumptions Check (KAC)** sensitivity review.
4. Draft a concise **Bottom-Line Up Front (BLUF)** intelligence judgment clearly separating facts, assumptions, hypotheses, and confidence.

## 2. Required Knowledge

- [01. Structured Analytic Techniques, ACH & Key Assumptions Check](/osint/investigation-methodologies/01-structured-analytic-techniques-and-ach/)
- [02. Link Analysis, Timelines & Intelligence Report Writing](/osint/investigation-methodologies/02-link-analysis-timelines-and-reporting/)

## 3. Environment and Prerequisites

- Debian/Ubuntu/Kali Linux with Python 3.10+ and any Markdown viewer.
- 100% synthetic analytical workshop (zero external queries).

## 4. Scenario and Background

Building on the synthetic `helios-login[.]example` and `meridian-sso[.]example` evidence pack from [Case Study 01](/osint/investigation-methodologies/03-investigation-case-studies/), senior management asks why your team ruled out an accidental internal QA deployment or benign typosquatting. You will formalize your entity graph, UTC timeline, ACH scoring script, and Key Assumptions Check so your reasoning withstands executive and legal scrutiny.

## 5. Step-by-Step Activities

1. Review the four core UTC evidence events (`E1`–`E4`) and verify chronological causality.
2. Run the Python ACH scoring helper below to compute exact inconsistency weights across $H_1$ (External Phishing Cluster), $H_2$ (Internal Shadow IT), and $H_3$ (Benign Domain Parking).
3. Perform a **sensitivity test**: temporarily remove `E2` (archived credential form) from the matrix and observe how the surviving hypothesis ranking changes—identifying which evidence carries the highest diagnostic weight!
4. Complete the **Key Assumptions Check** table listing at least 3 working assumptions and what single new fact would overturn your judgment.

## 6. Commands or Scripts

```bash
mkdir -p ~/osint-labs/lab-05-ach && cd ~/osint-labs/lab-05-ach

cat << 'EOF' > ach_scorer.py
#!/usr/bin/env python3
"""Minimal ACH Inconsistency Scorer (I = -1, II = -2; lower inconsistency wins)."""

HYPOTHESES = {
    "H1": "External multi-brand credential-harvesting actor",
    "H2": "Unannounced internal Helios shadow IT / QA test",
    "H3": "Benign domain parker / speculative typosquatter",
}

# Evidence rows: (id, utc_time, grade, description, scores_by_hypothesis)
EVIDENCE = [
    ("E1", "2026-11-28T14:02:11Z", "A1", "Shared Let's Encrypt SAN cert covers helios-login[.]example + meridian-sso[.]example",
     {"H1": "CC", "H2": "II", "H3": "C"}),
    ("E2", "2026-11-29T08:15:00Z", "B2", "Archived page clones Helios SSO login form posting to /sso/session_capture",
     {"H1": "CC", "H2": "I",  "H3": "II"}),
    ("E3", "2026-11-29T10:00:00Z", "B1", "Helios IT & Procurement confirm zero internal or vendor registrations",
     {"H1": "C",  "H2": "II", "H3": "C"}),
    ("E4", "2026-11-24T00:00:00Z", "B2", "Dedicated VPS 198[.]51[.]100[.]42 flagged for reverse-proxy phishing",
     {"H1": "CC", "H2": "II", "H3": "II"}),
]

PENALTY = {"II": 2, "I": 1, "N": 0, "C": 0, "CC": 0}

print("=== Chronological Evidence Timeline (UTC) ===")
for eid, ts, grade, desc, _ in sorted(EVIDENCE, key=lambda x: x[1]):
    print(f"  {ts} | {eid} [{grade}] | {desc}")

print("\n=== ACH Inconsistency Summary (Fewest Inconsistencies Survives) ===")
for h_id, h_desc in HYPOTHESES.items():
    score = sum(PENALTY[row[4][h_id]] for row in EVIDENCE)
    inconsistencies = [f"{row[0]}:{row[4][h_id]}" for row in EVIDENCE if row[4][h_id] in ("I", "II")]
    print(f"  {h_id} (penalty={score}): {h_desc} | Refuted by: {inconsistencies or ['None']}")
EOF

python3 ach_scorer.py
```

## 7. Expected Output

Running `ach_scorer.py` prints the chronologically sorted UTC timeline (`2026-11-24` → `2026-11-28` → `2026-11-29`) and the ACH inconsistency table:
- **`H1` (`penalty=0`, Refuted by: `['None']`)** survives cleanly as the strongest hypothesis.
- **`H2` (`penalty=7`, Refuted by: `['E1:II', 'E2:I', 'E3:II', 'E4:II']`)** is decisively refuted.
- **`H3` (`penalty=4`, Refuted by: `['E2:II', 'E4:II']`)** is decisively refuted.

## 8. Analysis Questions

1. Suppose you also added an evidence row `E5: Domain uses HTTPS via Let's Encrypt` scored `C` for `H1`, `C` for `H2`, and `C` for `H3`. Why does `E5` have **zero diagnostic value** in ACH?
2. During sensitivity testing, if `E3` (IT confirmation) turned out to be incomplete because a regional branch used a corporate credit card outside procurement, would `H2` become viable—or do `E1` and `E4` still refute `H2`? Explain why.
3. Write a 3-sentence **BLUF** judgment summarizing your ACH result, confidence level, and key remaining intelligence gap.

## 9. Validation Checklist

- [ ] At least three mutually exclusive hypotheses tested, including a benign null hypothesis (`H2` / `H3`).
- [ ] All evidence timestamps sorted in UTC (`YYYY-MM-DDTHH:MM:SSZ`) with Admiralty grades attached.
- [ ] Hypothesis ranking driven by **disconfirming (`I` / `II`)** evidence rather than confirming counts.
- [ ] Key Assumptions Check documents at least one trigger indicator that would force re-evaluation.

## 10. Cleanup Instructions

```bash
rm -rf ~/osint-labs/lab-05-ach
```

## 11. References

- Heuer, R. J. (1999), *Psychology of Intelligence Analysis* — [https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis/](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis/)
- U.S. Gov *Tradecraft Primer: Structured Analytic Techniques* — [https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf)
- ODNI ICD 203 Analytic Standards — [https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf](https://www.dni.gov/files/documents/ICD/ICD_203_Analytic_Standards.pdf)
