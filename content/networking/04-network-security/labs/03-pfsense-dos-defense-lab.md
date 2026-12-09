---
title: "Lab 03: pfSense DoS Defense Lab"
linkTitle: "Lab 03: pfSense DoS Defense"
description: "VirtualBox home lab: deploy a two-zone pfSense firewall, simulate hping3 DoS floods from Kali to Ubuntu, and block/log traffic."
weight: 3
category: "Network Security"
tags:
  - "lab"
  - "pfsense"
  - "firewall"
  - "dos"
  - "security"
  - "intermediate"
---

## 1. Overview

In this intermediate virtualized security lab, you will stand up a **two-zone pfSense firewall** in VirtualBox separating a simulated external network (**WAN — Bridged**) from an isolated internal subnet (**LAN — `LabNet`**). You will deploy **Kali Linux** as an external attacker and **Ubuntu Desktop** as an internal victim, observe ICMP and TCP SYN flood traffic in **Wireshark**, and mitigate the attack using a top-ordered pfSense WAN block rule with active logging.

> **Educational Lab Disclaimer:** Traffic-generation commands (`hping3 --flood`) in this lab are provided strictly for defensive training inside a **private, isolated hypervisor lab**. Never execute flood or stress-testing tools against networks, hosts, or public IP addresses you do not own and explicitly isolate.

**Related Theory Guide:** [pfSense Firewall & DoS Mitigation](/networking/04-network-security/03-pfsense-firewall-and-dos-mitigation/)

---

## 2. Lab Topology & IP Plan

```text
                       [ Physical Home Router / Gateway ]
                                 192.168.0.1/24
                                       |
          +----------------------------+----------------------------+
          |      Home LAN / External WAN Segment (192.168.0.0/24)   |
          |                    (VirtualBox Bridged)                 |
          |                                                         |
+---------+--------------------+                    +---------------+---------------+
|    Kali Linux (Attacker)     |                    |        pfSense Firewall       |
|  Adapter 1: Bridged (eth0)   |                    | Adapter 1: Bridged (vtnet0)   |
|  IP: e.g., 192.168.0.200/24  |                    |   WAN IP: 192.168.0.254/24*   |
|  Static Route:               |                    |   GW:     192.168.0.1         |
|   192.168.1.0/24             |                    |                               |
|   via <PFSENSE_WAN_IP>       |                    | Adapter 2: Internal (vtnet1)  |
+------------------------------+                    |   Network: LabNet             |
                                                    |   LAN IP:  192.168.1.1/24     |
                                                    |   DHCP:    .100 - .199        |
                                                    +---------------+---------------+
                                                                    |
                                                    +---------------+---------------+
                                                    |  Internal Segment (`LabNet`)  |
                                                    |        192.168.1.0/24         |
                                                    +---------------+---------------+
                                                                    |
                                                    +---------------+---------------+
                                                    |    Ubuntu Desktop (Victim)    |
                                                    |  Adapter 1: LabNet (eth0)     |
                                                    |  IP: 192.168.1.100/24 (DHCP)  |
                                                    |  GW/DNS: 192.168.1.1          |
                                                    |  Monitor: Wireshark on eth0   |
                                                    +-------------------------------+

* Note: pfSense WAN receives a DHCP IP from your home router (e.g., 192.168.0.58 or 192.168.0.254).
  Substitute your actual observed pfSense WAN IP in Kali's static route and firewall rules.
```

### VirtualBox Interface & IP Table

| Device / Segment | VirtualBox Adapter | Interface | IP / Subnet | Role |
| :--- | :--- | :--- | :--- | :--- |
| **Home LAN (Physical)** | Host network | — | `192.168.0.0/24` | Upstream Internet & external lab segment |
| **pfSense WAN** | Bridged Adapter | `vtnet0` | DHCP (e.g., `192.168.0.254/24`, GW `192.168.0.1`) | Edge firewall facing untrusted segment |
| **Kali Linux (Attacker)** | Bridged Adapter | `eth0` | DHCP (e.g., `192.168.0.200/24`) | Simulated external attacker host |
| **Lab LAN (`LabNet`)** | Internal Network | — | `192.168.1.0/24` | Isolated internal subnet behind pfSense |
| **pfSense LAN** | Internal Network (`LabNet`) | `vtnet1` | `192.168.1.1/24` (DHCP `.100–.199`) | Internal gateway, DHCP server & DNS relay |
| **Ubuntu Desktop (Victim)** | Internal Network (`LabNet`) | `eth0` | `192.168.1.100/24` (DHCP) | Protected victim host running Wireshark |

---

## 3. Prerequisites & VM Provisioning

### Host Requirements

- **VirtualBox ≥ 7.x** on Windows, macOS, or Linux (with admin privileges for bridged networking)
- **Host Resources:** Minimum 8 GB RAM and 40 GB free disk space
- **ISO Images:**
  - `pfSense-CE-2.7.x-amd64.iso`
  - `kali-linux-current-amd64.iso`
  - `ubuntu-22.04-desktop-amd64.iso` (or Ubuntu 24.04 LTS)

### VM Specifications

| VM Name | Guest OS Type | vCPU / RAM | Disk | Network Adapters |
| :--- | :--- | :--- | :--- | :--- |
| **`pfSense`** | FreeBSD (64-bit) | 2 vCPU / 2 GB | 20 GB VDI | **Adapter 1:** Bridged → Physical NIC <br> **Adapter 2:** Internal Network → `LabNet` |
| **`Kali`** | Debian (64-bit) | 2 vCPU / 2 GB | 15 GB VDI | **Adapter 1:** Bridged → Physical NIC |
| **`Ubuntu`** | Ubuntu (64-bit) | 2 vCPU / 2 GB | 15 GB VDI | **Adapter 1:** Internal Network → `LabNet` |

> **Tip:** Type `LabNet` into the VirtualBox **Internal Network** field on pfSense Adapter 2 and Ubuntu Adapter 1—VirtualBox automatically creates the virtual switch. Remove each installer ISO after OS installation before rebooting.

---

## 4. Step-by-Step Configuration

### Step 1: Install & Assign pfSense Interfaces

1. Install pfSense accepting default ZFS/UFS installation prompts, then eject the ISO and reboot.
2. In the pfSense console menu, select **`1) Assign Interfaces`**:
   - Assign **`vtnet0` = WAN** (Bridged)
   - Assign **`vtnet1` = LAN** (`LabNet`)
3. Keep **WAN** configured for **DHCP** and verify **LAN** is set to **`192.168.1.1/24`**. Record the DHCP WAN IP shown on the console (for example, `192.168.0.58` or `192.168.0.254`).

### Step 2: Bootstrap pfSense WebGUI Access (Lab Environment)

By default, pfSense blocks all inbound connections on the WAN interface. To manage pfSense from your host browser over the lab WAN segment:
1. On the pfSense console, open **`8) Shell`** and temporarily suspend PF filtering:
   ```sh
   pfctl -d
   ```
2. Open a browser on your host and navigate to `https://<PFSENSE_WAN_IP>` (default login: `admin` / `pfsense` — update password via the setup wizard).
3. Create an explicit management pass rule so PF can be re-enabled immediately:
   - Navigate to **`Firewall → Rules → WAN → Add`**
   - **Action:** `Pass` | **Protocol:** `TCP`
   - **Source:** `192.168.0.0/24` *(your home/lab subnet)*
   - **Destination:** `WAN address` | **Destination Port:** `443 (HTTPS)`
   - **Description:** `Allow GUI access from home lab network`
4. Click **Save → Apply Changes** (applying rules reloads and re-enables PF; confirm in console if desired with `pfctl -e`).

> **Note:** In `Interfaces → WAN`, uncheck **Block private networks and loopback addresses** if your WAN sits on an RFC1918 home subnet (`192.168.0.0/24`), otherwise pfSense's built-in RFC1918 rule will drop traffic from Kali (`192.168.0.200`) before your custom lab rules evaluate!

### Step 3: Configure LAN DHCP Server

1. Navigate to **`Services → DHCP Server → LAN`**.
2. Check **Enable DHCP server on LAN interface**.
3. Set **Range:** `192.168.1.100` to `192.168.1.199`.
4. Set **DNS servers:** `192.168.0.1` *(your upstream router, or leave blank to use pfSense DNS Resolver)*.
5. Click **Save → Apply Changes**.

### Step 4: Boot Ubuntu Victim & Verify LAN Connectivity

Boot the **Ubuntu** VM and verify it pulled `192.168.1.100` from pfSense DHCP and can reach the Internet:

```bash
ip addr show eth0          # Confirm 192.168.1.100/24 (or your interface name, e.g., enp0s3)
ip route                   # Confirm default via 192.168.1.1
ping -c 3 google.com       # Confirm outbound NAT & DNS resolution work
```

Install Wireshark on Ubuntu for live packet inspection:
```bash
sudo apt update && sudo apt install -y wireshark
```

### Step 5: Configure Kali Attacker Route & Temporary WAN Pass Rule

Because `192.168.1.0/24` sits behind pfSense, Kali needs a static route pointing to pfSense's WAN IP, and pfSense needs a temporary pass rule so we can demonstrate the unmitigated flood first:

1. **On Kali Linux**, check its IP and add the static route to `LabNet`:
   ```bash
   ip addr show eth0
   sudo ip route add 192.168.1.0/24 via <PFSENSE_WAN_IP>
   ```
   *(Replace `<PFSENSE_WAN_IP>` with your actual pfSense WAN address, e.g., `192.168.0.254`.)*

2. **On pfSense WebGUI**, add the temporary demonstration rule:
   - **`Firewall → Rules → WAN → Add`**
   - **Action:** `Pass` | **Protocol:** `Any`
   - **Source:** Single host `<KALI_IP>` *(e.g., `192.168.0.200`)*
   - **Destination:** Single host `192.168.1.100` *(Ubuntu victim IP)*
   - **Description:** `Allow Kali access to Ubuntu (Demo Baseline)`
   - Click **Save → Apply Changes**.

3. **Verify Baseline Reachability** from Kali to Ubuntu:
   ```bash
   ping -c 4 192.168.1.100
   ```
   Confirm `0% packet loss` before launching the flood simulation.

---

## 5. Launching the DoS Simulation & Observing Impact

### Step 6: Start Packet Capture on Ubuntu Victim

Launch Wireshark on Ubuntu and begin capturing on the `LabNet` interface (`eth0` / `enp0s3`):
```bash
sudo wireshark &
```

### Step 7: Launch Controlled Flood from Kali Linux

Run **one** of the following short-duration flood tests from Kali toward the isolated Ubuntu victim (`192.168.1.100`):

```bash
# Option A: ICMP Echo Flood
sudo hping3 -1 --flood 192.168.1.100

# Option B: TCP SYN Flood against Port 80
sudo hping3 --flood -S -p 80 192.168.1.100
```

Observe the immediate packet-rate spike in Wireshark on Ubuntu (thousands of `ICMP Echo Request` or `TCP [SYN]` frames per second arriving from Kali's IP) and inspect rising state counts in pfSense under **`Diagnostics → States`**.

---

## 6. Blocking the Attack & Verifying Mitigation

### Step 8: Create a Top-Ordered WAN Block Rule with Logging

While the test is running (or right before re-running it), add a blocking rule at the **very top** of the pfSense WAN ruleset so it evaluates *before* the baseline pass rule:

1. Navigate to **`Firewall → Rules → WAN`** and click **`Add ↑` (Add rule to the TOP of the list)**.
2. Configure the rule:
   - **Action:** `Block`
   - **Interface:** `WAN`
   - **Protocol:** `Any`
   - **Source:** Single host `<KALI_IP>` *(e.g., `192.168.0.200`)*
   - **Destination:** Single host `192.168.1.100` *(Ubuntu victim)*
   - **Log:** Check **`Log packets that are handled by this rule`**
   - **Description:** `Block Kali DoS`
3. Click **Save → Apply Changes**.

> **Important Stateful Firewall Detail:** If the `hping3` flood is already running continuously when you apply the rule, pfSense may still match an existing entry in the state table until cleared. Kill active attacker states under **`Diagnostics → States`** (filter by `<KALI_IP>` and click **Kill States**) or via pfSense shell: `pfctl -k <KALI_IP>`.

### Step 9: Verify Mitigation on Both Victim and Firewall

1. **On Ubuntu Wireshark:** Confirm flood packets from `<KALI_IP>` halt completely. Stop `hping3` on Kali with `Ctrl+C`.
2. **On pfSense Firewall Logs:** Navigate to **`Status → System Logs → Firewall`** (Normal or Dynamic View). Confirm red **`X` (Block)** log entries showing:
   - **Interface:** `WAN`
   - **Rule:** `Block Kali DoS`
   - **Source:** `<KALI_IP>` → **Destination:** `192.168.1.100`
3. **Rule Order Confirmation:** Verify on `Firewall → Rules → WAN` that `Block Kali DoS` sits strictly **above** `Allow Kali access to Ubuntu`—demonstrating pfSense's top-down, first-match-wins evaluation engine.

---

## 7. Lab Wrap-Up & Next Steps

You have successfully built a segmented two-zone pfSense perimeter firewall, configured DHCP and inter-subnet static routing, observed volumetric flood traffic at the packet level in Wireshark, and mitigated and logged the attack at the edge.

**Recommended Follow-Up Hardening Exercises:**
- Remove the temporary `Allow Kali access to Ubuntu` pass rule and re-enable **Block private networks** if moving to a production WAN.
- Experiment with **Advanced Per-Rule Options** (`Max. src. conn. Rate`, `Synproxy State`) on a legitimate port-forwarded web service.
- Combine perimeter pfSense filtering with host-level `nftables` rate-limiting on the Ubuntu server—see [Linux — 03. Networking & Security](/linux/debian-13/03-networking-security/).
