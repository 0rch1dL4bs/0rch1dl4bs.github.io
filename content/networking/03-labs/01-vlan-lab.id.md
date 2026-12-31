---
title: "Lab 01: Pembuatan VLAN & Penetapan Port"
linkTitle: "01. Lab VLAN"
weight: 10
description: "Lab praktik Cisco IOS: membuat VLAN, menetapkan access port, mengamati orphaned port saat VLAN dihapus, dan memverifikasi dengan show vlan brief."
level: "Beginner"
tags: ["lab", "cisco", "ios", "vlan", "switching", "beginner"]
---

## 1. Gambaran Umum

Pada lab ini, Anda memeriksa database VLAN default pada switch Cisco IOS, menemukan switch yang terhubung langsung melalui CDP, membuat VLAN baru bernama (`100` — `ENGINEERING`), menetapkan sebuah access port ke VLAN tersebut, serta mengamati jebakan operasional yang krusial: **apa yang terjadi pada port switch yang sudah ditetapkan ketika VLAN-nya dihapus**.

> **Referensi Konseptual:** Tinjau [06. VLAN & Trunking 802.1Q](/id/networking/01-fundamentals/06-vlans/) sebelum memulai lab ini.

---

## 2. Topologi Lab

```mermaid
flowchart TD
    SW1["SW1<br/>VLAN 1 Default: Gi0/0 – Gi0/3<br/>Gi0/0: Tidak digunakan · Gi0/3: Access Port Target (uji VLAN 100)"]
    SW2["SW2"]
    SW3["SW3"]

    SW1 ---|"Gi0/1 ↔ Gi0/1"| SW2
    SW1 ---|"Gi0/2 ↔ Gi0/1"| SW3
```

| Perangkat | Interface | Terhubung Ke / Peran |
| :--- | :--- | :--- |
| **SW1** | `Gi0/1` | `SW2 Gi0/1` |
| **SW1** | `Gi0/2` | `SW3 Gi0/1` |
| **SW1** | `Gi0/3` | Access port uji (ditetapkan ke VLAN 100, lalu dikembalikan ke VLAN 1) |
| **SW1** | `Gi0/0` | Port tidak terpakai di VLAN 1 default |

---

## 3. Perintah Konfigurasi Awal

Terapkan konfigurasi dasar berikut ke setiap switch sebelum memulai tugas lab:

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

1. Lihat daftar VLAN yang sudah ada pada switch **SW1**.
2. Gunakan `show cdp neighbors` pada **SW1** untuk memverifikasi port lokal mana yang terhubung ke **SW2** dan **SW3**.
3. Buat VLAN **`100`** pada **SW1** dan beri nama **`ENGINEERING`**.
4. Tetapkan interface **`GigabitEthernet0/3`** pada **SW1** ke VLAN **`100`**.
5. Pastikan bahwa interface **`GigabitEthernet0/3`** berada di VLAN **`100`**.
6. Hapus VLAN **`100`** dari **SW1**.
7. Periksa keanggotaan VLAN interface **`GigabitEthernet0/3`** setelah penghapusan.
8. Tetapkan kembali interface **`GigabitEthernet0/3`** ke VLAN **`1`**.
9. Pastikan bahwa interface **`GigabitEthernet0/3`** kembali muncul di VLAN **`1`**.

---

## 5. Solusi Langkah demi Langkah

### Langkah 1: Melihat VLAN yang Ada pada SW1

```cisco
SW1> enable
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2, Gi0/3
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

Keempat port (`Gi0/0`–`Gi0/3`) secara bawaan tergabung dalam VLAN `1` (`default`).

### Langkah 2: Memeriksa Switch yang Terhubung Menggunakan CDP

```cisco
SW1# show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone,
                  D - Remote, C - CVTA, M - Two-port Mac Relay

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW2              Gig 0/1           135             R S I            Gig 0/1
SW3              Gig 0/2           125             R S I            Gig 0/1
```

Hasil ini memastikan bahwa `Gi0/1` dan `Gi0/2` adalah tautan antarswitch, sehingga `Gi0/3` bebas digunakan untuk pengujian access port kita.

### Langkah 3: Membuat VLAN 100 (`ENGINEERING`)

```cisco
SW1# configure terminal
SW1(config)# vlan 100
SW1(config-vlan)# name ENGINEERING
SW1(config-vlan)# exit
```

### Langkah 4: Menetapkan `GigabitEthernet0/3` ke VLAN 100

```cisco
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 100
SW1(config-if)# end
```

### Langkah 5: Memastikan `GigabitEthernet0/3` Berada di VLAN 100

```cisco
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2
100  ENGINEERING                      active    Gi0/3
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

### Langkah 6: Menghapus VLAN 100

```cisco
SW1# configure terminal
SW1(config)# no vlan 100
SW1(config)# end
```

### Langkah 7: Mengamati Perilaku Orphaned Port

```cisco
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

> **Pengamatan Penting:** Perhatikan bahwa **`Gi0/3` benar-benar hilang** dari output `show vlan brief`! Menghapus VLAN **tidak** secara otomatis memindahkan kembali port anggotanya ke VLAN 1. Sebaliknya, `Gi0/3` tetap terkonfigurasi dengan `switchport access vlan 100` (mengarah ke VLAN yang tidak lagi ada) dan masuk ke status **inactive / orphaned** di mana port tersebut membuang semua trafik.

### Langkah 8: Menetapkan Kembali `GigabitEthernet0/3` ke VLAN 1

```cisco
SW1# configure terminal
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# switchport access vlan 1
SW1(config-if)# end
```

### Langkah 9: Memastikan Pemulihan

```cisco
SW1# show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/0, Gi0/1, Gi0/2, Gi0/3
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup
```

---

## 6. Poin-Poin Utama

- **Selalu pindahkan atau matikan (`shutdown`) port anggota sebelum menjalankan `no vlan <id>`** di lingkungan produksi; jika tidak, port tersebut akan menjadi *orphaned* (`inactive`) secara diam-diam dan berhenti meneruskan trafik hingga ditetapkan ulang atau hingga VLAN tersebut dibuat kembali.
- Verifikasi topologi uplink Layer 2 menggunakan `show cdp neighbors` sebelum mengubah keanggotaan VLAN pada port agar Anda tidak pernah memutus tautan antarswitch secara tidak sengaja.
- **Lab Berikutnya:** [Lab 02: Trunking IEEE 802.1Q & DTP](/id/networking/03-labs/02-trunking-lab/)
