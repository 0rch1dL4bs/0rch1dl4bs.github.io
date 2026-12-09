---
title: "Storage Basics — Partitions, LVM, Filesystems & LUKS"
linkTitle: "07. Storage Basics"
description: "Comprehensive guide to Linux storage: block devices, partitioning (GPT/MBR), LVM, filesystems (ext4, XFS, btrfs), LUKS encryption, and mount management on Debian 13 and Ubuntu 24.04."
weight: 7
category: "Fundamental Linux and Administration Guides"
tags:
---

## 1. Overview

Storage management is a core sysadmin skill. This guide covers the full stack from physical/virtual block devices through partitions, logical volumes, filesystems, encryption, and persistent mounting.

**Key principle:** Always identify devices by stable identifiers (UUID, PARTUUID, WWN) — never by `/dev/sdX` which can change on reboot.

---

## 2. Block Devices

### 2.1 Device Naming

| Pattern | Description | Example |
|---------|-------------|---------|
| `/dev/sd[a-z]` | SCSI/SATA/USB/NVMe (legacy) | `/dev/sda`, `/dev/sdb1` |
| `/dev/nvme<n>n<ns>p<p>` | NVMe namespace/partition | `/dev/nvme0n1p1` |
| `/dev/vd[a-z]` | Virtio (KVM/QEMU) | `/dev/vda` |
| `/dev/xvd[a-z]` | Xen virtual disk | `/dev/xvda` |
| `/dev/mapper/*` | Device-mapper (LVM, crypt, RAID) | `/dev/mapper/vg0-root` |
| `/dev/loop*` | Loop devices | `/dev/loop0` |
| `/dev/md*` | Software RAID (mdadm) | `/dev/md0` |

### 2.2 Identifying Devices

```bash
# All block devices with details
lsblk -f
# NAME        FSTYPE      LABEL    UUID                                 MOUNTPOINT
# sda
# ├─sda1      vfat        ESP      1234-ABCD                            /boot/efi
# ├─sda2      ext4        boot     a1b2c3d4-...                         /boot
# └─sda3      crypto_LUKS          e5f6g7h8-...                        
#   └─crypt   LVM2_member        i9j0k1l2-...                        
#     ├─vg0-root ext4       root     m3n4o5p6-...                         /
#     └─vg0-swap swap       swap     q7r8s9t0-...                         [SWAP]

# Detailed info
lsblk -o +SIZE,TYPE,TRAN,MODEL,SERIAL,WWN
# TRAN: transport (sata, nvme, usb, virtio)
# WWN: World Wide Name (stable hardware ID)

# Filesystem UUIDs
blkid
# /dev/sda1: UUID="1234-ABCD" TYPE="vfat" PARTUUID="abcd1234-01"
# /dev/mapper/vg0-root: UUID="m3n4o5p6-..." TYPE="ext4"

# Partition table
fdisk -l /dev/sda
# or
parted /dev/sda print
```

---

## 3. Partitioning

### 3.1 GPT vs MBR

| Feature | MBR (MS-DOS) | GPT (GUID Partition Table) |
|---------|--------------|----------------------------|
| Max disk size | 2 TiB | 9.4 ZiB |
| Max partitions | 4 primary (or 3 + extended) | 128+ (default) |
| Boot mode | BIOS (legacy) | UEFI (required) |
| Redundancy | None | Backup header at end |
| Partition IDs | Type codes (0x83, 0x82, etc.) | GUIDs (type UUIDs) |

**Debian 13 / Ubuntu 24.04 default:** GPT + UEFI.

### 3.2 Partition Tools

```bash
# fdisk (MBR/GPT) - interactive
fdisk /dev/sda

# gdisk (GPT only) - interactive
gdisk /dev/sda

# parted (scriptable, GPT/MBR)
parted /dev/sda mklabel gpt
parted /dev/sda mkpart ESP fat32 1MiB 513MiB
parted /dev/sda set 1 esp on
parted /dev/sda mkpart primary ext4 513MiB 100%

# sfdisk (scriptable, dump/restore)
sfdisk -d /dev/sda > sda.dump
sfdisk /dev/sdb < sda.dump
```

### 3.3 Common Partition Type GUIDs (GPT)

| Name | GUID | Use |
|------|------|-----|
| EFI System Partition | `C12A7328-F81F-11D2-BA4B-00A0C93EC93B` | `/boot/efi` (vfat) |
| Linux filesystem | `0FC63DAF-8483-4772-8E79-3D69D8477DE4` | ext4, xfs, btrfs |
| Linux swap | `0657FD6D-A4AB-43C4-84E5-0933C84B4F4F` | swap |
| Linux LVM | `E6D6D379-F507-44C2-A23C-238F2A3DF928` | LVM physical volume |
| Linux RAID | `A19D880F-05FC-4D3B-A006-743F0F84911E` | mdadm |
| Linux LUKS | `CA7D7CCB-63FA-4C83-A2C5-5E8D0B5C5E2C` | dm-crypt |

### 3.4 Alignment

**Always align to 1 MiB (2048 sectors):**
```bash
parted -a optimal /dev/sda mkpart primary ext4 1MiB 100%
```
Prevents performance penalties on 4K-sector drives and SSDs.

---

## 4. LVM (Logical Volume Manager)

### 4.1 Concepts

```
Physical Volumes (PV)          →  Physical disks/partitions
    ↓ pvcreate /dev/sda3
Volume Group (VG)              →  Pool of storage (vg0)
    ↓ vgcreate vg0 /dev/sda3
Logical Volumes (LV)           →  Virtual partitions (root, swap, home)
    ↓ lvcreate -L 50G -n root vg0
Filesystem                     →  mkfs.ext4 /dev/vg0/root
Mount                          →  mount /dev/vg0/root /
```

### 4.2 LVM Commands

```bash
# Physical Volumes
pvcreate /dev/sda3              # Initialize PV
pvdisplay                       # Show PVs
pvs / pvscan                    # Summary

# Volume Groups
vgcreate vg0 /dev/sda3          # Create VG
vgextend vg0 /dev/sdb1          # Add PV to VG
vgdisplay vg0                   # Show VG
vgs / vgscan                    # Summary
vgreduce vg0 /dev/sdb1          # Remove PV (must be empty)

# Logical Volumes
lvcreate -L 50G -n root vg0     # Create LV (size)
lvcreate -l 100%FREE -n home vg0 # Create LV (all free)
lvcreate -L 10G -n snap -s vg0/root # Snapshot
lvdisplay vg0/root              # Show LV
lvs / lvscan                    # Summary
lvextend -L +10G vg0/root       # Extend LV
lvreduce -L -5G vg0/home        # Shrink LV (unmount first!)
lvremove vg0/old                # Remove LV

# Resize filesystem AFTER lvextend
resize2fs /dev/vg0/root         # ext4 (online grow)
xfs_growfs /mountpoint          # XFS (online grow, mountpoint)
btrfs filesystem resize max /mountpoint # btrfs
```

### 4.3 Thin Provisioning

```bash
# Create thin pool
lvcreate -L 1T --thinpool thinpool vg0

# Create thin volumes
lvcreate -V 100G -T vg0/thinpool -n vm1
lvcreate -V 50G -T vg0/thinpool -n vm2

# Monitor usage
lvs -o +data_percent,metadata_percent vg0/thinpool
```

### 4.4 LVM Snapshots

```bash
# Create snapshot (COW - copy on write)
lvcreate -L 5G -s -n root_snap_$(date +%F) vg0/root

# Use: backup from snapshot, test changes
mount /dev/vg0/root_snap_2025-08-11 /mnt/backup

# Merge back (revert) - requires unmount
lvconvert --merge /dev/vg0/root_snap_2025-08-11
# Reboot to activate merge
```

---

## 5. Filesystems

### 5.1 Comparison

| Feature | ext4 | XFS | btrfs |
|---------|------|-----|-------|
| **Max size** | 1 EiB | 8 EiB | 16 EiB |
| **Max file** | 16 TiB | 8 EiB | 16 EiB |
| **Journaling** | Metadata + data | Metadata only | COW (no journal) |
| **Online grow** | Yes | Yes | Yes |
| **Online shrink** | Yes (unmount) | **No** | Yes |
| **Snapshots** | LVM only | LVM only | Native (subvolumes) |
| **Compression** | No | No | Yes (zstd, lzo) |
| **Deduplication** | No | No | Limited (userspace) |
| **RAID** | No (mdadm) | No (mdadm) | Native (0,1,10,5,6) |
| **Self-healing** | No | No | Yes (csums, dup metadata) |
| **Default on** | Debian/Ubuntu | RHEL/Fedora | openSUSE, Fedora WS |

### 5.2 Creation

```bash
# ext4 (conservative, universal)
mkfs.ext4 -L root /dev/vg0/root
mkfs.ext4 -L home -m 1 /dev/vg0/home   # -m 1 = 1% reserved for root

# XFS (high performance, large files)
mkfs.xfs -L data /dev/vg0/data
# Note: XFS cannot be shrunk!

# btrfs (modern features)
mkfs.btrfs -L btrfs_pool /dev/vg0/btrfs
# Subvolumes created after mount:
# mount /dev/vg0/btrfs /mnt
# btrfs subvolume create /mnt/@
# btrfs subvolume create /mnt/@home
# btrfs subvolume create /mnt/@var_log
```

### 5.3 Mount Options

```bash
# /etc/fstab examples
# ext4
UUID=xxxx  /       ext4  defaults,noatime,errors=remount-ro  0  1
UUID=yyyy  /home   ext4  defaults,noatime,nodev              0  2

# XFS
UUID=zzzz  /data   xfs   defaults,noatime,nodev              0  2

# btrfs (with compression)
UUID=aaaa  /       btrfs  defaults,noatime,compress=zstd:3,subvol=@  0  1
UUID=aaaa  /home   btrfs  defaults,noatime,compress=zstd:3,subvol=@home  0  2
UUID=aaaa  /var/log btrfs defaults,noatime,compress=zstd:3,subvol=@var_log 0 2
```

**Common options:**
| Option | Meaning |
|--------|---------|
| `defaults` | rw, suid, dev, exec, auto, nouser, async |
| `noatime` | Don't update access time (performance) |
| `nodev` | Don't interpret device nodes (security) |
| `nosuid` | Ignore setuid bits (security) |
| `noexec` | Prevent execution (security) |
| `discard` | Issue TRIM (SSD) — prefer `fstrim.timer` |
| `errors=remount-ro` | Remount read-only on error (ext4) |

### 5.4 Filesystem Maintenance

```bash
# ext4
e2fsck -f /dev/vg0/root          # Check (unmounted or ro)
tune2fs -l /dev/vg0/root         # Show superblock info
tune2fs -c 30 -i 180d /dev/vg0/root  # Max mount count, interval
resize2fs /dev/vg0/root          # Grow (online)
resize2fs /dev/vg0/root 50G      # Shrink (OFFLINE ONLY!)

# XFS
xfs_repair /dev/vg0/data         # Check (unmounted)
xfs_info /mountpoint             # Show geometry
xfs_growfs /mountpoint           # Grow (online, mountpoint!)
# NO SHRINK for XFS

# btrfs
btrfs check /dev/vg0/btrfs       # Check (unmounted)
btrfs filesystem usage /mountpoint
btrfs filesystem df /mountpoint
btrfs scrub start /mountpoint    # Checksum verification
btrfs balance start -dusage=50 /mountpoint  # Rebalance
# Defrag (careful on SSD)
btrfs filesystem defrag -r -v /mountpoint
```

---

## 6. LUKS Encryption (dm-crypt)

### 6.1 LUKS2 (Default on Debian 13 / Ubuntu 24.04)

```
Block Device (/dev/sda3)
    ↓ cryptsetup luksFormat
LUKS Header (keyslots, metadata)
    ↓ cryptsetup open /dev/sda3 crypt
Mapping: /dev/mapper/crypt → decrypted blocks
    ↓ pvcreate /dev/mapper/crypt
LVM on top (PV → VG → LV)
    ↓ mkfs.ext4 /dev/vg0/root
Filesystem
    ↓ mount /dev/vg0/root /
```

### 6.2 Encrypting a Partition

```bash
# 1. Format with LUKS2 (interactive passphrase)
cryptsetup luksFormat --type luks2 /dev/sda3

# 2. Open (maps to /dev/mapper/crypt)
cryptsetup open /dev/sda3 crypt

# 3. Use as PV for LVM
pvcreate /dev/mapper/crypt
vgcreate vg0 /dev/mapper/crypt
lvcreate -L 50G -n root vg0
lvcreate -L 16G -n swap vg0
mkfs.ext4 /dev/vg0/root
mkswap /dev/vg0/swap

# 4. Configure auto-unlock at boot (/etc/crypttab)
# crypt  UUID=luks-uuid  none  luks,discard
echo "crypt UUID=$(blkid -s UUID -o value /dev/sda3) none luks,discard" >> /etc/crypttab

# 5. Update initramfs
update-initramfs -u
```

### 6.3 Key Management

```bash
# Add keyfile (for auto-unlock without passphrase)
dd if=/dev/urandom of=/etc/luks/keyfile bs=4096 count=1
chmod 400 /etc/luks/keyfile
cryptsetup luksAddKey /dev/sda3 /etc/luks/keyfile

# /etc/crypttab with keyfile
# crypt  UUID=...  /etc/luks/keyfile  luks,discard

# Add recovery key (store offline!)
cryptsetup luksAddKey /dev/sda3 --key-file /etc/luks/keyfile
# Enter new passphrase

# List keyslots
cryptsetup luksDump /dev/sda3

# Remove keyslot
cryptsetup luksKillSlot /dev/sda3 2

# Backup LUKS header (CRITICAL!)
cryptsetup luksHeaderBackup /dev/sda3 --header-backup-file /root/luks-header-backup.img
# Restore: cryptsetup luksHeaderRestore /dev/sda3 --header-backup-file /root/luks-header-backup.img
```

### 6.4 TPM2 Auto-Unlock (systemd-cryptenroll)

```bash
# Enroll TPM2 (requires TPM 2.0, Secure Boot compatible)
systemd-cryptenroll --tpm2-device=auto --tpm2-pcrs=0+7 /dev/sda3

# /etc/crypttab entry created automatically:
# crypt  UUID=...  -  tpm2-device=auto,tpm2-pcrs=0+7
```

---

## 7. RAID (mdadm — Software RAID)

### 7.1 RAID Levels

| Level | Min Disks | Redundancy | Capacity | Use Case |
|-------|-----------|------------|----------|----------|
| RAID 0 | 2 | None | N× | Performance (scratch) |
| RAID 1 | 2 | Mirror | 1× | Boot, critical data |
| RAID 5 | 3 | 1 disk | (N-1)× | General purpose |
| RAID 6 | 4 | 2 disks | (N-2)× | Large arrays, archive |
| RAID 10 | 4 | Mirror+stripe | N/2× | High perf + redundancy |

### 7.2 Creation

```bash
# RAID 1 (mirror) for boot
mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sda1 /dev/sdb1
mkfs.ext4 /dev/md0

# RAID 5 for data
mdadm --create /dev/md1 --level=5 --raid-devices=4 /dev/sd[b-e]1
mkfs.xfs /dev/md1

# Save config
mdadm --detail --scan >> /etc/mdadm/mdadm.conf
update-initramfs -u
```

### 7.3 Monitoring

```bash
cat /proc/mdstat
# Personalities : [raid1] [raid5]
# md0 : active raid1 sda1[0] sdb1[1]
#       524224 blocks super 1.2 [2/2] [UU]
# md1 : active raid5 sdc1[0] sdd1[1] sde1[2] sdf1[3]
#       15628800 blocks super 1.2 [4/4] [UUUU]

mdadm --detail /dev/md0
watch -n 1 cat /proc/mdstat
```

---

## 8. Mount Management

### 8.1 /etc/fstab

```fstab
# <device>           <mount>  <type>  <options>                    <dump> <pass>
UUID=root-uuid       /        ext4    defaults,noatime             0      1
UUID=boot-uuid       /boot    ext4    defaults,noatime             0      2
UUID=efi-uuid        /boot/efi vfat   umask=0077,noatime           0      2
UUID=home-uuid       /home    ext4    defaults,noatime,nodev       0      2
UUID=swap-uuid       none     swap    sw                           0      0
# tmpfs
tmpfs                /tmp     tmpfs   defaults,nosuid,nodev,noexec,size=4G 0 0
# NFS
server:/export       /mnt/nfs nfs    defaults,_netdev,vers=4.1     0      0
# Bind mount
/var/lib/docker      /docker  none    bind                          0      0
```

**Pass numbers:**
- `1` = root (fsck first)
- `2` = other filesystems (fsck in parallel)
- `0` = skip fsck (swap, tmpfs, network, btrfs)

### 8.2 systemd Mount Units

```ini
# /etc/systemd/system/mnt-data.mount
[Unit]
Description=Data Volume
After=network-online.target
Wants=network-online.target

[Mount]
What=/dev/disk/by-uuid/xxxx
Where=/mnt/data
Type=xfs
Options=noatime,nodev
TimeoutSec=30

[Install]
WantedBy=multi-user.target
```

```ini
# /etc/systemd/system/mnt-data.automount (on-demand)
[Unit]
Description=Auto-mount Data Volume

[Automount]
Where=/mnt/data
TimeoutIdleSec=300

[Install]
WantedBy=multi-user.target
```

Enable: `systemctl enable --now mnt-data.automount`

### 8.3 Useful Mount Commands

```bash
# Mount by UUID (stable)
mount UUID=xxxx /mnt

# Bind mount (persistent in fstab)
mount --bind /source /target
mount --rbind /source /target  # Recursive

# Move mount
mount --move /old /new

# Remount with new options
mount -o remount,ro /mnt

# Unmount (lazy if busy)
umount /mnt
umount -l /mnt

# Show mounts
findmnt -t ext4,xfs,btrfs
mount | column -t
```

---

## 9. SSD/NVMe Optimization

```bash
# Check TRIM support
lsblk -D /dev/nvme0n1
# DISC-GRAN (granularity) and DISC-MAX (max) should be > 0

# Enable periodic fstrim (replaces discard mount option)
systemctl enable fstrim.timer
# Runs weekly by default; change in /etc/systemd/system/fstrim.timer.d/override.conf

# Check NVMe health
nvme smart-log /dev/nvme0
# Or
smartctl -a /dev/nvme0

# I/O scheduler (usually none for NVMe)
cat /sys/block/nvme0n1/queue/scheduler
# [none] mq-deadline kyber
# NVMe uses internal queueing; 'none' is correct
```

---

## 10. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| Partition table | `parted /dev/sda print` | GPT, correct partitions |
| LVM | `vgs`, `lvs` | VG/LV listed, no errors |
| Filesystem | `blkid /dev/vg0/root` | UUID, TYPE=ext4/xfs/btrfs |
| Mount | `findmnt /` | Correct device, options |
| fstab valid | `findmnt --verify` | No errors |
| LUKS open | `cryptsetup status crypt` | active, cipher info |
| RAID | `cat /proc/mdstat` | All [UU...] |
| TRIM | `systemctl status fstrim.timer` | active (elapsed) |
| Disk space | `df -h /` | Reasonable usage |

---

## 11. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| `mount: /mnt: wrong fs type` | Wrong type in fstab / no filesystem | `blkid`, `mkfs.<type>` |
| `mount: /mnt: unknown filesystem` | Missing kernel module | `modprobe <fs>` (btrfs, xfs) |
| LVM not visible at boot | Missing in initramfs | `update-initramfs -u` |
| LUKS passphrase rejected | Wrong keyboard layout in initramfs | `dpkg-reconfigure keyboard-configuration`, `update-initramfs -u` |
| XFS cannot shrink | Design limitation | Use LVM thin or btrfs if shrink needed |
| `device-mapper: reload ioctl failed` | LV in use, snapshot merge pending | `dmsetup ls`, reboot for merge |
| `/tmp` full (tmpfs) | RAM exhausted | Increase `size=` in fstab or use disk-backed `/var/tmp` |
| NFS mount fails at boot | Network not ready | Add `_netdev`, `x-systemd.requires=network-online.target` |
| fstrim not running | Timer disabled, no discard support | `systemctl enable fstrim.timer`, check `lsblk -D` |

---

## 12. Reference & Related Topics

### Key Files
- `/etc/fstab` — Static mounts
- `/etc/crypttab` — Encrypted device unlock
- `/etc/mdadm/mdadm.conf` — RAID arrays
- `/etc/lvm/lvm.conf` — LVM configuration
- `/etc/systemd/system/*.mount` — systemd mount units
- `/usr/lib/systemd/system/fstrim.timer` — TRIM timer

### Commands Quick Reference
```bash
# Block devices
lsblk -f
blkid
fdisk -l /dev/sdX
parted /dev/sdX print

# LVM
pvs / vgs / lvs
pvcreate / vgcreate / lvcreate
lvextend / lvreduce + resize2fs / xfs_growfs

# Filesystems
mkfs.ext4 / mkfs.xfs / mkfs.btrfs
mount / umount / findmnt
fstrim -v /

# Encryption
cryptsetup luksFormat / luksOpen / luksClose
cryptsetup luksAddKey / luksRemoveKey
cryptsetup luksHeaderBackup / luksHeaderRestore

# RAID
mdadm --create / --detail / --stop / --assemble
cat /proc/mdstat
```

### Related Guides
- [Filesystem Hierarchy](./02-filesystem-hierarchy.md) — Where things go
- [Linux Architecture & Boot](./01-linux-architecture.md) — initramfs, kernel modules
- [Process Management](./06-process-management.md) — systemd mount units
- [Troubleshooting: Storage Issues](/linux/debian-13/05-troubleshooting-references/#performance--resource-exhaustion)
- [Server Labs: Storage Server](../02-server-labs/03-storage-server.md) — Practical lab

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*