---
title: "02. Server Laboratories"
linkTitle: "02. Server Labs"
description: "Practical, end-to-end server deployment labs for Debian 13 and Ubuntu 24.04: web servers, databases, DNS, containers, monitoring, and infrastructure services."
weight: 2
category: "Server Labs"
tags:

---

## Overview

Each lab is a **complete, production-style deployment** with:
- Step-by-step installation and configuration
- Security hardening (firewall, TLS, least privilege)
- Verification tests
- Troubleshooting common issues
- Cleanup/teardown instructions

---

## Lab Catalog

### Web & Application Servers

| Lab | Stack | Description | Time |
|-----|-------|-------------|------|
| [Nginx + PHP-FPM](./01-nginx-php-fpm.md) | Nginx, PHP 8.3, MariaDB | LEMP stack with virtual hosts, TLS, caching | 45 min |
| [Apache + mod_php](./02-apache-php.md) | Apache 2.4, PHP 8.3 | Traditional LAMP with `.htaccess`, mpm_event | 40 min |
| [Reverse Proxy & Load Balancing](./03-reverse-proxy-lb.md) | Nginx/HAProxy | Upstreams, health checks, SSL termination, rate limiting | 45 min |

### Databases

| Lab | Engine | Description | Time |
|-----|--------|-------------|------|
| [PostgreSQL 16 Primary/Replica](./04-postgresql-replication.md) | PostgreSQL 16 | Streaming replication, WAL archiving, `repmgr`, failover | 60 min |
| [MariaDB Galera Cluster](./05-mariadb-galera.md) | MariaDB 11 | Multi-master sync replication, `garbd`, split-brain handling | 60 min |
| [Redis Sentinel/Cluster](./06-redis-ha.md) | Redis 7 | Sentinel failover, Cluster mode, persistence tuning | 45 min |

### Identity & Directory

| Lab | Service | Description | Time |
|-----|---------|-------------|------|
| [OpenLDAP + SSSD](./07-openldap-sssd.md) | OpenLDAP, SSSD | Centralized auth, sudo rules, TLS, client enrollment | 50 min |
| [FreeIPA Server](./08-freeipa.md) | FreeIPA | Kerberos, LDAP, DNS, CA, HBAC, replica setup | 60 min |

### Infrastructure Services

| Lab | Service | Description | Time |
|-----|---------|-------------|------|
| [BIND9 Authoritative DNS](./09-bind9-dns.md) | BIND9 | Zones, DNSSEC, TSIG, views, secondary servers | 45 min |
| [Kea DHCP + DDNS](./10-kea-dhcp.md) | Kea DHCP | Subnets, reservations, DDNS updates to BIND9 | 40 min |
| [Chrony NTP (PTP optional)](./11-chrony-ntp.md) | Chrony | Stratum selection, NTS, PTP hardware timestamping | 30 min |

### Containers & Orchestration

| Lab | Platform | Description | Time |
|-----|----------|-------------|------|
| [Docker Engine + Compose](./12-docker-compose.md) | Docker, Compose | Rootless, networks, volumes, secrets, `compose.yml` v3.8 | 40 min |
| [Podman Rootless + Quadlet](./13-podman-quadlet.md) | Podman, systemd | Rootless containers, systemd integration, Quadlet units | 45 min |
| [Kubernetes (kubeadm) Single-Node](./14-k8s-single-node.md) | kubeadm, containerd | CP + worker, CNI (Cilium), Ingress, `kubectl` basics | 60 min |

### Monitoring & Observability

| Lab | Stack | Description | Time |
|-----|-------|-------------|------|
| [Prometheus + Grafana](./15-prometheus-grafana.md) | Prometheus, Grafana, node_exporter | Service discovery, alerting rules, dashboards, HA | 50 min |
| [Loki + Promtail + Grafana](./16-loki-logging.md) | Loki, Promtail | Log aggregation, labels, logql, retention | 40 min |

---

## Lab Environment Requirements

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| CPU | 2 vCPU | 4 vCPU |
| RAM | 4 GB | 8–16 GB |
| Disk | 30 GB | 60 GB SSD |
| Network | Bridged/NAT | Bridged + VLANs |
| OS | Debian 13 / Ubuntu 24.04 | Fresh install per lab |

> **Tip:** Use snapshots/checkpoints before each lab. Most labs are independent.

---

## How to Run Labs

1. **Provision VM** — fresh Debian 13 or Ubuntu 24.04
2. **Run bootstrap** (optional):
   ```bash
   curl -fsSL https://raw.githubusercontent.com/orchidlabs/lab-bootstrap/main/bootstrap.sh | sudo bash
   ```
3. **Follow lab guide** — each is self-contained
4. **Verify** — run the verification commands at the end
5. **Snapshot** — save state for reference
6. **Cleanup** — follow teardown or revert snapshot

---

## Related Sections

| Section | Focus |
|---------|-------|
| [01-fundamentals](../01-fundamentals/) | Prerequisite knowledge |
| [03-networking-security](../03-networking-security/) | Network config, firewall, SSH, TLS |
| [04-scripting-automation](../04-scripting-automation/) | Automate these labs with Ansible/Bash |
| [05-troubleshooting-references](../05-troubleshooting-references/) | Debug lab failures |

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*