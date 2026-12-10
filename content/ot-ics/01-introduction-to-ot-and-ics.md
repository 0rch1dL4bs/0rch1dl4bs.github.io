---
title: "Introduction to OT and ICS"
linkTitle: "01. Introduction to OT & ICS"
weight: 10
description: "Understand what Operational Technology (OT) and Industrial Control Systems (ICS) are, where they operate in critical infrastructure, and how cyber incidents can cause real-world physical impact."
level: "Basic"
tags:
  - ot
  - ics
  - critical-infrastructure
  - cyber-physical
  - basics
---

## Introduction

### What You Will Learn

- What **Operational Technology (OT)** and **Industrial Control Systems (ICS)** mean and how they relate to each other.
- Where OT and ICS appear in everyday critical infrastructure such as electric power, water treatment, manufacturing, and building HVAC or cold storage.
- What **cyber-physical impact** is and why digital actions inside an OT network can affect physical equipment, essential services, and human safety.

### Why It Matters

Most beginners first learn cybersecurity in the context of Information Technology (IT)—protecting email, websites, databases, and office laptops. Yet the electricity powering your home, the clean water coming from your tap, and the refrigeration keeping vaccines and food safe all rely on specialized industrial systems. Understanding what OT and ICS are is the first step toward protecting the physical world's digital backbone.

### Prerequisites

- No prior industrial engineering background is required.
- General familiarity with basic IT concepts (computers, networks, and software) is helpful.

---

## Fundamentals

### What Is Operational Technology (OT)?

**Operational Technology (OT)** refers to the programmable hardware and software systems that monitor, detect, or directly control physical devices, processes, and events in an enterprise or industrial facility.

Whereas IT systems primarily process **data** (documents, financial transactions, customer records), OT systems interact directly with **physical reality**—measuring things like temperature, pressure, flow rate, voltage, or speed, and commanding valves, pumps, motors, relays, and circuit breakers to act.

### What Is an Industrial Control System (ICS)?

**Industrial Control Systems (ICS)** are a major subset of OT. An ICS combines control components—such as field sensors, automated controllers, operator screens, and supervisory servers—to run an industrial process reliably and safely.

Think of the relationship as nested circles:

- **OT** is the broad umbrella covering all technology that monitors or controls physical operations (including industrial plants, building automation systems, medical devices, and transportation signaling).
- **ICS** sits inside OT and refers specifically to the control systems used in industrial sectors like energy, water, oil and gas, chemicals, and manufacturing.

### The Feedback Control Loop

At the heart of almost every ICS is a simple, continuous **sense–decide–act** loop:

1. **Sense:** A sensor measures a physical condition (for example, water level in a storage tank).
2. **Decide:** A controller compares that measurement against a target setting called a **setpoint** (for example, keep the tank between 60% and 80% full).
3. **Act:** If the tank drops below 60%, the controller sends a signal to an **actuator** (such as an electric motor driving a pump) to turn on until the target level is reached.

---

## Core Concepts

### How Cyber Actions Produce Physical Outcomes

Because OT systems bridge digital instructions and mechanical equipment, they are **cyber-physical systems**. A software command sent over a network does not merely update a spreadsheet—it can open a floodgate, spin up a turbine, change chemical dosing, or shut down a cooling unit.

```mermaid
flowchart LR
    OP["Operator Console (Digital Command)"] --> CTRL["Controller (Logic & Setpoints)"]
    CTRL --> ACT["Actuator (Valve, Pump, Breaker)"]
    ACT --> PROC["Physical Process (Water, Power, Cooling)"]
    PROC --> SENS["Sensor (Level, Pressure, Temp)"]
    SENS --> CTRL
    CTRL --> OP
```

### Real-World Critical Infrastructure Examples

OT and ICS operate quietly behind essential services every day. The table below illustrates how the same sense–decide–act concept powers four very different sectors:

| Sector | Physical Process Controlled | Typical Field Inputs & Outputs | Potential Cyber-Physical Impact |
|--------|-----------------------------|--------------------------------|---------------------------------|
| **Electric Power** | Generating, transmitting, and distributing electricity | Voltage and frequency sensors; substation circuit breakers and transformers | Regional blackouts, equipment damage from out-of-sync switching, hospital/traffic disruption |
| **Water & Wastewater** | Pumping, filtration, chemical disinfection, and sewage treatment | Tank level meters, flow sensors, chlorine analyzers; intake pumps and dosing valves | Loss of drinking water pressure, unsafe chemical levels, environmental sewage spills |
| **Manufacturing** | Automated assembly, packaging, robotics, and quality control | Proximity sensors, robotic encoders, conveyor timers; robotic arms, presses, and conveyor drives | Production halts, defective or unsafe products, physical injury to floor workers |
| **HVAC & Cold Storage** | Climate control in buildings, data centers, food warehouses, and pharmaceutical storage | Temperature and humidity probes; chillers, fans, dampers, and compressor units | Spoiled vaccines or food supply, overheated server rooms, unsafe indoor air quality |

### Categories of Cyber-Physical Impact

When an OT/ICS environment is disrupted—whether by a cyberattack, misconfiguration, or equipment failure—the consequences extend well beyond stolen files:

- **Safety Impact:** Risk of injury or loss of life to plant personnel or the surrounding public (for example, over-pressurizing a boiler or disabling an alarm).
- **Operational Disruption:** Forced shutdown of manufacturing lines, utilities, or logistics, causing cascading downstream shortages.
- **Physical Equipment Damage:** Driving machinery beyond safe mechanical or thermal limits, destroying expensive hardware that can take months to replace.
- **Environmental Impact:** Unintended release of untreated wastewater, fuel, or industrial chemicals.
- **Loss of Visibility or Control:** Blinding operators so they can no longer trust screen readings (**loss of view**) or can no longer issue corrective commands (**loss of control**).

---

## Practical Examples

### Exercise 1: Classify Systems as IT or OT

A regional dairy processing company operates several digital systems. Classify each system below as primarily **IT** or **OT** and explain why:

1. **Pasteurization Temperature Controller** — monitors milk temperature and regulates steam valves to keep liquid at 72°C for 15 seconds.
2. **Corporate Payroll Server** — calculates employee wages and generates monthly direct deposits.
3. **Cold-Storage Warehouse Refrigeration Control Panel** — controls compressors and alerts technicians if storage rooms rise above 4°C.
4. **Customer Order Web Portal** — allows grocery chains to submit purchase orders and download invoices.

<details>
<summary>Review Suggested Classification</summary>

1. **OT (ICS):** Directly measures a physical property (temperature) and actuates steam valves to ensure food safety.
2. **IT:** Processes administrative and financial data with no direct physical process control.
3. **OT:** Monitors and controls physical refrigeration machinery to protect perishable inventory.
4. **IT:** Handles business transactions and web data for customers.

</details>

### Exercise 2: Trace the Cyber-Physical Impact Chain

Imagine a municipal water treatment plant where an unauthorized person alters a controller setting so the storage tank level sensor is ignored and the main distribution pumps shut down during peak morning demand.

Walk through the impact chain:

- **Digital Event:** Unauthorized configuration change in a control system.
- **Immediate Physical Effect:** Pumps stop supplying water to the municipal distribution network; water pressure drops across the city.
- **Secondary Community Impact:** Residents lose tap water, hospitals must switch to backup reserves, and fire hydrants lose the pressure needed for emergency firefighting.
- **Key Lesson:** Even without destroying hardware, interrupting an OT process creates immediate public-safety consequences.

---

## Knowledge Check

**1. How does Operational Technology (OT) differ at a high level from Information Technology (IT)?**

<details>
<summary>Show Answer</summary>

IT focuses on creating, storing, transmitting, and protecting digital information (such as emails, business databases, and web applications). OT focuses on monitoring and controlling physical equipment, industrial processes, and environmental conditions (such as pumps, turbines, manufacturing lines, and HVAC systems).

</details>

**2. What are the three basic stages of a closed feedback control loop in an ICS?**

<details>
<summary>Show Answer</summary>

1. **Sense:** Sensors measure physical conditions (such as pressure, flow, or temperature).
2. **Decide:** A controller compares the measurement to a desired setpoint.
3. **Act:** Actuators (such as valves, motors, or relays) adjust the physical process to bring it back toward the setpoint.

</details>

**3. What is the difference between "loss of view" and "loss of control" in an industrial facility?**

<details>
<summary>Show Answer</summary>

**Loss of view** means operators can no longer accurately see what is happening in the physical process (for example, screens freeze or show false sensor readings). **Loss of control** means operators can no longer issue commands to adjust, start, or safely stop the physical equipment.

</details>

**4. Why is a cold-storage refrigeration controller considered OT even though it is not inside a power plant or factory?**

<details>
<summary>Show Answer</summary>

OT is broader than heavy manufacturing or utilities; it encompasses any programmable system that monitors and controls physical environments or equipment. A cold-storage refrigeration controller senses temperature and drives physical compressors to protect perishable goods like food or medicine.

</details>

---

## Further Reading

- **NIST SP 800-82 Rev. 3:** [Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — Authoritative U.S. government reference on OT concepts, architectures, and security fundamentals.
- **CISA Critical Infrastructure Sectors:** [Critical Infrastructure Sectors Overview](https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors) — Overview of the sectors that depend on OT and ICS.
- **CISA ICS Resources:** [Industrial Control Systems (ICS) Hub](https://www.cisa.gov/topics/industrial-control-systems) — Introductory resources, guidance, and advisories from CISA.
- **Next Module:** [Module 2: IT vs. OT](/ot-ics/02-it-versus-ot/) — Explore why IT security practices cannot simply be copy-pasted onto industrial environments.
