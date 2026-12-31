---
title: "Lab 04: Konfigurasi OSPF Multi-Area (Cisco IOS)"
linkTitle: "04. Lab OSPF"
weight: 40
description: "Lab praktik Cisco IOS 3-router yang mengonfigurasi OSPF 2-area (Area 0 & Area 1) serta menganalisis LSDB Tipe 1, 2, dan 3."
level: "Intermediate"
tags: ["lab", "ospf", "routing", "cisco", "ios", "intermediate"]
---

## 1. Gambaran Umum

Pada lab ini, Anda mengonfigurasi jaringan **OSPFv2** tiga router dan dua area di Cisco IOS yang mencakup **Area 1** dan **Area 0 (Backbone)**. Router **R2** berperan sebagai **Area Border Router (ABR)** yang menghubungkan kedua area tersebut.

Untuk menguasai berbagai teknik pencocokan interface OSPF di Cisco IOS, masing-masing router sengaja menggunakan metode aktivasi yang berbeda:
- **R1:** Dua pernyataan `network` spesifik.
- **R2 (ABR):** Satu pernyataan `network` (Area 1) ditambah satu perintah tingkat interface `ip ospf 1 area 0` (Area 0).
- **R3:** Satu pernyataan `network 0.0.0.0 255.255.255.255 area 0` yang mencakup semua interface.

> **Referensi Konseptual:** Tinjau [02. Routing Statis dan Dinamis](/id/networking/02-intermediate/02-static-and-dynamic-routing/) sebelum memulai lab ini.

---

## 2. Topologi Lab

```mermaid
flowchart LR
    subgraph A1["OSPF Area 1"]
        direction LR
        LAN1["Stub LAN<br/>192.0.2.0/24"]
        R1["R1<br/>Gi0/1: 192.0.2.1/24<br/>Gi0/0: 10.1.1.1/24"]
    end

    R2["R2 (ABR)<br/>Gi0/0 (Area 1): 10.1.1.2/24<br/>Gi0/1 (Area 0): 172.16.1.1/24"]

    subgraph A0["OSPF Area 0 (Backbone)"]
        direction LR
        R3["R3<br/>Gi0/0: 172.16.1.2/24<br/>Gi0/1: 192.168.1.1/24"]
        LAN3["Stub LAN<br/>192.168.1.0/24"]
    end

    LAN1 --- R1
    R1 <-->|"Transit 10.1.1.0/24"| R2
    R2 <-->|"Transit 172.16.1.0/24"| R3
    R3 --- LAN3
```

| Router | Peran | Interface | Alamat IP / Mask | Area OSPF |
| :--- | :--- | :--- | :--- | :---: |
| **R1** | Router Internal | `GigabitEthernet0/1` | `192.0.2.1 /24` | `Area 1` |
| **R1** | Router Internal | `GigabitEthernet0/0` | `10.1.1.1 /24` | `Area 1` |
| **R2** | Area Border Router (ABR) | `GigabitEthernet0/0` | `10.1.1.2 /24` | `Area 1` |
| **R2** | Area Border Router (ABR) | `GigabitEthernet0/1` | `172.16.1.1 /24` | `Area 0` |
| **R3** | Router Backbone | `GigabitEthernet0/0` | `172.16.1.2 /24` | `Area 0` |
| **R3** | Router Backbone | `GigabitEthernet0/1` | `192.168.1.1 /24` | `Area 0` |

---

## 3. Perintah Konfigurasi Awal

Muat konfigurasi interface dasar berikut pada R1, R2, dan R3 (belum ada protokol routing yang dikonfigurasi).

### Konfigurasi Awal R1

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line console 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R1
interface GigabitEthernet0/1
 no shutdown
 ip address 192.0.2.1 255.255.255.0
interface GigabitEthernet0/0
 no shutdown
 ip address 10.1.1.1 255.255.255.0
end
copy running-config startup-config
```

### Konfigurasi Awal R2

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line console 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R2
interface GigabitEthernet0/0
 no shutdown
 ip address 10.1.1.2 255.255.255.0
interface GigabitEthernet0/1
 no shutdown
 ip address 172.16.1.1 255.255.255.0
end
copy running-config startup-config
```

### Konfigurasi Awal R3

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line console 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R3
interface GigabitEthernet0/0
 no shutdown
 ip address 172.16.1.2 255.255.255.0
interface GigabitEthernet0/1
 no shutdown
 ip address 192.168.1.1 255.255.255.0
end
copy running-config startup-config
```

---

## 4. Tugas Lab

1. Konfigurasikan **R1** agar kedua interface berpartisipasi dalam **OSPF Process 1, Area 1**, menggunakan **dua perintah `network`**.
2. Konfigurasikan **R2** sebagai ABR pada **OSPF Process 1** sehingga `Gi0/0` berpartisipasi dalam **Area 1** menggunakan **satu perintah `network`**, dan `Gi0/1` berpartisipasi dalam **Area 0** menggunakan **satu perintah tingkat interface `ip ospf <process-id> area <area-number>`**.
3. Konfigurasikan **R3** agar kedua interface berpartisipasi dalam **OSPF Process 1, Area 0**, menggunakan **hanya satu perintah `network`**.
4. Verifikasi konektivitas penuh *end-to-end* di keempat subnet (`192.0.2.0/24`, `10.1.1.0/24`, `172.16.1.0/24`, `192.168.1.0/24`) menggunakan `show ip route`, `show ip ospf database`, dan `ping`.

---

## 5. Solusi Langkah demi Langkah

### Langkah 1: Konfigurasi OSPF pada R1 (Dua Perintah `network`)

```cisco
R1> enable
R1# configure terminal
R1(config)# router ospf 1
R1(config-router)# network 192.0.2.0 0.0.0.255 area 1
R1(config-router)# network 10.1.1.0 0.0.0.255 area 1
R1(config-router)# end
```

### Langkah 2: Konfigurasi OSPF pada R2 (Gabungan `network` + Perintah Tingkat Interface)

```cisco
R2> enable
R2# configure terminal
R2(config)# router ospf 1
R2(config-router)# network 10.1.1.0 0.0.0.255 area 1
R2(config-router)# interface GigabitEthernet0/1
R2(config-if)# ip ospf 1 area 0
R2(config-if)# end
```

### Langkah 3: Konfigurasi OSPF pada R3 (Satu Perintah `network` Catch-All)

```cisco
R3> enable
R3# configure terminal
R3(config)# router ospf 1
R3(config-router)# network 0.0.0.0 255.255.255.255 area 0
R3(config-router)# end
```

---

## 6. Verifikasi & Output yang Diharapkan

### Verifikasi R1 (`show ip route` & `show ip ospf database`)

```text
R1# show ip route
...
Gateway of last resort is not set

      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.1.1.0/24 is directly connected, GigabitEthernet0/0
L        10.1.1.1/32 is directly connected, GigabitEthernet0/0
      172.16.0.0/24 is subnetted, 1 subnets
O IA     172.16.1.0 [110/2] via 10.1.1.2, 00:05:14, GigabitEthernet0/0
      192.0.2.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.0.2.0/24 is directly connected, GigabitEthernet0/1
L        192.0.2.1/32 is directly connected, GigabitEthernet0/1
O IA  192.168.1.0/24 [110/3] via 10.1.1.2, 00:02:45, GigabitEthernet0/0
```

```text
R1# show ip ospf database

            OSPF Router with ID (192.0.2.1) (Process ID 1)

                Router Link States (Area 1)              <-- Type 1 LSAs (Intra-Area)

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      381         0x80000003 0x00B5E1 1
192.0.2.1       192.0.2.1       390         0x80000005 0x001C9D 2

                Net Link States (Area 1)                 <-- Type 2 LSA (DR on 10.1.1.0/24)

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.1        192.0.2.1       390         0x80000001 0x00C91D

                Summary Net Link States (Area 1)         <-- Type 3 LSAs (Injected by ABR R2)

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.0      172.16.1.1      381         0x80000001 0x00635C
192.168.1.0     172.16.1.1      225         0x80000001 0x0041D0
```

### Verifikasi R2 (ABR) (`show ip route` & `show ip ospf database`)

Karena R2 memiliki interface di **Area 0 dan Area 1 sekaligus**, ia mempelajari kedua LAN jauh (`192.0.2.0/24` dan `192.168.1.0/24`) sebagai rute intra-area **`O`** dan memelihara **dua tabel LSDB terpisah** (satu untuk Area 0 dan satu untuk Area 1):

```text
R2# show ip route
...
Gateway of last resort is not set

      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.1.1.0/24 is directly connected, GigabitEthernet0/0
L        10.1.1.2/32 is directly connected, GigabitEthernet0/0
      172.16.0.0/16 is variably subnetted, 2 subnets, 2 masks
C        172.16.1.0/24 is directly connected, GigabitEthernet0/1
L        172.16.1.1/32 is directly connected, GigabitEthernet0/1
O     192.0.2.0/24 [110/2] via 10.1.1.1, 00:08:45, GigabitEthernet0/0
O     192.168.1.0/24 [110/2] via 172.16.1.2, 00:06:09, GigabitEthernet0/1
```

```text
R2# show ip ospf database

            OSPF Router with ID (172.16.1.1) (Process ID 1)

                Router Link States (Area 0)              <-- Area 0 Type 1 LSAs

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      431         0x80000003 0x0044F0 1
192.168.1.1     192.168.1.1     393         0x80000004 0x00AAB4 2

                Net Link States (Area 0)                 <-- Area 0 Type 2 LSA

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.1      172.16.1.1      431         0x80000001 0x00FC95

                Summary Net Link States (Area 0)         <-- Area 1 prefixes summarized into Area 0

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.0        172.16.1.1      583         0x80000001 0x005A17
192.0.2.0       172.16.1.1      583         0x80000001 0x001E9B

                Router Link States (Area 1)              <-- Area 1 Type 1 LSAs

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      583         0x80000003 0x00B5E1 1
192.0.2.1       192.0.2.1       594         0x80000005 0x001C9D 2

                Net Link States (Area 1)                 <-- Area 1 Type 2 LSA

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.1        192.0.2.1       594         0x80000001 0x00C91D

                Summary Net Link States (Area 1)         <-- Area 0 prefixes summarized into Area 1

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.0      172.16.1.1      583         0x80000001 0x00635C
192.168.1.0     172.16.1.1      427         0x80000001 0x0041D0
```

### Verifikasi R3 (`show ip route` & `show ip ospf database`)

```text
R3# show ip route
...
Gateway of last resort is not set

      10.0.0.0/24 is subnetted, 1 subnets
O IA     10.1.1.0 [110/2] via 172.16.1.1, 00:08:42, GigabitEthernet0/0
      172.16.0.0/16 is variably subnetted, 2 subnets, 2 masks
C        172.16.1.0/24 is directly connected, GigabitEthernet0/0
L        172.16.1.2/32 is directly connected, GigabitEthernet0/0
O IA  192.0.2.0/24 [110/3] via 172.16.1.1, 00:08:42, GigabitEthernet0/0
      192.168.1.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.168.1.0/24 is directly connected, GigabitEthernet0/1
L        192.168.1.1/32 is directly connected, GigabitEthernet0/1
```

```text
R3# show ip ospf database

            OSPF Router with ID (192.168.1.1) (Process ID 1)

                Router Link States (Area 0)              <-- Type 1 LSAs

Link ID         ADV Router      Age         Seq#       Checksum Link count
172.16.1.1      172.16.1.1      581         0x80000003 0x0044F0 1
192.168.1.1     192.168.1.1     540         0x80000004 0x00AAB4 2

                Net Link States (Area 0)                 <-- Type 2 LSA (DR on 172.16.1.0/24)

Link ID         ADV Router      Age         Seq#       Checksum
172.16.1.1      172.16.1.1      581         0x80000001 0x00FC95

                Summary Net Link States (Area 0)         <-- Type 3 LSAs from ABR R2

Link ID         ADV Router      Age         Seq#       Checksum
10.1.1.0        172.16.1.1      732         0x80000001 0x005A17
192.0.2.0       172.16.1.1      732         0x80000001 0x001E9B
```

---

## 7. Poin-Poin Utama

1. **Rute Intra-Area (`O`) vs Inter-Area (`O IA`):** R1 dan R3 melihat rute dari area seberang berlabel **`O IA`** (*OSPF Inter-Area*) karena rute tersebut dipelajari melalui **Type 3 Summary LSA** yang berasal dari ABR R2 (`ADV Router 172.16.1.1`). R2 melihat `192.0.2.0/24` maupun `192.168.1.0/24` sebagai **`O`** (*Intra-Area*) karena ia berpartisipasi langsung di kedua area.
2. **Pemilihan Router ID Otomatis:** Karena tidak ada `router-id` manual maupun Loopback yang dikonfigurasi, setiap router memilih IP fisik aktif tertingginya: R1 (`192.0.2.1`), R2 (`172.16.1.1`), dan R3 (`192.168.1.1`). Di lingkungan produksi, selalu konfigurasikan Loopback khusus atau `router-id` secara eksplisit.
3. **Pembatasan LSDB Antararea:** LSDB milik R1 hanya menyimpan detail topologi Tipe 1/2 untuk Area 1 dan melihat jaringan Area 0 semata-mata sebagai ringkasan Tipe 3. *Link flap* di Area 0 tidak akan memaksa R1 menjalankan kalkulasi ulang topologi SPF penuh untuk Area 1.
4. **Kesetaraan Metode Aktivasi:** Baik OSPF diaktifkan melalui pernyataan `network` spesifik (R1), `ip ospf 1 area 0` di tingkat interface (R2), ataupun `network 0.0.0.0 255.255.255.255 area 0` yang bersifat *catch-all* (R3), LSA dan *adjacency* yang dihasilkan identik. Konfigurasi tingkat interface (`ip ospf <pid> area <area>`) lebih disukai di jaringan produksi modern karena kejelasan dan presisinya.
- **Lab Berikutnya:** [Lab 05: Static NAT & PAT Overload](/id/networking/03-labs/05-nat-and-pat-lab/)
