---
title: "Platform-Specific Public Collection Guides"
linkTitle: "02. Platform Collection Guides"
weight: 20
description: "Dated, lawful public-source collection guides for GitHub, X (Twitter), LinkedIn, Telegram public channels, and Web Archives—documenting objectives, public data, verification, limitations, and legal boundaries."
category: "OSINT & CTI"
tags:
  - "osint"
  - "socmint"
  - "github"
  - "web-archives"
  - "collection-guides"
---

> **Verification Date:** `2026-12-09`
> **API & Platform Volatility Notice:** Social media and code-hosting platforms frequently modify search operators, guest viewing limits, authentication walls, and public API tiers without notice. Always verify current platform terms of service and endpoint availability before running collection workflows.

---

## 1. GitHub (Public Repositories & Developer Ecosystem)

- **Collection Objectives:** Identify exposed organizational secrets/domains (authorized defensive monitoring), analyze public security advisories/PoCs, and verify software supply-chain provenance.
- **Available Public Information:** Public user/org profiles, repositories, commit histories (author/committer timestamps & public email fields), issues, pull requests, releases, public SSH/GPG keys (`https://github.com/<user>.keys`, `<user>.gpg`), and gists.
- **Collection Methodology:**
  - Use GitHub Web Search or the official REST API (`https://api.github.com/users/<user>`, `/orgs/<org>/repos`) with rate-limited requests (respect `X-RateLimit-Remaining`).
  - For authorized organizational leak hunting, clone public org repos locally and scan with `gitleaks` or `trufflehog`.
- **Verification Techniques:** Inspect GPG-signed commit badges (`Verified`), confirm commit SHAs immutably, and cross-check maintainer handles against official project domains (`/.well-known/security.txt`).
- **Limitations:** Git commit `Author` email/name fields are **trivially spoofable** (`git config user.email` accepts any string without verification unless cryptographically GPG/SSH-signed!).
- **Legal & Ethical Considerations:** Never use discovered leaked credentials to access private systems; report accidental credential exposures responsibly through the owner's security contact.

---

## 2. X (Formerly Twitter)

- **Collection Objectives:** Monitor breaking cyber incident disclosures, public threat-intel IOC sharing, brand impersonation accounts, and public disinformation campaigns.
- **Available Public Information:** Public profiles (display name, `@handle`, join month/year, bio, pinned post), public posts, timestamps, media attachments, and public replies (subject to current platform guest-view limits).
- **Collection Methodology:**
  - Use official search operators where accessible (`from:<handle>`, `since:YYYY-MM-DD`, `until:YYYY-MM-DD`, `"exact phrase"`, `filter:links`) or official developer API tiers within documented rate limits.
  - Archive critical public posts immediately via web archives (`web.archive.org` / `archive.today`) and local full-page screenshots with UTC timestamps.
- **Verification Techniques:** Record the permanent numeric Tweet/Post ID (Snowflake ID embeds millisecond UTC creation time!) and User ID; verify official organization handles against links published on the organization's verified corporate domain.
- **Limitations (Verified 2026-12-09):** Unauthenticated guest browsing is heavily restricted compared to pre-2023 behavior; paid verification checkmarks do **not** guarantee identity authenticity; free API tiers are severely rate-limited.
- **Legal & Ethical Considerations:** Do not automate unauthorized scraping that violates platform Terms of Service or bypasses login walls; respect privacy boundaries of private citizens.

---

## 3. LinkedIn (Organizational & Corporate Footprinting)

- **Collection Objectives:** Map public corporate structure, technology stacks mentioned in public job postings (defensive attack-surface/supply-chain awareness), and verify official corporate executive announcements or brand impersonation.
- **Available Public Information:** Public company pages, public job descriptions (often naming specific firewalls, SIEMs, cloud platforms, or ERP software), official corporate blog posts, and publicly indexed search-engine snippets.
- **Collection Methodology:**
  - Prefer **passive search-engine queries** (`site:linkedin.com/company "<Org Name>"`, `site:linkedin.com/jobs "<Org Name>"`) rather than direct automated scraping.
  - Keep any manual viewing strictly compliant with platform rules and avoid using personal accounts that expose analyst identity via profile-view alerts.
- **Verification Techniques:** Cross-reference company announcements and subsidiaries against official corporate registries (SEC EDGAR, Companies House, OpenCorporates).
- **Limitations (Verified 2026-12-09):** LinkedIn enforces strict authentication walls and aggressive anti-automation defenses; self-reported profile claims are unverified and routinely exploited by fake recruiter/impersonation personas.
- **Legal & Ethical Considerations:** Never harvest employee contact lists for unauthorized phishing/social engineering; minimize personal data collection under GDPR/privacy laws.

---

## 4. Telegram (Public Channels & Broadcast Feeds)

- **Collection Objectives:** Monitor public cybersecurity advisories, hacktivist public claims, and brand-impersonation scam channels lawfully without engaging or infiltrating private groups.
- **Available Public Information:** Public broadcast channels accessible via web preview (`https://t.me/s/<channel_name>`), public message text, UTC timestamps, view counts, forwarded-from channel attributions, and public media.
- **Collection Methodology:**
  - Inspect public broadcast channels passively via `https://t.me/s/<channel_name>` in an isolated research browser/VM before ever considering client tools.
  - Record permanent message URLs (`https://t.me/<channel>/<msg_id>`), capture screenshots, and archive text with UTC timestamps.
- **Verification Techniques:** Corroborate threat claims against independent primary telemetry (e.g., actual domain/IP indicators or official victim statements)—public Telegram channels have a very high rate of recycled old leaks ("re-packaging") and fabricated claims (`D4`–`F6` on the Admiralty scale until independently confirmed!).
- **Limitations (Verified 2026-12-09):** Private/invite-only groups are not public web previews; channel admins can silently edit or delete messages after posting; forwarded headers can be stripped.
- **Legal & Ethical Considerations:** Never download or redistribute illicit stolen databases, CSAM, or malware binaries from public channels outside an authorized, isolated legal/SOC workflow; never interact with threat actors directly without explicit legal/management authorization.

---

## 5. Web Archives (Wayback Machine & Archive Snapshots)

- **Collection Objectives:** Recover historical versions of websites, deleted disclosures, historical DNS/contact details, and prove what a public webpage displayed on a specific historical date.
- **Available Public Information:** Historical HTML snapshots, HTTP status codes, MIME types, capture timestamps, and CDX index listings (`https://web.archive.org/cdx/search/cdx?url=example.com/*&output=json`).
- **Collection Methodology:**
  - Query the Wayback CDX API with polite rate limits (`1–2 req/sec`) and filter by `statuscode=200` and `collapse=digest` to deduplicate unchanged captures.
  - Save new immutable snapshots of volatile public evidence (preserving URL + archive permalink + local SHA-256 hash).
- **Verification Techniques:** Compare snapshot timestamps against Certificate Transparency logs and DNS records to verify chronological consistency.
- **Limitations (Verified 2026-12-09):** Sites using strict `robots.txt` exclusions, JavaScript-heavy SPAs, or aggressive bot-challenge interstitials often fail to render completely in web archives; archive services experience intermittent downtime or rate limits.
- **Legal & Ethical Considerations:** Archiving a URL submits that URL to a third-party public log—**never submit internal, confidential, or token-bearing URLs** (such as password-reset links or private presigned URLs) to public archive services!

---

## References

- GitHub REST API Documentation — [https://docs.github.com/en/rest](https://docs.github.com/en/rest)
- Internet Archive Wayback Machine CDX Server API — [https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server)
- OpenCorporates Public Corporate Registry — [https://opencorporates.com/](https://opencorporates.com/)
- Practice lawful SOCMINT correlation in [OSINT-LAB-03: SOCMINT Investigation](/osint/labs/osint-lab-03-socmint-investigation/).
