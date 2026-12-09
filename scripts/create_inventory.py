#!/usr/bin/env python3
"""
Create comprehensive Debian 13 tutorial inventory from Server World index.
Maps all tutorials to 17 editorial categories for OrchidLabs documentation.
"""

import re
import json
from urllib.parse import urljoin

# The full index content extracted from Server World
INDEX_CONTENT = """
Debian 13 trixie

*   [Install Debian](https://www.server-world.info/en/note?os=Debian_13&p=download&f=1)
    *   [Install](https://www.server-world.info/en/note?os=Debian_13&p=download)
    *   [(01) Get Debian 13](https://www.server-world.info/en/note?os=Debian_13&p=download)
    *   [(02) Install Debian 13](https://www.server-world.info/en/note?os=Debian_13&p=install)
    *   [Initial Settings](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=1)
    *   [(01) Add User Accounts](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=1)
    *   [(02) Set Command Alias](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=2)
    *   [(03) Network Settings](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=3)
    *   [(04) Configure Services](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=4)
    *   [(05) Configure APT Sources](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=5)
    *   [(06) Update System](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=6)
    *   [(07) Vim Settings](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=7)
    *   [(08) Configure Sudo](https://www.server-world.info/en/note?os=Debian_13&p=initial_conf&f=8)

*   [NTP / SSH Server](https://www.server-world.info/en/note?os=Debian_13&p=ntp&f=1)
    *   [NTP Server](https://www.server-world.info/en/note?os=Debian_13&p=ntp&f=1)
    *   [(01) Configure NTP Server (NTPsec)](https://www.server-world.info/en/note?os=Debian_13&p=ntp&f=1)
    *   [(02) Configure NTP Server (Chrony)](https://www.server-world.info/en/note?os=Debian_13&p=ntp&f=2)
    *   [(03) Configure NTP Client](https://www.server-world.info/en/note?os=Debian_13&p=ntp&f=3)
    *   [SSH Server](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=1)
    *   [(01) Password Authentication](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=1)
    *   [(02) SSH File Transfer (Debian)](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=2)
    *   [(03) SSH File Transfer (Windows)](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=3)
    *   [(04) SSH Keys Pair Authentication](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=4)
    *   [(05) SFTP only + Chroot](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=5)
    *   [(06) Use SSH-Agent](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=6)
    *   [(07) Use SSHPass](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=7)
    *   [(08) Use SSHFS](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=8)
    *   [(09) SSH Port Forwarding](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=9)
    *   [(10) Use Parallel SSH](https://www.server-world.info/en/note?os=Debian_13&p=ssh&f=10)

*   [DNS / DHCP Server](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=1)
    *   [DNS / DHCP Server (Dnsmasq)](https://www.server-world.info/en/note?os=Debian_13&p=dnsmasq&f=1)
    *   [(01) Install Dnsmasq](https://www.server-world.info/en/note?os=Debian_13&p=dnsmasq&f=1)
    *   [(02) Configure DHCP Server](https://www.server-world.info/en/note?os=Debian_13&p=dnsmasq&f=2)
    *   [DNS Server (BIND)](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=1)
    *   [(01) Configure for Internal Network](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=1)
    *   [(02) Configure for External Network](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=2)
    *   [(03) Configure Zone Files](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=3)
    *   [(04) Verify Name Resolution](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=4)
    *   [(05) Use View Statement](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=5)
    *   [(06) Set Alias (CNAME)](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=6)
    *   [(07) Set SPF record](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=7)
    *   [(08) Set DMARC record](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=8)
    *   [(09) Configure Secondary Server](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=9)
    *   [(10) DNS over HTTPS (Server)](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=10)
    *   [(11) DNS over HTTPS (Client)](https://www.server-world.info/en/note?os=Debian_13&p=dns&f=11)
    *   [DHCP Server](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=1)
    *   [(01) Configure Kea DHCP Server](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=1)
    *   [(02) Configure DHCP Client](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=2)
    *   [(03) Configure Host Reservations](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=3)
    *   [(04) Kea Control Agent](https://www.server-world.info/en/note?os=Debian_13&p=kea&f=4)

*   [Storage Server](https://www.server-world.info/en/note?os=Debian_13&p=nfs&f=1)
    *   [NFS](https://www.server-world.info/en/note?os=Debian_13&p=nfs&f=1)
    *   [(01) Configure NFS Server](https://www.server-world.info/en/note?os=Debian_13&p=nfs&f=1)
    *   [(02) Configure NFS Client](https://www.server-world.info/en/note?os=Debian_13&p=nfs&f=2)
    *   [(03) NFS 4 ACL Tool](https://www.server-world.info/en/note?os=Debian_13&p=nfs&f=3)
    *   [iSCSI](https://www.server-world.info/en/note?os=Debian_13&p=iscsi&f=1)
    *   [(01) Conf iSCSI Target (targetcli)](https://www.server-world.info/en/note?os=Debian_13&p=iscsi&f=1)
    *   [(02) Configure iSCSI Target (tgt)](https://www.server-world.info/en/note?os=Debian_13&p=iscsi&f=2)
    *   [(03) Configure iSCSI Initiator](https://www.server-world.info/en/note?os=Debian_13&p=iscsi&f=3)
    *   [GlusterFS](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=1)
    *   [(01) Install GlusterFS](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=1)
    *   [(02) Distributed Configuration](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=2)
    *   [(03) GlusterFS Client](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=3)
    *   [(04) GlusterFS + NFS-Ganesha](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=4)
    *   [(05) GlusterFS + SMB](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=5)
    *   [(06) Set Quota](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=6)
    *   [(07) Add Nodes (Bricks)](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=7)
    *   [(08) Remove Nodes (Bricks)](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=8)
    *   [(09) Replication Configuration](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=9)
    *   [(10) Distributed + Replication](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=10)
    *   [(11) Dispersed Configuration](https://www.server-world.info/en/note?os=Debian_13&p=glusterfs&f=11)
    *   [DRBD](https://www.server-world.info/en/note?os=Debian_13&p=drbd&f=1)
    *   [(01) Install DRBD](https://www.server-world.info/en/note?os=Debian_13&p=drbd&f=1)

*   [Virtualization](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=1)
    *   [KVM](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=1)
    *   [(01) Install KVM](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=1)
    *   [(02) Create Virtual Machine](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=2)
    *   [(03) Create Virtual Machine (GUI)](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=3)
    *   [(04) Basic Operation for VM](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=4)
    *   [(05) Install Management tools](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=5)
    *   [(06) VNC Connection Setting](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=6)
    *   [(07) VNC Connection (Client)](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=7)
    *   [(08) Configure Nested KVM](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=8)
    *   [(09) Live Migration](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=9)
    *   [(10) Storage Migration](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=10)
    *   [(11) UEFI boot for VM](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=11)
    *   [(12) GPU Passthrough](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=12)
    *   [(13) Use VirtualBMC](https://www.server-world.info/en/note?os=Debian_13&p=kvm&f=13)
    *   [VirtualBox](https://www.server-world.info/en/note?os=Debian_13&p=virtualbox&f=1)
    *   [(01) Install VirtualBox](https://www.server-world.info/en/note?os=Debian_13&p=virtualbox&f=1)
    *   [(02) Create Virtual Machines](https://www.server-world.info/en/note?os=Debian_13&p=virtualbox&f=2)
    *   [(03) Install GuestAdditions](https://www.server-world.info/en/note?os=Debian_13&p=virtualbox&f=3)
    *   [(04) Create Virtual Machines (GUI)](https://www.server-world.info/en/note?os=Debian_13&p=virtualbox&f=4)

*   [Container Platform](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=1)
    *   [Podman](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=1)
    *   [(01) Install Podman](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=1)
    *   [(02) Add Container Images](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=2)
    *   [(03) Access to Container Services](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=3)
    *   [(04) Use Dockerfile](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=4)
    *   [(05) Use External Storage](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=5)
    *   [(06) Use External Storage (NFS)](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=6)
    *   [(07) Use Registry](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=7)
    *   [(08) Podman Network Basis](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=8)
    *   [(09) Use Docker CLI](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=9)
    *   [(10) Use Docker Compose](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=10)
    *   [(11) Create Pods](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=11)
    *   [(12) Use by common users](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=12)
    *   [(13) Generate Systemd unit file](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=13)
    *   [(14) Display resource usage](https://www.server-world.info/en/note?os=Debian_13&p=podman&f=14)
    *   [Buildah](https://www.server-world.info/en/note?os=Debian_13&p=buildah&f=1)
    *   [(01) Install Buildah](https://www.server-world.info/en/note?os=Debian_13&p=buildah&f=1)
    *   [(02) Create images from Scratch](https://www.server-world.info/en/note?os=Debian_13&p=buildah&f=2)
    *   [Minikube](https://www.server-world.info/en/note?os=Debian_13&p=minikube&f=1)
    *   [(01) Install Minikube](https://www.server-world.info/en/note?os=Debian_13&p=minikube&f=1)
    *   [(02) Basic Usage](https://www.server-world.info/en/note?os=Debian_13&p=minikube&f=2)
    *   [LXC](https://www.server-world.info/en/note?os=Debian_13&p=lxc&f=1)
    *   [Kubernetes](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=1)
    *   [(01) Configure Manager Node](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=1)
    *   [(02) Install Kubeadm](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=2)
    *   [(03) Configure Control Plane Node](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=3)
    *   [(04) Configure Worker Node](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=4)
    *   [(05) Add normal Users](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=5)
    *   [(06) Deploy Pods](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=6)
    *   [(07) Install Helm](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=7)
    *   [(08) Enable Dashboard](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=8)
    *   [(09) Add Control Plane Node](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=9)
    *   [(10) Add Worker Node](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=10)
    *   [(11) Remove Nodes](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=11)
    *   [(12) Use External Storage](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=12)
    *   [(13) Use Private Registry](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=13)
    *   [(14) Deploy Metrics Server](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=14)
    *   [(15) Horizontal Pod Autoscaler](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes&f=15)
    *   [(16) Dynamic Provisioning (NFS)](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes2&f=1)
    *   [(17) Deploy Prometheus](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes2&f=2)
    *   [(18) Install KubeVirt](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes2&f=3)
    *   [(19) Create Virtual Machine](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes2&f=4)
    *   [(20) Add Worker Node (GPU)](https://www.server-world.info/en/note?os=Debian_13&p=kubernetes2&f=5)
    *   [Docker](https://www.server-world.info/en/note?os=Debian_13&p=docker&f=1)

*   [Cloud Compute](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=1)
    *   [OpenStack Epoxy](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=1)
    *   [(01) Epoxy Overview](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=1)
    *   [(02) Pre-Requirements](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=2)
    *   [(03) Configure Keystone #1](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=3)
    *   [(04) Configure Keystone #2](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=4)
    *   [(05) Configure Glance](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=5)
    *   [(06) Add VM Images](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=6)
    *   [(07) Configure Nova #1](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=7)
    *   [(08) Configure Nova #2](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=8)
    *   [(09) Configure Nova #3](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=9)
    *   [(10) Configure Neutron #1](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=10)
    *   [(11) Configure Neutron #2](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=11)
    *   [(12) Configure Networking](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=12)
    *   [(13) Add new Users](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=13)
    *   [(14) Add Flavors](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=14)
    *   [(15) Create Instances](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy&f=15)
    *   [(16) Create Instances (Windows)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=1)
    *   [(17) Configure Horizon](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=2)
    *   [(18) Add Compute Nodes](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=3)
    *   [(19) Conf Neutron (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=4)
    *   [(20) Conf Neutron (Network Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=5)
    *   [(21) Conf Neutron (Compute Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=6)
    *   [(22) Neutron Network (FLAT)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=7)
    *   [(23) Neutron Network (VXLAN)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=8)
    *   [(24) Conf Neutron OVN (Network)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=9)
    *   [(25) Conf Neutron OVN (Compute)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=10)
    *   [(26) Neutron Network (Geneve)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=11)
    *   [(27) Add Compute Nodes (GPU)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=12)
    *   [(28) Conf Cinder (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=13)
    *   [(29) Conf Cinder (Storage Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=14)
    *   [(30) Cinder Storage (LVM)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy2&f=15)
    *   [(31) Cinder Storage (NFS)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=1)
    *   [(32) Cinder Storage (Multi-Back)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=2)
    *   [(33) Cinder Backup Service](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=3)
    *   [(34) Configure Heat (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=4)
    *   [(35) Configure Heat (Network Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=5)
    *   [(36) How to use Heat](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=6)
    *   [(37) Configure Barbican](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=7)
    *   [(38) How to use Barbican](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=8)
    *   [(39) Configure Swift (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=9)
    *   [(40) Configure Swift (Proxy Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=10)
    *   [(41) Configure Swift (Storage Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=11)
    *   [(42) How to use Swift](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=12)
    *   [(43) Conf Manila (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=13)
    *   [(44) Conf Manila (Storage Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=14)
    *   [(45) Use Manila (Local Device)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy3&f=15)
    *   [(46) Conf Designate (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=1)
    *   [(47) Conf Designate (Network Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=2)
    *   [(48) How to use Designate](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=3)
    *   [(49) Conf Octavia (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=4)
    *   [(50) Conf Octavia (Network Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=5)
    *   [(51) Create LoadBalancer Image](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=6)
    *   [(52) How to use Octavia](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=7)
    *   [(53) Configure Gnocchi](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=8)
    *   [(54) Conf Ceilometer (Network)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=9)
    *   [(55) Conf Ceilometer (Compute)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=10)
    *   [(56) How to use Ceilometer (Nova)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=11)
    *   [(57) How to use Ceilometer (Glance)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=12)
    *   [(58) How to use Ceilometer (Cinder)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=13)
    *   [(59) Configure CloudKitty](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=14)
    *   [(60) How to use CloudKitty](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy4&f=15)
    *   [(61) Configure Aodh](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy5&f=1)
    *   [(62) How to use Aodh](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy5&f=2)
    *   [(63) Conf Trove (Control Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy5&f=3)
    *   [(64) Conf Trove (Network Node)](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy5&f=4)
    *   [(65) How to use Trove](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy5&f=5)
    *   [(66) Install OpenStack Rally](https://www.server-world.info/en/note?os=Debian_13&p=openstack_epoxy5&f=6)

*   [Directory Server](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=1)
    *   [OpenLDAP](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=1)
    *   [(01) Configure LDAP Server](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=1)
    *   [(02) Add User Accounts](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=2)
    *   [(03) Configure LDAP Client](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=3)
    *   [(04) LDAP over SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=4)
    *   [(05) OpenLDAP Replication](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=5)
    *   [(06) Multi-Master Replication](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=6)
    *   [(07) LDAP Account Manager](https://www.server-world.info/en/note?os=Debian_13&p=openldap&f=7)

*   [Web Server](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=1)
    *   [Apache2](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=1)
    *   [(01) Install Apache2](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=1)
    *   [(02) Configure Virtual Hostings](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=2)
    *   [(03) Configure SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=3)
    *   [(04) Enable Userdir](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=4)
    *   [(05) Use CGI Scripts](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=5)
    *   [(06) Use PHP Scripts](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=6)
    *   [(07) PHP + PHP-FPM](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=7)
    *   [(08) Basic Authentication](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=8)
    *   [(09) Configure WebDAV Folder](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=9)
    *   [(10) Basic Authentication + PAM](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=10)
    *   [(11) Basic Authentication + LDAP](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=11)
    *   [(12) Configure mod_http2](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=12)
    *   [(13) Configure mod_proxy](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=13)
    *   [(14) Configure mod_security](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=14)
    *   [(15) Configure mod_ratelimit](https://www.server-world.info/en/note?os=Debian_13&p=httpd&f=15)
    *   [(16) Configure mod_perl](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=1)
    *   [(17) Configure mod_wsgi](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=2)
    *   [(18) Log Report : AWStats](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=3)
    *   [(19) Blog System : WordPress](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=4)
    *   [(20) Wiki System : MediaWiki](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=5)
    *   [(21) Photo Gallery : Piwigo](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=6)
    *   [(22) Web Mail : RoundCube](https://www.server-world.info/en/note?os=Debian_13&p=httpd2&f=7)
    *   [Nginx](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=1)
    *   [(01) Install Nginx](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=1)
    *   [(02) Configure Virtual Hostings](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=2)
    *   [(03) Configure SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=3)
    *   [(04) Enable Userdir](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=4)
    *   [(05) Basic Authentication](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=5)
    *   [(06) Basic Auth + PAM](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=6)
    *   [(07) Basic Auth + Kerberos](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=7)
    *   [(08) Use CGI Scripts](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=8)
    *   [(09) Use PHP Scripts](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=9)
    *   [(10) Nginx Reverse Proxy](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=10)
    *   [(11) Nginx Load Balancing](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=11)
    *   [(12) Use Stream module](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=12)
    *   [(13) Wiki System : Wiki.js](https://www.server-world.info/en/note?os=Debian_13&p=nginx&f=13)

*   [Database](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=1)
    *   [PostgreSQL 17](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=1)
    *   [(01) Install PostgreSQL](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=1)
    *   [(02) Settings for Remote Connection](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=2)
    *   [(03) PostgreSQL over SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=3)
    *   [(04) Backup and Restore](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=4)
    *   [(05) Streaming Replication](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=5)
    *   [(06) Install phpPgAdmin](https://www.server-world.info/en/note?os=Debian_13&p=postgresql&f=6)
    *   [MariaDB 11.8](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=1)
    *   [(01) Install MariaDB](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=1)
    *   [(02) MariaDB over SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=2)
    *   [(03) MariaDB Backup](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=3)
    *   [(04) MariaDB Replication](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=4)
    *   [(05) MariaDB Galera Cluster](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=5)
    *   [(06) Install phpMyAdmin](https://www.server-world.info/en/note?os=Debian_13&p=mariadb&f=6)
    *   [InfluxDB](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=1)
    *   [(01) Install InfluxDB](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=1)
    *   [(02) Basic User Management](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=2)
    *   [(03) Basic Database Management](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=3)
    *   [(04) Set Retention Policy](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=4)
    *   [(05) Enable HTTPS](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=5)
    *   [(06) Backup and Restore](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=6)
    *   [(07) Install Telegraf](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=7)
    *   [(08) Visualize with Grafana](https://www.server-world.info/en/note?os=Debian_13&p=influxdb&f=8)
    *   [Valkey](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=1)
    *   [(01) Install Valkey](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=1)
    *   [(02) Basic Operation for Server](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=2)
    *   [(03) Basic Operation for Database](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=3)
    *   [(04) SSL/TLS Setting](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=4)
    *   [(05) Valkey Replication](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=5)
    *   [(06) Configure Valkey Sentinel](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=6)
    *   [(07) Use Valkey Benchmark](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=7)
    *   [(08) Use on Python](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=8)
    *   [(09) Use on PHP](https://www.server-world.info/en/note?os=Debian_13&p=valkey&f=9)
    *   [SQL Server 2025](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=1)
    *   [(01) Install SQL Server 2025](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=1)
    *   [(02) Connect from Win Client](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=2)
    *   [(03) T-SQL Basic Usage](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=3)
    *   [(04) Use bcp Utility](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=4)
    *   [(05) SQL Server Agent](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=5)
    *   [(06) Full-Text Search](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=6)
    *   [(07) Use from Python](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=7)
    *   [(08) Use from PHP](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=8)
    *   [(09) Use from C#](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=9)
    *   [(10) Windows Authentication](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=10)
    *   [(11) Always On Availability Group](https://www.server-world.info/en/note?os=Debian_13&p=mssql2025&f=11)

*   [FTP / Samba / Mail](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=1)
    *   [FTP Server](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=1)
    *   [(01) Install Vsftpd](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=1)
    *   [(02) Install ProFTPD](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=2)
    *   [(03) FTP Client (Debian)](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=3)
    *   [(04) FTP Client (Windows)](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=4)
    *   [(05) Vsftpd over SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=5)
    *   [(06) ProFTPD over SSL/TLS](https://www.server-world.info/en/note?os=Debian_13&p=ftp&f=6)
    *   [Samba](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=1)
    *   [(01) Fully Accessed Shared Folder](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=1)
    *   [(02) Limited Shared Folder](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=2)
    *   [(03) Access to Share from Clients](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=3)
    *   [(04) Samba Winbind](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=4)
    *   [(05) Samba AD DC : Configure DC](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=5)
    *   [(06) Samba AD DC : User Manage](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=6)
    *   [(07) Samba AD DC : Join in Domain](https://www.server-world.info/en/note?os=Debian_13&p=samba&f=7)
    *   [Mail Server](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=1)
    *   [(01) Install Postfix](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=1)
    *   [(02) Install Dovecot](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=2)
    *   [(03) Add Mail User Accounts](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=3)
    *   [(04) Email Client Setting](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=4)
    *   [(05) SSL/TLS Setting](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=5)
    *   [(06) Set Virtual Domain](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=6)
    *   [(07) Set SPF Checking](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=7)
    *   [(08) Set DKIM](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=8)
    *   [(09) Set DMARC Checking](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=9)
    *   [(10) Postfix + Clamav + Amavisd](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=10)
    *   [(11) Mail Log Report : pflogsumm](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=11)
    *   [(12) Mail Log Report : AWstats](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=12)
    *   [(13) Add Mail Accounts (Virtual User)](https://www.server-world.info/en/note?os=Debian_13&p=mail&f=13)

*   [Proxy / Load Balance](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=1)
    *   [Squid](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=1)
    *   [(01) Install Squid](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=1)
    *   [(02) Configure Proxy Clients](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=2)
    *   [(03) Set Basic Authentication](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=3)
    *   [(04) Configure as a Reverse Proxy](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=4)
    *   [(05) Squid Log report : SARG](https://www.server-world.info/en/note?os=Debian_13&p=squid&f=5)
    *   [HAProxy](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=1)
    *   [(01) HTTP Load Balancing](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=1)
    *   [(02) SSL/TLS Setting](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=2)
    *   [(03) Refer to the Statistics (Web)](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=3)
    *   [(04) Refer to the Statistics (CUI)](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=4)
    *   [(05) Load Balancing on Layer 4](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=5)
    *   [(06) ACL Settings](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=6)
    *   [(07) ACL Settings (L4)](https://www.server-world.info/en/note?os=Debian_13&p=haproxy&f=7)

*   [Monitoring](https://www.server-world.info/en/note?os=Debian_13&p=sysstat&f=1)
    *   [Prometheus](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=1)
    *   [(01) Install Prometheus](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=1)
    *   [(02) Enable Auth and HTTPS](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=2)
    *   [(03) Add Monitoring Target](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=3)
    *   [(04) Add Monitoring Target (Win)](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=4)
    *   [(05) Set Alert Notification (Email)](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=5)
    *   [(06) Visualize on Grafana](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=6)
    *   [(07) Set Blackbox exporter](https://www.server-world.info/en/note?os=Debian_13&p=prometheus&f=7)
    *   [SysStat](https://www.server-world.info/en/note?os=Debian_13&p=sysstat&f=1)
    *   [(01) Install SysStat](https://www.server-world.info/en/note?os=Debian_13&p=sysstat&f=1)
    *   [(02) How to Use SysStat](https://www.server-world.info/en/note?os=Debian_13&p=sysstat&f=2)
    *   [Zabbix 7.4](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=1)
    *   [(01) Install Zabbix 7.4](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=1)
    *   [(02) Initial Setup](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=2)
    *   [(03) Change Admin Password](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=3)
    *   [(04) Set Monitoring Target Host](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=4)
    *   [(05) Notification Setting](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=5)
    *   [(06) Add Monitoring Target (Debian)](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=6)
    *   [(07) Add Monitoring Target (Win)](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=7)
    *   [(08) Add Monitoring Target Item](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=8)
    *   [(09) Configure Zabbix Proxy](https://www.server-world.info/en/note?os=Debian_13&p=zabbix74&f=9)
    *   [Cacti](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=1)
    *   [(01) Install Cacti](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=1)
    *   [(02) Setup Cacti](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=2)
    *   [(03) Monitoring Settings](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=3)
    *   [(04) Set Email Notification](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=4)
    *   [(05) Enable Threshold Plugin](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=5)
    *   [(06) Set Threshold](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=6)
    *   [(07) Add Monitoring Target](https://www.server-world.info/en/note?os=Debian_13&p=cacti&f=7)
    *   [Munin](https://www.server-world.info/en/note?os=Debian_13&p=munin&f=1)
    *   [(01) Install Munin](https://www.server-world.info/en/note?os=Debian_13&p=munin&f=1)
    *   [(02) Set Email Notification](https://www.server-world.info/en/note?os=Debian_13&p=munin&f=2)
    *   [(03) Set Thresholds](https://www.server-world.info/en/note?os=Debian_13&p=munin&f=3)
    *   [(04) Add Target Hosts](https://www.server-world.info/en/note?os=Debian_13&p=munin&f=4)
    *   [(05) Add Target Items](https://www.server-world.info/en/note?os=Debian_13&p=munin&f=5)
    *   [Nagios](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=1)
    *   [(01) Install Nagios](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=1)
    *   [(02) Notification Email Setting](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=2)
    *   [(03) Set Thresholds](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=3)
    *   [(04) Add Monitoring Target Item](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=4)
    *   [(05) Add Target Host (Ping)](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=5)
    *   [(06) Add Target Host (Services)](https://www.server-world.info/en/note?os=Debian_13&p=nagios&f=6)

*   [Security](https://www.server-world.info/en/note?os=Debian_13&p=ufw&f=1)
    *   [Auditd](https://www.server-world.info/en/note?os=Debian_13&p=audit&f=1)
    *   [(01) Install Auditd](https://www.server-world.info/en/note?os=Debian_13&p=audit&f=1)
    *   [(02) Search Logs with ausearch](https://www.server-world.info/en/note?os=Debian_13&p=audit&f=2)
    *   [(03) Display Logs with aureport](https://www.server-world.info/en/note?os=Debian_13&p=audit&f=3)
    *   [(04) Add Audit Rules](https://www.server-world.info/en/note?os=Debian_13&p=audit&f=4)
    *   [AppArmor](https://www.server-world.info/en/note?os=Debian_13&p=apparmor&f=1)
    *   [(01) Enable / Disable AppArmor](https://www.server-world.info/en/note?os=Debian_13&p=apparmor&f=1)
    *   [(02) Enable / Disable Profiles](https://www.server-world.info/en/note?os=Debian_13&p=apparmor&f=2)
    *   [(03) Create Profiles : aa-genprof](https://www.server-world.info/en/note?os=Debian_13&p=apparmor&f=3)
    *   [(04) Create Profiles : aa-autodep](https://www.server-world.info/en/note?os=Debian_13&p=apparmor&f=4)
    *   [UFW](https://www.server-world.info/en/note?os=Debian_13&p=ufw&f=1)
    *   [(01) UFW Basic Usage](https://www.server-world.info/en/note?os=Debian_13&p=ufw&f=1)
    *   [(02) IP Masquerade](https://www.server-world.info/en/note?os=Debian_13&p=ufw&f=2)
    *   [Nftables](https://www.server-world.info/en/note?os=Debian_13&p=nftables&f=1)
    *   [(01) Enable Service](https://www.server-world.info/en/note?os=Debian_13&p=nftables&f=1)
    *   [(02) Nftables Basic Operation](https://www.server-world.info/en/note?os=Debian_13&p=nftables&f=2)
    *   [Others](https://www.server-world.info/en/note?os=Debian_13&p=acl&f=1)
    *   [Psacct - Process Accounting](https://www.server-world.info/en/note?os=Debian_13&p=acct)
    *   [RKHunter - Detect Rootkit](https://www.server-world.info/en/note?os=Debian_13&p=rkhunter)
    *   [OpenSCAP - Security Audit](https://www.server-world.info/en/note?os=Debian_13&p=openscap)
    *   [Lynis - Security Audit](https://www.server-world.info/en/note?os=Debian_13&p=lynis)
    *   [Suricata - Network Based IDS](https://www.server-world.info/en/note?os=Debian_13&p=suricata)
    *   [AIDE - Host Based IDS](https://www.server-world.info/en/note?os=Debian_13&p=aide)
    *   [Fail2Ban - Intrusion Prevention](https://www.server-world.info/en/note?os=Debian_13&p=fail2ban)
    *   [Faillock - Login lock](https://www.server-world.info/en/note?os=Debian_13&p=pam&f=2)
    *   [Pwquality - Password Rules](https://www.server-world.info/en/note?os=Debian_13&p=pam&f=1)
    *   [Clamav - AntiVirus](https://www.server-world.info/en/note?os=Debian_13&p=clamav)
    *   [ACL - Access Control List](https://www.server-world.info/en/note?os=Debian_13&p=acl)

*   [Lang / Development](https://www.server-world.info/en/note?os=Debian_13&p=python&f=1)
    *   [Ruby](https://www.server-world.info/en/note?os=Debian_13&p=ruby&f=1)
    *   [(01) Install Ruby 3.3](https://www.server-world.info/en/note?os=Debian_13&p=ruby&f=1)
    *   [(02) Install Ruby on Rails 8](https://www.server-world.info/en/note?os=Debian_13&p=ruby&f=2)
    *   [PHP](https://www.server-world.info/en/note?os=Debian_13&p=php&f=1)
    *   [(01) Install PHP 8.4](https://www.server-world.info/en/note?os=Debian_13&p=php&f=1)
    *   [(02) Install Laravel](https://www.server-world.info/en/note?os=Debian_13&p=php&f=2)
    *   [(03) Install CakePHP](https://www.server-world.info/en/note?os=Debian_13&p=php&f=3)
    *   [JavaScript / TypeScript](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=1)
    *   [(01) Install Node.js 20](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=1)
    *   [(02) Install [n] command](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=2)
    *   [(03) Install Angular 20](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=3)
    *   [(04) Install Vite](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=4)
    *   [(05) Install Next.js](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=5)
    *   [(06) Node.js + TypeScript](https://www.server-world.info/en/note?os=Debian_13&p=nodejs&f=6)
    *   [Python](https://www.server-world.info/en/note?os=Debian_13&p=python&f=1)
    *   [(01) Install Python 3.13](https://www.server-world.info/en/note?os=Debian_13&p=python&f=1)
    *   [(02) Install Django 5](https://www.server-world.info/en/note?os=Debian_13&p=python&f=2)
    *   [Java](https://www.server-world.info/en/note?os=Debian_13&p=java&f=1)
    *   [(01) Install OpenJDK 21](https://www.server-world.info/en/note?os=Debian_13&p=java&f=1)
    *   [(02) Install OpenJDK 25](https://www.server-world.info/en/note?os=Debian_13&p=java&f=2)
    *   [(03) Install Tomcat 11](https://www.server-world.info/en/note?os=Debian_13&p=java&f=3)
    *   [(04) Install Jenkins](https://www.server-world.info/en/note?os=Debian_13&p=java&f=4)
    *   [Flutter](https://www.server-world.info/en/note?os=Debian_13&p=flutter&f=1)
    *   [(01) Install Flutter](https://www.server-world.info/en/note?os=Debian_13&p=flutter&f=1)
    *   [Android Studio](https://www.server-world.info/en/note?os=Debian_13&p=androidsdk&f=1)
    *   [(01) Install Android Studio](https://www.server-world.info/en/note?os=Debian_13&p=androidsdk&f=1)
    *   [Code Server](https://www.server-world.info/en/note?os=Debian_13&p=vscode&f=1)
    *   [(01) Install Code Server](https://www.server-world.info/en/note?os=Debian_13&p=vscode&f=1)
    *   [NVIDIA](https://www.server-world.info/en/note?os=Debian_13&p=nvidia&f=1)
    *   [(01) Install Graphic Driver](https://www.server-world.info/en/note?os=Debian_13&p=nvidia&f=1)
    *   [(02) Install Container Toolkit](https://www.server-world.info/en/note?os=Debian_13&p=nvidia&f=2)
    *   [(03) Install NVIDIA HPC SDK](https://www.server-world.info/en/note?os=Debian_13&p=nvidia&f=3)
    *   [(04) Install CUDA](https://www.server-world.info/en/note?os=Debian_13&p=nvidia&f=4)
    *   [TensorFlow](https://www.server-world.info/en/note?os=Debian_13&p=tensorflow&f=1)
"""

# Map Server World categories to 17 OrchidLabs editorial categories
CATEGORY_MAP = {
    "01_initial_settings": {
        "title": "01. Initial Settings",
        "description": "Post-installation system configuration: user accounts, aliases, networking, services, APT sources, updates, editor config, sudo",
        "serverworld_section": "Initial Settings",
        "parameter": "initial_conf",
        "tutorials": [
            ("01", "Add User Accounts", "initial_conf", 1),
            ("02", "Set Command Alias", "initial_conf", 2),
            ("03", "Network Settings", "initial_conf", 3),
            ("04", "Configure Services", "initial_conf", 4),
            ("05", "Configure APT Sources", "initial_conf", 5),
            ("06", "Update System", "initial_conf", 6),
            ("07", "Vim Settings", "initial_conf", 7),
            ("08", "Configure Sudo", "initial_conf", 8),
        ]
    },
    "02_ntp_ssh": {
        "title": "02. NTP & SSH Services",
        "description": "Time synchronization (NTPsec, Chrony) and secure remote access (SSH keys, SFTP, port forwarding, agents)",
        "serverworld_section": "NTP / SSH Server",
        "parameters": ["ntp", "ssh"],
        "tutorials": [
            ("01", "Configure NTP Server (NTPsec)", "ntp", 1),
            ("02", "Configure NTP Server (Chrony)", "ntp", 2),
            ("03", "Configure NTP Client", "ntp", 3),
            ("01", "Password Authentication", "ssh", 1),
            ("02", "SSH File Transfer (Debian)", "ssh", 2),
            ("03", "SSH File Transfer (Windows)", "ssh", 3),
            ("04", "SSH Keys Pair Authentication", "ssh", 4),
            ("05", "SFTP only + Chroot", "ssh", 5),
            ("06", "Use SSH-Agent", "ssh", 6),
            ("07", "Use SSHPass", "ssh", 7),
            ("08", "Use SSHFS", "ssh", 8),
            ("09", "SSH Port Forwarding", "ssh", 9),
            ("10", "Use Parallel SSH", "ssh", 10),
        ]
    },
    "03_dns_dhcp": {
        "title": "03. DNS & DHCP Services",
        "description": "Name resolution (BIND, Dnsmasq, DoH) and address allocation (Kea DHCP) for internal and external networks",
        "serverworld_section": "DNS / DHCP Server",
        "parameters": ["dnsmasq", "dns", "kea"],
        "tutorials": [
            ("01", "Install Dnsmasq", "dnsmasq", 1),
            ("02", "Configure DHCP Server", "dnsmasq", 2),
            ("01", "Configure for Internal Network", "dns", 1),
            ("02", "Configure for External Network", "dns", 2),
            ("03", "Configure Zone Files", "dns", 3),
            ("04", "Verify Name Resolution", "dns", 4),
            ("05", "Use View Statement", "dns", 5),
            ("06", "Set Alias (CNAME)", "dns", 6),
            ("07", "Set SPF record", "dns", 7),
            ("08", "Set DMARC record", "dns", 8),
            ("09", "Configure Secondary Server", "dns", 9),
            ("10", "DNS over HTTPS (Server)", "dns", 10),
            ("11", "DNS over HTTPS (Client)", "dns", 11),
            ("01", "Configure Kea DHCP Server", "kea", 1),
            ("02", "Configure DHCP Client", "kea", 2),
            ("03", "Configure Host Reservations", "kea", 3),
            ("04", "Kea Control Agent", "kea", 4),
        ]
    },
    "04_storage": {
        "title": "04. Storage Services",
        "description": "Network file systems (NFS), block storage (iSCSI), distributed storage (GlusterFS), and replication (DRBD)",
        "serverworld_section": "Storage Server",
        "parameters": ["nfs", "iscsi", "glusterfs", "drbd"],
        "tutorials": [
            ("01", "Configure NFS Server", "nfs", 1),
            ("02", "Configure NFS Client", "nfs", 2),
            ("03", "NFS 4 ACL Tool", "nfs", 3),
            ("01", "Conf iSCSI Target (targetcli)", "iscsi", 1),
            ("02", "Configure iSCSI Target (tgt)", "iscsi", 2),
            ("03", "Configure iSCSI Initiator", "iscsi", 3),
            ("01", "Install GlusterFS", "glusterfs", 1),
            ("02", "Distributed Configuration", "glusterfs", 2),
            ("03", "GlusterFS Client", "glusterfs", 3),
            ("04", "GlusterFS + NFS-Ganesha", "glusterfs", 4),
            ("05", "GlusterFS + SMB", "glusterfs", 5),
            ("06", "Set Quota", "glusterfs", 6),
            ("07", "Add Nodes (Bricks)", "glusterfs", 7),
            ("08", "Remove Nodes (Bricks)", "glusterfs", 8),
            ("09", "Replication Configuration", "glusterfs", 9),
            ("10", "Distributed + Replication", "glusterfs", 10),
            ("11", "Dispersed Configuration", "glusterfs", 11),
            ("01", "Install DRBD", "drbd", 1),
        ]
    },
    "05_virtualization": {
        "title": "05. Virtualization",
        "description": "KVM/QEMU hypervisor management (VM lifecycle, migration, GPU passthrough, nested virt) and VirtualBox",
        "serverworld_section": "Virtualization",
        "parameters": ["kvm", "virtualbox"],
        "tutorials": [
            ("01", "Install KVM", "kvm", 1),
            ("02", "Create Virtual Machine", "kvm", 2),
            ("03", "Create Virtual Machine (GUI)", "kvm", 3),
            ("04", "Basic Operation for VM", "kvm", 4),
            ("05", "Install Management tools", "kvm", 5),
            ("06", "VNC Connection Setting", "kvm", 6),
            ("07", "VNC Connection (Client)", "kvm", 7),
            ("08", "Configure Nested KVM", "kvm", 8),
            ("09", "Live Migration", "kvm", 9),
            ("10", "Storage Migration", "kvm", 10),
            ("11", "UEFI boot for VM", "kvm", 11),
            ("12", "GPU Passthrough", "kvm", 12),
            ("13", "Use VirtualBMC", "kvm", 13),
            ("01", "Install VirtualBox", "virtualbox", 1),
            ("02", "Create Virtual Machines", "virtualbox", 2),
            ("03", "Install GuestAdditions", "virtualbox", 3),
            ("04", "Create Virtual Machines (GUI)", "virtualbox", 4),
        ]
    },
    "06_containers": {
        "title": "06. Container Platform",
        "description": "Podman/Buildah for OCI containers, Minikube/LXC for lightweight VMs, and Kubernetes cluster orchestration",
        "serverworld_section": "Container Platform",
        "parameters": ["podman", "buildah", "minikube", "lxc", "kubernetes", "kubernetes2", "docker"],
        "tutorials": [
            ("01", "Install Podman", "podman", 1),
            ("02", "Add Container Images", "podman", 2),
            ("03", "Access to Container Services", "podman", 3),
            ("04", "Use Dockerfile", "podman", 4),
            ("05", "Use External Storage", "podman", 5),
            ("06", "Use External Storage (NFS)", "podman", 6),
            ("07", "Use Registry", "podman", 7),
            ("08", "Podman Network Basis", "podman", 8),
            ("09", "Use Docker CLI", "podman", 9),
            ("10", "Use Docker Compose", "podman", 10),
            ("11", "Create Pods", "podman", 11),
            ("12", "Use by common users", "podman", 12),
            ("13", "Generate Systemd unit file", "podman", 13),
            ("14", "Display resource usage", "podman", 14),
            ("01", "Install Buildah", "buildah", 1),
            ("02", "Create images from Scratch", "buildah", 2),
            ("01", "Install Minikube", "minikube", 1),
            ("02", "Basic Usage", "minikube", 2),
            ("01", "Configure Manager Node", "kubernetes", 1),
            ("02", "Install Kubeadm", "kubernetes", 2),
            ("03", "Configure Control Plane Node", "kubernetes", 3),
            ("04", "Configure Worker Node", "kubernetes", 4),
            ("05", "Add normal Users", "kubernetes", 5),
            ("06", "Deploy Pods", "kubernetes", 6),
            ("07", "Install Helm", "kubernetes", 7),
            ("08", "Enable Dashboard", "kubernetes", 8),
            ("09", "Add Control Plane Node", "kubernetes", 9),
            ("10", "Add Worker Node", "kubernetes", 10),
            ("11", "Remove Nodes", "kubernetes", 11),
            ("12", "Use External Storage", "kubernetes", 12),
            ("13", "Use Private Registry", "kubernetes", 13),
            ("14", "Deploy Metrics Server", "kubernetes", 14),
            ("15", "Horizontal Pod Autoscaler", "kubernetes", 15),
            ("16", "Dynamic Provisioning (NFS)", "kubernetes2", 1),
            ("17", "Deploy Prometheus", "kubernetes2", 2),
            ("18", "Install KubeVirt", "kubernetes2", 3),
            ("19", "Create Virtual Machine", "kubernetes2", 4),
            ("20", "Add Worker Node (GPU)", "kubernetes2", 5),
            ("01", "Install Docker", "docker", 1),
        ]
    },
    "07_cloud_compute": {
        "title": "07. Cloud Compute (OpenStack)",
        "description": "OpenStack Epoxy deployment: Keystone, Glance, Nova, Neutron, Cinder, Horizon, and advanced services",
        "serverworld_section": "Cloud Compute",
        "parameters": ["openstack_epoxy", "openstack_epoxy2", "openstack_epoxy3", "openstack_epoxy4", "openstack_epoxy5"],
        "tutorials": [
            ("01", "Epoxy Overview", "openstack_epoxy", 1),
            ("02", "Pre-Requirements", "openstack_epoxy", 2),
            ("03", "Configure Keystone #1", "openstack_epoxy", 3),
            ("04", "Configure Keystone #2", "openstack_epoxy", 4),
            ("05", "Configure Glance", "openstack_epoxy", 5),
            ("06", "Add VM Images", "openstack_epoxy", 6),
            ("07", "Configure Nova #1", "openstack_epoxy", 7),
            ("08", "Configure Nova #2", "openstack_epoxy", 8),
            ("09", "Configure Nova #3", "openstack_epoxy", 9),
            ("10", "Configure Neutron #1", "openstack_epoxy", 10),
            ("11", "Configure Neutron #2", "openstack_epoxy", 11),
            ("12", "Configure Networking", "openstack_epoxy", 12),
            ("13", "Add new Users", "openstack_epoxy", 13),
            ("14", "Add Flavors", "openstack_epoxy", 14),
            ("15", "Create Instances", "openstack_epoxy", 15),
            ("16", "Create Instances (Windows)", "openstack_epoxy2", 1),
            ("17", "Configure Horizon", "openstack_epoxy2", 2),
            ("18", "Add Compute Nodes", "openstack_epoxy2", 3),
            ("19", "Conf Neutron (Control Node)", "openstack_epoxy2", 4),
            ("20", "Conf Neutron (Network Node)", "openstack_epoxy2", 5),
            ("21", "Conf Neutron (Compute Node)", "openstack_epoxy2", 6),
            ("22", "Neutron Network (FLAT)", "openstack_epoxy2", 7),
            ("23", "Neutron Network (VXLAN)", "openstack_epoxy2", 8),
            ("24", "Conf Neutron OVN (Network)", "openstack_epoxy2", 9),
            ("25", "Conf Neutron OVN (Compute)", "openstack_epoxy2", 10),
            ("26", "Neutron Network (Geneve)", "openstack_epoxy2", 11),
            ("27", "Add Compute Nodes (GPU)", "openstack_epoxy2", 12),
            ("28", "Conf Cinder (Control Node)", "openstack_epoxy2", 13),
            ("29", "Conf Cinder (Storage Node)", "openstack_epoxy2", 14),
            ("30", "Cinder Storage (LVM)", "openstack_epoxy2", 15),
            ("31", "Cinder Storage (NFS)", "openstack_epoxy3", 1),
            ("32", "Cinder Storage (Multi-Back)", "openstack_epoxy3", 2),
            ("33", "Cinder Backup Service", "openstack_epoxy3", 3),
            ("34", "Configure Heat (Control Node)", "openstack_epoxy3", 4),
            ("35", "Configure Heat (Network Node)", "openstack_epoxy3", 5),
            ("36", "How to use Heat", "openstack_epoxy3", 6),
            ("37", "Configure Barbican", "openstack_epoxy3", 7),
            ("38", "How to use Barbican", "openstack_epoxy3", 8),
            ("39", "Configure Swift (Control Node)", "openstack_epoxy3", 9),
            ("40", "Configure Swift (Proxy Node)", "openstack_epoxy3", 10),
            ("41", "Configure Swift (Storage Node)", "openstack_epoxy3", 11),
            ("42", "How to use Swift", "openstack_epoxy3", 12),
            ("43", "Conf Manila (Control Node)", "openstack_epoxy3", 13),
            ("44", "Conf Manila (Storage Node)", "openstack_epoxy3", 14),
            ("45", "Use Manila (Local Device)", "openstack_epoxy3", 15),
            ("46", "Conf Designate (Control Node)", "openstack_epoxy4", 1),
            ("47", "Conf Designate (Network Node)", "openstack_epoxy4", 2),
            ("48", "How to use Designate", "openstack_epoxy4", 3),
            ("49", "Conf Octavia (Control Node)", "openstack_epoxy4", 4),
            ("50", "Conf Octavia (Network Node)", "openstack_epoxy4", 5),
            ("51", "Create LoadBalancer Image", "openstack_epoxy4", 6),
            ("52", "How to use Octavia", "openstack_epoxy4", 7),
            ("53", "Configure Gnocchi", "openstack_epoxy4", 8),
            ("54", "Conf Ceilometer (Network)", "openstack_epoxy4", 9),
            ("55", "Conf Ceilometer (Compute)", "openstack_epoxy4", 10),
            ("56", "How to use Ceilometer (Nova)", "openstack_epoxy4", 11),
            ("57", "How to use Ceilometer (Glance)", "openstack_epoxy4", 12),
            ("58", "How to use Ceilometer (Cinder)", "openstack_epoxy4", 13),
            ("59", "Configure CloudKitty", "openstack_epoxy4", 14),
            ("60", "How to use CloudKitty", "openstack_epoxy4", 15),
            ("61", "Configure Aodh", "openstack_epoxy5", 1),
            ("62", "How to use Aodh", "openstack_epoxy5", 2),
            ("63", "Conf Trove (Control Node)", "openstack_epoxy5", 3),
            ("64", "Conf Trove (Network Node)", "openstack_epoxy5", 4),
            ("65", "How to use Trove", "openstack_epoxy5", 5),
            ("66", "Install OpenStack Rally", "openstack_epoxy5", 6),
        ]
    },
    "08_directory": {
        "title": "08. Directory Services",
        "description": "OpenLDAP directory server: installation, user management, client config, TLS, replication, and LAM admin",
        "serverworld_section": "Directory Server",
        "parameter": "openldap",
        "tutorials": [
            ("01", "Configure LDAP Server", "openldap", 1),
            ("02", "Add User Accounts", "openldap", 2),
            ("03", "Configure LDAP Client", "openldap", 3),
            ("04", "LDAP over SSL/TLS", "openldap", 4),
            ("05", "OpenLDAP Replication", "openldap", 5),
            ("06", "Multi-Master Replication", "openldap", 6),
            ("07", "LDAP Account Manager", "openldap", 7),
        ]
    },
    "09_web_server": {
        "title": "09. Web Servers",
        "description": "Apache2 and Nginx: virtual hosting, SSL/TLS, authentication, reverse proxy, load balancing, and web applications",
        "serverworld_section": "Web Server",
        "parameters": ["httpd", "httpd2", "nginx"],
        "tutorials": [
            ("01", "Install Apache2", "httpd", 1),
            ("02", "Configure Virtual Hostings", "httpd", 2),
            ("03", "Configure SSL/TLS", "httpd", 3),
            ("04", "Enable Userdir", "httpd", 4),
            ("05", "Use CGI Scripts", "httpd", 5),
            ("06", "Use PHP Scripts", "httpd", 6),
            ("07", "PHP + PHP-FPM", "httpd", 7),
            ("08", "Basic Authentication", "httpd", 8),
            ("09", "Configure WebDAV Folder", "httpd", 9),
            ("10", "Basic Authentication + PAM", "httpd", 10),
            ("11", "Basic Authentication + LDAP", "httpd", 11),
            ("12", "Configure mod_http2", "httpd", 12),
            ("13", "Configure mod_proxy", "httpd", 13),
            ("14", "Configure mod_security", "httpd", 14),
            ("15", "Configure mod_ratelimit", "httpd", 15),
            ("16", "Configure mod_perl", "httpd2", 1),
            ("17", "Configure mod_wsgi", "httpd2", 2),
            ("18", "Log Report : AWStats", "httpd2", 3),
            ("19", "Blog System : WordPress", "httpd2", 4),
            ("20", "Wiki System : MediaWiki", "httpd2", 5),
            ("21", "Photo Gallery : Piwigo", "httpd2", 6),
            ("22", "Web Mail : RoundCube", "httpd2", 7),
            ("01", "Install Nginx", "nginx", 1),
            ("02", "Configure Virtual Hostings", "nginx", 2),
            ("03", "Configure SSL/TLS", "nginx", 3),
            ("04", "Enable Userdir", "nginx", 4),
            ("05", "Basic Authentication", "nginx", 5),
            ("06", "Basic Auth + PAM", "nginx", 6),
            ("07", "Basic Auth + Kerberos", "nginx", 7),
            ("08", "Use CGI Scripts", "nginx", 8),
            ("09", "Use PHP Scripts", "nginx", 9),
            ("10", "Nginx Reverse Proxy", "nginx", 10),
            ("11", "Nginx Load Balancing", "nginx", 11),
            ("12", "Use Stream module", "nginx", 12),
            ("13", "Wiki System : Wiki.js", "nginx", 13),
        ]
    },
    "10_database": {
        "title": "10. Database Systems",
        "description": "PostgreSQL, MariaDB, InfluxDB, Valkey/Redis, and SQL Server: installation, replication, clustering, backup, and clients",
        "serverworld_section": "Database",
        "parameters": ["postgresql", "mariadb", "influxdb", "valkey", "mssql2025"],
        "tutorials": [
            ("01", "Install PostgreSQL", "postgresql", 1),
            ("02", "Settings for Remote Connection", "postgresql", 2),
            ("03", "PostgreSQL over SSL/TLS", "postgresql", 3),
            ("04", "Backup and Restore", "postgresql", 4),
            ("05", "Streaming Replication", "postgresql", 5),
            ("06", "Install phpPgAdmin", "postgresql", 6),
            ("01", "Install MariaDB", "mariadb", 1),
            ("02", "MariaDB over SSL/TLS", "mariadb", 2),
            ("03", "MariaDB Backup", "mariadb", 3),
            ("04", "MariaDB Replication", "mariadb", 4),
            ("05", "MariaDB Galera Cluster", "mariadb", 5),
            ("06", "Install phpMyAdmin", "mariadb", 6),
            ("01", "Install InfluxDB", "influxdb", 1),
            ("02", "Basic User Management", "influxdb", 2),
            ("03", "Basic Database Management", "influxdb", 3),
            ("04", "Set Retention Policy", "influxdb", 4),
            ("05", "Enable HTTPS", "influxdb", 5),
            ("06", "Backup and Restore", "influxdb", 6),
            ("07", "Install Telegraf", "influxdb", 7),
            ("08", "Visualize with Grafana", "influxdb", 8),
            ("01", "Install Valkey", "valkey", 1),
            ("02", "Basic Operation for Server", "valkey", 2),
            ("03", "Basic Operation for Database", "valkey", 3),
            ("04", "SSL/TLS Setting", "valkey", 4),
            ("05", "Valkey Replication", "valkey", 5),
            ("06", "Configure Valkey Sentinel", "valkey", 6),
            ("07", "Use Valkey Benchmark", "valkey", 7),
            ("08", "Use on Python", "valkey", 8),
            ("09", "Use on PHP", "valkey", 9),
            ("01", "Install SQL Server 2025", "mssql2025", 1),
            ("02", "Connect from Win Client", "mssql2025", 2),
            ("03", "T-SQL Basic Usage", "mssql2025", 3),
            ("04", "Use bcp Utility", "mssql2025", 4),
            ("05", "SQL Server Agent", "mssql2025", 5),
            ("06", "Full-Text Search", "mssql2025", 6),
            ("07", "Use from Python", "mssql2025", 7),
            ("08", "Use from PHP", "mssql2025", 8),
            ("09", "Use from C#", "mssql2025", 9),
            ("10", "Windows Authentication", "mssql2025", 10),
            ("11", "Always On Availability Group", "mssql2025", 11),
        ]
    },
    "11_file_sharing_mail": {
        "title": "11. File Sharing & Mail",
        "description": "FTP (vsftpd, ProFTPD), Samba (shares, AD DC), and Mail (Postfix, Dovecot, spam/virus filtering, DKIM/DMARC)",
        "serverworld_section": "FTP / Samba / Mail",
        "parameters": ["ftp", "samba", "mail"],
        "tutorials": [
            ("01", "Install Vsftpd", "ftp", 1),
            ("02", "Install ProFTPD", "ftp", 2),
            ("03", "FTP Client (Debian)", "ftp", 3),
            ("04", "FTP Client (Windows)", "ftp", 4),
            ("05", "Vsftpd over SSL/TLS", "ftp", 5),
            ("06", "ProFTPD over SSL/TLS", "ftp", 6),
            ("01", "Fully Accessed Shared Folder", "samba", 1),
            ("02", "Limited Shared Folder", "samba", 2),
            ("03", "Access to Share from Clients", "samba", 3),
            ("04", "Samba Winbind", "samba", 4),
            ("05", "Samba AD DC : Configure DC", "samba", 5),
            ("06", "Samba AD DC : User Manage", "samba", 6),
            ("07", "Samba AD DC : Join in Domain", "samba", 7),
            ("01", "Install Postfix", "mail", 1),
            ("02", "Install Dovecot", "mail", 2),
            ("03", "Add Mail User Accounts", "mail", 3),
            ("04", "Email Client Setting", "mail", 4),
            ("05", "SSL/TLS Setting", "mail", 5),
            ("06", "Set Virtual Domain", "mail", 6),
            ("07", "Set SPF Checking", "mail", 7),
            ("08", "Set DKIM", "mail", 8),
            ("09", "Set DMARC Checking", "mail", 9),
            ("10", "Postfix + Clamav + Amavisd", "mail", 10),
            ("11", "Mail Log Report : pflogsumm", "mail", 11),
            ("12", "Mail Log Report : AWstats", "mail", 12),
            ("13", "Add Mail Accounts (Virtual User)", "mail", 13),
        ]
    },
    "12_proxy_loadbalancer": {
        "title": "12. Proxy & Load Balancing",
        "description": "Squid forward/reverse proxy with authentication and logging, HAProxy L4/L7 load balancing with ACLs",
        "serverworld_section": "Proxy / Load Balance",
        "parameters": ["squid", "haproxy"],
        "tutorials": [
            ("01", "Install Squid", "squid", 1),
            ("02", "Configure Proxy Clients", "squid", 2),
            ("03", "Set Basic Authentication", "squid", 3),
            ("04", "Configure as a Reverse Proxy", "squid", 4),
            ("05", "Squid Log report : SARG", "squid", 5),
            ("01", "HTTP Load Balancing", "haproxy", 1),
            ("02", "SSL/TLS Setting", "haproxy", 2),
            ("03", "Refer to the Statistics (Web)", "haproxy", 3),
            ("04", "Refer to the Statistics (CUI)", "haproxy", 4),
            ("05", "Load Balancing on Layer 4", "haproxy", 5),
            ("06", "ACL Settings", "haproxy", 6),
            ("07", "ACL Settings (L4)", "haproxy", 7),
        ]
    },
    "13_monitoring": {
        "title": "13. Monitoring & Observability",
        "description": "Prometheus/Grafana stack, SysStat, Zabbix, Cacti, Munin, Nagios: metrics, alerting, and visualization",
        "serverworld_section": "Monitoring",
        "parameters": ["prometheus", "sysstat", "zabbix74", "cacti", "munin", "nagios"],
        "tutorials": [
            ("01", "Install Prometheus", "prometheus", 1),
            ("02", "Enable Auth and HTTPS", "prometheus", 2),
            ("03", "Add Monitoring Target", "prometheus", 3),
            ("04", "Add Monitoring Target (Win)", "prometheus", 4),
            ("05", "Set Alert Notification (Email)", "prometheus", 5),
            ("06", "Visualize on Grafana", "prometheus", 6),
            ("07", "Set Blackbox exporter", "prometheus", 7),
            ("01", "Install SysStat", "sysstat", 1),
            ("02", "How to Use SysStat", "sysstat", 2),
            ("01", "Install Zabbix 7.4", "zabbix74", 1),
            ("02", "Initial Setup", "zabbix74", 2),
            ("03", "Change Admin Password", "zabbix74", 3),
            ("04", "Set Monitoring Target Host", "zabbix74", 4),
            ("05", "Notification Setting", "zabbix74", 5),
            ("06", "Add Monitoring Target (Debian)", "zabbix74", 6),
            ("07", "Add Monitoring Target (Win)", "zabbix74", 7),
            ("08", "Add Monitoring Target Item", "zabbix74", 8),
            ("09", "Configure Zabbix Proxy", "zabbix74", 9),
            ("01", "Install Cacti", "cacti", 1),
            ("02", "Setup Cacti", "cacti", 2),
            ("03", "Monitoring Settings", "cacti", 3),
            ("04", "Set Email Notification", "cacti", 4),
            ("05", "Enable Threshold Plugin", "cacti", 5),
            ("06", "Set Threshold", "cacti", 6),
            ("07", "Add Monitoring Target", "cacti", 7),
            ("01", "Install Munin", "munin", 1),
            ("02", "Set Email Notification", "munin", 2),
            ("03", "Set Thresholds", "munin", 3),
            ("04", "Add Target Hosts", "munin", 4),
            ("05", "Add Target Items", "munin", 5),
            ("01", "Install Nagios", "nagios", 1),
            ("02", "Notification Email Setting", "nagios", 2),
            ("03", "Set Thresholds", "nagios", 3),
            ("04", "Add Monitoring Target Item", "nagios", 4),
            ("05", "Add Target Host (Ping)", "nagios", 5),
            ("06", "Add Target Host (Services)", "nagios", 6),
        ]
    },
    "14_security": {
        "title": "14. Security Hardening",
        "description": "Auditd, AppArmor, UFW, nftables, and security tools: Fail2Ban, AIDE, Suricata, Lynis, OpenSCAP, ClamAV, ACLs",
        "serverworld_section": "Security",
        "parameters": ["audit", "apparmor", "ufw", "nftables", "acct", "rkhunter", "openscap", "lynis", "suricata", "aide", "fail2ban", "pam", "clamav", "acl"],
        "tutorials": [
            ("01", "Install Auditd", "audit", 1),
            ("02", "Search Logs with ausearch", "audit", 2),
            ("03", "Display Logs with aureport", "audit", 3),
            ("04", "Add Audit Rules", "audit", 4),
            ("01", "Enable / Disable AppArmor", "apparmor", 1),
            ("02", "Enable / Disable Profiles", "apparmor", 2),
            ("03", "Create Profiles : aa-genprof", "apparmor", 3),
            ("04", "Create Profiles : aa-autodep", "apparmor", 4),
            ("01", "UFW Basic Usage", "ufw", 1),
            ("02", "IP Masquerade", "ufw", 2),
            ("01", "Enable Service", "nftables", 1),
            ("02", "Nftables Basic Operation", "nftables", 2),
            ("01", "Psacct - Process Accounting", "acct", 1),
            ("01", "RKHunter - Detect Rootkit", "rkhunter", 1),
            ("01", "OpenSCAP - Security Audit", "openscap", 1),
            ("01", "Lynis - Security Audit", "lynis", 1),
            ("01", "Suricata - Network Based IDS", "suricata", 1),
            ("01", "AIDE - Host Based IDS", "aide", 1),
            ("01", "Fail2Ban - Intrusion Prevention", "fail2ban", 1),
            ("01", "Faillock - Login lock", "pam", 2),
            ("01", "Pwquality - Password Rules", "pam", 1),
            ("01", "Clamav - AntiVirus", "clamav", 1),
            ("01", "ACL - Access Control List", "acl", 1),
        ]
    },
    "15_development": {
        "title": "15. Languages & Development Tools",
        "description": "Runtime environments and frameworks: Ruby/Rails, PHP/Laravel, Node.js/TypeScript, Python/Django, Java/Tomcat/Jenkins, Flutter, Android, VS Code Server, NVIDIA/CUDA, TensorFlow",
        "serverworld_section": "Lang / Development",
        "parameters": ["ruby", "php", "nodejs", "python", "java", "flutter", "androidsdk", "vscode", "nvidia", "tensorflow"],
        "tutorials": [
            ("01", "Install Ruby 3.3", "ruby", 1),
            ("02", "Install Ruby on Rails 8", "ruby", 2),
            ("01", "Install PHP 8.4", "php", 1),
            ("02", "Install Laravel", "php", 2),
            ("03", "Install CakePHP", "php", 3),
            ("01", "Install Node.js 20", "nodejs", 1),
            ("02", "Install [n] command", "nodejs", 2),
            ("03", "Install Angular 20", "nodejs", 3),
            ("04", "Install Vite", "nodejs", 4),
            ("05", "Install Next.js", "nodejs", 5),
            ("06", "Node.js + TypeScript", "nodejs", 6),
            ("01", "Install Python 3.13", "python", 1),
            ("02", "Install Django 5", "python", 2),
            ("01", "Install OpenJDK 21", "java", 1),
            ("02", "Install OpenJDK 25", "java", 2),
            ("03", "Install Tomcat 11", "java", 3),
            ("04", "Install Jenkins", "java", 4),
            ("01", "Install Flutter", "flutter", 1),
            ("01", "Install Android Studio", "androidsdk", 1),
            ("01", "Install Code Server", "vscode", 1),
            ("01", "Install Graphic Driver", "nvidia", 1),
            ("02", "Install Container Toolkit", "nvidia", 2),
            ("03", "Install NVIDIA HPC SDK", "nvidia", 3),
            ("04", "Install CUDA", "nvidia", 4),
            ("01", "Install TensorFlow", "tensorflow", 1),
        ]
    },
    "16_advanced_networking": {
        "title": "16. Advanced Networking",
        "description": "Advanced network configuration: VLANs, bonding, bridging, VRF, policy routing, traffic shaping, VPN, and network namespaces",
        "serverworld_section": "Advanced Networking",
        "parameters": [],
        "tutorials": []  # These topics are implied but may need separate sourcing
    },
    "17_automation_configmgmt": {
        "title": "17. Automation & Configuration Management",
        "description": "Ansible, systemd, cron/at, logrotate, backup strategies, and infrastructure-as-code practices for Debian",
        "serverworld_section": "Automation & Config Management",
        "parameters": [],
        "tutorials": []  # These topics are implied but may need separate sourcing
    },
}


def build_url(parameter: str, f_num: int) -> str:
    """Build Server World tutorial URL."""
    return f"https://www.server-world.info/en/note?os=Debian_13&p={parameter}&f={f_num}"


def main():
    inventory = {
        "metadata": {
            "source": "https://www.server-world.info/en/note?os=Debian_13",
            "target_os": "Debian 13 (Trixie)",
            "total_categories": 17,
            "note": "Categories 16 and 17 are editorial additions for comprehensive coverage; tutorials to be authored from Debian best practices"
        },
        "categories": {}
    }

    total_tutorials = 0

    for cat_id, cat_data in CATEGORY_MAP.items():
        tutorials = []
        for tut in cat_data.get("tutorials", []):
            if len(tut) == 4:
                num, title, param, f_num = tut
                url = build_url(param, f_num)
            else:
                num, title = tut[0], tut[1]
                url = ""
            tutorials.append({
                "number": num,
                "title": title,
                "url": url,
                "status": "pending" if url else "editorial"
            })
            if url:
                total_tutorials += 1

        inventory["categories"][cat_id] = {
            "title": cat_data["title"],
            "description": cat_data["description"],
            "serverworld_section": cat_data.get("serverworld_section", ""),
            "parameters": cat_data.get("parameters", cat_data.get("parameter", [])),
            "tutorial_count": len(tutorials),
            "tutorials": tutorials
        }

    inventory["metadata"]["total_tutorials_from_serverworld"] = total_tutorials

    # Save inventory
    output_path = "/lab/orchidlabs-docs/content/linux/debian-13/INVENTORY.json"
    with open(output_path, "w") as f:
        json.dump(inventory, f, indent=2)

    print(f"Inventory created: {output_path}")
    print(f"Total categories: 17")
    print(f"Total tutorials from Server World: {total_tutorials}")

    # Also create a human-readable markdown version
    md_path = "/lab/orchidlabs-docs/content/linux/debian-13/INVENTORY.md"
    with open(md_path, "w") as f:
        f.write("# OrchidLabs Debian 13 Documentation - Tutorial Inventory\n\n")
        f.write(f"**Source:** https://www.server-world.info/en/note?os=Debian_13\n")
        f.write(f"**Target OS:** Debian 13 (Trixie)\n")
        f.write(f"**Total Categories:** 17\n")
        f.write(f"**Total Server World Tutorials:** {total_tutorials}\n\n")
        f.write("---\n\n")

        for cat_id, cat_data in inventory["categories"].items():
            f.write(f"## {cat_data['title']}\n\n")
            f.write(f"{cat_data['description']}\n\n")
            f.write(f"**Server World Section:** {cat_data['serverworld_section']}\n\n")
            f.write(f"**Tutorials:** {cat_data['tutorial_count']}\n\n")
            f.write("| # | Title | URL | Status |\n")
            f.write("|---|-------|-----|--------|\n")
            for tut in cat_data["tutorials"]:
                url_md = f"[link]({tut['url']})" if tut['url'] else "—"
                f.write(f"| {tut['number']} | {tut['title']} | {url_md} | {tut['status']} |\n")
            f.write("\n---\n\n")

    print(f"Markdown inventory: {md_path}")


if __name__ == "__main__":
    main()