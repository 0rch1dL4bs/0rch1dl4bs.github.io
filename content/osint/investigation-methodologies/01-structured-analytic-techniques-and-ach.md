---
title: "Structured Analytic Techniques, ACH & Key Assumptions Check"
linkTitle: "01. SATs, ACH & Key Assumptions"
weight: 10
description: "Applying Structured Analytic Techniques (SATs) in OSINT & CTI: Analysis of Competing Hypotheses (ACH), Key Assumptions Check (KAC), cognitive bias mitigation, and rigorous epistemic separation."
category: "OSINT & CTI"
tags:
  - "osint"
  - "structured-analysis"
  - "ach"
  - "key-assumptions"
  - "critical-thinking"
---

## Learning Objectives

- Identify cognitive biases (confirmation bias, anchoring, availability heuristic, mirror-imaging) that corrupt OSINT and CTI conclusions.
- Build and score a complete **Analysis of Competing Hypotheses (ACH)** matrix focused on **disconfirming** evidence.
- Execute a **Key Assumptions Check (KAC)** and enforce strict separation between **verified facts**, **observations**, **assumptions**, **hypotheses**, and **analytical judgments**.

---

## 1. Why Structured Analytic Techniques (SATs) Matter

When an investigator forms a compelling theory early ("*This lookalike domain is clearly Group X!*"), the human brain automatically searches for confirming clues while rationalizing away contradictory data. **Structured Analytic Techniques** (pioneered by Richards Heuer and Randolph Pherson) counter intuitive errors by forcing analysts to make their evidence, assumptions, and competing explanations **explicit and peer-reviewable**.

### Five Distinct Epistemic Categories (Never Blur Them!)

1. **Verified Fact:** Independently confirmed, objective primary record (e.g., *"SHA-256 hash matches; CT log timestamp is `2026-11-28T14:02:11Z`"*).
2. **Observation:** Direct pattern noticed in collected data whose cause is not yet proven (e.g., *"Three domains registered within 15 minutes using the same registrar"*).
3. **Assumption:** An unverified premise accepted as likely true to move analysis forward—must be explicitly listed and stress-tested!
4. **Hypothesis:** A testable candidate explanation competing against plausible alternatives (including a **benign / null hypothesis**!).
5. **Analytical Judgment:** The final reasoned assessment weighing evidence across hypotheses, explicitly paired with a **confidence level** and **key uncertainties**.

---

## 2. Analysis of Competing Hypotheses (ACH)

**ACH** prevents confirmation bias by flipping intuitive reasoning upside down: instead of trying to *prove* your favorite hypothesis, you try to **disprove (refute)** every competing hypothesis using diagnostic evidence.

### Eight-Step ACH Workflow
1. **Brainstorm All Mutually Exclusive Hypotheses** ($H_1, H_2, H_3, \dots$) — always include a **benign explanation** (e.g., unauthorized internal shadow IT or benign brand-protection registration) and a **false-flag / third-party** hypothesis!
2. **List Significant Evidence & Arguments** ($E_1, E_2, \dots$), including notable *absences* of expected evidence, graded by Admiralty reliability/credibility.
3. **Build the Matrix:** Rows = Evidence ($E_i$), Columns = Hypotheses ($H_j$).
4. **Score Consistency Row-by-Row:** Mark each cell:
   - **`C`** (Consistent), **`CC`** (Strongly Consistent), **`N`** (Neutral / Non-diagnostic), **`I`** (Inconsistent), **`II`** (Strongly Inconsistent).
5. **Refine & Highlight Diagnostic Evidence:** Evidence scored `C` across *every* column has **zero diagnostic value**; focus scrutiny on rows that clearly differentiate hypotheses (`I` / `II` vs. `C`).
6. **Draw Tentative Conclusions:** The strongest surviving hypothesis is typically the one with the **fewest strong inconsistencies (`II`/`I`)**—not the most `C` marks!
7. **Analyze Sensitivity:** Ask: *"If my single strongest `II` evidence item turned out to be forged or misinterpreted, would the winning hypothesis flip?"*
8. **Define Milestones / Indicators to Watch:** List concrete future observations that would confirm or overturn the current judgment.

### Compact ACH Example Matrix (Fictional Lookalike Domain `helios-portal-auth[.]example`)

| Evidence / Observation | Grade | $H_1$: External Phishing Actor | $H_2$: Internal Shadow IT Test | $H_3$: Benign Domain Squatter / Parked |
| :--- | :---: | :---: | :---: | :---: |
| **$E_1$:** Registered via privacy-shielded offshore registrar never used by Helios IT | A1 | `C` | `I` | `C` |
| **$E_2$:** Hosts an exact clone of Helios SSO login HTML + credential POST endpoint | A1 | `CC` | `I` | `II` |
| **$E_3$:** IT & Procurement confirmed zero internal requests or vendor contracts for domain | B1 | `C` | `II` | `C` |
| **$E_4$:** IP `198.51.100.42` also appeared in public credential-harvesting feed last week | B2 | `CC` | `II` | `II` |
| **Inconsistency Count (`I` / `II`)** | — | **0** | **1 `I`, 2 `II`** | **2 `II`** |

*Analytical Judgment:* $H_2$ and $H_3$ are strongly refuted (`II` on cloned credential form + malicious hosting history); **$H_1$ survives with zero inconsistencies** (High Confidence).

---

## 3. Key Assumptions Check (KAC)

Every intelligence conclusion rests on hidden assumptions. A **Key Assumptions Check** systematically audits them before publishing:

1. **List every working assumption** underlying your conclusion (e.g., *"Assuming internal IT records of contractor domains are complete"* or *"Assuming the hosting IP is dedicated rather than shared NAT"*).
2. **Challenge each assumption:** Why do we believe it? Under what conditions could it be wrong?
3. **Classify Fragility & Impact:**
   - **Solid:** Backed by primary verification.
   - **Vulnerable / Unverified (High Impact):** If false, the entire conclusion collapses → immediately convert into a **Priority Intelligence Gap** or **Collection Requirement**!

---

## 4. Common Mistakes, Limitations & References

- **Common Mistake — Omitting the Benign Hypothesis:** Analysts who only compare *"APT Group A vs. APT Group B"* completely miss misconfigured internal IT or opportunistic commodity crime.
- **Common Mistake — Counting `C`s Instead of `I`s:** Confirming evidence is easy to accumulate for almost any plausible theory; **refuting evidence (`I`/`II`)** is what eliminates wrong hypotheses.
- **Limitation:** ACH does not automatically eliminate bad input data—garbage or circular evidence produces a misleading matrix. Always pair ACH with Admiralty source grading!
- **References:**
  - Heuer, R. J. (1999), *Psychology of Intelligence Analysis* (CIA Center for the Study of Intelligence, public PDF) — [https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis/](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis/)
  - U.S. Government *A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis* — [https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf)
  - Practice building an ACH matrix and KAC hands-on in [OSINT-LAB-05](/osint/labs/osint-lab-05-link-analysis-and-structured-investigation/).
