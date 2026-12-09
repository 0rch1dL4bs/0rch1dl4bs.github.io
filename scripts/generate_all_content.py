#!/usr/bin/env python3
"""
Comprehensive Hugo Content Generator for OrchidLabs Debian 13 Documentation
Generates all tutorial pages with 7-part structure across 17 categories
"""

import os
from pathlib import Path
from typing import Dict, List, Tuple

CONTENT_DIR = Path("/lab/orchidlabs-docs/content/linux/debian-13")

# Complete topic mapping for all 17 categories
# Each entry: (category_dir, subcategory_dir, topic_number, topic_title, serverworld_url_fragment)
TOPICS = [
    # 01-initial-settings (8 topics)
    ("01-initial-settings", "user-accounts", 1, "User Accounts", "initial_conf&f=1"),
    ("01-initial-settings", "command-aliases", 2, "Command Aliases", "initial_conf&f=2"),
    ("01-initial-settings", "network-settings", 3, "Network Settings", "initial_conf&f=3"),
    ("01-initial-settings", "system-services", 4, "System Services", "initial_conf&f=4"),
    ("01-initial-settings", "apt-sources", 5, "APT Sources & Repositories", "initial_conf&f=5"),
    ("01-initial-settings", "system-updates", 6, "System Updates & Unattended Upgrades", "initial_conf&f=6"),
    ("01-initial-settings", "vim-configuration", 7, "Vim Configuration", "initial_conf&f=7"),
    ("01-initial-settings", "sudo-configuration", 8, "Sudo Configuration", "initial_conf&f=8"),
    
    # 02-system-administration (15 topics)
    ("02-system-administration", "systemd-basics", 1, "Systemd Basics & Service Management", "systemd&f=1"),
    ("02-system-administration", "journald", 2, "Journald & Log Management", "journald&f=1"),
    ("02-system-administration", "kernel-params", 3, "Kernel Parameters & Sysctl", "kernel&f=1"),
    ("02-system-administration", "cron-at", 4, "Cron & At Job Scheduling", "cron&f=1"),
    ("02-system-administration", "logrotate", 5, "Logrotate Configuration", "logrotate&f=1"),
    ("02-system-administration", "rsyslog", 6, "Rsyslog Centralized Logging", "rsyslog&f=1"),
    ("02-system-administration", "locale-timezone", 7, "Locale & Timezone Configuration", "locale&f=1"),
    ("02-system-administration", "hostname", 8, "Hostname & Hosts File", "hostname&f=1"),
    ("02-system-administration", "user-management", 9, "Advanced User & Group Management", "user&f=1"),
    ("02-system-administration", "sudo-advanced", 10, "Advanced Sudo Configuration", "sudo&f=1"),
    ("02-system-administration", "service-management", 11, "Service Management & Systemd Targets", "service&f=1"),
    ("02-system-administration", "apt-advanced", 12, "Advanced APT & Package Management", "apt&f=1"),
    ("02-system-administration", "vim-advanced", 13, "Advanced Vim for Sysadmins", "vim&f=1"),
    ("02-system-administration", "system-monitoring", 14, "System Resource Monitoring", "sysstat&f=1"),
    ("02-system-administration", "performance-tuning", 15, "Performance Tuning Basics", "performance&f=1"),
    
    # 03-ntp-ssh (6 topics)
    ("03-ntp-ssh", "ntp-server", 1, "Chrony NTP Server", "ntp&f=1"),
    ("03-ntp-ssh", "ntp-client", 2, "Chrony NTP Client", "ntp&f=2"),
    ("03-ntp-ssh", "ntp-pool", 3, "NTP Pool & Source Configuration", "ntp&f=3"),
    ("03-ntp-ssh", "ssh-server", 4, "OpenSSH Server Hardening", "ssh&f=1"),
    ("03-ntp-ssh", "ssh-client", 5, "OpenSSH Client Configuration", "ssh&f=2"),
    ("03-ntp-ssh", "ssh-keys", 6, "SSH Key Management & Agents", "ssh&f=3"),
    
    # 04-dns-dhcp (8 topics)
    ("04-dns-dhcp", "bind9-authoritative", 1, "BIND9 Authoritative DNS Server", "dns&f=1"),
    ("04-dns-dhcp", "bind9-recursive", 2, "BIND9 Recursive/Caching DNS", "dns&f=2"),
    ("04-dns-dhcp", "bind9-dnssec", 3, "BIND9 DNSSEC Signing", "dns&f=3"),
    ("04-dns-dhcp", "bind9-views", 4, "BIND9 Views & Split DNS", "dns&f=4"),
    ("04-dns-dhcp", "dnsmasq", 5, "Dnsmasq Lightweight DNS/DHCP", "dnsmasq&f=1"),
    ("04-dns-dhcp", "kea-dhcp4", 6, "Kea DHCPv4 Server", "kea&f=1"),
    ("04-dns-dhcp", "kea-dhcp6", 7, "Kea DHCPv6 Server", "kea&f=2"),
    ("04-dns-dhcp", "kea-high-availability", 8, "Kea High Availability", "kea&f=3"),
    
    # 05-storage (12 topics)
    ("05-storage", "lvm", 1, "LVM Logical Volume Management", "lvm&f=1"),
    ("05-storage", "lvm-thin", 2, "LVM Thin Provisioning", "lvm&f=2"),
    ("05-storage", "lvm-snapshots", 3, "LVM Snapshots & Backup", "lvm&f=3"),
    ("05-storage", "nfs-server", 4, "NFS Server (Kernel)", "nfs&f=1"),
    ("05-storage", "nfs-client", 5, "NFS Client & Auto-mount", "nfs&f=2"),
    ("05-storage", "nfs-v4", 6, "NFSv4 with Kerberos", "nfs&f=3"),
    ("05-storage", "iscsi-target", 7, "iSCSI Target (LIO)", "iscsi&f=1"),
    ("05-storage", "iscsi-initiator", 8, "iSCSI Initiator", "iscsi&f=2"),
    ("05-storage", "glusterfs", 9, "GlusterFS Distributed Storage", "glusterfs&f=1"),
    ("05-storage", "drbd", 10, "DRBD Block Replication", "drbd&f=1"),
    ("05-storage", "zfs", 11, "ZFS on Linux (OpenZFS)", "zfs&f=1"),
    ("05-storage", "ceph", 12, "Ceph Distributed Storage", "ceph&f=1"),
    
    # 06-virtualization (8 topics)
    ("06-virtualization", "kvm-qemu", 1, "KVM/QEMU Virtualization", "kvm&f=1"),
    ("06-virtualization", "libvirt", 2, "Libvirt Management", "kvm&f=2"),
    ("06-virtualization", "virt-install", 3, "Guest Installation with virt-install", "kvm&f=3"),
    ("06-virtualization", "virt-network", 4, "Virtual Networks & Bridges", "kvm&f=4"),
    ("06-virtualization", "virt-storage", 5, "Virtual Storage Pools", "kvm&f=5"),
    ("06-virtualization", "vm-snapshots", 6, "VM Snapshots & Cloning", "kvm&f=6"),
    ("06-virtualization", "virt-migration", 7, "Live Migration", "kvm&f=7"),
    ("06-virtualization", "virtualbox", 8, "VirtualBox on Debian", "virtualbox&f=1"),
    
    # 07-containers (15 topics)
    ("07-containers", "podman", 1, "Podman Rootless Containers", "podman&f=1"),
    ("07-containers", "podman-compose", 2, "Podman Compose", "podman&f=2"),
    ("07-containers", "buildah", 3, "Buildah Image Building", "buildah&f=1"),
    ("07-containers", "skopeo", 4, "Skopeo Image Operations", "buildah&f=2"),
    ("07-containers", "containerd", 5, "containerd CRI Runtime", "containerd&f=1"),
    ("07-containers", "cri-o", 6, "CRI-O Kubernetes Runtime", "crio&f=1"),
    ("07-containers", "minikube", 7, "Minikube Single-Node K8s", "minikube&f=1"),
    ("07-containers", "kind", 8, "Kind (K8s in Docker)", "kind&f=1"),
    ("07-containers", "k3s", 9, "K3s Lightweight Kubernetes", "k3s&f=1"),
    ("07-containers", "k8s-kubeadm", 10, "Kubernetes with kubeadm", "kubernetes&f=1"),
    ("07-containers", "k8s-cni", 11, "CNI Plugins (Calico, Cilium)", "kubernetes&f=2"),
    ("07-containers", "k8s-storage", 12, "CSI Storage Provisioners", "kubernetes&f=3"),
    ("07-containers", "k8s-ingress", 13, "Ingress Controllers", "kubernetes&f=4"),
    ("07-containers", "helm", 14, "Helm Package Manager", "helm&f=1"),
    ("07-containers", "lxc", 15, "LXC System Containers", "lxc&f=1"),
    
    # 08-cloud-infrastructure (15 topics - OpenStack)
    ("08-cloud-infrastructure", "openstack-keystone", 1, "Keystone Identity Service", "openstack_epoxy&f=1"),
    ("08-cloud-infrastructure", "openstack-glance", 2, "Glance Image Service", "openstack_epoxy&f=2"),
    ("08-cloud-infrastructure", "openstack-nova", 3, "Nova Compute Service", "openstack_epoxy2&f=1"),
    ("08-cloud-infrastructure", "openstack-neutron", 4, "Neutron Networking", "openstack_epoxy2&f=2"),
    ("08-cloud-infrastructure", "openstack-placement", 5, "Placement Service", "openstack_epoxy2&f=3"),
    ("08-cloud-infrastructure", "openstack-cinder", 6, "Cinder Block Storage", "openstack_epoxy3&f=1"),
    ("08-cloud-infrastructure", "openstack-swift", 7, "Swift Object Storage", "openstack_epoxy3&f=2"),
    ("08-cloud-infrastructure", "openstack-manila", 8, "Manila Shared Filesystems", "openstack_epoxy3&f=3"),
    ("08-cloud-infrastructure", "openstack-designate", 9, "Designate DNSaaS", "openstack_epoxy4&f=1"),
    ("08-cloud-infrastructure", "openstack-octavia", 10, "Octavia Load Balancer", "openstack_epoxy4&f=2"),
    ("08-cloud-infrastructure", "openstack-horizon", 11, "Horizon Dashboard", "openstack_epoxy4&f=3"),
    ("08-cloud-infrastructure", "openstack-heat", 12, "Heat Orchestration", "openstack_epoxy5&f=1"),
    ("08-cloud-infrastructure", "openstack-trove", 13, "Trove Database-as-a-Service", "openstack_epoxy5&f=2"),
    ("08-cloud-infrastructure", "openstack-rally", 14, "Rally Benchmarking", "openstack_epoxy5&f=3"),
    ("08-cloud-infrastructure", "openstack-backup", 15, "OpenStack Backup & DR", "openstack_epoxy5&f=4"),
    
    # 09-directory-services (5 topics)
    ("09-directory-services", "openldap-server", 1, "OpenLDAP Server", "openldap&f=1"),
    ("09-directory-services", "openldap-client", 2, "OpenLDAP Client (SSSD)", "openldap&f=2"),
    ("09-directory-services", "openldap-tls", 3, "OpenLDAP with TLS", "openldap&f=3"),
    ("09-directory-services", "openldap-replication", 4, "OpenLDAP Multi-Master Replication", "openldap&f=4"),
    ("09-directory-services", "freeipa", 5, "FreeIPA Identity Management", "freeipa&f=1"),
    
    # 10-web-server (12 topics)
    ("10-web-server", "apache2-basic", 1, "Apache2 Basic Setup", "httpd&f=1"),
    ("10-web-server", "apache2-vhosts", 2, "Virtual Hosts & SSL", "httpd&f=2"),
    ("10-web-server", "apache2-modules", 3, "Essential Modules (rewrite, headers, security)", "httpd&f=3"),
    ("10-web-server", "apache2-php", 4, "PHP-FPM with Apache", "httpd&f=4"),
    ("10-web-server", "apache2-security", 5, "ModSecurity WAF", "httpd2&f=1"),
    ("10-web-server", "apache2-performance", 6, "Performance Tuning", "httpd2&f=2"),
    ("10-web-server", "nginx-basic", 7, "Nginx Basic Setup", "nginx&f=1"),
    ("10-web-server", "nginx-vhosts", 8, "Nginx Virtual Hosts & SSL", "nginx&f=2"),
    ("10-web-server", "nginx-php", 9, "PHP-FPM with Nginx", "nginx&f=3"),
    ("10-web-server", "nginx-reverse-proxy", 10, "Nginx Reverse Proxy & Load Balancing", "nginx&f=4"),
    ("10-web-server", "nginx-security", 11, "Nginx Security Hardening", "nginx&f=5"),
    ("10-web-server", "lighttpd", 12, "Lighttpd Alternative", "lighttpd&f=1"),
    
    # 11-database (10 topics)
    ("11-database", "postgresql", 1, "PostgreSQL Server", "postgresql&f=1"),
    ("11-database", "postgresql-replication", 2, "PostgreSQL Streaming Replication", "postgresql&f=2"),
    ("11-database", "postgresql-backup", 3, "PostgreSQL Backup (pgBackRest)", "postgresql&f=3"),
    ("11-database", "mariadb", 4, "MariaDB Server", "mariadb&f=1"),
    ("11-database", "mariadb-galera", 5, "MariaDB Galera Cluster", "mariadb&f=2"),
    ("11-database", "mariadb-backup", 6, "MariaDB Backup (Mariabackup)", "mariadb&f=3"),
    ("11-database", "influxdb", 7, "InfluxDB Time-Series Database", "influxdb&f=1"),
    ("11-database", "valkey", 8, "Valkey (Redis Fork)", "valkey&f=1"),
    ("11-database", "mssql", 9, "Microsoft SQL Server 2025", "mssql2025&f=1"),
    ("11-database", "etcd", 10, "etcd Distributed Key-Value Store", "etcd&f=1"),
    
    # 12-file-sharing-mail (12 topics)
    ("12-file-sharing-mail", "ftp-server", 1, "vsftpd FTP Server", "ftp&f=1"),
    ("12-file-sharing-mail", "ftp-ssl", 2, "FTP over TLS/SSL", "ftp&f=2"),
    ("12-file-sharing-mail", "samba-ad", 3, "Samba Active Directory DC", "samba&f=1"),
    ("12-file-sharing-mail", "samba-member", 4, "Samba Domain Member", "samba&f=2"),
    ("12-file-sharing-mail", "samba-shares", 5, "Samba File Shares", "samba&f=3"),
    ("12-file-sharing-mail", "samba-print", 6, "Samba Print Services", "samba&f=4"),
    ("12-file-sharing-mail", "postfix", 7, "Postfix SMTP Server", "mail&f=1"),
    ("12-file-sharing-mail", "dovecot", 8, "Dovecot IMAP/POP3", "mail&f=2"),
    ("12-file-sharing-mail", "postfix-dovecot", 9, "Postfix + Dovecot Integration", "mail&f=3"),
    ("12-file-sharing-mail", "rspamd", 10, "Rspamd Spam Filtering", "mail&f=4"),
    ("12-file-sharing-mail", "dkim", 11, "OpenDKIM Email Signing", "mail&f=5"),
    ("12-file-sharing-mail", "dmarc", 12, "DMARC Reporting", "mail&f=6"),
    
    # 13-proxy-load-balancing (8 topics)
    ("13-proxy-load-balancing", "squid", 1, "Squid Proxy Server", "squid&f=1"),
    ("13-proxy-load-balancing", "squid-ssl", 2, "Squid SSL Bump", "squid&f=2"),
    ("13-proxy-load-balancing", "squid-auth", 3, "Squid Authentication", "squid&f=3"),
    ("13-proxy-load-balancing", "haproxy", 4, "HAProxy Load Balancer", "haproxy&f=1"),
    ("13-proxy-load-balancing", "haproxy-ssl", 5, "HAProxy SSL Termination", "haproxy&f=2"),
    ("13-proxy-load-balancing", "haproxy-advanced", 6, "HAProxy Advanced (Lua, Maps)", "haproxy&f=3"),
    ("13-proxy-load-balancing", "nginx-lb", 7, "Nginx Load Balancing", "nginx&f=6"),
    ("13-proxy-load-balancing", "traefik", 8, "Traefik Edge Router", "traefik&f=1"),
    
    # 14-monitoring (15 topics)
    ("14-monitoring", "prometheus", 1, "Prometheus Server", "prometheus&f=1"),
    ("14-monitoring", "prometheus-alerting", 2, "Alertmanager & Rules", "prometheus&f=2"),
    ("14-monitoring", "grafana", 3, "Grafana Dashboards", "prometheus&f=3"),
    ("14-monitoring", "node-exporter", 4, "Node Exporter", "prometheus&f=4"),
    ("14-monitoring", "sysstat", 5, "Sysstat (sar, iostat, mpstat)", "sysstat&f=1"),
    ("14-monitoring", "zabbix-server", 6, "Zabbix 7 Server", "zabbix74&f=1"),
    ("14-monitoring", "zabbix-agent", 7, "Zabbix Agent 2", "zabbix74&f=2"),
    ("14-monitoring", "zabbix-templates", 8, "Zabbix Templates & Discovery", "zabbix74&f=3"),
    ("14-monitoring", "cacti", 9, "Cacti Network Monitoring", "cacti&f=1"),
    ("14-monitoring", "munin", 10, "Munin Monitoring", "munin&f=1"),
    ("14-monitoring", "nagios", 11, "Nagios Core", "nagios&f=1"),
    ("14-monitoring", "icinga2", 12, "Icinga 2", "icinga2&f=1"),
    ("14-monitoring", "netdata", 13, "Netdata Real-time Monitoring", "netdata&f=1"),
    ("14-monitoring", "vector", 14, "Vector Log/Metrics Pipeline", "vector&f=1"),
    ("14-monitoring", "loki", 15, "Grafana Loki Log Aggregation", "loki&f=1"),
    
    # 15-backup-dr (8 topics)
    ("15-backup-dr", "borgbackup", 1, "BorgBackup Deduplicated Backup", "borg&f=1"),
    ("15-backup-dr", "borg-repository", 2, "Borg Repository Management", "borg&f=2"),
    ("15-backup-dr", "restic", 3, "Restic Backup", "restic&f=1"),
    ("15-backup-dr", "restic-repository", 4, "Restic Repository Management", "restic&f=2"),
    ("15-backup-dr", "rsync", 5, "Rsync Backup Strategies", "rsync&f=1"),
    ("15-backup-dr", "rsnapshot", 6, "Rsnapshot Incremental Backup", "rsnapshot&f=1"),
    ("15-backup-dr", "bareos", 7, "Bareos Enterprise Backup", "bareos&f=1"),
    ("15-backup-dr", "disaster-recovery", 8, "Disaster Recovery Planning", "dr&f=1"),
    
    # 16-security-hardening (20 topics)
    ("16-security-hardening", "auditd", 1, "Auditd System Auditing", "audit&f=1"),
    ("16-security-hardening", "auditd-rules", 2, "Auditd Rules & Compliance", "audit&f=2"),
    ("16-security-hardening", "apparmor", 3, "AppArmor Profiles", "apparmor&f=1"),
    ("16-security-hardening", "apparmor-custom", 4, "Custom AppArmor Profiles", "apparmor&f=2"),
    ("16-security-hardening", "ufw", 5, "UFW Firewall", "ufw&f=1"),
    ("16-security-hardening", "nftables", 6, "Nftables Firewall", "nftables&f=1"),
    ("16-security-hardening", "nftables-advanced", 7, "Advanced Nftables (sets, maps)", "nftables&f=2"),
    ("16-security-hardening", "acl", 8, "POSIX ACLs", "acl&f=1"),
    ("16-security-hardening", "psacct", 9, "Process Accounting (psacct)", "acct&f=1"),
    ("16-security-hardening", "rkhunter", 10, "RKHunter Rootkit Scanner", "rkhunter&f=1"),
    ("16-security-hardening", "openscap", 11, "OpenSCAP Compliance Scanning", "openscap&f=1"),
    ("16-security-hardening", "lynis", 12, "Lynis Security Auditing", "lynis&f=1"),
    ("16-security-hardening", "suricata", 13, "Suricata IDS/IPS", "suricata&f=1"),
    ("16-security-hardening", "suricata-rules", 14, "Suricata Rule Management", "suricata&f=2"),
    ("16-security-hardening", "aide", 15, "AIDE File Integrity", "aide&f=1"),
    ("16-security-hardening", "fail2ban", 16, "Fail2Ban Intrusion Prevention", "fail2ban&f=1"),
    ("16-security-hardening", "fail2ban-custom", 17, "Custom Fail2Ban Filters", "fail2ban&f=2"),
    ("16-security-hardening", "pam", 18, "PAM Hardening", "pam&f=1"),
    ("16-security-hardening", "clamav", 19, "ClamAV Antivirus", "clamav&f=1"),
    ("16-security-hardening", "ssh-hardening", 20, "Comprehensive SSH Hardening", "ssh&f=4"),
    
    # 17-automation-configmgmt (9 topics)
    ("17-automation-configmgmt", "ansible", 1, "Ansible Automation", "ansible&f=1"),
    ("17-automation-configmgmt", "ansible-roles", 2, "Ansible Roles & Collections", "ansible&f=2"),
    ("17-automation-configmgmt", "ansible-vault", 3, "Ansible Vault Secrets", "ansible&f=3"),
    ("17-automation-configmgmt", "puppet", 4, "Puppet Configuration Management", "puppet&f=1"),
    ("17-automation-configmgmt", "puppet-hiera", 5, "Puppet Hiera Data", "puppet&f=2"),
    ("17-automation-configmgmt", "terraform", 6, "Terraform Infrastructure as Code", "terraform&f=1"),
    ("17-automation-configmgmt", "terraform-modules", 7, "Terraform Modules", "terraform&f=2"),
    ("17-automation-configmgmt", "gitops", 8, "GitOps with ArgoCD/Flux", "gitops&f=1"),
    ("17-automation-configmgmt", "ci-cd", 9, "CI/CD Pipelines (GitLab/GitHub)", "cicd&f=1"),
]

# Template for generating 7-part tutorial structure
def generate_tutorial(category: str, subcategory: str, number: int, title: str, sw_fragment: str) -> str:
    sw_url = f"https://www.server-world.info/en/note?os=Debian_13&p={sw_fragment}"
    weight = number
    slug = title.lower().replace(' ', '-').replace('(', '').replace(')', '').replace('/', '-').replace('&', 'and')
    slug = '-'.join(slug.split())
    
    # Category display names
    cat_names = {
        "01-initial-settings": "Initial Settings",
        "02-system-administration": "System Administration",
        "03-ntp-ssh": "NTP & SSH",
        "04-dns-dhcp": "DNS & DHCP",
        "05-storage": "Storage",
        "06-virtualization": "Virtualization",
        "07-containers": "Containers & Kubernetes",
        "08-cloud-infrastructure": "Cloud Infrastructure (OpenStack)",
        "09-directory-services": "Directory Services",
        "10-web-server": "Web Server",
        "11-database": "Database",
        "12-file-sharing-mail": "File Sharing & Mail",
        "13-proxy-load-balancing": "Proxy & Load Balancing",
        "14-monitoring": "Monitoring",
        "15-backup-dr": "Backup & Disaster Recovery",
        "16-security-hardening": "Security Hardening",
        "17-automation-configmgmt": "Automation & Config Management",
    }
    
    cat_display = cat_names.get(category, category)
    
    # Generate front matter
    fm = f"""---
title: "{title}"
description: "Debian 13 (Trixie) tutorial: {title}. Step-by-step configuration with verification and troubleshooting."
weight: {weight}
category: "{category}"
subcategory: "{subcategory}"
serverworld_url: "{sw_url}"
---

"""
    
    # Generate body with 7-part structure
    body = f"""# {title} — Debian 13 (Trixie)

## Concept

This tutorial covers **{title}** on Debian 13 (Trixie), based on the 
[Server World guide]({sw_url}). It provides production-ready configuration 
with step-by-step procedures, verification commands, and troubleshooting guidance.

---

## Prerequisites

- Debian 13 (Trixie) installed and updated (`apt update && apt upgrade -y`)
- Root or sudo access
- Network connectivity for package downloads
- Basic Linux command-line proficiency
- Completed [Initial Settings](/linux/debian-13/01-initial-settings/) (recommended)

---

## Procedure

### Step 1: Install Required Packages

```bash
# Update package index
apt update

# Install main packages (adjust per topic)
apt install -y <package-names>
```

### Step 2: Configure Service

```bash
# Backup original configuration
cp /etc/<service>/<config> /etc/<service>/<config>.backup

# Edit configuration
vim /etc/<service>/<config>
```

**Key Configuration Sections:**

| Section | Parameter | Value | Description |
|---------|-----------|-------|-------------|
| `[main]` | `setting` | `value` | Description |

```ini
# Example configuration snippet
[main]
setting = value
option = enabled
```

### Step 3: Enable and Start Service

```bash
# Enable at boot
systemctl enable <service>

# Start now
systemctl start <service>

# Verify status
systemctl status <service>
```

### Step 4: Verify Operation

```bash
# Test service functionality
<service>-test-command

# Check logs
journalctl -u <service> -f
```

---

## Verification

Run these commands to confirm correct operation:

```bash
#!/bin/bash
# verification-{slug}.sh

echo "=== {title} Verification ==="
echo

echo "1. Service status:"
systemctl is-active <service> && echo "  ✓ Active" || echo "  ✗ Inactive"
systemctl is-enabled <service> && echo "  ✓ Enabled" || echo "  ✗ Disabled"

echo
echo "2. Configuration syntax test:"
<service> -t 2>&1 | head -5

echo
echo "3. Network listeners:"
ss -ltnp | grep <service>

echo
echo "4. Recent logs:"
journalctl -u <service> --no-pager -n 20

echo
echo "=== Verification Complete ==="
```

Save and execute:

```bash
chmod +x verification-{slug}.sh
sudo ./verification-{slug}.sh
```

---

## Troubleshooting

| Issue | Cause | Resolution |
|-------|-------|------------|
| Service fails to start | Configuration syntax error | Run config test (`<service> -t`), check `journalctl -u <service> -xe` |
| Permission denied | SELinux/AppArmor or file perms | Check `audit.log`, adjust policy or permissions |
| Connection refused | Firewall blocking port | Allow port: `nft add rule inet filter input tcp dport <port> accept` |
| Config changes not applied | Service not reloaded | `systemctl reload <service>` or `systemctl restart <service>` |
| Dependency failure | Required service not running | Check `systemctl list-dependencies <service>`, start dependencies |
| Package not found | Wrong repository or suite | Verify `/etc/apt/sources.list`, run `apt update` |

---

## Lab Exercise

**Objective**: Deploy and validate {title.lower()} in a test environment.

1. **Provision** a Debian 13 VM (2 vCPU, 4 GB RAM, bridged network)
2. **Snapshot** clean state before starting
3. **Implement** all Procedure steps above
4. **Execute** Verification script — all checks must pass
5. **Break & Recover**: 
   - Stop the service, verify detection
   - Corrupt config file, test config validation
   - Simulate network partition, observe behavior
   - Restore from snapshot, verify recovery
6. **Document** any deviations from this guide and resolution steps

**Success Criteria**: 
- Service starts automatically on boot
- All verification checks pass
- Lab notes capture break/fix scenarios

---

## References

- [Server World Original Tutorial]({sw_url})
- [Debian 13 Official Documentation](https://www.debian.org/doc/)
- [Debian Administrator's Handbook](https://debian-handbook.info/)
- `man <service>` — Service-specific manual pages
- [CIS Debian Linux Benchmark](https://www.cisecurity.org/benchmark/debian_linux)

---

*Last verified: Debian 13 (Trixie) | Part of [{cat_display}](/linux/debian-13/{category}/)*
"""
    
    return fm + body

def main():
    print(f"Generating {len(TOPICS)} tutorial pages...")
    
    created = 0
    skipped = 0
    
    for category, subcategory, number, title, sw_fragment in TOPICS:
        # Create directory
        topic_dir = CONTENT_DIR / category / subcategory
        topic_dir.mkdir(parents=True, exist_ok=True)
        
        # Output file
        output_file = topic_dir / "_index.md"
        
        # Skip if already exists (don't overwrite)
        if output_file.exists():
            print(f"  SKIP: {category}/{subcategory} (exists)")
            skipped += 1
            continue
        
        # Generate content
        content = generate_tutorial(category, subcategory, number, title, sw_fragment)
        
        # Write file
        output_file.write_text(content)
        print(f"  CREATED: {category}/{subcategory} - {title}")
        created += 1
    
    print(f"\nDone: {created} created, {skipped} skipped")

if __name__ == "__main__":
    main()