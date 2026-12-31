---
title: "Lab 05: Static NAT & PAT Overload"
linkTitle: "05. Lab NAT & PAT"
weight: 50
description: "Lab praktik Cisco IOS yang membuktikan Static NAT 1:1 dan PAT (NAT Overload) Many:1 secara nyata tanpa membocorkan rute privat 10.1.1.0/24 ke OSPF."
level: "Intermediate"
tags: ["lab", "cisco", "ios", "nat", "static-nat", "pat", "overload", "intermediate"]
---

## 1. Gambaran Umum

Pada lab terpadu ini, Anda mengonfigurasi **Static NAT 1:1** maupun **Port Address Translation (PAT / NAT Overload) Many:1** pada router Cisco IOS `R1`.

Hal yang krusial, `R1` **hanya** mengiklankan subnet WAN luarnya (`4.4.4.0/24`) ke dalam OSPF menuju `INTERNET`—ia **tidak** mengiklankan LAN dalam yang bersifat privat (`10.1.1.0/24`). Karena `INTERNET` tidak memiliki informasi routing sama sekali mengenai `10.1.1.0/24`, paket dari `PC1` dan `PC2` akan **gagal sebelum NAT dikonfigurasi** dan berhasil **hanya setelah NAT/PAT menerjemahkannya**, sehingga memberi Anda bukti autentik bahwa translasi alamat bekerja dengan bersih.

> **Referensi Konseptual:** Tinjau [03. Network Address Translation (NAT)](/id/networking/02-intermediate/03-nat/) untuk terminologi Inside/Outside Local dan Global.

---

## 2. Topologi Lab

```mermaid
flowchart LR
    subgraph IN["INSIDE (LAN Privat: 10.1.1.0/24 — TIDAK diiklankan ke INTERNET)"]
        direction LR
        PC1["PC1<br/>eth0: 10.1.1.101/24<br/>GW: 10.1.1.1"]
        PC2["PC2<br/>eth0: 10.1.1.102/24<br/>GW: 10.1.1.1"]
        SW1["SW1 (L2)"]
        PC1 --- SW1
        PC2 --- SW1
    end

    R1["R1 (Router NAT Tepi)<br/>Gi0/0 (inside): 10.1.1.1/24<br/>Gi0/1 (outside): 4.4.4.4/24<br/>Bagian A: Statis 10.1.1.101 ↔ 4.4.4.2<br/>Bagian B: PAT 10.1.1.0/24 → 4.4.4.4:port"]

    subgraph OUT["OUTSIDE (Simulasi WAN Publik: 4.4.4.0/24)"]
        INET["INTERNET (HTTP:80)<br/>Gi0/0: 4.4.4.5/24<br/>Lo0: 3.3.3.3/32"]
    end

    SW1 --- R1 --- INET
```

### Tabel Pengalamatan

| Perangkat | Interface | Alamat IPv4 / Mask | Peran / Fungsi NAT |
| :--- | :--- | :--- | :--- |
| **PC1** | `eth0` | `10.1.1.101/24` (GW `10.1.1.1`) | Host Inside Local 1 |
| **PC2** | `eth0` | `10.1.1.102/24` (GW `10.1.1.1`) | Host Inside Local 2 |
| **SW1** | Port access | Switch Layer 2 | Menghubungkan `PC1` & `PC2` ke `R1 Gi0/0` |
| **R1** | `GigabitEthernet0/0` | `10.1.1.1/24` | `ip nat inside` (Gateway LAN Privat) |
| **R1** | `GigabitEthernet0/1` | `4.4.4.4/24` | `ip nat outside` (Uplink WAN Publik) |
| **INTERNET** | `GigabitEthernet0/0` | `4.4.4.5/24` | Tautan Router ISP Eksternal |
| **INTERNET** | `Loopback0` | `3.3.3.3/32` | Simulasi Web Server Eksternal (`HTTP/80`) |

---

## 3. Perintah Konfigurasi Awal

Terapkan konfigurasi dasar berikut pada `PC1`, `PC2`, `SW1`, `R1`, dan `INTERNET` sebelum memulai tugas lab.

### Konfigurasi Awal PC1 & PC2 (Host Linux)

```bash
# On PC1:
sudo ip addr add 10.1.1.101/24 dev eth0
sudo ip link set eth0 up
sudo ip route add default via 10.1.1.1

# On PC2:
sudo ip addr add 10.1.1.102/24 dev eth0
sudo ip link set eth0 up
sudo ip route add default via 10.1.1.1
```

### Konfigurasi Awal SW1

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line con 0
 logging synchronous
 exec-timeout 0 0
exit
hostname SW1
end
copy running-config startup-config
```

### Konfigurasi Awal R1 (Perhatikan Subnet Privat `10.1.1.0/24` TIDAK Masuk OSPF!)

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line con 0
 logging synchronous
 exec-timeout 0 0
exit
hostname R1
interface GigabitEthernet0/0
 no shutdown
 ip address 10.1.1.1 255.255.255.0
interface GigabitEthernet0/1
 no shutdown
 ip address 4.4.4.4 255.255.255.0
router ospf 1
 ! Advertise ONLY the outside transit link—never leak private 10.1.1.0/24 to INTERNET
 network 4.4.4.0 0.0.0.255 area 0
end
copy running-config startup-config
```

### Konfigurasi Awal INTERNET

```cisco
enable
configure terminal
no ip domain-lookup
logging console
line con 0
 logging synchronous
 exec-timeout 0 0
exit
hostname INTERNET
interface GigabitEthernet0/0
 no shutdown
 ip address 4.4.4.5 255.255.255.0
interface Loopback0
 ip address 3.3.3.3 255.255.255.255
router ospf 1
 network 4.4.4.0 0.0.0.255 area 0
 network 3.3.3.3 0.0.0.0 area 0
exit
ip http server
end
copy running-config startup-config
```

---

## 4. Tugas Lab

### Pembuktian Dasar (Pra-NAT)
1. Pastikan pada `INTERNET` (`show ip route`) bahwa tidak ada **rute sama sekali** ke `10.1.1.0/24`, dan verifikasi bahwa `ping -c 3 3.3.3.3` dari `PC1` gagal sebelum NAT dikonfigurasi.

### Bagian A — Static NAT 1:1
2. Pada `R1`, tandai `GigabitEthernet0/0` sebagai `ip nat inside` dan `GigabitEthernet0/1` sebagai `ip nat outside`.
3. Konfigurasikan aturan **Static NAT 1:1** yang memetakan `PC1` (`10.1.1.101`) ke alamat Inside Global khusus **`4.4.4.2`**.
4. Verifikasi bahwa `PC1` kini dapat melakukan `ping 3.3.3.3` (sementara `PC2` yang tidak diterjemahkan masih gagal!) dan periksa `show ip nat translations` pada `R1`.

### Bagian B — PAT (NAT Overload)
5. Hapus aturan Static NAT dan bersihkan tabel translasi NAT pada `R1`.
6. Buat **`access-list 1`** standar yang mencocokkan `10.1.1.0/24` dan konfigurasikan **PAT Overload** berbasis interface menggunakan `GigabitEthernet0/1` (`4.4.4.4`).
7. Dari **kedua** host `PC1` dan `PC2`, buat koneksi TCP port 80 secara bersamaan ke `3.3.3.3` dan pastikan bahwa `R1` menggabungkan (*multiplex*) kedua host di balik `4.4.4.4` menggunakan port sumber TCP yang berbeda.

---

## 5. Solusi Langkah demi Langkah

### Langkah 1: Verifikasi Isolasi Pra-NAT

Periksa tabel routing `INTERNET` terlebih dahulu:
```cisco
INTERNET# show ip route
...
      3.0.0.0/32 is subnetted, 1 subnets
C        3.3.3.3 is directly connected, Loopback0
      4.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        4.4.4.0/24 is directly connected, GigabitEthernet0/0
L        4.4.4.5/32 is directly connected, GigabitEthernet0/0
```
`INTERNET` tidak memiliki **rute** menuju `10.1.1.0/24`. Pada `PC1`, ping ke `3.3.3.3` gagal dengan 100% *packet loss* karena `INTERNET` membuang paket balasan yang ditujukan ke alamat `10.1.1.101` yang tidak dapat di-route:
```bash
pc1:~$ ping -c 3 3.3.3.3
--- 3.3.3.3 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss
```

### Langkah 2 & Langkah 3: Menetapkan Interface NAT & Mengonfigurasi Bagian A (Static NAT 1:1)

```cisco
R1> enable
R1# configure terminal
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip nat inside
R1(config-if)# interface GigabitEthernet0/1
R1(config-if)# ip nat outside
R1(config-if)# exit
R1(config)# ip nat inside source static 10.1.1.101 4.4.4.2
R1(config)# end
```

### Langkah 4: Verifikasi Bagian A (Static NAT)

Uji dari `PC1` (`10.1.1.101`) — langsung berhasil melalui `4.4.4.2`:
```bash
pc1:~$ ping -c 4 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: seq=0 ttl=254 time=2.14 ms
64 bytes from 3.3.3.3: seq=1 ttl=254 time=1.42 ms
64 bytes from 3.3.3.3: seq=2 ttl=254 time=1.51 ms
64 bytes from 3.3.3.3: seq=3 ttl=254 time=1.39 ms
--- 3.3.3.3 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss
```

Sementara itu, `PC2` (`10.1.1.102`) masih mengalami 100% *loss* karena tidak ada aturan NAT yang mencakup `10.1.1.102`. Periksa `R1`:
```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
icmp 4.4.4.2:7         10.1.1.101:7       3.3.3.3:7          3.3.3.3:7
---  4.4.4.2           10.1.1.101         ---                ---
```

### Langkah 5 & Langkah 6: Beralih ke Bagian B (PAT / NAT Overload)

Hapus pemetaan statis, bersihkan entri yang aktif, dan konfigurasikan PAT Overload untuk seluruh subnet `10.1.1.0/24`:

```cisco
R1# configure terminal
R1(config)# no ip nat inside source static 10.1.1.101 4.4.4.2
R1(config)# exit
R1# clear ip nat translation *
R1# configure terminal
R1(config)# access-list 1 permit 10.1.1.0 0.0.0.255
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
R1(config)# end
```

---

## 6. Verifikasi (Bagian B — PAT Overload)

### Buka Koneksi HTTP (TCP/80) Bersamaan dari `PC1` dan `PC2`

Biarkan kedua sesi TCP `nc` (Netcat) tetap terbuka selagi memeriksa `R1`:

```bash
# On PC1 (10.1.1.101):
pc1:~$ nc -v 3.3.3.3 80
Connection to 3.3.3.3 80 port [tcp/http] succeeded!

# On PC2 (10.1.1.102):
pc2:~$ nc -v 3.3.3.3 80
Connection to 3.3.3.3 80 port [tcp/http] succeeded!
```

*(Anda juga dapat menjalankan `curl -I http://3.3.3.3` di kedua host untuk memastikan respons HTTP berhasil melalui PAT.)*

### Periksa Translasi PAT Aktif dan Statistik pada `R1`

```cisco
R1# show ip nat translations
Pro Inside global      Inside local       Outside local      Outside global
tcp 4.4.4.4:41348      10.1.1.101:41348   3.3.3.3:80         3.3.3.3:80
tcp 4.4.4.4:60718      10.1.1.102:60718   3.3.3.3:80         3.3.3.3:80
```

*(Nomor port sumber TCP sementara akan bervariasi di lingkungan lab Anda.)*

Pastikan jumlah *hit* dan interface yang aktif:
```cisco
R1# show ip nat statistics
```

---

## 7. Poin-Poin Utama

1. **Jangan Pernah Membocorkan Subnet Privat ke Router Eksternal:** Menjaga `10.1.1.0/24` tetap di luar OSPF memastikan `INTERNET` hanya pernah melihat alamat WAN yang dapat di-route (`4.4.4.2` pada Static NAT, `4.4.4.4` pada PAT)—sesuai dengan perilaku *peering* ISP di dunia nyata sekaligus membuktikan bahwa NAT benar-benar menerjemahkan trafik.
2. **Perilaku Static NAT vs. PAT:** Pada Bagian A, `4.4.4.2` tetap terpasang permanen di tabel hanya untuk `PC1` (sementara `PC2` gagal). Pada Bagian B, PAT secara dinamis menggabungkan **kedua** host `PC1` dan `PC2` ke satu IP `Gi0/1` milik `R1` (`4.4.4.4`) dengan melacak port sumber TCP yang unik (`41348` vs. `60718`).
3. **Proxy ARP pada Tautan Outside Cisco:** Pada Bagian A, `INTERNET` dapat menjangkau `4.4.4.2` karena `4.4.4.2` termasuk dalam tautan bersama `4.4.4.0/24` dan Cisco IOS secara otomatis merespons ARP untuk alamat Static NAT Inside Global pada subnet tersebut.
- **Kembali ke Hub Kurikulum:** [Ringkasan Jaringan](/id/networking/)
