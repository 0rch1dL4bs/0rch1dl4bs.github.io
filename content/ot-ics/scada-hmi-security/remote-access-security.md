---
title: "Secure OT Remote Access Architecture (VPN, Jump Hosts & Vendors)"
linkTitle: "04. Secure Remote Access"
weight: 40
description: "Reference architecture for secure remote access into industrial environments: eliminating direct vendor VPNs, enforcing MFA + Level 3.5 Jump Host/Bastion session recording, and time-bound vendor approval workflows."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "remote-access"
  - "jump-host"
  - "vpn"
  - "mfa"
  - "vendor-risk"
---

## Learning Objectives

- Explain why **uncontrolled remote access** (direct RDP/VNC, shared vendor VPNs, rogue cellular modems) is one of the top initial-access vectors in industrial cyber incidents.
- Design a **Level 3.5 IDMZ Jump Host / Bastion Reference Architecture** enforcing MFA, zero direct routing, full video/keystroke session recording, and plant-operator kill-switch control.
- Implement a **time-bound vendor remote access approval workflow**.

---

## 1. Why Industrial Remote Access Requires Strict Governance

Remote access is often operationally unavoidable—specialized OEM engineers may be thousands of kilometers away when a turbine or filtration PLC faults at 02:00 AM. However, poorly secured remote access (historically exemplified by shared TeamViewer/VNC credentials, flat VPNs routing straight to Level 1 PLCs, or compromised vendor accounts) collapses every physical and logical perimeter control instantly.

### Key Vendor Remote Access Risks
- **Shared Generic Accounts (`vendor_support`):** Zero individual accountability and passwords rarely rotated after vendor staff leave.
- **Always-On Persistent Tunnels:** Vendor VPNs left permanently enabled 24/7 allow compromised third-party integrator laptops to pivot straight into plant networks at any time.
- **Unmonitored File Transfers & Dual-Homed Modems:** Copying unverified files directly onto Engineering Workstations or bypassing corporate firewalls via panel-mounted 4G/5G routers.

---

## 2. Recommended Secure Remote Access Reference Architecture

```mermaid
flowchart LR
    EXT["Authorized Engineer / OEM Vendor<br/>(Outside Plant)"] -->|"1. TLS/IPsec VPN + Hardware/App MFA"| FW1["IT/IDMZ Firewall"]
    FW1 -->|"2. Only When Ticket Approved"| JH["Level 3.5 IDMZ Bastion / Jump Host<br/>Named Individual Account · Full Session Video Recording<br/>No Clipboard/Drive Mount by Default"]
    OPS["Control Room Operator<br/>Manual Approval & Live Kill-Switch"] -. "Authorizes & Monitors Session" .-> JH
    JH -->|"3. Scoped RDP/SSH/HTTPS to Single Approved Target"| FW2["IDMZ/OT Core Firewall"]
    FW2 -->|"4. Strictly Approved Host Only"| TGT["Approved Level 3 EWS / Diagnostic Server<br/>(Never Direct to Level 1 PLCs or SIS!)"]
```

### Mandatory Engineering Controls
1. **Zero Direct Routing (Protocol Break):** Remote users **never** receive an IP route directly into Level 1, 2, or 3 subnets. Every remote session terminates strictly at the **Level 3.5 Jump Host / Privileged Access Management (PAM) Bastion**.
2. **Phishing-Resistant MFA & Named Individual Accounts:** Every internal engineer and external vendor receives an individual named account authenticated via strong MFA (FIDO2/TOTP) — zero shared passwords!
3. **Just-in-Time (JIT) Time-Bound Access + Control Room Approval:** Remote accounts and firewall conduits remain **disabled by default**. Access is enabled only against an approved maintenance ticket, with explicit Control Room verbal/portal authorization and automatic session expiry (e.g., 2–4 hours).
4. **Full Session Recording & File-Transfer Staging:** Record full video/command logs of every jump-host session (stored outside the jump host for tamper resistance) and disable direct RDP clipboard/drive mapping—forcing any firmware/patch files through a malware-scanned DMZ staging dropbox.
5. **Absolute Prohibition on SIS Remote Access:** Never allow remote network access to Safety Instrumented Systems (SIS).

---

## 3. Operational Safety Consideration & References

- **Operational Safety:** Ensure the Control Room retains an immediate, well-practiced **manual disconnect ("kill switch")** procedure—and verify that disconnecting an active remote vendor session cannot leave a valve or drive stuck in an unsafe manual override state (require a local plant engineer on the phone/console watching physical process parameters throughout every remote vendor intervention!).
- **References:**
  - CISA: *Securing Remote Access in Industrial Control Systems* — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
  - NIST SP 800-82 Rev. 3 (Section 5.4: Remote Access Security) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
  - Practice auditing remote access flaws in [OT-LAB-04: SCADA/HMI Security Assessment](/ot-ics/labs/ot-lab-04-scada-hardening/).
