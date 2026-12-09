---
title: "SCADA & OT Hardening Checklists (10 Operational Domains)"
linkTitle: "05. SCADA Hardening Checklists"
weight: 50
description: "Practical 10-domain SCADA/HMI/Historian/EWS hardening checklists detailing security objective, verification item, risk addressed, verification procedure, expected secure state, and operational safety considerations."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "scada"
  - "hardening"
  - "checklist"
  - "hmi"
---

## Overview

Hardening industrial systems requires balancing security improvement against **engineering determinism and process continuity**. Never apply a hardening item to a live production SCADA, HMI, or EWS host without first completing an engineering risk assessment, staging validation, and golden backup verification.

Every domain below documents: **Security Objective · Configuration/Verification Item · Risk Addressed · Verification Procedure · Expected Secure State · Operational Considerations**.

---

## 1. SCADA Servers
- **Security Objective:** Minimize attack surface on redundant Level 2/3 supervisory servers.
- **Verification Item:** Disable unused OS services (SMBv1, Print Spooler, LLMNR/NetBIOS, WinRM if unused), remove browsers/Office suites, and enforce application allowlisting.
- **Risk Addressed:** Ransomware lateral movement and unauthorized binary execution (`T0853`).
- **Verification Procedure:** Review `Get-Service` / `ss -tulpn`, installed software list, and allowlisting policy logs in audit mode.
- **Expected Secure State:** Only vendor-validated SCADA runtime services and approved management agents execute; zero internet browsers installed.
- **Operational Considerations:** Always run application allowlisting in **Audit Mode** across full shift/maintenance cycles before enforcement so vendor helper scripts are never accidentally blocked.

## 2. HMI Workstations
- **Security Objective:** Prevent operators or walk-up adversaries from escaping the HMI visualization shell into the underlying OS.
- **Verification Item:** Configure OS kiosk/shell replacement, disable `Ctrl+Alt+Del` Task Manager / USB mass storage, and require individual named login for setpoint/engineering actions.
- **Risk Addressed:** Unauthorized local command execution, USB malware ingress, and unattributed setpoint tampering.
- **Verification Procedure:** Test physical keyboard escape sequences (`Win+R`, `Alt+Tab`, `Ctrl+Shift+Esc`) and insert a test blank USB stick during a staging check.
- **Expected Secure State:** Console remains locked inside HMI runtime; unauthorized USB storage blocked; operator actions logged individually.
- **Operational Considerations:** Ensure emergency process-stop views remain instantaneously accessible without multi-step re-authentication delays during plant upsets!

## 3. Historian Systems
- **Security Objective:** Prevent Enterprise IT compromise from pivoting into Level 3 OT via Historian queries.
- **Verification Item:** Deploy read-only Level 3.5 IDMZ Historian mirror pushed outbound from Level 3 (or via data diode); enforce read-only PLC collection credentials.
- **Risk Addressed:** Direct IT→OT lateral movement and unauthorized writes back to controllers.
- **Verification Procedure:** Inspect firewall rulebase between L4↔L3.5 and L3.5↔L3; verify zero inbound L4→L3 rules exist and test collector write rejection in lab.
- **Expected Secure State:** Zero direct IT-to-L3 Historian connections; local store-and-forward buffer active.
- **Operational Considerations:** Size Level 3 store-and-forward disk buffer for ≥72 hours of "island mode" disconnection from corporate IT.

## 4. Engineering Workstations (EWS)
- **Security Objective:** Protect the highest-privilege system capable of modifying PLC/RTU logic.
- **Verification Item:** Isolate EWS on dedicated Level 3 admin VLAN, enforce MFA/smartcard login, encrypt stored PLC project archives, lock USB ports (use scanned transfer kiosk), and prohibit internet/email access.
- **Risk Addressed:** Unauthorized PLC logic modification (`T0843` Program Download) and project theft.
- **Verification Procedure:** Verify network routing (zero default internet route), audit local admin accounts, and confirm golden project SHA-256 vault sync.
- **Expected Secure State:** Dedicated hardened EWS reachable only via approved maintenance procedures; zero corporate email/web access.
- **Operational Considerations:** Keep an offline recovery image of the exact vendor IDE version (`TIA Portal` / `Studio 5000` + license dongle backup) to guarantee fast rebuild if hardware fails.

## 5. Remote Access Infrastructure
- **Security Objective:** Eliminate uncontrolled third-party and direct VPN/RDP paths into OT.
- **Verification Item:** Terminate all remote VPN+MFA sessions on a Level 3.5 Jump Host with JIT ticket activation, Control Room approval, full session recording, and disabled clipboard/drive redirection; remove all rogue cellular modems.
- **Risk Addressed:** Credential-stuffing/vendor breach pivot into SCADA/PLCs (`T0886`).
- **Verification Procedure:** Attempt unapproved login and verify rejection; confirm session video archive writes off-host; audit control cabinets physically for undocumented modems.
- **Expected Secure State:** All remote access disabled by default until ticketed; 100% session recording; zero direct L4→L1/2/3 routes.
- **Operational Considerations:** Maintain documented emergency break-glass procedure for 24/7 plant support with automatic post-use credential rotation and audit review.

## 6. Firewall & Network Segmentation
- **Security Objective:** Enforce IEC 62443 Zone & Conduit isolation between IT, IDMZ, Site OT, Process Cells, and SIS.
- **Verification Item:** Default-deny (`deny any any log`) inter-zone policies; explicit IP + port + industrial protocol allowlists; separate OT management plane for firewall admin.
- **Risk Addressed:** Worm propagation and unauthorized cross-zone controller access.
- **Verification Procedure:** Export firewall rulebases and audit for `any` sources/destinations, disabled logging, or direct L4↔L1/2/3 bypass rules.
- **Expected Secure State:** Zero IT→OT bypass rules; all denied traffic logged to OT SIEM; SIS physically isolated.
- **Operational Considerations:** Validate HA firewall failover times against PLC communication watchdogs before enabling inline enforcement.

## 7. Account & Access Management
- **Security Objective:** Eliminate shared/default credentials and decouple OT identity from Enterprise Active Directory.
- **Verification Item:** Run an independent OT Active Directory (no forest trust to Corporate AD); enforce unique named accounts per engineer/operator; change every factory default PLC/HMI/switch credential; apply least privilege.
- **Risk Addressed:** Corporate AD credential compromise cascading into OT takeover.
- **Verification Procedure:** Inspect AD trust relationships (`nltest /domain_trusts`), check for dormant/shared admin accounts, and audit controller/switch default password checklist.
- **Expected Secure State:** Zero AD trust to IT; zero default vendor passwords; quarterly access recertification completed.
- **Operational Considerations:** Coordinate password changes on service accounts carefully so SCADA↔Historian or OPC UA interfaces do not lose authentication mid-production.

## 8. Backup & Recovery
- **Security Objective:** Guarantee rapid, verified restoration of SCADA, HMIs, switches, and PLCs after cyber or hardware failure.
- **Verification Item:** Maintain 3-2-1-1 backups (including strictly offline/immutable copies) covering OS images, SCADA configs, firewall rules, and golden PLC logic with SHA-256 manifests.
- **Risk Addressed:** Prolonged plant downtime or permanent loss of proprietary control logic after ransomware.
- **Verification Procedure:** Verify offline backup timestamps/hashes monthly and run annual bare-metal/VM restore drill on non-production hardware.
- **Expected Secure State:** Verified restorable backups within agreed RTO/RPO; zero online write path from production AD to offline backup vault.
- **Operational Considerations:** Always capture a fresh golden backup immediately before and after every MoC change.

## 9. Logging & Monitoring
- **Security Objective:** Establish continuous passive visibility across OT networks and supervisory hosts.
- **Verification Item:** Mirror cell/core switch traffic via read-only TAP/SPAN to passive Zeek/Suricata sensors; forward Windows Security/Sysmon, firewall, jump-host, and PLC/OPC UA audit logs to an OT SIEM with synchronized local NTP (`UTC`).
- **Risk Addressed:** Undetected lateral movement, rogue assets, and unauthorized controller writes.
- **Verification Procedure:** Verify time sync (`w32tm` / `chronyc`), confirm active Zeek/Suricata protocol logs, and test alert pipeline using a safe synthetic test event in staging.
- **Expected Secure State:** Full passive L1–L3.5 visibility, synchronized UTC logs, ≥90 days retention, zero active scanners on OT subnets.
- **Operational Considerations:** Rate-limit syslog forwarding on legacy switches/PLCs so logging never degrades control-plane CPU.

## 10. Patch & Vulnerability Management
- **Security Objective:** Reduce exploitable vulnerabilities systematically without destabilizing validated industrial systems.
- **Verification Item:** Match CISA ICS Advisories passively against the [OT Asset Inventory](/ot-ics/ot-ics-fundamentals/asset-inventory/); stage and test vendor-approved OS/application patches on an isolated testbench via Level 3.5 WSUS/patch relay; apply during planned turnarounds or document compensating firewall/allowlist controls.
- **Risk Addressed:** Exploitation of known CVEs on SCADA/HMI/EWS/network appliances.
- **Verification Procedure:** Review vulnerability register, vendor compatibility approvals, compensating-control exceptions, and post-turnaround patch status.
- **Expected Secure State:** Every critical CVE either patched during approved outage or mitigated with documented, verified compensating controls.
- **Operational Considerations:** Never deploy unvalidated Microsoft/Linux patches onto vendor-certified SCADA/DCS hosts without checking the OEM's official Patch Compatibility Matrix!

---

## References

- NIST SP 800-82 Rev. 3 (*Guide to OT Security*, Appendix F: OT Overlays) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA ICS Recommended Practices & Hardening Guides — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
- Apply this checklist hands-on in [OT-LAB-04: SCADA/HMI Security Assessment](/ot-ics/labs/ot-lab-04-scada-hardening/).
