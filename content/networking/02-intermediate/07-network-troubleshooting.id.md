---
title: "Troubleshooting Jaringan"
linkTitle: "07. Troubleshooting"
weight: 70
description: "Terapkan alur kerja troubleshooting bottom-up dan divide-and-conquer terstruktur menggunakan alat Linux modern (ip, ss, dig, tcpdump), perintah show Cisco IOS, serta diagnostik MikroTik RouterOS v7."
level: "Intermediate"
tags: ["networking", "intermediate", "troubleshooting", "linux", "tcpdump", "cisco", "mikrotik"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara menerapkan metodologi terstruktur **Bottom-Up** dan **Divide-and-Conquer** alih-alih coba-coba acak.
- Perintah diagnostik Linux modern (`ip a`, `ip r`, `ss`, `ping`, `traceroute`, `dig`, `tcpdump`) tanpa bergantung pada utilitas lama yang sudah usang (*deprecated*).
- Perintah verifikasi *read-only* penting pada **Cisco IOS** dan **MikroTik RouterOS v7** (termasuk `/tool torch`).

### Mengapa Ini Penting
Siapa saja bisa menyalin template konfigurasi; insinyur jaringan yang terampil membuktikan kemampuannya ketika sesuatu rusak pukul 02.00 dini hari. Alur kerja diagnostik yang disiplin mempersempit gangguan kompleks dari "jaringan mati" hingga ke lapisan dan hop yang bermasalah dalam hitungan menit.

### Prasyarat
- [02. Model OSI dan TCP/IP](/id/networking/01-fundamentals/02-osi-and-tcpip-models/)
- [04. DNS dan DHCP](/id/networking/02-intermediate/04-dns-and-dhcp/)
- [05. Dasar-Dasar Firewall](/id/networking/02-intermediate/05-firewall-fundamentals/)

---

## Konsep Dasar

Troubleshooting yang efektif mengikuti dua metode terbukti yang selaras dengan model OSI:
1. **Bottom-Up (Layer 1 → Layer 7):** Mulai dari status tautan fisik, verifikasi MAC/ARP, periksa IP/rute, uji port TCP/UDP, dan terakhir uji respons DNS/aplikasi. Terbaik saat host mengalami **konektivitas nol** (mis. kabel atau workstation baru).
2. **Divide-and-Conquer (Mulai dari Layer 3):** Jalankan `ping` segera.
   - Jika `ping` ke IP jarak jauh **berhasil**, Layer 1–3 sehat—bergeraklah **ke atas** menuju Layer 4–7 (firewall, port yang mendengarkan, DNS, TLS).
   - Jika `ping` **gagal**, bergeraklah **ke bawah** menuju Layer 3→2→1 (tabel routing, default gateway, ARP, VLAN, status tautan).

> **Aturan Emas Troubleshooting:** Ubah **hanya satu hal dalam satu waktu**, dokumentasikan kondisi awal (*baseline*) sebelum menyentuh apa pun, dan buktikan hipotesis Anda dengan data nyata (penghitung, tangkapan paket, atau log) sebelum mengedit konfigurasi produksi.

---

## Konsep Inti

### Alur Keputusan Diagnostik Divide-and-Conquer

```mermaid
flowchart TD
    START["Gejala: Tidak Dapat Mengakses https://app.example.com"]
    L3A{"1. Apakah `ip a` menampilkan IP valid<br/>(bukan 169.254.x.x) & Link UP?"}
    L2FIX["Selidiki Layer 1/2 & DHCP<br/>Periksa kabel, VLAN, port switch, `ip link`"]
    L3B{"2. Bisakah `ping` ke Default Gateway?"}
    ARPFIX["Selidiki Subnet Lokal / ARP<br/>Periksa subnet mask, `ip neigh`, ACL switch"]
    L3C{"3. Bisakah `ping` ke IP Jarak Jauh<br/>(mis. 1.1.1.1)?"}
    RTFIX["Selidiki Routing / NAT / WAN<br/>Jalankan `ip r` dan `traceroute -n 1.1.1.1`"]
    DNS{"4. Apakah `dig app.example.com`<br/>mengembalikan IP yang diharapkan?"}
    DNSFIX["Selidiki Resolver DNS<br/>Periksa `/etc/resolv.conf`, firewall UDP/53"]
    L4{"5. Bisakah port TCP terhubung &<br/>apakah server listening (`ss -tulnp`)?"}
    FWFIX["Selidiki Firewall / Layanan<br/>Periksa aturan firewall, `tcpdump`, log aplikasi"]
    OK["Layer 1–4 Sehat → Periksa Log App/TLS/HTTP"]

    START --> L3A
    L3A -->|Tidak| L2FIX
    L3A -->|Ya| L3B
    L3B -->|Tidak| ARPFIX
    L3B -->|Ya| L3C
    L3C -->|Tidak| RTFIX
    L3C -->|Ya| DNS
    DNS -->|Tidak| DNSFIX
    DNS -->|Ya| L4
    L4 -->|Tidak| FWFIX
    L4 -->|Ya| OK
```

### Perangkat Diagnostik Jaringan Linux Modern

Selalu gunakan perangkat `iproute2` dan `ss` modern yang tersedia di seluruh distribusi Linux saat ini:

| Layer | Perintah | Apa yang Diperiksa |
| :---: | :--- | :--- |
| **L1–L3** | `ip -brief a` / `ip a` | Status pembawa antarmuka (`UP`), alamat MAC, alamat IPv4/IPv6 dan mask CIDR |
| **L2** | `ip neigh show` | Cache ARP lokal (IPv4) dan Neighbor Discovery (IPv6) |
| **L3** | `ip r` / `ip route get <ip>` | Tabel routing aktif dan pemilihan *next-hop* persis untuk suatu IP tujuan |
| **L3** | `ping -c 4 <ip>` | Keterjangkauan ICMP dua arah, kehilangan paket (*packet loss*), dan latensi pulang-pergi (RTT) |
| **L3** | `traceroute -n <ip>` | Penemuan jalur Layer 3 hop-by-hop (mengungkap di mana paket jatuh atau berputar) |
| **L4** | `ss -tulnp` | Soket TCP/UDP aktif yang sedang mendengarkan beserta proses pemiliknya di server |
| **L4** | `nc -vz <host> <port>` | Uji keterjangkauan port TCP yang cepat dan tidak mengganggu |
| **L7** | `dig @1.1.1.1 <domain> A` | Pencarian DNS otoritatif/rekursif dengan TTL dan kode respons (`NOERROR`, `NXDOMAIN`, `SERVFAIL`) |
| **L2–L7** | `sudo tcpdump -i eth0 -n ...` | Penangkapan paket *read-only* langsung untuk memastikan paket benar-benar tiba dan keluar |

---

## Contoh Praktis

### 1. Filter Diagnostik `tcpdump` Read-Only di Linux
Tangkapan paket langsung menyelesaikan perdebatan dengan menunjukkan paket persis di atas kabel:

```bash
# Pantau ICMP echo request/reply pada eth0 tanpa lookup reverse DNS yang lambat (-n)
sudo tcpdump -i eth0 -n icmp

# Pantau trafik ke/dari server tertentu pada HTTPS (TCP/443), batasi 20 paket
sudo tcpdump -i eth0 -n -c 20 host 93.184.216.34 and tcp port 443

# Pantau kueri dan balasan DNS (UDP/TCP 53)
sudo tcpdump -i eth0 -n port 53

# Periksa permintaan ARP untuk memverifikasi visibilitas Layer 2 pada VLAN
sudo tcpdump -i eth0 -n -e arp
```

### 2. Perintah Diagnostik Read-Only Penting pada Cisco IOS
```cisco
! Kesehatan Layer 1 & Layer 2
SW1# show interfaces status
SW1# show interfaces GigabitEthernet0/1
SW1# show vlan brief
SW1# show interfaces trunk
SW1# show mac address-table dynamic

! Kesehatan routing Layer 3, ARP, dan NAT
R1# show ip interface brief
R1# show ip arp
R1# show ip route
R1# show ip ospf neighbor
R1# show ip nat translations
R1# show access-lists
```
Perhatikan pasangan status `show ip interface brief` dengan saksama:
- **`administratively down / down`**: Port dimatikan secara konfigurasi (perlu `no shutdown`).
- **`down / down`**: Gangguan fisik Layer 1 (kabel terlepas, SFP rusak, masalah speed/duplex).
- **`up / down`**: Sinyal fisik Layer 1 ada, tetapi framing/protokol Layer 2 gagal.
- **`up / up`**: Baik Layer 1 maupun Layer 2 beroperasi normal.

### 3. Diagnostik MikroTik RouterOS v7 (`/tool torch` & Pemantauan Langsung)
MikroTik menyertakan inspeksi paket *real-time* bawaan tanpa memerlukan host penangkap eksternal:

```routeros
# Verifikasi status antarmuka, penghitung tautan, alamat IP, dan rute aktif
/interface print stats
/ip address print
/ip route print
/ip arp print

# Periksa aliran trafik real-time langsung per IP & port sumber/tujuan pada ether1
/tool torch interface=ether1 src-address=0.0.0.0/0 dst-address=0.0.0.0/0 port=any protocol=any

# Lacak jalur dan uji keterjangkauan langsung dari router
/tool traceroute 1.1.1.1
/ping 1.1.1.1 count=4
```
*(Di RouterOS v7, gunakan **`protocol=any`** pada `/tool torch` untuk memeriksa aliran TCP, UDP, dan ICMP secara bersamaan.)*

---

## Uji Pemahaman

1. **Sebuah server Linux tidak dapat terhubung ke database jarak jauh di `10.20.0.50:5432`. Anda menjalankan `ping -c 3 10.20.0.50` dengan hasil 0% loss, lalu menjalankan `nc -vz 10.20.0.50 5432` dan mendapat `Connection refused`. Apa yang ditunjukkan oleh `Connection refused` (TCP RST)?**
<details>
<summary>Lihat Jawaban</summary>
Layer 1–3 sehat dan paket berhasil mencapai server, yang kemudian secara aktif membalas dengan TCP <code>RST</code>. Ini biasanya berarti daemon database <strong>tidak sedang mendengarkan (listening)</strong> di port 5432 (verifikasi dengan <code>ss -tulnp</code> di server DB), hanya terikat ke <code>127.0.0.1</code>, atau ada firewall yang secara eksplisit mengirimkan <code>reject</code>.
</details>

2. **Pada router Cisco, `show ip interface brief` menampilkan `GigabitEthernet0/1   10.1.1.1   YES manual   administratively down   down`. Apa penyebab pasti dan perbaikannya?**
<details>
<summary>Lihat Jawaban</summary>
<code>administratively down</code> berarti antarmuka dinonaktifkan dalam konfigurasi. Masuk ke mode konfigurasi antarmuka (<code>interface GigabitEthernet0/1</code>) dan jalankan <code>no shutdown</code>.
</details>

3. **Mengapa Anda harus menyertakan flag `-n` saat menjalankan `tcpdump` atau `traceroute` selama gangguan jaringan?**
<details>
<summary>Lihat Jawaban</summary>
Flag <code>-n</code> menonaktifkan pencarian reverse DNS. Jika DNS sendiri sedang rusak atau lambat saat gangguan terjadi, tidak menyertakan <code>-n</code> akan membuat <code>tcpdump</code> dan <code>traceroute</code> tersendat beberapa detik pada setiap hop atau paket sambil menunggu timeout DNS.
</details>

---

## Bacaan Lanjutan

- [Halaman Manual Resmi tcpdump](https://www.tcpdump.org/manpages/tcpdump.1.html)
- [Dokumentasi Linux `iproute2` (`ip` & `ss`)](https://man7.org/linux/man-pages/man8/ip.8.html)
- [Dokumentasi MikroTik — Torch (RouterOS v7)](https://help.mikrotik.com/docs/spaces/ROS/pages/8323209/Torch)
- **Modul Berikutnya:** [08. Keamanan dan Segmentasi Jaringan](/id/networking/02-intermediate/08-network-security-and-segmentation/)
