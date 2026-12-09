---
title: "OT-LAB-05: OT Threat Modeling Workshop (MITRE ATT&CK for ICS & Cyber-PHA)"
linkTitle: "OT-LAB-05: Threat Modeling"
weight: 50
description: "Structured OT threat modeling workshop for a fictional municipal water treatment facility: map crown-jewel assets, trust boundaries, MITRE ATT&CK for ICS attack paths, safety impacts, and a prioritized risk register."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "lab"
  - "threat-modeling"
  - "mitre-attack-ics"
  - "iec-62443"
  - "tara"
---

## 1. Lab Objectives

1. Identify **crown-jewel physical processes** and their digital control/safety dependencies inside a fictional water facility.
2. Construct two end-to-end **MITRE ATT&CK for ICS** threat scenarios crossing documented trust boundaries.
3. Evaluate **physical safety vs. operational availability impact**, check whether independent non-digital / SIS safeguards hold, and produce a prioritized **OT Risk Register**.

## 2. Prerequisites

- Read [MITRE ATT&CK for ICS](/ot-ics/threat-modeling-standards/mitre-attack-ics/), [IEC 62443](/ot-ics/threat-modeling-standards/iec-62443/), [TARA](/ot-ics/threat-modeling-standards/tara/), and [OT Risk Assessment & Cyber-PHA](/ot-ics/threat-modeling-standards/ot-risk-assessment/).

## 3. Required Hardware and Software

- Workstation with `python3` and Markdown/spreadsheet editor (tabletop engineering workshop).

## 4. Architecture Diagram (Trust Boundaries & Attack Paths)

```mermaid
flowchart LR
    EXT["Threat Actor<br/>(External Remote Access)"] -->|"T0886 Remote Services"| EWS["Trust Boundary 1: EWS-01<br/>(Level 3)"]
    EWS -->|"T0843 Program Download /<br/>T0855 Unauthorized Cmd"| PLC["Trust Boundary 2: PLC-DOSE-02<br/>(Chlorine Dosing — Level 1)"]
    EWS -. "T0878 Alarm Suppression" .-> HMI["HMI-01 (Level 2)"]
    PLC -->|"Overdose Setpoint"| PROC["Physical Process:<br/>Drinking Water Chlorine Injection"]
    SIS["Trust Boundary 3: Independent SIS-TRIP-01<br/>+ Mechanical Max-Flow Orifice"] -->|"Hardwired High-Chlorine Shutoff"| PROC
```

## 5. Scenario and Background

You are facilitating a joint OT Cybersecurity + Process Safety **Cyber-PHA / Threat Modeling Workshop** for the fictional **Cascadia Municipal Water Treatment Plant**. The plant's top HAZOP hazard is **excessive chlorine dosing into treated municipal drinking water**. Your team must map attack paths to `PLC-DOSE-02` and `HMI-01`, score consequence and feasibility, verify independent safety barriers, and prioritize countermeasures.

## 6. Step-by-Step Activities

1. Review the crown-jewel hazard (`Chlorine Overdosing`) and its digital dependencies (`VPN/Jump Host → EWS-01 → PLC-DOSE-02` and `HMI-01`).
2. Map each attack step to exact **MITRE ATT&CK for ICS** technique IDs (`T0886`, `T0843`, `T0855`, `T0878`, `T0880`).
3. Run the Python risk-register calculator below to score **Unmitigated vs. Mitigated Risk** across two threat scenarios (Scenario A: Chlorine Dosing Manipulation; Scenario B: Ransomware on SCADA/HMI causing Loss of View).
4. Document the final prioritized remediation roadmap linking IEC 62443 controls and passive detections.

## 7. Commands and Configuration Examples

```bash
mkdir -p ~/ot-labs/ot-lab-05 && cd ~/ot-labs/ot-lab-05

cat << 'EOF' > risk_register.py
#!/usr/bin/env python3
"""Consequence-Driven OT Threat Model & Risk Register Scorer (1-5 scales)."""

SCENARIOS = [
    {
        "id": "TS-01",
        "title": "Unauthorized Chlorine Dosing Manipulation + HMI Alarm Suppression",
        "attack_chain": "T0886 -> T0843/T0855 + T0878 -> T0880 (Loss of Safety)",
        "safety_impact": 5,       # Public health / life-safety consequence
        "unmitigated_feasibility": 4,  # Shared VPN + Keyswitch left in REM
        "mitigations": "MFA IDMZ Jump Host + Keyswitch RUN + Isolated SIS + Mechanical Flow Limiter + Suricata FC06 Alert",
        "residual_feasibility": 1,
    },
    {
        "id": "TS-02",
        "title": "Ransomware Lateral Movement from IT Disrupting Level 2 SCADA/HMI",
        "attack_chain": "T1566 (Ent) -> T0886 -> T0881 (Service Stop) -> T0829 (Loss of View)",
        "safety_impact": 3,       # Operational outage; manual local control & SIS intact
        "unmitigated_feasibility": 4,  # Corp AD trust + direct IT->OT routing
        "mitigations": "Decouple OT AD + Level 3.5 IDMZ + Tested Offline 3-2-1-1 Backups + Island Mode Playbook",
        "residual_feasibility": 2,
    },
]

print("=== Cascadia Water Plant (Fictional) — OT Risk Register ===")
for s in SCENARIOS:
    raw_risk = s["safety_impact"] * s["unmitigated_feasibility"]
    res_risk = s["safety_impact"] * s["residual_feasibility"]
    print(f"\n[{s['id']}] {s['title']}")
    print(f"  ATT&CK for ICS:   {s['attack_chain']}")
    print(f"  Unmitigated Risk: {raw_risk:2d}/25 (Impact={s['safety_impact']} x Feasibility={s['unmitigated_feasibility']})")
    print(f"  Countermeasures:  {s['mitigations']}")
    print(f"  Residual Risk:    {res_risk:2d}/25 (Impact={s['safety_impact']} x ResidualFeasibility={s['residual_feasibility']})")
EOF

python3 risk_register.py
```

## 8. Expected Outputs

```text
=== Cascadia Water Plant (Fictional) — OT Risk Register ===

[TS-01] Unauthorized Chlorine Dosing Manipulation + HMI Alarm Suppression
  ATT&CK for ICS:   T0886 -> T0843/T0855 + T0878 -> T0880 (Loss of Safety)
  Unmitigated Risk: 20/25 (Impact=5 x Feasibility=4)
  Countermeasures:  MFA IDMZ Jump Host + Keyswitch RUN + Isolated SIS + Mechanical Flow Limiter + Suricata FC06 Alert
  Residual Risk:     5/25 (Impact=5 x ResidualFeasibility=1)

[TS-02] Ransomware Lateral Movement from IT Disrupting Level 2 SCADA/HMI
  ATT&CK for ICS:   T1566 (Ent) -> T0886 -> T0881 (Service Stop) -> T0829 (Loss of View)
  Unmitigated Risk: 12/25 (Impact=3 x Feasibility=4)
  Countermeasures:  Decouple OT AD + Level 3.5 IDMZ + Tested Offline 3-2-1-1 Backups + Island Mode Playbook
  Residual Risk:     6/25 (Impact=3 x ResidualFeasibility=2)
```

## 9. Analysis Questions

1. Notice that in `TS-01`, `safety_impact` stays `5` even after IT/network mitigations (until a **physical mechanical flow limiter** caps maximum chlorine injection physically!). Why is engineering out physical consequence stronger than relying purely on software detections?
2. Which single control in `TS-01` and `TS-02` breaks **both** attack paths simultaneously?
3. Why must plant process engineers participate directly in scoring `safety_impact`?

## 10. Validation Checklist

- [ ] Crown-jewel physical process (`Chlorine Dosing`) and digital trust boundaries mapped.
- [ ] All threat steps linked to exact MITRE ATT&CK for ICS technique IDs.
- [ ] Unmitigated vs. Residual Risk scores documented alongside concrete engineering, architectural, and passive monitoring controls.

## 11. Cleanup Procedure

```bash
rm -rf ~/ot-labs/ot-lab-05
```

## 12. Safety Warnings

- **Threat modeling is a tabletop/analytical engineering exercise.** Never attempt to "test" physical safety scenarios (such as chlorine overdosing or SIS trip suppression) on live operational facilities!

## 13. References

- MITRE ATT&CK for ICS — [https://attack.mitre.org/matrices/ics/](https://attack.mitre.org/matrices/ics/)
- INL Consequence-Driven Cyber-Informed Engineering (CCE) — [https://inl.gov/cce/](https://inl.gov/cce/)
- IEC 62443-3-2 Risk Assessment — [https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)
