---
title: "VLAN dan Trunking 802.1Q"
linkTitle: "06. VLAN"
weight: 60
description: "Segmentasikan broadcast domain Layer 2 menggunakan VLAN IEEE 802.1Q, access port vs. trunk port, native VLAN, inter-VLAN routing, serta konfigurasi Cisco IOS / MikroTik RouterOS v7."
level: "Beginner"
tags: ["networking", "beginner", "vlan", "802.1q", "trunking", "cisco", "mikrotik"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Mengapa **VLAN (Virtual Local Area Network)** secara logis membagi satu switch fisik menjadi beberapa broadcast domain yang terisolasi.
- Bagaimana **IEEE 802.1Q** memberi tag pada frame di **trunk port** dibandingkan **access port** tanpa tag, serta peran **Native VLAN**.
- Bagaimana **Inter-VLAN Routing** (Router-on-a-Stick dan SVI Layer 3) memungkinkan VLAN yang berbeda berkomunikasi dengan aman.
- Cara mengonfigurasi VLAN secara akurat pada **Cisco IOS** dan **MikroTik RouterOS v7** (dengan `ingress-filtering=yes`).

### Mengapa Ini Penting
Tanpa VLAN, laptop Wi-Fi tamu, workstation keuangan, telepon VoIP, kamera IP, dan antarmuka manajemen semuanya berbagi satu broadcast domain yang datar—menimbulkan kebisingan broadcast yang tidak perlu sekaligus risiko pergerakan lateral (*lateral movement*) yang parah. VLAN adalah blok penyusun dasar bagi setiap jaringan enterprise yang tersegmentasi.

### Prasyarat
- [05. Ethernet dan Switching](/id/networking/01-fundamentals/05-ethernet-and-switching/)

---

## Konsep Dasar

**VLAN (Virtual LAN)** mengelompokkan port-port switch menjadi broadcast domain Layer 2 logis yang independen—bahkan ketika perangkat terhubung ke switch fisik yang sama. Dua komputer yang dicolokkan berdampingan pada port 1 dan port 2 di switch yang sama tidak dapat bertukar frame Layer 2 secara langsung jika port 1 berada di **VLAN 10 (`STAFF`)** dan port 2 berada di **VLAN 20 (`GUEST`)**.

Manfaat operasional utama:
- **Pembatasan Broadcast:** Broadcast ARP dan DHCP tetap berada di dalam masing-masing VLAN alih-alih mengganggu setiap perangkat di kampus.
- **Isolasi Keamanan:** Memisahkan Wi-Fi tamu, perangkat IoT, server, dan manajemen switch menegakkan batas yang jelas agar firewall dapat memeriksa lalu lintas.
- **Fleksibilitas Fisik:** Memindahkan pengguna dari satu departemen ke departemen lain hanya memerlukan satu perubahan VLAN pada port switch alih-alih memasang ulang kabel pada patch panel.

---

## Konsep Inti

### Access Port vs. Trunk Port (IEEE 802.1Q)

| Jenis Port | Terhubung Ke | Penandaan Frame (*Tagging*) | Jumlah VLAN |
| :--- | :--- | :--- | :--- |
| **Access Port** | End host (PC, printer, server, kamera) | **Untagged** di kabel (switch memberi tag secara internal saat ingress dan melepas tag saat egress) | 1 VLAN data (ditambah opsional voice VLAN) |
| **Trunk Port** | Switch, router, hypervisor virtualisasi, Wi-Fi AP | **Bertag IEEE 802.1Q** (tag 4-byte disisipkan ke header Ethernet dengan VLAN ID 12-bit: `1`–`4094`) | Banyak VLAN dibawa secara bersamaan melalui satu kabel |

#### Native VLAN
Pada trunk 802.1Q, satu VLAN—yang disebut **Native VLAN** (secara default VLAN `1`)—dikirim dalam kondisi **untagged**.
- Kedua ujung tautan trunk **harus menyepakati Native VLAN yang sama**; ketidakcocokan menyebabkan kebocoran lalu lintas antar-VLAN dan memicu galat Spanning Tree.
- **Praktik Terbaik Keamanan:** Ubah Native VLAN dari VLAN `1` ke ID VLAN khusus yang tidak digunakan (misalnya VLAN `999`) atau paksa seluruh VLAN trunk agar bertag, serta jangan pernah menempatkan host pengguna di VLAN `1`.

### Ringkasan Topologi VLAN & Inter-VLAN Routing

```mermaid
flowchart TB
    R1["Router / Firewall<br/>Gi0/0.10: 10.10.10.1/24 (VLAN 10)<br/>Gi0/0.20: 10.10.20.1/24 (VLAN 20)"]
    SW1["Switch SW1"]
    SW2["Switch SW2"]
    PC1["PC Staf<br/>VLAN 10 · 10.10.10.11"]
    PC2["PC Tamu<br/>VLAN 20 · 10.10.20.11"]
    PC3["PC Staf 2<br/>VLAN 10 · 10.10.10.12"]

    R1 <-->|"Trunk 802.1Q (VLAN 10, 20)"| SW1
    SW1 <-->|"Trunk 802.1Q (VLAN 10, 20)"| SW2
    SW1 ---|"Access VLAN 10"| PC1
    SW1 ---|"Access VLAN 20"| PC2
    SW2 ---|"Access VLAN 10"| PC3
```

Karena setiap VLAN dipetakan ke subnet IP-nya sendiri (`10.10.10.0/24` untuk VLAN 10, `10.10.20.0/24` untuk VLAN 20), host di VLAN yang **berbeda** memerlukan perangkat Layer 3 untuk saling berkomunikasi:
1. **Router-on-a-Stick (ROAS):** Satu tautan router fisik yang dikonfigurasi sebagai trunk 802.1Q dengan **subinterface** logis (`Gi0/0.10`, `Gi0/0.20`), yang masing-masing bertindak sebagai default gateway bagi satu VLAN.
2. **Layer 3 Switch (SVI):** Switch multilayer menampung antarmuka virtual (`interface Vlan10`, `interface Vlan20`) dan me-route packet antar-VLAN pada kecepatan kabel (*wire speed*) di dalam perangkat keras switch (ASIC).

---

## Contoh Praktik

### 1. Cisco IOS: VLAN, Access Port, dan Trunk 802.1Q Statis

```cisco
SW1(config)# vlan 10
SW1(config-vlan)# name STAFF
SW1(config-vlan)# vlan 20
SW1(config-vlan)# name GUEST
SW1(config-vlan)# exit

! Konfigurasi access port untuk workstation Staf
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# spanning-tree portfast

! Konfigurasi uplink trunk 802.1Q yang hanya membawa VLAN 10 dan 20
SW1(config)# interface GigabitEthernet0/24
SW1(config-if)# switchport trunk encapsulation dot1q
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport nonegotiate
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# end
```

Verifikasi pada Cisco IOS:
```cisco
SW1# show vlan brief
SW1# show interfaces trunk
```

### 2. MikroTik RouterOS v7: Bridge VLAN Filtering

Di RouterOS v7, pendekatan modern yang mendukung hardware offload menggunakan satu bridge dengan **`vlan-filtering=yes`** dan **`ingress-filtering=yes`** per port sehingga frame VLAN tanpa tag atau yang tidak cocok tidak dapat menyusup melewati batas port:

```routeros
# 1. Buat bridge (aktifkan vlan-filtering PALING AKHIR agar tidak terkunci keluar)
/interface bridge add name=bridge1 vlan-filtering=no

# 2. Tetapkan bridge port dengan frame-types eksplisit dan ingress-filtering=yes
# ether1 = Uplink trunk 802.1Q (hanya frame bertag)
/interface bridge port add bridge=bridge1 interface=ether1 \
    frame-types=admit-only-vlan-tagged ingress-filtering=yes

# ether2 = Access port untuk VLAN 10 (hanya frame untagged, PVID=10)
/interface bridge port add bridge=bridge1 interface=ether2 pvid=10 \
    frame-types=admit-only-untagged-and-priority-tagged ingress-filtering=yes

# ether3 = Access port untuk VLAN 20 (hanya frame untagged, PVID=20)
/interface bridge port add bridge=bridge1 interface=ether3 pvid=20 \
    frame-types=admit-only-untagged-and-priority-tagged ingress-filtering=yes

# 3. Definisikan tabel bridge VLAN (sertakan bridge1 di tagged= jika CPU router me-route VLAN ini)
/interface bridge vlan add bridge=bridge1 vlan-ids=10 tagged=bridge1,ether1 untagged=ether2
/interface bridge vlan add bridge=bridge1 vlan-ids=20 tagged=bridge1,ether1 untagged=ether3

# 4. Buat antarmuka VLAN RouterOS untuk inter-VLAN routing (SVI)
/interface vlan add interface=bridge1 name=vlan10-staff vlan-id=10
/interface vlan add interface=bridge1 name=vlan20-guest vlan-id=20
/ip address add address=10.10.10.1/24 interface=vlan10-staff
/ip address add address=10.10.20.1/24 interface=vlan20-guest

# 5. Aktifkan Bridge VLAN Filtering
/interface bridge set bridge1 vlan-filtering=yes
```

Verifikasi pada RouterOS v7:
```routeros
/interface bridge port print
/interface bridge vlan print
```

---

## Uji Pemahaman

1. **Apa yang terjadi jika dua switch Cisco yang terhubung melalui trunk 802.1Q memiliki ID Native VLAN yang berbeda (misalnya VLAN 1 di SW1 dan VLAN 99 di SW2)?**
<details>
<summary>Lihat Jawaban</summary>
Frame untagged yang dikirim oleh SW1 (milik VLAN 1) tiba dalam kondisi untagged di SW2 dan keliru dimasukkan ke VLAN 99—menyebabkan kebocoran lalu lintas lintas VLAN serta memicu peringatan ketidakcocokan Native VLAN dari Spanning Tree / CDP.
</details>

2. **Mengapa `ingress-filtering=yes` dan `frame-types` yang ketat harus dikonfigurasi pada port bridge MikroTik RouterOS v7?**
<details>
<summary>Lihat Jawaban</summary>
<code>ingress-filtering=yes</code> memastikan bahwa port membuang setiap frame masuk yang ID VLAN-nya tidak diizinkan secara eksplisit pada port tersebut di dalam <code>/interface bridge vlan</code>. Dipadukan dengan <code>admit-only-untagged-and-priority-tagged</code> pada access port, hal ini mencegah client menyuntikkan tag 802.1Q palsu (VLAN hopping).
</details>

3. **Dapatkah dua host pada VLAN 10 (`10.10.10.11/24`) dan VLAN 20 (`10.10.20.11/24`) saling melakukan ping jika keduanya hanya terhubung ke switch Layer 2 murni?**
<details>
<summary>Lihat Jawaban</summary>
<strong>Tidak.</strong> VLAN mengisolasi broadcast domain Layer 2. Komunikasi antar-VLAN yang berbeda selalu membutuhkan perangkat Layer 3 (seperti router dengan subinterface atau Layer 3 switch dengan SVI).
</details>

---

## Bacaan Lanjutan

- [IEEE 802.1Q — Bridges and Bridged Networks](https://1.ieee802.org/tsn/802-1q/)
- [MikroTik Documentation — Bridging and Switching (VLAN Filtering)](https://help.mikrotik.com/docs/spaces/ROS/pages/328068/Bridging+and+Switching)
- [Cisco — Configuring VLANs and Trunks](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-9/configuration_guide/vlan/b_179_vlan_9200_cg.html)
- **Latihan Praktik:** [Lab 01: Pembuatan VLAN & Penetapan Port](/id/networking/03-labs/01-vlan-lab/) dan [Lab 02: Trunking IEEE 802.1Q & DTP](/id/networking/03-labs/02-trunking-lab/)
- **Modul Berikutnya:** [Bagian 2: Jaringan Menengah — 01. Dasar-Dasar Routing](/id/networking/02-intermediate/01-routing-fundamentals/)
