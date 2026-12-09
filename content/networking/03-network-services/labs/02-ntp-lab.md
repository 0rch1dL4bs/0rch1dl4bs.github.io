---
title: "Lab 02: NTP Master & Client"
linkTitle: "Lab 02: NTP Synchronization"
description: "Configure a Cisco IOS Stratum 3 NTP Master, UTC/EST timezones, recurring EDT daylight saving time, and verify Stratum 4 sync."
weight: 2
category: "Network Services"
tags: ["lab", "cisco", "ntp", "beginner", "network-services"]
---

## 1. Overview

In this lab, you will configure the `INTERNET` router as an authoritative **Stratum 3 NTP Master** referenced via its Loopback0 interface (`1.1.1.1/32`), configure `R1` as an **NTP client** operating in the Eastern Time Zone (`EST -5`) with recurring Daylight Saving Time (`EDT`), and observe NTP convergence from Stratum 16 (`unsynchronized`) to Stratum 4.

> **Conceptual Reference:** Review [03. NTP Time Synchronization](/networking/03-network-services/03-ntp-time-synchronization/) for NTP stratum levels and clock discipline mechanics.

---

## 2. Lab Topology

```text
                       192.0.2.0/24
  +------------------------+      +-----------------------------+
  |           R1           |      |          INTERNET           |
  |     (NTP Client)       |      |     (NTP Master Stratum 3)  |
  |  TZ: EST (-5) + EDT    |      |  TZ: UTC (0)                |
  |                   Gi0/1+------+Gi0/1                        |
  |           192.0.2.100  |      |192.0.2.1    Lo0: 1.1.1.1/32 |
  +------------------------+      +-----------------------------+
                   OSPF Area 0 (Pre-configured)
```

### Addressing Table

| Device | Interface | IPv4 Address / Mask | NTP Role |
| :--- | :--- | :--- | :--- |
| **R1** | `GigabitEthernet0/1` | `192.0.2.100/24` | NTP Client (target Stratum 4) |
| **INTERNET** | `GigabitEthernet0/1` | `192.0.2.1/24` | Transit link to R1 |
| **INTERNET** | `Loopback0` | `1.1.1.1/32` | Authoritative NTP Master (Stratum 3) |

---

## 3. Initial Configuration Commands

Apply these baseline configurations to `R1` and `INTERNET` before starting the lab tasks.

### R1 Initial Configuration

```cisco
enable
configure terminal
hostname R1
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
line con 0
 logging synchronous
exit
no ip domain-lookup
interface GigabitEthernet0/1
 ip address 192.0.2.100 255.255.255.0
 no shutdown
router ospf 1
 network 0.0.0.0 0.0.0.0 area 0
end
copy running-config startup-config
```

### INTERNET Initial Configuration

```cisco
enable
configure terminal
hostname INTERNET
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
line con 0
 logging synchronous
exit
no ip domain-lookup
interface GigabitEthernet0/1
 ip address 192.0.2.1 255.255.255.0
 no shutdown
router ospf 1
 network 0.0.0.0 0.0.0.0 area 0
interface Loopback0
 ip address 1.1.1.1 255.255.255.255
ip http server
end
copy running-config startup-config
```

---

## 4. Lab Tasks

1. On `INTERNET`, set the system clock to **`12:00:00`**, date **`June 28, 2024`**, and timezone **`UTC 0`**.
2. Configure `INTERNET` as an **`ntp master`** with a stratum value of **`3`**.
3. Configure `R1` as an NTP client pointing to `INTERNET`'s Loopback0 address (**`1.1.1.1`**), and set `R1`'s timezone to **`EST -5`**.
4. Enable recurring Daylight Saving Time on `R1` using **`clock summer-time EDT recurring`**.
5. Immediately check `show clock` and `show ntp status` on `R1` to observe the initial pre-convergence state.
6. Wait for NTP convergence (typically up to 15 minutes in Cisco IOS) and re-run `show clock` and `show ntp status` on `R1` to observe the synchronized time and Stratum 4 update.
7. Run `show ntp associations` on `R1` to verify its active peer relationship with `1.1.1.1`.

---

## 5. Step-by-Step Solution

### Step 1: Set Date, Time, and UTC Timezone on `INTERNET`

Note that `clock set` runs in **Privileged EXEC mode (`#`)**, whereas `clock timezone` runs in **Global Configuration mode**:

```cisco
INTERNET> enable
INTERNET# clock set 12:00:00 June 28 2024
INTERNET# configure terminal
INTERNET(config)# clock timezone UTC 0
```

### Step 2: Configure `INTERNET` as a Stratum 3 NTP Master

```cisco
INTERNET(config)# ntp master 3
INTERNET(config)# end
```

### Step 3 & Step 4: Configure NTP Client, Timezone, and Recurring DST on `R1`

```cisco
R1> enable
R1# configure terminal
R1(config)# ntp server 1.1.1.1
R1(config)# clock timezone EST -5
R1(config)# clock summer-time EDT recurring
R1(config)# end
```

### Step 5: Check Initial Pre-Convergence Status on `R1`

Immediately after configuration, `R1` has not yet trusted the upstream clock:

```cisco
R1# show clock
*09:37:46.355 EDT Sat Jun 29 2024

R1# show ntp status
Clock is unsynchronized, stratum 16, no reference clock
nominal freq is 1000.0003 Hz, actual freq is 1000.0003 Hz, precision is 2**13
ntp uptime is 5000 (1/100 of seconds), resolution is 1000
reference time is 00000000.00000000 (19:00:00.000 EST Thu Dec 31 1899)
clock offset is 0.0000 msec, root delay is 0.00 msec
root dispersion is 0.76 msec, peer dispersion is 0.00 msec
loopfilter state is 'NSET' (Never set), drift is 0.000000000 s/s
system poll interval is 8, never updated.
```

> **Interpreting Stratum 16 & `NSET`:** A stratum of `16` and loopfilter state `NSET` (*Never set*) mean `R1` has not yet validated time updates from `1.1.1.1`. Because NTP verifies sample stability across multiple poll cycles, convergence takes several minutes (up to ~15 minutes).

---

## 6. Verification

### Step 6: Verify Clock & Stratum Update After Convergence on `R1`

After waiting ~15–20 minutes for NTP polling and frequency measurement (`FREQ` → `SYNC`):

```cisco
R1# show clock
*08:20:14.035 EDT Fri Jun 28 2024

R1# show ntp status
Clock is synchronized, stratum 4, reference is 1.1.1.1
nominal freq is 1000.0003 Hz, actual freq is 1000.0003 Hz, precision is 2**13
ntp uptime is 90700 (1/100 of seconds), resolution is 1000
reference time is EA2928DA.A5BF6998 (08:19:38.647 EDT Fri Jun 28 2024)
clock offset is 1.4861 msec, root delay is 9.31 msec
root dispersion is 4.90 msec, peer dispersion is 0.97 msec
loopfilter state is 'FREQ' (Drift being measured), drift is 0.000000000 s/s
system poll interval is 64, last update was 43 sec ago.
```

> **Timezone & DST Math Check:** On `INTERNET`, we set `12:00:00 UTC` on **June 28, 2024**. Twenty minutes later (`12:20 UTC`), `R1` displays **`08:20 EDT`** — **4 hours behind UTC** (not 5 hours), because June 28 falls inside US Eastern Daylight Time (`EDT = EST -5 + 1 hour DST = UTC -4`). Also notice `R1`'s stratum incremented automatically from `3` (`INTERNET`) to **`4`**. *(Note: During the `FREQ` drift-measurement transition, Cisco IOS may temporarily show `stratum 4, reference is 1.1.1.1` before flipping the header text from `unsynchronized` to `synchronized`.)*

### Step 7: Verify NTP Associations on `R1`

```cisco
R1# show ntp associations

  address         ref clock       st   when   poll reach  delay  offset   disp
*~1.1.1.1         127.127.1.1      3     44     64     3  7.737  43.130 62.774
 * sys.peer, # selected, + candidate, - outlyer, x falseticker, ~ configured
```

- **`*`** (`sys.peer`): `R1` has selected `1.1.1.1` as its active authoritative synchronization source.
- **`~`** (`configured`): Statically added via `ntp server 1.1.1.1`.
- **`ref clock 127.127.1.1`**: Indicates `INTERNET` is using its own local internal clock (`ntp master 3`, `st = 3`).
