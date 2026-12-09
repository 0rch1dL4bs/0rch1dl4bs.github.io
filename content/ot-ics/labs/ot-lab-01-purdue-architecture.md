---
title: "OT-LAB-01: Purdue Model & Segmented OT Network Architecture"
linkTitle: "OT-LAB-01: Purdue Architecture"
weight: 10
description: "Hands-on OT architecture workshop: audit an insecure flat fictional plant network, classify assets by Purdue Level, define IEC 62443 zones and conduits, and design a segmented Level 3.5 IDMZ reference architecture."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "lab"
  - "purdue-model"
  - "iec-62443"
  - "segmentation"
---

## 1. Lab Objectives

1. Classify every device in a fictional industrial facility by **Purdue Level (0–5)**, operational criticality, and safety impact.
2. Identify critical architectural flaws in a legacy flat IT/OT network.
3. Partition the facility into **IEC 62443 Zones and Conduits** with a **Level 3.5 Industrial DMZ (IDMZ)** and physically isolated **Safety Zone (SIS)**.
4. Produce a structured **OT Asset Inventory CSV** and segmented reference architecture diagram.

## 2. Prerequisites

- Read [Purdue Model](/ot-ics/ot-ics-fundamentals/purdue-model/), [OT Asset Inventory](/ot-ics/ot-ics-fundamentals/asset-inventory/), and [Zones & Conduits](/ot-ics/ot-ics-fundamentals/zones-and-conduits/).

## 3. Required Hardware and Software

- Standard workstation (Linux/macOS/Windows) with any Markdown/Mermaid editor and shell (`python3` optional for CSV verification).
- **No physical PLC or live plant network required** (100% architecture & design lab).

## 4. Architecture Diagram (Target Segmented Design)

```mermaid
flowchart TB
    IT["Level 4/5: Corporate IT (10.10.0.0/16)<br/>ERP · Email · Corporate AD"]
    FW1["Perimeter IT/IDMZ Firewall (Default Deny)"]
    subgraph IDMZ["Level 3.5: Industrial DMZ (10.20.35.0/24)"]
        JH["MFA Jump Host (10.20.35.10)"]
        HM["DMZ Historian Mirror (10.20.35.20)"]
    end
    FW2["OT Core Firewall (Zero Direct IT->OT)"]
    subgraph L3["Level 3: Site Operations (10.20.30.0/24)"]
        HO["Primary Historian (10.20.30.20)"]
        EWS["Engineering Workstation (10.20.30.50)"]
        MON["Passive Sensor (TAP Mirror)"]
    end
    FW3["Cell Firewall (Modbus/OPC UA Allowlist)"]
    subgraph CELL["Level 1–2: Filtration Cell (10.20.10.0/24 & 10.20.20.0/24)"]
        HMI["Area HMI (10.20.20.10)"]
        PLC["Filtration PLC-01 (10.20.10.11)"]
    end
    SIS["Isolated Safety Zone (SIS-01)<br/>Physically Segregated · Keyswitch RUN"]

    IT <--> FW1 <--> IDMZ
    IDMZ <--> FW2 <--> L3
    HO -->|"Outbound Push / Data Diode"| HM
    L3 <--> FW3 <--> CELL
    CELL -. "Read-Only TAP" .-> MON
    SIS -. "Unidirectional Status Only" .-> HMI
```

## 5. Scenario and Background

You have been hired as an OT Security Architect for the fictional **Cascadia Municipal Water Treatment Plant**. Currently, the plant runs a single flat `10.0.0.0/16` subnet routed directly to Corporate IT. On this flat subnet sit: `ERP-01`, `SCADA-01`, `HMI-01`, `HIST-01`, `EWS-01`, `PLC-FILT-01`, `PLC-DOSE-02` (chlorine dosing), `SIS-TRIP-01` (independent chlorine shutoff safety PLC), and an undocumented vendor 4G router wired straight into the main switch. Your deliverable is a classified **OT Asset Inventory** and a segmented **Zones & Conduits** architecture.

## 6. Step-by-Step Activities

1. Create `~/ot-labs/ot-lab-01/` and generate the baseline `ot_asset_inventory.csv`.
2. Assign each of the 8 fictional assets to its correct **Purdue Level**, **IEC 62443 Zone**, **Target Security Level (`SL-T`)**, and **Criticality Tier**.
3. Define explicit **Conduit Rules** (`Source Zone`, `Destination Zone`, `Allowed Protocol/Port`, `Direction`, `Justification`) eliminating direct IT→OT routing and removing the rogue vendor 4G modem.
4. Run the verification check below to confirm zero direct Level 4 → Level 1/2 rules exist in your conduit table.

## 7. Commands and Configuration Examples

```bash
mkdir -p ~/ot-labs/ot-lab-01 && cd ~/ot-labs/ot-lab-01

cat << 'EOF' > ot_asset_inventory.csv
asset_id,purdue_level,zone,ip_subnet,criticality,sl_target,notes
ERP-01,Level 4,Enterprise-IT,10.10.1.10,Business,SL-1,Queries DMZ Historian Mirror only
JUMP-01,Level 3.5,IDMZ,10.20.35.10,High,SL-3,MFA + Session Recording Bastion
HIST-DMZ,Level 3.5,IDMZ,10.20.35.20,Medium,SL-2,Read-only Historian replica for IT
HIST-OT,Level 3,Site-Ops,10.20.30.20,High,SL-2,Authoritative OT Historian (push-only to DMZ)
EWS-01,Level 3,Site-Ops,10.20.30.50,Critical,SL-3,Isolated PLC engineering workstation
HMI-01,Level 2,Filtration-Cell,10.20.20.10,High,SL-2,Locked kiosk operator HMI
PLC-DOSE-02,Level 1,Filtration-Cell,10.20.10.12,Critical-Safety,SL-3,Chlorine dosing PLC (keyswitch RUN)
SIS-TRIP-01,Safety,Safety-SIS,Isolated-Phys,Safety-Critical,SL-4,Physically isolated SIS; unidirectional status only
EOF

cat << 'EOF' > conduits.csv
conduit_id,src_zone,dst_zone,protocol_port,direction,approved
C-01,Enterprise-IT,IDMZ,HTTPS/443 (HIST-DMZ),IT->IDMZ,yes
C-02,Enterprise-IT,IDMZ,VPN+MFA (JUMP-01),IT->IDMZ,yes
C-03,Site-Ops,IDMZ,Historian Push/5450-TLS,OT->IDMZ,yes
C-04,IDMZ,Site-Ops,RDP/3389 (JUMP-01->EWS-01 JIT),IDMZ->OT,yes
C-05,Site-Ops,Filtration-Cell,Modbus/502 (Read-Only HIST-OT),L3->L1,yes
C-06,Safety-SIS,Filtration-Cell,Unidirectional Status (Diode),SIS->L2,yes
EOF

python3 - << 'PY'
import csv
assets = list(csv.DictReader(open("ot_asset_inventory.csv")))
conduits = list(csv.DictReader(open("conduits.csv")))
print(f"Loaded {len(assets)} OT assets across {len({a['zone'] for a in assets})} zones.")
bad = [c for c in conduits if c["src_zone"] == "Enterprise-IT" and c["dst_zone"] in ("Site-Ops", "Filtration-Cell", "Safety-SIS")]
print("Direct IT->OT bypass conduits found:", len(bad))
PY
```

## 8. Expected Outputs

```text
Loaded 8 OT assets across 5 zones.
Direct IT->OT bypass conduits found: 0
```

## 9. Analysis Questions

1. Why must `SIS-TRIP-01` reside in a physically isolated Safety Zone rather than sharing the `Filtration-Cell` VLAN with `PLC-DOSE-02`?
2. Why does Conduit `C-03` push Historian data **outbound** from `Site-Ops` to `IDMZ` instead of letting `IDMZ` or `Enterprise-IT` initiate inbound queries to `HIST-OT`?
3. What immediate risks did the undocumented vendor 4G cellular modem introduce, and how does `JUMP-01` replace it safely?

## 10. Validation Checklist

- [ ] All 8 assets classified with Purdue Level, Zone, Criticality, and `SL-T`.
- [ ] Zero direct `Enterprise-IT → Site-Ops / Filtration-Cell / Safety-SIS` conduits exist.
- [ ] Rogue vendor 4G modem removed from target architecture in favor of `JUMP-01`.
- [ ] Unidirectional status boundary specified for `SIS-TRIP-01`.

## 11. Cleanup Procedure

```bash
rm -rf ~/ot-labs/ot-lab-01
```

## 12. Safety Warnings

- **Never re-architect, re-IP, or insert inline firewalls into a live production plant network without an approved Management of Change (MoC) plan, HA failover testing, and scheduled process outage.**

## 13. References

- NIST SP 800-82 Rev. 3 (Section 5: OT Network Architecture) — [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- IEC 62443-3-2 Zones & Conduits — [https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards)
