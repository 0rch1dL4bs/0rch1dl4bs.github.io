+++
title = "Forensics"
weight = 40
chapter = false
description = "Digital forensics for CTF: disk, memory, network, and file analysis techniques with tools like Autopsy, Volatility, Wireshark, and The Sleuth Kit."
+++


## A. Overview

Digital forensics in CTF involves recovering, analyzing, and interpreting digital evidence from various sources: disk images, memory dumps, network captures, log files, mobile backups, and file systems. The goal is to find hidden flags, reconstruct events, or extract artifacts that reveal the solution.

Unlike real-world forensics where chain of custody and legal admissibility are paramount, CTF forensics focuses on **technical extraction and analysis skills** — knowing which tools to use, understanding file system structures, recognizing artifact locations, and automating repetitive tasks.

**Role in CTF:** Forensics challenges provide an artifact (`.dd`, `.raw`, `.E01`, `.mem`, `.pcap`, `.vmem`, `.img`, `.zip` with deleted files). The flag may be a deleted file, a string in memory, a network conversation, a registry key, or metadata.

**Real-world relevance:** Forensics skills are essential for incident response, threat hunting, malware analysis, and legal investigations. Understanding file systems, memory structures, and network protocols enables rapid triage and root cause analysis.

---

## B. Learning Objectives

By completing this category, learners will be able to:

1. **Acquire and verify** disk/memory/network evidence (hash verification, write-blocking concepts)
2. **Analyze file systems** (FAT32, NTFS, ext4, APFS, HFS+) using The Sleuth Kit (TSK) and Autopsy
3. **Recover deleted files** via file carving (foremost, scalpel, photorec, bulk_extractor) and metadata analysis
4. **Perform memory forensics** with Volatility 3: process listing, DLL/module enumeration, network connections, command history, injected code detection
5. **Analyze network traffic** with Wireshark/Zeek: protocol dissection, file extraction, C2 detection, credential harvesting
6. **Parse Windows artifacts:** Registry, Event Logs (EVTX), Prefetch, Shimcache, Amcache, SRUM, $MFT, $LogFile, $UsnJrnl
7. **Analyze Linux artifacts:** `/var/log`, bash history, systemd journal, auditd, `/proc`, `/tmp`
8. **Extract and analyze mobile artifacts:** Android (ADB backup, SQLite databases), iOS (iTunes backup, plist)
9. **Automate analysis** with Python scripts (pytsk3, volatility3, pyshark, evtx, registry)

---

## C. Core Concepts

### Beginner
- **Evidence Integrity:** Hashing (MD5, SHA-1, SHA-256), write-blockers, chain of custody (conceptual)
- **File Systems:** FAT32 (clusters, FAT, directory entries), NTFS (MFT, $DATA, $FILE_NAME, $STANDARD_INFORMATION, ADS), ext4 (inodes, blocks, journal)
- **Disk Imaging:** `dd`, `dcfldd`, `ewfacquire`, `img_dump` — raw (`.dd`/`.raw`), E01 (EnCase), AFF
- **File Carving:** Header/footer signatures (magic bytes), fragmented vs contiguous, scalpel/foremost configuration
- **Metadata:** EXIF (images), Office metadata, PDF structure, ZIP/APK/JAR structure
- **Strings & Grep:** `strings`, `grep -a`, `ripgrep` on binary files
- **Encoding/Compression:** Base64, gzip, zlib, tar, 7z, XOR, custom encodings

### Intermediate
- **TSK/Autopsy Workflow:** `fls` (list), `icat` (extract), `istat` (inode info), `ffind` (find by name), `mmls` (partition layout)
- **NTFS Deep Dive:** $MFT structure, $ATTRIBUTE_LIST, resident vs non-resident, ADS (Alternate Data Streams), $LogFile, $UsnJrnl
- **Memory Forensics (Volatility 3):** Layers, plugins, symbol tables (ISF/JSON), `windows.pslist`, `windows.pstree`, `windows.netscan`, `windows.malfind`, `windows.cmdline`, `windows.filescan`, `windows.registry.hivelist`
- **Network Forensics (Wireshark):** Display filters, follow TCP stream, export objects (HTTP, SMB, TLS), TLS decryption (keylog), Zeek logs
- **Windows Registry:** Hive files (SYSTEM, SOFTWARE, SAM, SECURITY, NTUSER.DAT), `regripper`, `python-registry`
- **Event Logs (EVTX):** `evtx_dump`, `python-evtx`, Event IDs (4624/4625 logon, 4688 process creation, 1102 log clear)
- **Linux Logs:** `/var/log/auth.log`, `syslog`, `journalctl`, `audit.log`, `wtmp`/`utmp`/`btmp` (`last`, `lastb`)
- **Browser Artifacts:** SQLite (cookies, history, downloads), Cache, SessionStorage, Login Data (DPAPI on Windows)

### Advanced
- **Advanced Memory:** Process hollowing, DLL injection, reflective injection, process doppelgänging, kernel rootkits (DKOM, IDT/SSDT hooks), VAD analysis
- **File System Advanced:** NTFS transaction logs (`$TxfLog`), reparse points, hard links, sparse files, compressed files, USN Journal parsing
- **Network Advanced:** TLS 1.3 decryption (harder), QUIC/HTTP3, DNS tunneling, C2 protocol reverse engineering, PCAP steganography
- **Mobile Forensics:** Android (SQLite: contacts, messages, call logs, app data), iOS (plist, Keychain, SQLite), deleted record recovery
- **Cloud/Container Forensics:** Docker layer analysis, Kubernetes audit logs, AWS CloudTrail, GCP audit logs, Azure Activity Log
- **Anti-Forensics Detection:** Timestomping (`setmace`), secure deletion (sdelete, shred), log clearing, rootkit artifacts
- **Malware Forensics:** Static/dynamic analysis overlap, YARA rules, CAPA, string deobfuscation, config extraction
- **Timeline Analysis:** `log2timeline`/`plaso`, `timesketch`, super-timeline correlation

---

## D. Technical Topics

| Subtopic | Key Concepts |
|----------|--------------|
| **Disk Imaging & Verification** | `dd`/`dcfldd`/`ewfacquire`, hash verification (`sha256sum`), write-blocking, split images, compression |
| **Partition Analysis** | MBR vs GPT, `mmls`, `fdisk -l`, hidden partitions, HPA/DCO |
| **FAT32/NTFS/ext4 Analysis** | `fls`, `icat`, `istat`, `fsstat`, `ffind`, `jcat` (journal), `icat` for ADS |
| **File Carving** | `foremost`, `scalpel`, `photorec`, `bulk_extractor`, custom signatures, fragmented recovery |
| **Metadata Extraction** | `exiftool`, `oletools` (Office), `pdf-parser`, `peepdf`, `binwalk` (firmware) |
| **Memory Acquisition** | `WinPMEM`, `LinPMEM`, `MacPMEM`, `AVML`, `LiME`, `/dev/mem`, `crash` dump (kdump) |
| **Volatility 3 Framework** | Layers (File, Stack), Symbol Tables (PDB/ISF), Plugin architecture, `vol -f mem.raw windows.info` |
| **Process & DLL Analysis** | `pslist`, `pstree`, `dlllist`, `ldrmodules`, `malfind` (VAD + heuristic), `hollowfind` |
| **Network in Memory** | `netscan` (TCP/UDP), `netstat`, connections to malicious IPs, C2 detection |
| **Registry Forensics** | `hivelist`, `printkey`, `userassist`, `shimcache`, `amcache`, `bam`, `appcompatcache` |
| **Event Log Analysis** | `evtx_dump`, `evtx_dump.py`, Event ID cheat sheet, `wevtx` (Windows XML) |
| **Wireshark/Zeek** | `tshark -r`, display filters (`http`, `dns`, `tcp.stream`), `Follow Stream`, `Export Objects`, `File -> Export Packet Dissections` |
| **PCAP File Extraction** | `binwalk -e`, `foremost`, `networkminer`, `pcapfix`, `tshark --export-objects` |
| **Browser Forensics** | `sqlite3` on `History`, `Cookies`, `Login Data`, `Web Data`; DPAPI decryption (Windows) |
| **Email Forensics** | `.eml`, `.msg`, `.pst`, `.ost`, headers analysis, DKIM/SPF/DMARC verification |
| **Mobile Forensics** | `adb backup`, `idevicebackup2`, SQLite databases (`mmssms.db`, `contacts2.db`, `calllog.db`) |
| **Timeline Construction** | `log2timeline.py` (plaso), `psort.py`, Timesketch, `mactime` (TSK) |

---

## E. Methodology and Workflow

### 1. Evidence Acquisition & Verification
```bash
# Hash the evidence
sha256sum evidence.dd > evidence.sha256

# Identify partitions
mmls evidence.dd

# Mount read-only (if safe)
mount -o ro,loop,offset=$((start_sector*512)) evidence.dd /mnt/evidence
```

### 2. Disk Forensics (TSK/Autopsy)
```bash
# List files (including deleted)
fls -r -p evidence.dd

# Extract specific file by inode
icat evidence.dd 12345 > recovered_file

# File system stats
fsstat evidence.dd

# Timeline (body file)
fls -r -m / evidence.dd > body.txt
mactime -b body.txt > timeline.csv
```

### 3. Memory Forensics (Volatility 3)
```bash
# Identify profile (Vol 2) or just run (Vol 3 auto-detects)
python3 vol.py -f mem.raw windows.info

# Process listing
python3 vol.py -f mem.raw windows.pslist

# Find injected code
python3 vol.py -f mem.raw windows.malfind

# Command history
python3 vol.py -f mem.raw windows.cmdline

# Network connections
python3 vol.py -f mem.raw windows.netscan

# Registry hives
python3 vol.py -f mem.raw windows.registry.hivelist
python3 vol.py -f mem.raw windows.registry.printkey --key "Software\Microsoft\Windows\CurrentVersion\Run"
```

### 4. Network Forensics (Wireshark/tshark)
```bash
# Extract HTTP objects
tshark -r capture.pcap --export-objects http,./http_objects/

# Follow TCP stream
tshark -r capture.pcap -z "follow,tcp,ascii,5"

# DNS queries
tshark -r capture.pcap -Y "dns" -T fields -e dns.qry.name

# TLS keylog decryption (if keys available)
# Wireshark: Preferences -> Protocols -> TLS -> (Pre)-Master-Secret log filename
```

### 5. File Carving & Metadata
```bash
# Bulk extractor (fast, multi-threaded)
bulk_extractor -o output_dir evidence.dd

# Foremost with custom config
foremost -c foremost.conf -i evidence.dd -o output_dir

# ExifTool for metadata
exiftool suspicious.jpg

# Binwalk for firmware/embedded
binwalk -e firmware.bin
```

### 6. Windows Artifact Parsing (Automation)
```python
# Python: Registry parsing
import python_registry
reg = python_registry.Registry("SOFTWARE")
key = reg.open("Microsoft\Windows\CurrentVersion\Run")
for value in key.values():
    print(value.name(), value.value())

# Python: EVTX parsing
import Evtx
with Evtx.Evtx("Security.evtx") as log:
    for record in log.records():
        xml = record.xml()
        if "4624" in xml:  # Logon success
            print(xml)
```

---

## F. Tools and Technologies

| Tool | Purpose | Category | Official Link |
|------|---------|----------|---------------|
| **The Sleuth Kit (TSK)** | Command-line file system analysis (`fls`, `icat`, `istat`, `mmls`, `fsstat`) | Disk Forensics | https://www.sleuthkit.org/ |
| **Autopsy** | GUI frontend for TSK, timeline, keyword search, hash filtering | Disk Forensics | https://www.autopsy.com/ |
| **Volatility 3** | Memory forensics framework (Python 3) | Memory Forensics | https://github.com/volatilityfoundation/volatility3 |
| **Volatility 2** | Legacy memory forensics (still used for older profiles) | Memory Forensics | https://github.com/volatilityfoundation/volatility |
| **Wireshark / tshark** | Network protocol analyzer, packet dissection | Network Forensics | https://www.wireshark.org/ |
| **Zeek (formerly Bro)** | Network security monitor, protocol logs | Network Forensics | https://zeek.org/ |
| **bulk_extractor** | Fast, multi-threaded feature extraction (email, URLs, credit cards, crypto keys) | Disk/Memory | https://github.com/simsong/bulk_extractor |
| **foremost / scalpel** | File carving by headers/footers | File Carving | http://foremost.sourceforge.net/ / https://github.com/sleuthkit/scalpel |
| **photorec** | File carving (part of TestDisk), recovers 480+ file types | File Carving | https://www.cgsecurity.org/wiki/PhotoRec |
| **exiftool** | Metadata extraction (images, documents, media) | Metadata | https://exiftool.org/ |
| **binwalk** | Firmware/embedded file system extraction, signature scanning | Firmware/Embedded | https://github.com/ReFirmLabs/binwalk |
| **oletools** | OLE/MS Office document analysis (macros, streams) | Document Forensics | https://github.com/decalage2/oletools |
| **pdf-parser / peepdf** | PDF structure analysis, JavaScript extraction | Document Forensics | https://blog.didierstevens.com/programs/pdf-tools/ |
| **RegRipper / python-registry** | Windows Registry hive parsing | Registry | https://github.com/keydet89/RegRipper / https://github.com/williballenthin/python-registry |
| **evtx_dump / python-evtx** | Windows Event Log (EVTX) parsing | Log Analysis | https://github.com/omerbenamram/evtx / https://github.com/williballenthin/python-evtx |
| **plaso (log2timeline)** | Super-timeline creation from multiple sources | Timeline | https://github.com/log2timeline/plaso |
| **Timesketch** | Web-based timeline analysis, collaboration | Timeline | https://github.com/google/timesketch |
| **YARA** | Pattern matching for malware/file identification | Malware/General | https://github.com/VirusTotal/yara |
| **CAPA** | Capability detection in executables (FLARE) | Malware/General | https://github.com/mandiant/capa |
| **DPAPIck / mimikatz** | Windows DPAPI decryption, credential extraction | Credential | https://github.com/jordanbtucker/DPAPIck / https://github.com/gentilkiwi/mimikatz |

---

## G. Practical Learning Path

### Beginner Exercises
1. **NIST CFReDS** — https://www.cfreds.nist.gov/ (free disk images with known answers)
2. **Digital Forensics Tool Testing Images** — NIST, CFReDS, DFTT
3. **OverTheWire: Bandit** — Levels 0-30 (Linux basics, file inspection, strings, grep)
4. **PicoCTF Forensics** — Beginner: "Look at the Flag", "What's in the File", "Metadata", "Disk Image"
5. **CTFlearn Forensics** — Easy challenges: file carving, strings, Wireshark basics
6. **Wireshark Sample Captures** — https://wiki.wireshark.org/SampleCaptures (practice filters, export objects)

### Intermediate Exercises
1. **Volatility 3 Practice:** 
   - `memory-forensics-training` (GitHub) — sample dumps with exercises
   - `VolatilityBot` — automated analysis
   - Malware memory dumps: `malware-traffic-analysis.net` (PCAP + memory)
2. **HackTheBox Forensics** — Retired: "Forensics", "Memory", "Network", "Disk" categories
3. **DFIR Training** — https://dfir.training/ (free labs, evidence files)
4. **SANS FOR500/508/610 Labs** — If accessible (paid)
5. **CTFtime Forensics** — Search "forensics" tag, medium difficulty
6. **Custom Labs:** Create disk images with hidden files, ADS, deleted data; practice TSK/Autopsy

### Advanced Exercises
1. **Advanced Memory:** 
   - `Volatility 3` plugin development (custom plugins)
   - Kernel rootkit detection (DKOM, IDT hooks)
   - Process injection analysis (hollowfind, malfind deep dive)
2. **Network + Memory Correlation:** Malware-traffic-analysis.net (PCAP + memory dump pairs)
3. **Mobile Forensics:** Android/iOS backup analysis (free tools: `adb`, `idevicebackup2`, `sqlite3`)
4. **Cloud/Container:** Docker image layer analysis (`dive`, `docker history`), Kubernetes audit logs
5. **Competition Practice:** 
   - DFIR CTF (SANS, DEF CON, Hack.lu, BSides)
   - Magnet CTF, Champlain College DFIR CTF
   - Google CTF / PlaidCTF forensics categories
6. **Anti-Forensics Detection:** Timestomping, log clearing, secure deletion artifacts

---

## H. Common Challenge Patterns

| Pattern | Recognition | Approach |
|---------|-------------|----------|
| **Deleted File Recovery** | `fls` shows `* filename` (deleted), inode intact | `icat <inode> > recovered`; check `$MFT` for NTFS |
| **Alternate Data Streams** | NTFS, `file:stream` syntax, `dir /r` | `icat` with `-s` for stream name, `fls -F` |
| **File Carving Needed** | No file system, raw data, fragmented files | `foremost`/`scalpel`/`photorec`/`bulk_extractor`; check for custom signatures |
| **Memory: Process Injection** | `malfind` shows `VAD` with `PAGE_EXECUTE_READWRITE`, no file backing | Dump process (`procdump`), analyze with YARA/CAPA, find shellcode |
| **Memory: Command History** | `cmdline` plugin shows suspicious commands | Correlate with `pslist`, `netscan`, `filescan` |
| **Memory: Network C2** | `netscan` shows connections to suspicious IP:port | Extract memory region, analyze protocol, find config |
| **PCAP: Credential Harvest** | HTTP Basic Auth, FTP, Telnet, SMTP, Postgres, MySQL in plaintext | `tshark -Y "http.authbasic || ftp || telnet"` → follow stream |
| **PCAP: File Exfiltration** | HTTP POST, FTP STOR, SMB write, DNS tunneling | Export objects (HTTP/SMB), reassemble TCP streams, check DNS TXT |
| **PCAP: TLS Decryption** | `Client Hello` + `Server Hello`, keylog file provided | Wireshark: Preferences → TLS → Master Secret log file |
| **Registry: Persistence** | `Run`, `RunOnce`, `Winlogon`, `Services`, `Scheduled Tasks`, `WMI` | `regripper` plugins: `runmru`, `userassist`, `shimcache`, `amcache` |
| **Event Log: Lateral Movement** | 4624 Type 3 (network), 4688 (process create), 5145 (share access) | Timeline correlation, `evtx_dump` + `grep`/`python-evtx` |
| **Steganography** | Image/audio/video with hidden data | `zsteg`, `steghide`, `stegsolve`, `binwalk`, `exiftool`, `strings` |
| **Log Analysis** | Large text logs (auth, syslog, firewall, proxy) | `grep`, `awk`, `ripgrep`, `lnav`, `Timesketch` for timeline |

**Typical Mistakes:**
- Not hashing evidence before/after analysis
- Mounting evidence read-write (modifies timestamps, journal)
- Ignoring deleted/unallocated space (where flags often hide)
- Using Volatility 2 profiles on Volatility 3 (incompatible)
- Not checking for ADS on NTFS (common hiding place)
- Forgetting to verify carved file integrity (hash, magic bytes)
- Not correlating memory + disk + network artifacts
- Overlooking `slack space` and `volume shadow copies` (VSS)

---

## I. Skills and Competencies

After completing this category, a learner should demonstrate:

- **Evidence Handling:** Proper acquisition, hashing, preservation, documentation
- **File System Mastery:** Navigate and extract from FAT32, NTFS, ext4, APFS using TSK
- **Memory Analysis:** Use Volatility 3 to find processes, injections, network artifacts, registry
- **Network Analysis:** Extract files, credentials, C2 indicators from PCAP with Wireshark/tshark/Zeek
- **Artifact Knowledge:** Locate and parse Windows/Linux/mobile forensic artifacts
- **Automation:** Write Python scripts to parse evidence at scale (pytsk3, volatility3, pyshark, evtx)
- **Timeline Construction:** Build super-timelines with plaso/Timesketch for event correlation
- **Reporting:** Document findings with tool commands, offsets, timestamps, and conclusions

---

## J. Further Reading

### Standards & Guides
- **NIST SP 800-86** (Guide to Integrating Forensic Techniques into Incident Response) — https://csrc.nist.gov/publications/detail/sp/800-86/final
- **NIST SP 800-101** (Guidelines for Mobile Device Forensics) — https://csrc.nist.gov/publications/detail/sp/800-101/rev-1/final
- **SWGDE Best Practices** — https://www.swgde.org/documents
- **SANS Digital Forensics Posters** — https://www.sans.org/posters/

### Essential Books
- *File System Forensic Analysis* — Brian Carrier (TSK author, definitive reference)
- *The Art of Memory Forensics* — Ligh, Case, Levy, Walters (Volatility team)
- *Windows Forensic Analysis DVD Toolkit* — Harlan Carvey
- *Practical Forensic Imaging* — Bruce Nikkel
- *Network Forensics* — Sherri Davidoff & Jonathan Ham

### Online Resources
- **Volatility 3 Documentation** — https://volatility3.readthedocs.io/
- **The Sleuth Kit Wiki** — https://wiki.sleuthkit.org/
- **DFIR.training** — https://dfir.training/ (free labs, evidence, cheat sheets)
- **Malware-Traffic-Analysis.net** — https://www.malware-traffic-analysis.net/ (PCAP + memory + writeups)
- **Forensic Focus** — https://www.forensicfocus.com/ (articles, tools, jobs)
- **Digital Forensics Magazine** — https://digitalforensicsmagazine.com/

### Practice Platforms
- **NIST CFReDS** — https://www.cfreds.nist.gov/
- **HackTheBox Forensics** — Retired machines
- **CTFtime.org** — https://ctftime.org/ (search "forensics")
- **DFIR CTFs** — SANS, Magnet, Champlain, DEF CON, BSides
- **Google CTF / PlaidCTF / SECCON** — Forensics categories with writeups

### Tool Documentation
- **Autopsy User Guide** — https://www.autopsy.com/user-guide/
- **Volatility 3 Plugin List** — https://volatility3.readthedocs.io/en/latest/plugins.html
- **Wireshark Display Filter Reference** — https://www.wireshark.org/docs/dfref/
- **Zeek Script Reference** — https://docs.zeek.org/en/current/scripts/reference/
- **plaso/log2timeline** — https://github.com/log2timeline/plaso/wiki