---
title: "Suricata for OT Detection Engineering"
linkTitle: "04. Suricata for OT"
weight: 40
description: "Passive OT intrusion detection with Suricata: enabling ICS application-layer parsers (modbus, dnp3, enip), writing custom defensive OT alert rules, and validating against synthetic PCAPs."
category: "OT/ICS Security"
tags:
  - "ot-ics"
  - "suricata"
  - "ids"
  - "detection-engineering"
  - "rules"
---

## Learning Objectives

- Configure **Suricata** in passive **IDS/NSM** mode with OT application-layer parsers enabled (`modbus`, `dnp3`, `enip`).
- Author precise, low-noise Suricata detection rules targeting unauthorized PLC writes, unexpected protocols, rogue EWS connections, and unexpected remote access.
- Validate custom rules safely offline against synthetic PCAP captures before deploying to passive OT sensors.

---

## 1. Enabling Suricata ICS Parsers (`suricata.yaml`)

By default in some distributions, industrial app-layer parsers may be disabled or require explicit enabling inside `/etc/suricata/suricata.yaml`:

```yaml
app-layer:
  protocols:
    modbus:
      enabled: yes
      detection-enabled: yes
    dnp3:
      enabled: yes
      detection-enabled: yes
    enip:
      enabled: yes
      detection-enabled: yes
```

Define accurate OT network variables (`vars.address-groups`) matching your [OT Asset Inventory](/ot-ics/ot-ics-fundamentals/asset-inventory/):
```yaml
vars:
  address-groups:
    OT_PLCS: "[10.20.10.0/24]"
    OT_HMIS: "[10.20.20.10,10.20.20.11]"
    OT_EWS: "[10.20.30.50]"
    IDMZ_JUMP: "[10.20.35.10]"
```

---

## 2. Defensive OT Suricata Rule Examples (Passive Alert Only!)

```suricata
# Rule 1: Detect Modbus/TCP Write Command (FC 5/6/15/16) from ANY host NOT in authorized HMI/EWS list
alert modbus !$OT_HMIS any -> $OT_PLCS 502 (msg:"OT-DETECT Unauthorized Source Issuing Modbus Write Command"; flow:to_server,established; modbus:function 5; classtype:attempted-admin; sid:9001001; rev:1;)
alert modbus !$OT_HMIS any -> $OT_PLCS 502 (msg:"OT-DETECT Unauthorized Source Issuing Modbus Register Write (FC6)"; flow:to_server,established; modbus:function 6; classtype:attempted-admin; sid:9001002; rev:1;)

# Rule 2: Detect Schneider Modicon UMAS Engineering Traffic (Modbus FC 90) from Non-EWS Host
alert modbus !$OT_EWS any -> $OT_PLCS 502 (msg:"OT-DETECT Non-EWS Modicon UMAS Engineering Command (FC 90)"; flow:to_server,established; modbus:function 90; classtype:attempted-admin; sid:9001003; rev:1;)

# Rule 3: Detect Unexpected RDP (3389/TCP) Entering Level 3 OT From Outside Level 3.5 Jump Host
alert tcp !$IDMZ_JUMP any -> $OT_EWS 3389 (msg:"OT-DETECT Unexpected Direct RDP to Engineering Workstation Bypassing Jump Host"; flow:to_server,established; classtype:policy-violation; sid:9001004; rev:1;)

# Rule 4: Detect Unencrypted OPC UA SecurityPolicy#None Handshake
alert tcp any any -> any 4840 (msg:"OT-DETECT Insecure OPC UA SecurityPolicy None Negotiated"; flow:established; content:"SecurityPolicy#None"; nocase; classtype:policy-violation; sid:9001005; rev:1;)
```

### Offline Validation Against Synthetic Lab PCAP
```bash
# Test rules safely offline without touching any network interface
suricata -c /etc/suricata/suricata.yaml -S ./ot_local.rules -r synthetic_modbus.pcap -l ./suricata_out/
jq 'select(.event_type=="alert") | {timestamp, src_ip, dest_ip, alert: .alert.signature}' ./suricata_out/eve.json
```

---

## 3. Operational Safety & References

- **Operational Safety:** Always use `alert` (never inline `drop`/`reject`) on Level 1–2 passive sensors; tune rules against a 2-week normal plant baseline (including shift handovers and planned maintenance) to eliminate alert fatigue.
- **References:**
  - Suricata Official Documentation (Modbus, DNP3, ENIP Keywords) — [https://docs.suricata.io/en/latest/rules/modbus-keyword.html](https://docs.suricata.io/en/latest/rules/modbus-keyword.html)
  - CISA / Community ICS Suricata Rulesets (Quickdraw / Emerging Threats ICS) — [https://www.cisa.gov/topics/industrial-control-systems](https://www.cisa.gov/topics/industrial-control-systems)
  - Practice rule validation in [OT-LAB-06: OT Monitoring & Detection](/ot-ics/labs/ot-lab-06-monitoring-detection/).
