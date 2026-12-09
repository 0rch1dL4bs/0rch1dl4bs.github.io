---
title: "SOCMINT (Social Media Intelligence)"
linkTitle: "03. SOCMINT"
weight: 30
description: "Lawful public social media intelligence: profile analysis, username correlation, geolocation reasoning, temporal analysis, relationship mapping, platform-specific collection guides, and confidence calibration."
category: "OSINT & CTI"
tags:
  - "osint"
  - "socmint"
  - "geolocation"
  - "temporal-analysis"
  - "social-media"
---

## Overview

**Social Media Intelligence (SOCMINT)** examines publicly published content, metadata, timelines, and relational patterns across social platforms, developer hubs, and public messaging channels to verify events, detect impersonation/fraud, map disinformation networks, or correlate public threat-actor personas.

Because social platforms involve human privacy, rapidly shifting APIs, and rampant impersonation/misinformation, lawful SOCMINT demands strict **privacy boundaries**, **source preservation**, and explicit separation between **verified facts** and **analytical assumptions**.

> **Strict Ethical Boundary:** OrchidLabs SOCMINT materials cover **public, lawful analysis only**. We strictly prohibit account compromise, credential theft, unauthorized scraping behind authentication walls, stalking, harassment, or doxxing of private individuals.

---

## Learning Objectives

By completing Study Area 03, you will be able to:

1. Analyze public profiles systematically and correlate usernames/handles across platforms without falling into false-positive name collisions.
2. Perform **temporal analysis** (posting-activity heatmaps, UTC timestamp reconciliation) and **geolocation reasoning** (landmarks, signage, sun/shadow consistency, open satellite imagery) strictly from verifiable clues.
3. Construct **social relationship graphs**, preserve volatile posts with cryptographic timestamps, and assign calibrated confidence levels.
4. Apply dated **platform-specific public collection guides** while respecting terms of service, API limits, and legal/privacy frameworks.

---

## Prerequisites

- Completion of [01. OSINT Fundamentals](/osint/osint-fundamentals/).

---

## Curriculum Modules & Lab

| Weight | Module | Focus | Type |
| :--- | :--- | :--- | :--- |
| **01** | [Profile Analysis, Correlation, Temporal & Geolocation Reasoning](/osint/socmint/01-profile-correlation-temporal-and-geolocation/) | Public profile triage, username correlation caveats, temporal/timezone analysis, geolocation verification, network mapping, evidence preservation | Tutorial |
| **02** | [Platform-Specific Public Collection Guides](/osint/socmint/02-platform-collection-guides/) | Structured lawful collection guides for GitHub, X/Twitter, LinkedIn, Telegram, and Web Archives (verified 2026-12-09) | Learning Material |
| **Lab** | [OSINT-LAB-03: SOCMINT Investigation](/osint/labs/osint-lab-03-socmint-investigation/) | Investigate fictional synthetic profiles to perform handle correlation, temporal analysis, clue-based geolocation, relationship mapping, and confidence grading | Hands-On Lab |
