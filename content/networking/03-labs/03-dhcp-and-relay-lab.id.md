---
title: "Lab 03: DHCP Server & Relay Agent"
linkTitle: "03. Lab DHCP & Relay"
weight: 30
description: "Lab praktik Cisco IOS: mengonfigurasi pool DHCP server, router sebagai DHCP client, dan DHCP Relay Agent perantara menggunakan ip helper-address."
level: "Intermediate"
tags: ["lab", "cisco", "ios", "dhcp", "dhcp-relay", "intermediate"]
---

## 1. Gambaran Umum

Pada lab ini, Anda mengonfigurasi router Cisco IOS terpusat (`DHCP_SERVER`) untuk menyewakan alamat IPv4 ke subnet jauh (`192.168.1.0/24`) yang dipisahkan oleh router Layer 3 (`R2`). Pertama-tama Anda akan mengamati mengapa DHCP client (`R1`) gagal menerima *lease* melintasi batas broadcast yang di-route, lalu menyelesaikan masalah tersebut dengan mengonfigurasi `R2` sebagai **DHCP Relay Agent** (`ip helper-address`).

> **Referensi Konseptual:** Tinjau [04. DNS dan DHCP](/id/networking/02-intermediate/04-dns-and-dhcp/) untuk mekanisme handshake DORA dan relay `giaddr`.

---

## 2. Topologi Lab

```mermaid
flowchart LR
    R1["R1 (DHCP Client)<br/>Gi0/1: DHCP"]
    R2["R2 (DHCP Relay Agent)<br/>Gi0/1: 192.168.1.1<br/>Gi0/2: 192.0.2.100<br/>(OSPF Area 0 Sudah Dikonfigurasi)"]
    SRV["DHCP_SERVER<br/>Gi0/1: 192.0.2.1<br/>Pool: DEMO"]

    R1 <-->|"192.168.1.0/24"| R2
    R2 <-->|"192.0.2.0/24"| SRV
```

### Tabel Pengalamatan

| Perangkat | Interface | Alamat IPv4 / Mask | Peran |
| :--- | :--- | :--- | :--- |
| **R1** | `GigabitEthernet0/1` | Diberikan melalui DHCP (diharapkan `192.168.1.100/24`) | DHCP Client |
| **R2** | `GigabitEthernet0/1` | `192.168.1.1/24` | Gateway LAN & DHCP Relay Agent |
| **R2** | `GigabitEthernet0/2` | `192.0.2.100/24` | Tautan Transit ke DHCP Server |
| **DHCP_SERVER** | `GigabitEthernet0/1` | `192.0.2.1/24` | DHCP Server Terpusat |

---

## 3. Perintah Konfigurasi Awal

Terapkan konfigurasi dasar berikut ke ketiga router sebelum memulai tugas lab.

### Konfigurasi Awal R1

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
 exec-timeout 0 0
line con 0
 logging synchronous
exit
no ip domain-lookup
router ospf 1
 network 192.168.1.0 0.0.0.255 area 0
end
copy running-config startup-config
```

### Konfigurasi Awal R2

```cisco
enable
configure terminal
hostname R2
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
 exec-timeout 0 0
line con 0
 logging synchronous
exit
no ip domain-lookup
interface GigabitEthernet0/1
 ip address 192.168.1.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/2
 ip address 192.0.2.100 255.255.255.0
 no shutdown
router ospf 1
 network 192.168.1.0 0.0.0.255 area 0
 network 192.0.2.0 0.0.0.255 area 0
end
copy running-config startup-config
```

### Konfigurasi Awal DHCP_SERVER

```cisco
enable
configure terminal
hostname DHCP_SERVER
no banner motd
no banner login
no banner exec
no banner incoming
line vty 0 15
 password cisco
 login
 exec-timeout 0 0
line con 0
 logging synchronous
exit
no ip domain-lookup
interface GigabitEthernet0/1
 ip address 192.0.2.1 255.255.255.0
 no shutdown
router ospf 1
 network 192.0.2.0 0.0.0.255 area 0
end
copy running-config startup-config
```

---

## 4. Tugas Lab

1. Konfigurasikan `DHCP_SERVER` untuk melayani subnet `192.168.1.0/24` dengan rentang alamat yang dapat diberikan **`192.168.1.100 – 192.168.1.199`** dengan mengecualikan **`192.168.1.1 – 192.168.1.99`** dan **`192.168.1.200 – 192.168.1.254`**.
2. Pada `DHCP_SERVER`, buat pool DHCP bernama **`DEMO`** untuk `192.168.1.0/24` dengan gateway default **`192.168.1.1`** dan server DNS **`8.8.8.8`**.
3. Pada `R1`, konfigurasikan interface `GigabitEthernet0/1` untuk memperoleh alamat IPv4 melalui DHCP dan aktifkan secara administratif (`no shutdown`).
4. Pada `R1`, jalankan `show ip interface brief` untuk memeriksa apakah `GigabitEthernet0/1` memperoleh alamat IP melalui DHCP, lalu diagnosis hasilnya.
5. Konfigurasikan interface `GigabitEthernet0/1` milik `R2` sebagai **DHCP Relay Agent** yang mengarah ke `DHCP_SERVER` (`192.0.2.1`).
6. Lakukan *bounce* (matikan lalu aktifkan kembali) interface `GigabitEthernet0/1` pada `R1` untuk memicu `DHCPDISCOVER` baru, lalu verifikasi bahwa `R1` menerima alamat IP dari pool `DEMO`.

---

## 5. Solusi Langkah demi Langkah

### Langkah 1: Mengecualikan Rentang Cadangan pada `DHCP_SERVER`

```cisco
DHCP_SERVER> enable
DHCP_SERVER# configure terminal
DHCP_SERVER(config)# ip dhcp excluded-address 192.168.1.1 192.168.1.99
DHCP_SERVER(config)# ip dhcp excluded-address 192.168.1.200 192.168.1.254
```

### Langkah 2: Membuat Pool DHCP `DEMO` pada `DHCP_SERVER`

```cisco
DHCP_SERVER(config)# ip dhcp pool DEMO
DHCP_SERVER(dhcp-config)# network 192.168.1.0 255.255.255.0
DHCP_SERVER(dhcp-config)# default-router 192.168.1.1
DHCP_SERVER(dhcp-config)# dns-server 8.8.8.8
DHCP_SERVER(dhcp-config)# end
```

### Langkah 3: Mengonfigurasi `GigabitEthernet0/1` pada `R1` sebagai DHCP Client

```cisco
R1> enable
R1# configure terminal
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address dhcp
R1(config-if)# no shutdown
R1(config-if)# end
```

### Langkah 4: Memeriksa `R1` Sebelum DHCP Relay Dikonfigurasi

```cisco
R1# show ip interface brief
Interface                  IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0         unassigned      YES TFTP   administratively down down
GigabitEthernet0/1         unassigned      YES DHCP   up                    up
GigabitEthernet0/2         unassigned      YES TFTP   administratively down down
GigabitEthernet0/3         unassigned      YES TFTP   administratively down down
```

> **Mengapa `R1` tetap berstatus `unassigned`?**
> Frame `DHCPDISCOVER` milik `R1` dikirim ke alamat broadcast terbatas (`255.255.255.255`). Karena router secara default membatasi broadcast Layer 3, `R2` membuang broadcast tersebut di `GigabitEthernet0/1`, sehingga permintaan tidak pernah sampai ke `DHCP_SERVER` di `192.0.2.1`.

### Langkah 5: Mengaktifkan DHCP Relay Agent pada `R2`

Konfigurasikan `ip helper-address` pada interface yang menghadap DHCP client (`GigabitEthernet0/1`):

```cisco
R2> enable
R2# configure terminal
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip helper-address 192.0.2.1
R2(config-if)# end
```

### Langkah 6: Melakukan *Bounce* pada `GigabitEthernet0/1` `R1` untuk Memicu DORA Baru

Mematikan dan mengaktifkan kembali interface memaksa `R1` untuk segera mengirimkan broadcast `DHCPDISCOVER` baru, yang diteruskan oleh `R2` melalui unicast ke `192.0.2.1` (dengan menetapkan `giaddr = 192.168.1.1`):

```cisco
R1# configure terminal
R1(config)# interface GigabitEthernet0/1
R1(config-if)# shutdown
R1(config-if)# no shutdown
R1(config-if)# end
```

---

## 6. Verifikasi

### Memverifikasi IP yang Disewa pada `R1`

```cisco
R1# show ip interface brief
Interface                  IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0         unassigned      YES TFTP   administratively down down
GigabitEthernet0/1         192.168.1.100   YES DHCP   up                    up
GigabitEthernet0/2         unassigned      YES TFTP   administratively down down
GigabitEthernet0/3         unassigned      YES TFTP   administratively down down
```

`GigabitEthernet0/1` kini memperoleh alamat **`192.168.1.100`** (alamat pertama yang tidak dikecualikan dalam pool `DEMO`).

### Perintah Verifikasi Tambahan

Pada `DHCP_SERVER`, periksa *binding* lease yang aktif dan utilisasi pool:

```cisco
DHCP_SERVER# show ip dhcp binding
DHCP_SERVER# show ip dhcp pool DEMO
```

Pada `R1`, pastikan keterjangkauan OSPF serta opsi DHCP yang diterima (gateway dan DNS):

```cisco
R1# show dhcp lease
R1# ping 192.0.2.1
```

---

## 7. Poin-Poin Utama

- Selalu tempatkan `ip helper-address <dhcp-server-ip>` pada **interface router yang menghadap client**, bukan pada interface yang menghadap DHCP server.
- Pastikan `DHCP_SERVER` memiliki rute kembali yang valid menuju subnet client (`192.168.1.0/24` yang dipelajari melalui OSPF pada lab ini); jika tidak, balasan `DHCPOFFER` tidak dapat kembali ke relay agent.
- **Lab Berikutnya:** [Lab 04: Konfigurasi OSPF Multi-Area](/id/networking/03-labs/04-ospf-lab/)
