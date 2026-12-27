---
title: "Networking"
linkTitle: "Networking"
weight: 20
description: "Progressive networking curriculum from Beginner foundations (OSI, IPv4/IPv6, subnetting, VLANs) to Intermediate routing, NAT, DNS/DHCP, firewalls, VPNs, troubleshooting, and Cisco IOS labs."
level: "Beginner to Intermediate"
tags: ["networking", "tcp-ip", "subnetting", "vlans", "routing", "security", "labs"]
---

Networking is the backbone of modern IT infrastructure, cloud computing, and cybersecurity. Whether you are administering Linux servers, diagnosing slow applications, or securing enterprise perimeters, understanding how packets move from source to destination is essential.

This domain is structured as a progressive **Beginner to Intermediate** learning track divided into three parts: core fundamentals, intermediate network engineering and security, and hands-on Cisco IOS labs.

## Curriculum Roadmap

```mermaid
flowchart LR
    P1["Part 1: Beginner Fundamentals<br/>Models · IPv4/IPv6 · Subnetting · Switching · VLANs"]
    P2["Part 2: Intermediate Networking<br/>Routing · OSPF · NAT · DNS/DHCP · Firewalls · VPNs · Troubleshooting · Zero Trust"]
    P3["Part 3: Practical Labs<br/>5 Hands-On Cisco IOS Labs"]

    P1 --> P2 --> P3
```

{{< cards columns="3" >}}
{{< card title="Part 1: Fundamentals" icon="network-wired" href="/networking/01-fundamentals/" params=`{"accent":"indigo","tags":["Beginner","6 Guides"]}` >}}
Start here to master LAN/WAN basics, OSI and TCP/IP models, IPv4/IPv6 addressing, binary subnetting, Ethernet switching, and 802.1Q VLANs.
{{< /card >}}

{{< card title="Part 2: Intermediate" icon="layers" href="/networking/02-intermediate/" params=`{"accent":"sky","tags":["Intermediate","8 Guides"]}` >}}
Build operational skills in IP routing, static and OSPF dynamic routing, NAT/PAT, DNS and DHCP, stateful firewalls, VPNs, structured troubleshooting, and Zero Trust segmentation.
{{< /card >}}

{{< card title="Part 3: Practical Labs" icon="flask" href="/networking/03-labs/" params=`{"accent":"emerald","tags":["Beginner to Intermediate","5 Labs"]}` >}}
Apply theory directly on Cisco IOS topologies covering VLANs, 802.1Q trunking, DHCP relay, multi-area OSPF, and Static NAT / PAT Overload.
{{< /card >}}
{{< /cards >}}

## Recommended Study Sequence

| Stage | Section | Focus Areas | Target Level |
| :--- | :--- | :--- | :--- |
| **1** | [01. Fundamentals](/networking/01-fundamentals/) | Core concepts, OSI/TCP-IP, IPv4/IPv6, CIDR subnetting, Ethernet/ARP, VLANs | Beginner |
| **2** | [03. Labs (01–02)](/networking/03-labs/) | Reinforce Layer 2 concepts with the VLAN and Trunking Cisco IOS labs | Beginner |
| **3** | [02. Intermediate](/networking/02-intermediate/) | Routing tables, static/OSPF routing, NAT/PAT, DNS/DHCP, firewalls, VPNs, troubleshooting, segmentation | Intermediate |
| **4** | [03. Labs (03–05)](/networking/03-labs/) | Practice Layer 3 services with DHCP Relay, OSPF, and Static NAT / PAT labs | Intermediate |

Ready to begin? Start with [01. Networking Fundamentals](/networking/01-fundamentals/01-networking-fundamentals/).

## MikroTik Practice Exams (CBT)

Test your networking and routing skills with our randomized 25-question CBT simulations (60-minute timer, instant topic analysis & explanations):

{{< cards columns="2" >}}
{{< card title="MikroTik Exam — Beginner" icon="network-wired" href="https://orchidlabs.pages.dev/mikrotik-beginner" params=`{"accent":"indigo","tags":["Beginner","25 Random Qs","67 Bank","60 min"]}` >}}
RouterOS fundamentals, DHCP/ARP, Bridging, Routing basics, Wireless, Firewall & NAT, QoS, and Tunnels — direct link: <code>orchidlabs.pages.dev/mikrotik-beginner</code>
{{< /card >}}

{{< card title="MikroTik Exam — Intermediate" icon="layers" href="https://orchidlabs.pages.dev/mikrotik-intermediate" params=`{"accent":"emerald","tags":["Intermediate","25 Random Qs","72 Bank","60 min"]}` >}}
Static & Policy Routing, ECMP, OSPF Multi-Area, VLAN 802.1Q/QinQ, and Tunnels (with topology diagrams) — direct link: <code>orchidlabs.pages.dev/mikrotik-intermediate</code>
{{< /card >}}
{{< /cards >}}
