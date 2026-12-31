---
title: "Lab 02: Trunking IEEE 802.1Q & DTP"
linkTitle: "02. Lab Trunking"
weight: 20
description: "Lab praktik Cisco IOS: mengonfigurasi trunk IEEE 802.1Q menggunakan mode DTP dynamic desirable, dynamic auto, dan trunk statis."
level: "Beginner"
tags: ["lab", "cisco", "ios", "trunking", "802.1q", "dtp", "switching", "beginner"]
---

## 1. Gambaran Umum

Pada lab ini, Anda mengonfigurasi tautan trunk antarswitch **IEEE 802.1Q** di tiga switch Cisco IOS (**SW1**, **SW2**, dan **SW3**) serta menguji cara **Dynamic Trunking Protocol (DTP)** milik Cisco melakukan negosiasi trunking pada mode port `dynamic desirable`, `dynamic auto`, dan `trunk` statis tanpa syarat.

> **Referensi Konseptual:** Tinjau [06. VLAN & Trunking 802.1Q](/id/networking/01-fundamentals/06-vlans/) sebelum memulai lab ini.

---

## 2. Topologi Lab

```mermaid
flowchart TD
    SW1["SW1<br/>Gi0/1–2: dot1q<br/>mode dynamic desirable"]
    SW2["SW2<br/>Gi0/1: dot1q<br/>mode dynamic auto"]
    SW3["SW3<br/>Gi0/1: dot1q<br/>mode trunk (statis)"]

    SW1 <-->|"Gi0/1 ↔ Gi0/1<br/>Trunk 802.1Q (DTP Aktif)"| SW2
    SW1 <-->|"Gi0/2 ↔ Gi0/1<br/>Trunk 802.1Q (DTP → Statis)"| SW3
```

| Tautan | Ujung Lokal | Ujung Jauh | Hasil yang Diharapkan |
| :--- | :--- | :--- | :--- |
| **SW1 ↔ SW2** | `SW1 Gi0/1` (`dynamic desirable`) | `SW2 Gi0/1` (`dynamic auto`) | **Trunk 802.1Q** (SW1 menginisiasi DTP) |
| **SW1 ↔ SW3** | `SW1 Gi0/2` (`dynamic desirable`) | `SW3 Gi0/1` (`trunk`) | **Trunk 802.1Q** (kedua sisi membentuk trunk) |

---

## 3. Perintah Konfigurasi Awal

Terapkan konfigurasi dasar berikut ke setiap switch:

### SW1
```cisco
enable
configure terminal
no ip domain-lookup
line con 0
 logging synchronous
 exec-timeout 0 0
hostname SW1
end
copy running-config startup-config
```

### SW2
```cisco
enable
configure terminal
no ip domain-lookup
line con 0
 logging synchronous
 exec-timeout 0 0
hostname SW2
end
copy running-config startup-config
```

### SW3
```cisco
enable
configure terminal
no ip domain-lookup
line con 0
 logging synchronous
 exec-timeout 0 0
hostname SW3
end
copy running-config startup-config
```

---

## 4. Tugas Lab

1. Pada **SW1**, masuk ke mode konfigurasi interface-range untuk **`GigabitEthernet0/1`–`GigabitEthernet0/2`** dan atur IEEE **802.1Q** (`dot1q`) sebagai enkapsulasi trunking.
2. Masih dalam mode interface-range pada **SW1**, konfigurasikan mode switchport ke **`dynamic desirable`**.
3. Pada **SW2**, konfigurasikan **`GigabitEthernet0/1`** untuk enkapsulasi trunking IEEE **802.1Q** dan mode switchport **`dynamic auto`**.
4. Pada **SW3**, konfigurasikan **`GigabitEthernet0/1`** untuk enkapsulasi trunking IEEE **802.1Q** dan mode **`trunk`** tanpa syarat.
5. Pada **SW1**, verifikasi bahwa baik **`GigabitEthernet0/1`** maupun **`GigabitEthernet0/2`** aktif melakukan trunking dengan enkapsulasi 802.1Q.

---

## 5. Solusi Langkah demi Langkah

### Langkah 1 & Langkah 2: Konfigurasi `Gi0/1`–`Gi0/2` pada SW1 (`dot1q` + `dynamic desirable`)

```cisco
SW1> enable
SW1# configure terminal
SW1(config)# interface range GigabitEthernet0/1 - 2
SW1(config-if-range)# switchport trunk encapsulation dot1q
SW1(config-if-range)# switchport mode dynamic desirable
SW1(config-if-range)# end
```

### Langkah 3: Konfigurasi `Gi0/1` pada SW2 (`dot1q` + `dynamic auto`)

```cisco
SW2> enable
SW2# configure terminal
SW2(config)# interface GigabitEthernet0/1
SW2(config-if)# switchport trunk encapsulation dot1q
SW2(config-if)# switchport mode dynamic auto
SW2(config-if)# end
```

### Langkah 4: Konfigurasi `Gi0/1` pada SW3 (`dot1q` + `trunk` Statis)

```cisco
SW3> enable
SW3# configure terminal
SW3(config)# interface GigabitEthernet0/1
SW3(config-if)# switchport trunk encapsulation dot1q
SW3(config-if)# switchport mode trunk
SW3(config-if)# end
```

---

## 6. Verifikasi

Periksa tautan trunk yang aktif pada **SW1**:

```cisco
SW1# show interfaces trunk

Port        Mode             Encapsulation  Status        Native vlan
Gi0/1       desirable        802.1q         trunking      1
Gi0/2       desirable        802.1q         trunking      1

Port        Vlans allowed on trunk
Gi0/1       1-4094
Gi0/2       1-4094

Port        Vlans allowed and active in management domain
Gi0/1       1
Gi0/2       1

Port        Vlans in spanning tree forwarding state and not pruned
Gi0/1       1
Gi0/2       1
```

Baik `Gi0/1` (dinegosiasikan dengan mode `dynamic auto` pada SW2) maupun `Gi0/2` (terhubung ke mode `trunk` statis pada SW3) menampilkan **`Status: trunking`** menggunakan enkapsulasi **`802.1q`**.

---

## 7. Poin-Poin Utama & Matriks Mode DTP

| Mode Lokal \ Mode Peer | `dynamic auto` | `dynamic desirable` | `trunk` | `access` |
| :--- | :--- | :--- | :--- | :--- |
| **`dynamic auto`** | Access *(bukan trunk!)* | Trunk | Trunk | Access |
| **`dynamic desirable`** | Trunk | Trunk | Trunk | Access |
| **`trunk`** | Trunk | Trunk | **Trunk** *(Praktik Terbaik)* | Terbatas / Bermasalah |
| **`access`** | Access | Access | Terbatas / Bermasalah | **Access** *(Praktik Terbaik)* |

- **Penguatan Keamanan Produksi:** Meskipun DTP penting untuk dipahami demi keperluan ujian dan troubleshooting, **nonaktifkan DTP pada trunk produksi** dengan mengonfigurasi `switchport mode trunk` statis yang dipasangkan dengan `switchport nonegotiate` di kedua sisi guna mencegah serangan *VLAN-hopping*.
- **Lab Berikutnya:** [Lab 03: DHCP Server & Relay Agent](/id/networking/03-labs/03-dhcp-and-relay-lab/)
