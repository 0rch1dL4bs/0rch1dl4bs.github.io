---
title: "IT vs. OT"
linkTitle: "02. IT vs. OT"
weight: 20
description: "Compare Information Technology and Operational Technology across security priorities, asset lifecycles, patching windows, real-time constraints, and physical safety."
level: "Basic"
tags:
  - it-vs-ot
  - cia-triad
  - safety
  - availability
  - patching
  - basics
---

## Introduction

### What You Will Learn

- Why traditional IT security priorities (**Confidentiality, Integrity, Availability**) are reordered in OT to put **Safety** first, followed by **Availability, Integrity, and Confidentiality**.
- How hardware lifecycles, patching schedules, and real-time operational requirements differ dramatically between office networks and industrial plants.
- Why standard IT habits—such as automatic reboots, aggressive vulnerability scanning, or immediate monthly patching—can disrupt or endanger an OT environment.

### Why It Matters

One of the most common mistakes newcomers make when entering OT cybersecurity is treating factory controllers and power-grid servers like ordinary corporate laptops. An automated antivirus quarantine or unscheduled reboot that is merely an annoyance in an office can halt a 24/7 production line or leave an operator blind to a hazardous process. Understanding IT vs. OT differences prevents well-intentioned defenders from causing outages themselves.

### Prerequisites

- Completion of [Module 1: Introduction to OT and ICS](/ot-ics/01-introduction-to-ot-and-ics/).
- Basic familiarity with the CIA Triad from the [Cybersecurity](/cybersecurity/) domain.

---

## Fundamentals

### Shifting the Security Priority Order

In traditional IT security, teams frequently prioritize the **CIA Triad** in this order:

1. **Confidentiality:** Preventing unauthorized disclosure of sensitive data (customer records, passwords, intellectual property).
2. **Integrity:** Ensuring data has not been tampered with or corrupted.
3. **Availability:** Keeping systems and applications accessible when needed.

In OT/ICS environments, physical reality changes that hierarchy. **Human and environmental safety** sits above everything else. Next comes **Availability** (keeping essential physical processes running continuously) and **Integrity** (ensuring sensor readings and control commands are trustworthy so machines act accurately), while **Confidentiality** typically ranks lower because raw sensor values like "tank temperature = 42°C" are rarely top-secret by themselves—though intellectual property (recipes, plant designs) and credentials still require protection.

### Real-Time and Deterministic Behavior

Office IT networks are designed for **high throughput** and can easily tolerate brief delays. If a web page takes two extra seconds to load or an email arrives 30 seconds late, no physical harm occurs.

Industrial control loops require **deterministic, real-time responses**. A protective relay in an electrical substation or a high-speed packaging robot expects signals within predictable millisecond windows. Unexpected network jitter, dropped control packets, or CPU spikes caused by heavy security software can cause equipment to trip offline or fail a safety check.

---

## Core Concepts

### Priority Pyramid: IT vs. OT

```mermaid
flowchart TB
    subgraph IT["Typical IT Priority Order"]
        direction TB
        IT1["1. Confidentiality (Protect Data)"]
        IT2["2. Integrity (Trust Data)"]
        IT3["3. Availability (Keep Apps Online)"]
        IT1 --> IT2 --> IT3
    end

    subgraph OT["Typical OT Priority Order"]
        direction TB
        OT0["0. Physical Safety (People & Environment First)"]
        OT1["1. Availability (Continuous Operation)"]
        OT2["2. Integrity (Accurate Signals & Commands)"]
        OT3["3. Confidentiality (Protect Credentials & IP)"]
        OT0 --> OT1 --> OT2 --> OT3
    end
```

### Side-by-Side Comparison: IT vs. OT

| Dimension | Information Technology (IT) | Operational Technology (OT / ICS) |
|-----------|-----------------------------|-----------------------------------|
| **Primary Mission** | Process, store, and communicate business data | Monitor and control physical processes safely and reliably |
| **Security Priority** | Confidentiality → Integrity → Availability | **Safety** → Availability → Integrity → Confidentiality |
| **Typical Asset Lifecycle** | 3–5 years (regular hardware refreshes) | 15–25+ years (capital equipment engineered for decades) |
| **Patching Cadence** | Frequent (monthly or automated weekly updates) | Infrequent; requires vendor validation and scheduled maintenance outages (quarterly, semi-annually, or during annual turnarounds) |
| **Reboot Tolerance** | High; systems can often reboot overnight or fail over automatically | Very low; rebooting a controller may halt a continuous process or require safe shutdown procedures |
| **Timing Requirements** | Non-real-time; brief latency spikes are usually acceptable | Real-time / deterministic; consistent low latency is critical for control loops |
| **Failure Consequence** | Financial loss, data breach, temporary productivity drop | Equipment damage, service outages (power/water), environmental harm, or physical injury |
| **Security Testing** | Active vulnerability scanning and frequent automated checks are routine | Aggressive active scanning can crash fragile legacy devices; passive observation and offline lab testing are preferred |
| **Operating Systems** | Standard Windows, Linux, macOS kept near current versions | Mix of proprietary firmware, embedded real-time OS (RTOS), and older long-lived OS versions tied to vendor software |

### Why Patching Is Different in OT

In IT, leaving a known vulnerability unpatched for six months is usually unacceptable. In OT, patching cannot be rushed without careful engineering review because:

1. **Vendor Certification:** Applying an unapproved operating system patch to an industrial workstation may break vendor control software or void equipment support warranties.
2. **Limited Maintenance Windows:** A refinery, water plant, or hospital chiller cannot simply restart at 2:00 AM on a Tuesday. Major updates often wait for planned maintenance shutdowns.
3. **Compensating Controls:** Because immediate patching is often impossible, OT defenders rely heavily on **compensating controls**—such as network segmentation, strict access control, application allowlisting, and monitoring—to reduce risk until a safe maintenance window arrives.

---

## Practical Examples

### Exercise 1: IT vs. OT Patching Decision Scenario

Compare how a security team should handle the same critical operating system update on two different machines:

- **Machine A (Corporate Finance Laptop):** Used by an accountant to access cloud email and spreadsheets.
- **Machine B (Water Plant Operator Workstation):** Displays live pump pressures and chemical dosing alarms for a municipal water treatment facility running 24/7.

**Decision Walkthrough:**

| Decision Step | Machine A (IT Laptop) | Machine B (OT Operator Workstation) |
|---------------|-----------------------|-------------------------------------|
| **Testing** | Brief validation in IT pilot group | Verify vendor approval and test in an isolated staging/lab environment first |
| **Scheduling** | Push automatically during next weekly patch cycle | Schedule during a planned maintenance window with operations sign-off and backup operator console ready |
| **Rollback Plan** | Standard IT backup / re-image | Verified offline image backup and documented rapid rollback procedure |
| **Interim Protection** | Not usually needed beyond a few days | Apply compensating controls immediately (restrict network access, block USB media, monitor connections) |

### Exercise 2: Spot the Risky IT Habit in an OT Plant

An enthusiastic IT administrator is asked to help audit a manufacturing floor for the first time and proposes three actions:

1. Run an aggressive high-speed network port scanner across the factory controller subnet during midday production.
2. Enable automatic Windows updates with forced 3:00 AM reboots on the production line's monitoring displays.
3. Inventory all control room assets by reviewing network switch tables and asking plant engineers for existing architecture diagrams.

Which actions are risky, and which one is safe?

<details>
<summary>Review Suggested Evaluation</summary>

- **Action 1 (Risky):** Legacy industrial controllers have limited processing power and fragile network stacks; aggressive active scanning can freeze controllers or halt production.
- **Action 2 (Risky):** Unplanned automatic reboots can cause a sudden loss of view on a 24/7 line or break unvalidated vendor software.
- **Action 3 (Safe):** Gathering asset information collaboratively from existing diagrams, switch configuration tables, and plant engineers avoids disrupting live operations.

</details>

---

## Knowledge Check

**1. Which factor sits at the very top of OT cybersecurity priorities, even ahead of Availability?**

<details>
<summary>Show Answer</summary>

**Physical safety** (protecting human life, worker safety, and the surrounding environment). Security measures must never compromise a facility's safety systems or safe shutdown capability.

</details>

**2. Roughly how long do OT industrial assets typically remain in service compared to corporate IT assets?**

<details>
<summary>Show Answer</summary>

Corporate IT assets typically have a **3–5 year** lifecycle, whereas OT/ICS equipment often remains in operation for **15–25 years** (and sometimes longer).

</details>

**3. Why do OT teams frequently rely on "compensating controls" instead of immediate patching?**

<details>
<summary>Show Answer</summary>

Industrial systems often run continuously, require vendor validation before applying patches, or run legacy firmware that can no longer be patched. Compensating controls—such as network segmentation, restricted remote access, and monitoring—protect vulnerable systems without forcing unsafe reboots or downtime.

</details>

**4. Why can a brief delay or unexpected reboot that is minor in an IT network be serious in an OT network?**

<details>
<summary>Show Answer</summary>

OT processes operate under real-time, deterministic constraints. Missing a control signal or losing an operator screen during an active physical process can trip equipment offline, ruin batches, damage machinery, or leave operators unable to respond to an alarm.

</details>

---

## Further Reading

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Provides a comprehensive comparison of IT and OT characteristics, performance needs, and security priorities.
- **CISA ICS Guidance:** [Industrial Control Systems (ICS) Resources](https://www.cisa.gov/topics/industrial-control-systems) — Practical guidance on defending industrial environments safely.
- **Next Module:** [Module 3: Purdue Model Fundamentals](/ot-ics/03-purdue-model-fundamentals/) — Learn how organizations structure IT and OT networks into clear architectural layers.
