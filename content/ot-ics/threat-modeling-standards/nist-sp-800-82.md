---
title: "NIST SP 800-82 Rev. 3 (Guide to OT Security)"
linkTitle: "03. NIST SP 800-82 Rev. 3"
weight: 30
description: "Structured guide to NIST SP 800-82 Revision 3 (September 2023): purpose, scope, OT control overlays on SP 800-53 Rev. 5, architecture guidance, limitations, and practical assessment workflow."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "nist-800-82"
  - "standards"
  - "risk-management"
---

## 1. Purpose

**NIST Special Publication 800-82 Revision 3** (*Guide to Operational Technology (OT) Security*, published **September 2023**, superseding Rev. 2 from 2015) is the premier freely available, authoritative reference explaining how to secure OT systems while preserving **safety, reliability, and real-time operational performance**.

*(Normative Status: Voluntary federal/industry guidance—implementation recommendations rather than a legally binding mandate unless adopted by sector regulators or contracts.)*

## 2. Scope

Broadened in Revision 3 from "ICS" to all **Operational Technology (OT)**: SCADA, DCS, PLCs/RTUs, Building Automation Systems (BAS/BACnet), Physical Access Control Systems (PACS), IIoT, and Safety Instrumented Systems (SIS).

## 3. Main Concepts

- **OT-Specific Risk Management:** Integrates OT security into the **NIST Risk Management Framework (RMF)** and **NIST Cybersecurity Framework (CSF)** while accounting for physical safety, environmental, and kinetic impacts.
- **Defense-in-Depth Architecture:** Detailed reference guidance on dual-firewall DMZs, Historian placement, unidirectional gateways, remote access jump hosts, and wireless/IIoT boundaries.
- **OT Control Overlays (Appendix F):** Tailors **NIST SP 800-53 Revision 5** security controls specifically for Low-, Moderate-, and High-Impact OT systems—explicitly noting where standard IT controls (like automated patching, password lockouts on emergency HMI consoles, or full-disk encryption on legacy PLCs) must be **modified or replaced with compensating controls** to protect safety and availability!

## 4. Practical Application

Security engineers use SP 800-82 Rev. 3 to justify OT-appropriate exceptions during IT security audits (citing exact Appendix F OT tailoring guidance!), design Level 3.5 DMZs, and structure cross-functional IT/OT governance charters.

## 5. Limitations

- Provides rich technical guidance and control overlays, but does not offer third-party device/vendor product certification (unlike IEC 62443-4-1/4-2).

## 6. Example Assessment Workflow

1. Categorize OT system impact level (Low/Moderate/High) incorporating physical safety and environmental consequences.
2. Select baseline **NIST SP 800-53 Rev. 5** controls and apply **SP 800-82 Rev. 3 Appendix F OT Overlays**.
3. Tailor out unsafe IT actions (e.g., replace active scanning with passive monitoring; replace instant operator lockout with physical control-room access + audit logging).
4. Assess gaps across architecture, remote access, backups, and monitoring; track remediation in a POA&M (Plan of Action and Milestones).

## References

- NIST SP 800-82 Rev. 3 (*Guide to Operational Technology (OT) Security*, Sept 2023) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- NIST SP 800-53 Rev. 5 Security Controls — [https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- Verification date: `2026-12-09`.
