---
title: "OT-LAB-04: SCADA & HMI Architecture Security Assessment"
linkTitle: "OT-LAB-04: SCADA Assessment"
weight: 40
description: "Hands-on SCADA security workshop: audit a fictional supervisory control architecture, uncover remote-access, historian, AD-trust, and HMI hardening flaws, and map prioritized remediations using the 10-domain checklist."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "lab"
  - "scada"
  - "hmi"
  - "hardening"
  - "remote-access"
---

## 1. Lab Objectives

1. Audit a fictional SCADA/HMI deployment configuration to identify **six high-impact supervisory security gaps**.
2. Evaluate remote-access, Historian placement, Active Directory trust, and HMI kiosk exposure against [SCADA Hardening Checklists](/ot-ics/scada-hmi-security/scada-hardening/).
3. Produce a prioritized **SCADA Architecture Security Review** incorporating operational safety constraints and maintenance-window sequencing.

## 2. Prerequisites

- Read [SCADA Architecture](/ot-ics/scada-hmi-security/scada-architecture/), [Historian Security](/ot-ics/scada-hmi-security/historian-security/), [Secure Remote Access](/ot-ics/scada-hmi-security/remote-access-security/), and [SCADA Hardening Checklists](/ot-ics/scada-hmi-security/scada-hardening/).

## 3. Required Hardware and Software

- Standard workstation with `python3` and Markdown editor (100% synthetic configuration audit lab).

## 4. Architecture Diagram (Fictional Flawed Baseline Under Review)

```mermaid
flowchart LR
    VEND["External OEM Vendor"] -->|"Always-On Shared VPN (No MFA)"| SCADA["SCADA-01 (Windows Server)<br/>Joined to Corp AD · Local Admin HMI Auto-Login"]
    CORP["Corporate BI (Level 4)"] -->|"Direct SQL 1433/TCP"| HIST["HIST-01 (Level 3)<br/>Read/Write PLC Credentials"]
    SCADA <--> PLC["Level 1 PLCs (Modbus/502)"]
    HIST <--> PLC
```

## 5. Scenario and Background

You are assessing the fictional **Pacific Cold-Storage Ammonia Refrigeration Plant** SCADA environment shown above. Management asks for an automated configuration audit summary and a safe, phased remediation roadmap that will **never interrupt refrigeration compressor control**.

## 6. Step-by-Step Activities

1. Create `~/ot-labs/ot-lab-04/` and run the synthetic SCADA architecture compliance checker against `scada_audit_snapshot.json`.
2. Inspect every flagged Critical/High finding (`shared_vendor_vpn`, `corp_ad_trust`, `direct_it_sql_to_historian`, `historian_write_creds`, `hmi_admin_autologin`, `no_offline_backup`).
3. Map each finding to its corresponding domain in [SCADA Hardening Checklists](/ot-ics/scada-hmi-security/scada-hardening/) and classify which fixes can run **online safely** vs. which require a **scheduled plant turnaround**.

## 7. Commands and Configuration Examples

```bash
mkdir -p ~/ot-labs/ot-lab-04 && cd ~/ot-labs/ot-lab-04

cat << 'EOF' > scada_audit_snapshot.json
{
  "plant": "Pacific Cold-Storage (Fictional)",
  "corp_ad_forest_trust": true,
  "vendor_vpn_always_on_shared": true,
  "jump_host_in_idmz": false,
  "direct_l4_sql_to_l3_historian": true,
  "historian_plc_access": "read_write",
  "hmi_kiosk_mode": false,
  "hmi_runs_as_local_admin": true,
  "offline_immutable_backups_tested": false
}
EOF

python3 - << 'PY'
import json
cfg = json.load(open("scada_audit_snapshot.json"))
checks = [
    ("CRITICAL", "Decouple OT from Corporate AD", not cfg["corp_ad_forest_trust"], "Turnaround / Phased"),
    ("CRITICAL", "Replace Always-On Shared Vendor VPN with IDMZ MFA Jump Host", (not cfg["vendor_vpn_always_on_shared"]) and cfg["jump_host_in_idmz"], "Immediate (Parallel Cutover)"),
    ("HIGH",     "Eliminate Direct L4 SQL -> L3 Historian (Use L3.5 Mirror)", not cfg["direct_l4_sql_to_l3_historian"], "Staged Cutover"),
    ("HIGH",     "Restrict Historian PLC Collector to Read-Only", cfg["historian_plc_access"] == "read_only", "Maintenance Window"),
    ("HIGH",     "Enforce HMI Kiosk Mode & Non-Admin Runtime Account", cfg["hmi_kiosk_mode"] and not cfg["hmi_runs_as_local_admin"], "Staging -> Turnaround"),
    ("HIGH",     "Verify Offline 3-2-1-1 Immutable Backups", cfg["offline_immutable_backups_tested"], "Immediate (Non-Disruptive)"),
]
failed = 0
print(f"=== SCADA Hardening Audit: {cfg['plant']} ===")
for sev, title, ok, window in checks:
    status = "PASS" if ok else "FAIL"
    if not ok: failed += 1
    print(f"  [{status}] ({sev:8s}) {title} | Window: {window}")
print(f"\nTotal Failed Controls: {failed}/{len(checks)}")
PY
```

## 8. Expected Outputs

```text
=== SCADA Hardening Audit: Pacific Cold-Storage (Fictional) ===
  [FAIL] (CRITICAL) Decouple OT from Corporate AD | Window: Turnaround / Phased
  [FAIL] (CRITICAL) Replace Always-On Shared Vendor VPN with IDMZ MFA Jump Host | Window: Immediate (Parallel Cutover)
  [FAIL] (HIGH    ) Eliminate Direct L4 SQL -> L3 Historian (Use L3.5 Mirror) | Window: Staged Cutover
  [FAIL] (HIGH    ) Restrict Historian PLC Collector to Read-Only | Window: Maintenance Window
  [FAIL] (HIGH    ) Enforce HMI Kiosk Mode & Non-Admin Runtime Account | Window: Staging -> Turnaround
  [FAIL] (HIGH    ) Verify Offline 3-2-1-1 Immutable Backups | Window: Immediate (Non-Disruptive)

Total Failed Controls: 6/6
```

## 9. Analysis Questions

1. Which **two** failed controls above can be remediated **immediately with zero process downtime** (and why should offline backups always come first)?
2. Why is migrating off a shared Corporate AD trust classified under *"Turnaround / Phased"* rather than *"Immediate"*?
3. What single additional operational control should protect the Control Room whenever a remote vendor uses the new Level 3.5 Jump Host?

## 10. Validation Checklist

- [ ] All 6 failed controls identified and prioritized by consequence and operational feasibility.
- [ ] Zero-downtime controls (`3-2-1-1 offline backups`, parallel IDMZ Jump Host build) scheduled first.
- [ ] Every intrusive OS/AD/HMI change gated behind staging validation and scheduled plant outage.

## 11. Cleanup Procedure

```bash
rm -rf ~/ot-labs/ot-lab-04
```

## 12. Safety Warnings

- **Never cut off Corporate AD authentication, change SCADA service account passwords, or apply OS Group Policies onto live refrigeration/industrial SCADA servers without staged verification and rollback backups.**

## 13. References

- NIST SP 800-82 Rev. 3 (SCADA Hardening & Remote Access) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- CISA: Securing Remote Access in ICS — [https://www.cisa.gov/resources-tools/resources/ics-recommended-practices](https://www.cisa.gov/resources-tools/resources/ics-recommended-practices)
