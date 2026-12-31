---
title: "Keamanan dan Segmentasi Jaringan"
linkTitle: "08. Keamanan & Segmentasi"
weight: 80
description: "Lindungi jaringan dengan defense in depth, segmentasi VLAN dan DMZ, isolasi management plane, port security Layer 2, serta CISA Zero Trust Maturity Model v2.0."
level: "Intermediate"
tags: ["networking", "intermediate", "security", "segmentation", "zero-trust", "cisa", "port-security"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara **Defense in Depth** menumpuk beberapa kontrol independen sehingga tidak ada satu kegagalan tunggal pun yang mengompromikan seluruh jaringan.
- Cara **segmentasi VLAN**, **isolasi DMZ**, dan **pemisahan Management Plane khusus** membatasi pergerakan lateral (*lateral movement*).
- Pengamanan port akses Layer 2 praktis menggunakan **Port Security**.
- Struktur **CISA Zero Trust Maturity Model v2.0** (**5 pilar** dan **3 kapabilitas lintas sektor / *cross-cutting capabilities***-nya).

### Mengapa Ini Penting
Jaringan perusahaan yang datar (*flat*) ibarat kapal tanpa sekat kedap air: satu laptop yang terkena *phishing* atau satu kamera IoT yang terekspos memungkinkan penyerang memindai server, menjangkau *domain controller*, dan mengutak-atik switch inti. Segmentasi dan arsitektur Zero Trust memperkecil radius ledakan (*blast radius*) sebelum insiden terjadi.

### Prasyarat
- [06. VLAN & 802.1Q Trunking](/id/networking/01-fundamentals/06-vlans/)
- [05. Dasar-Dasar Firewall](/id/networking/02-intermediate/05-firewall-fundamentals/)

---

## Konsep Dasar

Jaringan tradisional model "kastil dan parit" (*castle-and-moat*) mempercayai segala sesuatu di dalam firewall kantor dan mencurigai segala sesuatu di luar. Jaringan modern menolak kepercayaan internal implisit dan menerapkan **Defense in Depth**—menumpuk kontrol yang saling melengkapi di setiap lapisan:

1. **Kontrol Akses Fisik & Layer 2:** Mematikan port switch yang tidak terpakai, Port Security membatasi alamat MAC, dan DHCP Snooping memblokir server DHCP ilegal.
2. **Segmentasi Jaringan (Layer 2 & Layer 3):** Memisahkan pengguna, Wi-Fi tamu, perangkat IoT/OT, server DMZ, database internal, dan manajemen jaringan ke dalam VLAN/subnet terisolasi dengan aturan firewall stateful di antaranya.
3. **Transpor & Manajemen Terenkripsi:** SSH (berbasis kunci), HTTPS/TLS, serta WireGuard/IPsec—jangan pernah menggunakan protokol administratif teks polos (*cleartext*).
4. **Visibilitas Berkelanjutan:** Syslog terpusat, telemetri aliran (*flow telemetry*), dan peringatan terhadap trafik *east-west* yang anomali.

---

## Konsep Inti

### Arsitektur Zona Enterprise Tersegmentasi & Isolasi Management Plane

Setiap perangkat jaringan memiliki tiga bidang konseptual: **Data Plane** (meneruskan trafik pengguna), **Control Plane** (pensinyalan OSPF/ARP/STP), dan **Management Plane** (SSH, HTTPS, SNMP, syslog). **Jangan pernah mengekspos Management Plane di VLAN pengguna atau WAN publik.**

```mermaid
flowchart TB
    WAN["WAN / Internet Tidak Tepercaya"]
    FW["Firewall Stateful Inti / Router"]

    subgraph ZONES["Zona Internal Tersegmentasi"]
        DMZ["VLAN 50: DMZ<br/>Web Publik / Reverse Proxy<br/>10.50.0.0/24"]
        USER["VLAN 10: Pengguna Staf<br/>Workstation<br/>10.10.0.0/24"]
        GUEST["VLAN 20: Tamu & IoT<br/>Hanya Internet (Terisolasi)<br/>10.20.0.0/24"]
        SRV["VLAN 30: Server Internal<br/>Tingkat App & Database<br/>10.30.0.0/24"]
        MGMT["VLAN 99: Management Plane<br/>SSH Switch/Router · Hanya Jump Host<br/>10.99.0.0/24"]
    end

    WAN <--> FW
    FW <--> DMZ
    FW <--> USER
    FW <--> GUEST
    FW <--> SRV
    FW <--> MGMT
```

| Zona | Tingkat Kepercayaan | Aliran yang Diizinkan | Aliran yang Diblokir |
| :--- | :--- | :--- | :--- |
| **DMZ (`VLAN 50`)** | Rendah | HTTPS masuk dari WAN; panggilan API bercakupan ketat ke `VLAN 30` | DMZ langsung → LAN Pengguna atau Management |
| **Tamu / IoT (`VLAN 20`)** | Tidak Tepercaya | Internet keluar (HTTP/S, DNS) saja | Semua subnet internal RFC 1918 *east-west* |
| **Pengguna Staf (`VLAN 10`)** | Sedang | Internet keluar + aplikasi berizin di `VLAN 30` | SSH/HTTPS langsung ke perangkat jaringan `VLAN 99` |
| **Management (`VLAN 99`)** | Tertinggi | SSH/HTTPS/Syslog dari Admin Jump Host terproteksi (dengan MFA) | Semua trafik tak diminta dari Pengguna, Tamu, DMZ, atau WAN |

### CISA Zero Trust Maturity Model v2.0

**Zero Trust** (NIST SP 800-207 & CISA ZTMM v2.0) beroperasi di atas prinsip **"Never trust, always verify"**—keputusan akses dievaluasi per sesi berdasarkan identitas terverifikasi, kesehatan perangkat, dan hak istimewa terkecil (*least privilege*), bukan sekadar karena terhubung ke soket Ethernet kantor.

**CISA Zero Trust Maturity Model v2.0** menyusun Zero Trust ke dalam **5 Pilar** dan **3 Kapabilitas Lintas Sektor**, yang berkembang melintasi empat tahap kematangan (*Traditional → Initial → Advanced → Optimal*):

```mermaid
flowchart TB
    subgraph PILLARS["CISA Zero Trust Maturity Model v2.0 — 5 Pilar"]
        direction LR
        P1["1. Identity<br/>MFA tahan phishing &<br/>Least Privilege"]
        P2["2. Devices<br/>Inventaris, Kepatuhan &<br/>Kesehatan Endpoint"]
        P3["3. Networks<br/>Mikro-Segmentasi &<br/>Trafik Terenkripsi"]
        P4["4. Applications &<br/>Workloads<br/>AuthZ Tingkat App & Pengujian"]
        P5["5. Data<br/>Klasifikasi, DLP &<br/>Enkripsi at Rest/Transit"]
    end

    subgraph CROSS["3 Kapabilitas Lintas Sektor (Mencakup Kelima Pilar)"]
        direction LR
        C1["Visibility and Analytics"]
        C2["Automation and Orchestration"]
        C3["Governance"]
    end

    PILLARS --- CROSS
```

Perhatikan bagaimana **Networks** adalah salah satu dari lima pilar: segmentasi VLAN/DMZ yang kuat, terowongan terenkripsi, dan kebijakan firewall bekerja berdampingan dengan Identity yang kuat (MFA), Devices yang patuh, Applications yang diperkeras, dan Data yang terlindungi.

---

## Contoh Praktis

### 1. Cisco IOS: Pengamanan Port Akses Layer 2 (Port Security + Port Tidak Terpakai)

Cegah switch ilegal atau alat *MAC-flooding* dicolokkan ke soket dinding kantor dengan mengaktifkan **Port Security** dan mematikan semua port yang tidak dipakai ke dalam VLAN *blackhole* khusus:

```cisco
! 1. Amankan port akses pengguna aktif (izinkan maks 2 MAC: mis. telepon IP + PC)
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# switchport port-security
SW1(config-if)# switchport port-security maximum 2
SW1(config-if)# switchport port-security mac-address sticky
SW1(config-if)# switchport port-security violation restrict
SW1(config-if)# spanning-tree portfast
SW1(config-if)# spanning-tree bpduguard enable

! 2. Parkir dan matikan secara administratif port switch yang tidak digunakan ke VLAN khusus
SW1(config)# vlan 999
SW1(config-vlan)# name UNUSED_BLACKHOLE
SW1(config-vlan)# exit
SW1(config)# interface range GigabitEthernet0/10 - 20
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 999
SW1(config-if-range)# shutdown
SW1(config-if-range)# end
```

Verifikasi status Port Security di Cisco IOS:
```cisco
SW1# show port-security
SW1# show port-security interface GigabitEthernet0/1
```

### 2. MikroTik RouterOS v7: Isolasi Management Plane

Batasi administrasi router secara eksklusif ke VLAN `MGMT` khusus (`10.99.0.0/24`) dan nonaktifkan layanan lama yang tidak aman:

```routeros
# Nonaktifkan layanan manajemen yang tidak terpakai dan teks polos (cleartext)
/ip service disable telnet,ftp,www,api,api-ssl

# Batasi SSH dan Winbox secara ketat hanya ke subnet Management
/ip service set ssh address=10.99.0.0/24
/ip service set winbox address=10.99.0.0/24

# Batasi penemuan tetangga (MNDP/CDP/LLDP) hanya pada antarmuka manajemen tepercaya
/interface list add name=MGMT
/interface list member add list=MGMT interface=vlan99-mgmt
/ip neighbor discovery-settings set discover-interface-list=MGMT
```

---

## Uji Pemahaman

1. **Apa saja 5 pilar dan 3 kapabilitas lintas sektor (*cross-cutting capabilities*) yang didefinisikan dalam CISA Zero Trust Maturity Model v2.0?**
<details>
<summary>Lihat Jawaban</summary>
<strong>5 Pilar:</strong> Identity, Devices, Networks, Applications &amp; Workloads, dan Data.<br/>
<strong>3 Kapabilitas Lintas Sektor:</strong> Visibility and Analytics, Automation and Orchestration, dan Governance.
</details>

2. **Mengapa server web yang menghadap publik harus berada di dalam VLAN DMZ dan bukan di VLAN yang sama dengan workstation karyawan serta database internal?**
<details>
<summary>Lihat Jawaban</summary>
Server yang menghadap publik memiliki paparan tertinggi terhadap serangan eksternal. Menempatkannya di DMZ terisolasi dengan aturan firewall default-deny yang ketat mencegah penyerang yang berhasil meretas server web agar tidak dapat memindai atau bergerak secara lateral ke workstation pengguna internal dan infrastruktur manajemen.
</details>

3. **Pada Cisco Port Security, apa perbedaan antara `violation restrict` dan `violation shutdown`?**
<details>
<summary>Lihat Jawaban</summary>
<code>shutdown</code> (default) segera menempatkan port ke status <code>err-disabled</code> hingga administrator memulihkannya (atau pemulihan errdisable berjalan). <code>restrict</code> membuang frame dari alamat MAC tidak sah serta menambah penghitung pelanggaran keamanan / mengirim peringatan syslog/SNMP sembari menjaga port tetap aktif bagi MAC yang sudah diotorisasi.
</details>

---

## Bacaan Lanjutan

- [CISA — Zero Trust Maturity Model Version 2.0](https://www.cisa.gov/zero-trust-maturity-model)
- [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
- [Cisco — Configuring Port Security](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-9/configuration_guide/sec/b_179_sec_9200_cg/configuring_port_security.html)
- **Langkah Berikutnya:** Praktikkan semuanya secara langsung di [Bagian 3: Lab Jaringan Praktis](/id/networking/03-labs/)!
