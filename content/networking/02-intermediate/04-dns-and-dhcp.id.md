---
title: "DNS dan DHCP"
linkTitle: "04. DNS & DHCP"
weight: 40
description: "Kuasai siklus sewa DHCP DORA, DHCP Relay (ip helper-address), Cisco DHCP Snooping, hierarki DNS, jenis record penting, serta diagnostik dengan dig."
level: "Intermediate"
tags: ["networking", "intermediate", "dhcp", "dns", "dig", "cisco", "network-services"]
---

## Pendahuluan

### Apa yang Akan Anda Pelajari
- Cara **DHCP (Dynamic Host Configuration Protocol)** mengonfigurasi endpoint secara otomatis melalui jabat tangan **DORA** dan timer pembaruan sewa (*lease*).
- Cara **DHCP Relay Agent (`ip helper-address`)** meneruskan permintaan *broadcast* melintasi router Layer 3, serta cara **Cisco DHCP Snooping** menghentikan server DHCP ilegal (*rogue DHCP*) termasuk catatan penting Option 82.
- Cara hierarki **DNS (Domain Name System)** global menerjemahkan nama domain yang mudah dibaca manusia menjadi alamat IP.
- Jenis-jenis record DNS penting (`A`, `AAAA`, `CNAME`, `MX`, `PTR`, `TXT`) dan troubleshooting langsung dengan `dig`.

### Mengapa Ini Penting
DHCP dan DNS adalah dua pekerja senyap di balik hampir setiap koneksi. Saat DHCP gagal, endpoint jatuh ke alamat APIPA (`169.254.x.x`) yang tidak bisa berkomunikasi ke luar; saat DNS gagal, pengguna melaporkan "internet mati" meskipun routing Layer 3 sebenarnya sehat sepenuhnya.

### Prasyarat
- [01. Dasar-Dasar Routing](/id/networking/02-intermediate/01-routing-fundamentals/)

---

## Konsep Dasar

### DHCP: Konfigurasi IP Otomatis (RFC 2131)
Alih-alih mengetik alamat IP, subnet mask, default gateway, dan server DNS secara manual di setiap laptop dan ponsel, **DHCP** menyewakannya secara dinamis melalui **port UDP 67 (server) dan 68 (klien)**.

Negosiasi sewa awal mengikuti empat langkah yang diingat sebagai **DORA**:

```mermaid
sequenceDiagram
    participant C as Klien DHCP (UDP/68)
    participant S as Server DHCP (UDP/67)

    C->>S: 1. DHCPDISCOVER (Broadcast 255.255.255.255)
    S->>C: 2. DHCPOFFER (Usulan IP, Mask, Gateway, DNS, Waktu Sewa)
    C->>S: 3. DHCPREQUEST (Broadcast menerima IP yang ditawarkan)
    S->>C: 4. DHCPACK (Sewa disahkan dan diikat ke MAC klien)
```

- **Pembaruan Sewa (`T1` = 50% dari waktu sewa):** Klien mengirim `DHCPREQUEST` **unicast** ke server DHCP asal untuk memperpanjang sewanya secara diam-diam.
- **Rebinding (`T2` = 87.5% dari waktu sewa):** Jika server asal tidak merespons hingga `T2`, klien melakukan *broadcast* `DHCPREQUEST` ke server DHCP mana pun yang tersedia sebelum masa sewa berakhir.

### DNS: Direktori Terdistribusi Internet (RFC 1034 / RFC 1035)
**DNS** menerjemahkan nama domain (seperti `www.example.com`) menjadi alamat IPv4/IPv6 dan metadata layanan melalui **UDP/53** (kueri standar) serta **TCP/53** (transfer zona dan respons DNSSEC/terpotong yang berukuran besar).

DNS disusun sebagai pohon terbalik:
1. **Root Servers (`.`):** 13 identitas root server logis (`a.root-servers.net`–`m.root-servers.net`) yang mengetahui lokasi setiap Top-Level Domain.
2. **TLD (Top-Level Domain) Servers:** Mengelola ekstensi seperti `.com`, `.org`, `.net`, `.id`, dan `.gov`.
3. **Authoritative Name Servers:** Menyimpan record zona DNS yang sebenarnya untuk domain tertentu (mis. `example.com`).
4. **Recursive Resolver:** DNS ISP lokal Anda, DNS perusahaan, atau resolver publik (`1.1.1.1`, `9.9.9.9`) yang melakukan pencarian iteratif atas nama Anda dan menyimpan hasilnya dalam cache sesuai **TTL (Time to Live)** record.

---

## Konsep Inti

### DHCP Relay (`ip helper-address`) dan Keamanan (DHCP Snooping)

Karena `DHCPDISCOVER` merupakan *broadcast* Layer 2/Layer 3 (`255.255.255.255`), router membuangnya secara default. Untuk melayani beberapa VLAN dari satu server DHCP terpusat, konfigurasikan **DHCP Relay Agent** pada antarmuka router yang menghadap klien:
- Relay menangkap *broadcast* klien, mengisi field **`giaddr` (Gateway IP Address)** dengan IP antarmuka penerima, lalu meneruskan paket **unicast** ke server DHCP terpusat.
- Server DHCP memeriksa `giaddr` untuk memilih pool subnet yang sesuai dan mengirim `DHCPOFFER` secara unicast kembali ke relay, yang kemudian menyampaikannya ke klien.

#### Mencegah Server DHCP Ilegal dengan DHCP Snooping
Jika penyerang (atau router Wi-Fi rumahan yang salah konfigurasi) dicolokkan ke soket dinding kantor, perangkat tersebut dapat menjawab permintaan `DHCPDISCOVER` dengan default gateway berbahaya dan mencegat seluruh trafik pengguna (Man-in-the-Middle). **Cisco DHCP Snooping** mengatasi hal ini pada switch Layer 2:
- **Trusted Ports** (uplink menuju server DHCP/router yang sah): Diizinkan mengirim `DHCPOFFER` dan `DHCPACK`.
- **Untrusted Ports** (semua port akses pengguna secara default): **Membuang** pesan DHCP dari sisi server (`OFFER`/`ACK`), dan hanya mengizinkan pesan sisi klien (`DISCOVER`/`REQUEST`).
- **Catatan Penting Option 82:** Pada switch Cisco Catalyst, mengaktifkan DHCP snooping akan menyalakan penyisipan **Option 82 (Relay Agent Information)** secara default—mengatur `giaddr = 0.0.0.0` sambil menambahkan Option 82. Banyak router dan server DHCP Cisco IOS di hulu **membuang** paket yang membawa Option 82 dengan `giaddr` bernilai nol kecuali dipercaya secara eksplisit. Pada switch akses enterprise standar yang server DHCP-nya tidak membutuhkan Option 82, nonaktifkan dengan **`no ip dhcp snooping information option`**.

### Jenis-Jenis Record DNS Penting

| Jenis Record | Kepanjangan | Tujuan | Contoh |
| :---: | :--- | :--- | :--- |
| **`A`** | Address (IPv4) | Memetakan hostname ke alamat IPv4 32-bit | `web.example.com. → 93.184.216.34` |
| **`AAAA`** | Quad-A (IPv6) | Memetakan hostname ke alamat IPv6 128-bit | `web.example.com. → 2606:2800:220:1::` |
| **`CNAME`** | Canonical Name | Membuat alias yang menunjuk satu hostname ke hostname kanonik lain | `www.example.com. → example.com.` |
| **`MX`** | Mail Exchanger | Mengidentifikasi server email penerima untuk domain (dengan prioritas; lebih kecil menang) | `10 mail1.example.com.` |
| **`PTR`** | Pointer | Pencarian Reverse DNS yang memetakan alamat IP kembali ke hostname (`in-addr.arpa`) | `34.216.184.93.in-addr.arpa. → example.com.` |
| **`TXT`** | Text | Menyimpan string verifikasi dan keamanan email (`SPF`, `DKIM`, `DMARC`) | `"v=spf1 include:_spf.example.com ~all"` |

---

## Contoh Praktis

### 1. Cisco IOS: Pool Server DHCP & Relay Agent
```cisco
! Pada DHCP_SERVER terpusat (192.0.2.1):
DHCP_SERVER(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.50
DHCP_SERVER(config)# ip dhcp pool OFFICE_LAN
DHCP_SERVER(dhcp-config)# network 192.168.10.0 255.255.255.0
DHCP_SERVER(dhcp-config)# default-router 192.168.10.1
DHCP_SERVER(dhcp-config)# dns-server 1.1.1.1 9.9.9.9
DHCP_SERVER(dhcp-config)# lease 1
DHCP_SERVER(dhcp-config)# end

! Pada Router R2 yang menghadap klien (DHCP Relay):
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip address 192.168.10.1 255.255.255.0
R2(config-if)# ip helper-address 192.0.2.1
R2(config-if)# end
```

### 2. Cisco IOS: Pengamanan Switch Akses dengan DHCP Snooping
```cisco
SW1(config)# ip dhcp snooping
SW1(config)# ip dhcp snooping vlan 10,20
! Nonaktifkan penyisipan Option 82 kecuali DHCP relay/server hulu memang mengharapkannya
SW1(config)# no ip dhcp snooping information option

! Tandai HANYA uplink menuju server DHCP/router yang sah sebagai trusted
SW1(config)# interface GigabitEthernet0/24
SW1(config-if)# ip dhcp snooping trust

! Batasi laju paket DHCP pada port klien untrusted untuk mencegah serangan starvation
SW1(config)# interface range GigabitEthernet0/1 - 20
SW1(config-if-range)# ip dhcp snooping limit rate 15
SW1(config-if-range)# end
```

Verifikasi binding aktif pada switch:
```cisco
SW1# show ip dhcp snooping binding
```

### 3. Memeriksa Record DNS Secara Langsung dengan `dig`
`dig` (*Domain Information Groper*) adalah alat standar lintas platform untuk mengkueri DNS secara langsung serta memeriksa TTL, flag, dan jawaban otoritatif:

```bash
# Kueri record IPv4 (A) dan IPv6 (AAAA)
dig example.com A +short
dig example.com AAAA +short

# Kueri record Mail Exchanger (MX) dan SPF/TXT ke resolver tertentu (1.1.1.1)
dig @1.1.1.1 example.com MX +noall +answer
dig @1.1.1.1 example.com TXT +noall +answer

# Pencarian Reverse DNS (record PTR)
dig -x 1.1.1.1 +short

# Lacak rantai resolusi penuh dari Root → TLD → Authoritative server
dig +trace example.com
```

---

## Uji Pemahaman

1. **Dalam permintaan DHCP yang diteruskan (relayed) melintasi router, bagaimana server DHCP terpusat mengetahui pool subnet IP mana yang harus digunakan untuk menyewakan alamat?**
<details>
<summary>Lihat Jawaban</summary>
Router DHCP relay menuliskan IP antarmukanya sendiri yang menghadap klien ke dalam field <strong><code>giaddr</code> (Gateway IP Address)</strong> paket sebelum meneruskan permintaan unicast. Server DHCP mencocokkan <code>giaddr</code> tersebut dengan pool yang telah dikonfigurasi.
</details>

2. **Mengapa mengaktifkan `ip dhcp snooping` pada switch akses Cisco dapat merusak sewa DHCP yang sah jika Anda lupa menambahkan `no ip dhcp snooping information option`?**
<details>
<summary>Lihat Jawaban</summary>
Secara default, Cisco DHCP Snooping menyisipkan <strong>Option 82</strong> sambil membiarkan <code>giaddr</code> bernilai <code>0.0.0.0</code>. Router dan server DHCP Cisco IOS di hulu memperlakukan paket non-relayed yang membawa Option 82 sebagai tidak tepercaya dan membuangnya, kecuali Option 82 dinonaktifkan pada switch atau dipercaya secara eksplisit di hulu.
</details>

3. **Jenis record DNS mana yang memetakan alamat IPv4 kembali ke hostname, dan flag `dig` apa yang mengkuerinya secara otomatis?**
<details>
<summary>Lihat Jawaban</summary>
Record <strong><code>PTR</code> (Pointer)</strong> menyediakan resolusi reverse DNS, yang dikueri dengan rapi menggunakan <code>dig -x &lt;ip-address&gt;</code>.
</details>

---

## Bacaan Lanjutan

- [RFC 2131 — Dynamic Host Configuration Protocol (DHCP)](https://datatracker.ietf.org/doc/html/rfc2131)
- [RFC 1035 — Domain Names: Implementation and Specification](https://datatracker.ietf.org/doc/html/rfc1035)
- [Cisco — Configuring DHCP Snooping](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-9/configuration_guide/sec/b_179_sec_9200_cg/configuring_dhcp_snooping.html)
- **Latihan Praktik:** [Lab 03: DHCP Server & Relay Agent](/id/networking/03-labs/03-dhcp-and-relay-lab/)
- **Modul Berikutnya:** [05. Dasar-Dasar Firewall](/id/networking/02-intermediate/05-firewall-fundamentals/)
