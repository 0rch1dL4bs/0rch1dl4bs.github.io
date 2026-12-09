#!/usr/bin/env python3
"""
Server World Debian 13 Tutorial Extractor & Hugo Generator
Extracts all tutorials from Server World and generates comprehensive Hugo documentation
with the 7-part structure: Concept → Prerequisites → Procedure → Verification → Troubleshooting → Lab → References
"""

import re
import json
import time
import asyncio
import aiohttp
from pathlib import Path
from urllib.parse import urljoin, urlparse, parse_qs
from bs4 import BeautifulSoup
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

BASE_URL = "https://www.server-world.info"
INDEX_URL = f"{BASE_URL}/en/note?os=Debian_13"

@dataclass
class Tutorial:
    category: str
    subcategory: str
    title: str
    number: str
    url: str
    content: str = ""
    
    def to_dict(self):
        return asdict(self)

@dataclass
class TutorialContent:
    title: str
    steps: List[Dict]
    notes: List[str]
    commands: List[str]
    configs: List[Dict]
    verification: List[str]

class ServerWorldExtractor:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.tutorials: List[Tutorial] = []
        self.session: Optional[aiohttp.ClientSession] = None
        
    async def __aenter__(self):
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={'User-Agent': 'Mozilla/5.0 (compatible; OrchidLabs/1.0)'}
        )
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
            
    async def fetch(self, url: str) -> Optional[str]:
        """Fetch a page with retries"""
        for attempt in range(3):
            try:
                async with self.session.get(url) as resp:
                    if resp.status == 200:
                        return await resp.text()
                    elif resp.status == 429:
                        wait = 2 ** attempt
                        logger.warning(f"Rate limited, waiting {wait}s")
                        await asyncio.sleep(wait)
            except Exception as e:
                logger.warning(f"Fetch attempt {attempt+1} failed for {url}: {e}")
                await asyncio.sleep(1)
        logger.error(f"Failed to fetch {url} after 3 attempts")
        return None
        
    def parse_index(self, html: str) -> List[Tutorial]:
        """Parse the main index page to extract all tutorial URLs"""
        soup = BeautifulSoup(html, 'html.parser')
        tutorials = []
        
        # Find all tutorial links in the index
        # Server World uses nested bullet lists with links like ?os=Debian_13&p=xxx&f=n
        for link in soup.find_all('a', href=True):
            href = link['href']
            if 'os=Debian_13' in href and '&p=' in href and '&f=' in href:
                full_url = urljoin(BASE_URL, href)
                text = link.get_text(strip=True)
                
                # Parse category from URL
                parsed = urlparse(href)
                params = parse_qs(parsed.query)
                p_param = params.get('p', [''])[0]
                f_param = params.get('f', [''])[0]
                
                # Determine category from p parameter
                category = self._map_category(p_param)
                subcategory = self._map_subcategory(p_param)
                
                # Extract number from title (e.g., "(01) Add User Accounts")
                number_match = re.match(r'\((\d+)\)\s*(.+)', text)
                if number_match:
                    number = number_match.group(1)
                    title = number_match.group(2)
                else:
                    number = f_param
                    title = text
                    
                tutorials.append(Tutorial(
                    category=category,
                    subcategory=subcategory,
                    title=title,
                    number=number,
                    url=full_url
                ))
                
        # Deduplicate by URL
        seen = set()
        unique = []
        for t in tutorials:
            if t.url not in seen:
                seen.add(t.url)
                unique.append(t)
                
        logger.info(f"Found {len(unique)} unique tutorials")
        return unique
        
    def _map_category(self, p_param: str) -> str:
        """Map Server World p parameter to our 17 categories"""
        category_map = {
            'download': '00-installation',  # skipped
            'install': '00-installation',    # skipped
            'initial_conf': '01-initial-settings',
            'ntp': '03-ntp-ssh',
            'ssh': '03-ntp-ssh',
            'dnsmasq': '04-dns-dhcp',
            'dns': '04-dns-dhcp',
            'kea': '04-dns-dhcp',
            'nfs': '05-storage',
            'iscsi': '05-storage',
            'glusterfs': '05-storage',
            'drbd': '05-storage',
            'kvm': '06-virtualization',
            'virtualbox': '06-virtualization',
            'podman': '07-containers',
            'buildah': '07-containers',
            'minikube': '07-containers',
            'lxc': '07-containers',
            'kubernetes': '07-containers',
            'kubernetes2': '07-containers',
            'docker': '07-containers',
            'openstack_epoxy': '08-cloud-infrastructure',
            'openstack_epoxy2': '08-cloud-infrastructure',
            'openstack_epoxy3': '08-cloud-infrastructure',
            'openstack_epoxy4': '08-cloud-infrastructure',
            'openstack_epoxy5': '08-cloud-infrastructure',
            'openldap': '09-directory-services',
            'httpd': '10-web-server',
            'httpd2': '10-web-server',
            'nginx': '10-web-server',
            'postgresql': '11-database',
            'mariadb': '11-database',
            'influxdb': '11-database',
            'valkey': '11-database',
            'mssql2025': '11-database',
            'ftp': '12-file-sharing-mail',
            'samba': '12-file-sharing-mail',
            'mail': '12-file-sharing-mail',
            'squid': '13-proxy-load-balancing',
            'haproxy': '13-proxy-load-balancing',
            'prometheus': '14-monitoring',
            'sysstat': '14-monitoring',
            'zabbix74': '14-monitoring',
            'cacti': '14-monitoring',
            'munin': '14-monitoring',
            'nagios': '14-monitoring',
            'audit': '16-security-hardening',
            'apparmor': '16-security-hardening',
            'ufw': '16-security-hardening',
            'nftables': '16-security-hardening',
            'acl': '16-security-hardening',
            'acct': '16-security-hardening',
            'rkhunter': '16-security-hardening',
            'openscap': '16-security-hardening',
            'lynis': '16-security-hardening',
            'suricata': '16-security-hardening',
            'aide': '16-security-hardening',
            'fail2ban': '16-security-hardening',
            'pam': '16-security-hardening',
            'clamav': '16-security-hardening',
            # System administration topics
            'systemd': '02-system-administration',
            'journald': '02-system-administration',
            'kernel': '02-system-administration',
            'cron': '02-system-administration',
            'logrotate': '02-system-administration',
            'rsyslog': '02-system-administration',
            'locale': '02-system-administration',
            'timezone': '02-system-administration',
            'hostname': '02-system-administration',
            'user': '02-system-administration',
            'group': '02-system-administration',
            'sudo': '02-system-administration',
            'service': '02-system-administration',
            'apt': '02-system-administration',
            'vim': '02-system-administration',
            # Backup
            'borg': '15-backup-dr',
            'restic': '15-backup-dr',
            'rsync': '15-backup-dr',
            # Automation
            'ansible': '17-automation-configmgmt',
            'puppet': '17-automation-configmgmt',
            'terraform': '17-automation-configmgmt',
        }
        
        # Handle variants like openstack_epoxy2, kubernetes2, etc.
        base = p_param.rstrip('0123456789')
        return category_map.get(base, category_map.get(p_param, '02-system-administration'))
        
    def _map_subcategory(self, p_param: str) -> str:
        """Map to subcategory within category"""
        sub_map = {
            'ntp': 'ntp-server',
            'ssh': 'ssh-server',
            'dnsmasq': 'dnsmasq',
            'dns': 'bind9',
            'kea': 'kea-dhcp',
            'nfs': 'nfs',
            'iscsi': 'iscsi',
            'glusterfs': 'glusterfs',
            'drbd': 'drbd',
            'kvm': 'kvm',
            'virtualbox': 'virtualbox',
            'podman': 'podman',
            'buildah': 'buildah',
            'minikube': 'minikube',
            'lxc': 'lxc',
            'kubernetes': 'kubernetes',
            'kubernetes2': 'kubernetes-advanced',
            'docker': 'docker',
            'openstack_epoxy': 'openstack-keystone',
            'openstack_epoxy2': 'openstack-nova-neutron',
            'openstack_epoxy3': 'openstack-cinder-swift',
            'openstack_epoxy4': 'openstack-designate-octavia',
            'openstack_epoxy5': 'openstack-trove-rally',
            'openldap': 'openldap',
            'httpd': 'apache2',
            'httpd2': 'apache2-advanced',
            'nginx': 'nginx',
            'postgresql': 'postgresql',
            'mariadb': 'mariadb',
            'influxdb': 'influxdb',
            'valkey': 'valkey',
            'mssql2025': 'mssql',
            'ftp': 'ftp',
            'samba': 'samba',
            'mail': 'postfix-dovecot',
            'squid': 'squid',
            'haproxy': 'haproxy',
            'prometheus': 'prometheus-grafana',
            'sysstat': 'sysstat',
            'zabbix74': 'zabbix',
            'cacti': 'cacti',
            'munin': 'munin',
            'nagios': 'nagios',
            'audit': 'auditd',
            'apparmor': 'apparmor',
            'ufw': 'ufw',
            'nftables': 'nftables',
            'acl': 'acl',
            'acct': 'psacct',
            'rkhunter': 'rkhunter',
            'openscap': 'openscap',
            'lynis': 'lynis',
            'suricata': 'suricata',
            'aide': 'aide',
            'fail2ban': 'fail2ban',
            'pam': 'pam',
            'clamav': 'clamav',
            'borg': 'borgbackup',
            'restic': 'restic',
            'rsync': 'rsync',
            'ansible': 'ansible',
            'puppet': 'puppet',
            'terraform': 'terraform',
            'initial_conf': 'initial',
        }
        base = p_param.rstrip('0123456789')
        return sub_map.get(base, sub_map.get(p_param, 'general'))
        
    async def extract_tutorial_content(self, tutorial: Tutorial) -> Tutorial:
        """Extract full content from a tutorial page"""
        html = await self.fetch(tutorial.url)
        if not html:
            return tutorial
            
        soup = BeautifulSoup(html, 'html.parser')
        
        # Server World content is typically in a specific div
        # Look for the main content area
        content_div = soup.find('div', id='content') or soup.find('div', class_='content') or soup.find('main') or soup
        
        # Extract text content
        text = content_div.get_text('\n', strip=True)
        
        # Clean up - remove navigation/sidebar noise
        lines = text.split('\n')
        cleaned = []
        skip = False
        for line in lines:
            line = line.strip()
            if not line:
                continue
            # Skip navigation items
            if any(x in line for x in ['Server World', 'Other OS Configs', 'Privacy Policy', 'Support/Contact']):
                skip = True
                continue
            if skip and line.startswith('|'):
                continue
            if line.startswith('Debian 13 trixie') and 'Server World' in line:
                skip = False
            if not skip:
                cleaned.append(line)
                
        tutorial.content = '\n'.join(cleaned)
        return tutorial
        
    def parse_tutorial_steps(self, content: str) -> TutorialContent:
        """Parse the tutorial content into structured steps"""
        steps = []
        configs = []
        commands = []
        verification = []
        notes = []
        
        # Server World format: numbered steps with commands in code blocks
        lines = content.split('\n')
        current_step = None
        in_code = False
        code_lines = []
        
        for line in lines:
            line_stripped = line.strip()
            
            # Detect step headers like "[1] Install and Configure NTPsec."
            step_match = re.match(r'\[(\d+)\]\s*(.+)', line_stripped)
            if step_match:
                if current_step:
                    steps.append(current_step)
                current_step = {
                    'number': step_match.group(1),
                    'title': step_match.group(2),
                    'commands': [],
                    'config_changes': [],
                    'explanation': ''
                }
                continue
                
            # Detect code blocks (indented or markdown)
            if line_stripped.startswith('```') or line_stripped.startswith('root@') or line_stripped.startswith('# '):
                in_code = True
                code_lines.append(line_stripped)
            elif in_code and line_stripped and not line_stripped.startswith(' '):
                in_code = False
                if code_lines and current_step:
                    current_step['commands'].extend(code_lines)
                code_lines = []
                
        if current_step:
            steps.append(current_step)
            
        return TutorialContent(
            title="",
            steps=steps,
            notes=notes,
            commands=commands,
            configs=configs,
            verification=verification
        )

class HugoGenerator:
    def __init__(self, content_dir: Path):
        self.content_dir = content_dir
        
    def generate_front_matter(self, tutorial: Tutorial, weight: int) -> str:
        """Generate Hugo front matter"""
        # Create a clean slug
        slug = re.sub(r'[^a-z0-9-]', '-', tutorial.title.lower())
        slug = re.sub(r'-+', '-', slug).strip('-')
        
        return f"""---
title: "{tutorial.title}"
description: "Server World Debian 13 tutorial: {tutorial.title}"
weight: {weight}
category: "{tutorial.category}"
subcategory: "{tutorial.subcategory}"
serverworld_url: "{tutorial.url}"
---

"""
    
    def generate_seven_part_structure(self, tutorial: Tutorial, parsed: TutorialContent) -> str:
        """Generate the 7-part documentation structure"""
        parts = []
        
        # Part 1: Concept
        parts.append("## Concept\n")
        parts.append(f"This tutorial covers **{tutorial.title}** on Debian 13 (Trixie), based on the ")
        parts.append(f"[Server World guide]({tutorial.url}). ")
        parts.append("It provides step-by-step configuration with verification procedures.\n")
        
        # Part 2: Prerequisites
        parts.append("## Prerequisites\n")
        parts.append("- Debian 13 (Trixie) installed and updated\n")
        parts.append("- Root or sudo access\n")
        parts.append("- Basic familiarity with Linux command line\n")
        if tutorial.subcategory in ['ssh-server', 'ssh-client']:
            parts.append("- Network connectivity between client and server\n")
        if 'network' in tutorial.subcategory or 'ntp' in tutorial.subcategory:
            parts.append("- Static IP configuration recommended\n")
        parts.append("\n")
        
        # Part 3: Procedure
        parts.append("## Procedure\n")
        if parsed.steps:
            for step in parsed.steps:
                parts.append(f"### Step {step['number']}: {step['title']}\n")
                if step['explanation']:
                    parts.append(f"{step['explanation']}\n")
                if step['commands']:
                    parts.append("```bash\n")
                    for cmd in step['commands']:
                        if cmd.startswith('root@') or cmd.startswith('# '):
                            parts.append(f"{cmd}\n")
                    parts.append("```\n")
        else:
            parts.append("*Procedure steps extracted from Server World. See the full tutorial for details.*\n")
        parts.append("\n")
        
        # Part 4: Verification
        parts.append("## Verification\n")
        parts.append("After completing the procedure, verify the configuration:\n")
        parts.append("```bash\n")
        parts.append("# Example verification commands (adapt to your setup)\n")
        if 'ntp' in tutorial.subcategory:
            parts.append("ntpq -p\n")
            parts.append("chronyc sources\n")
        elif 'ssh' in tutorial.subcategory:
            parts.append("ssh -T user@hostname\n")
            parts.append("systemctl status ssh\n")
        elif 'dns' in tutorial.subcategory or 'bind' in tutorial.subcategory:
            parts.append("dig @localhost example.com\n")
            parts.append("named-checkconf\n")
        elif 'dhcp' in tutorial.subcategory:
            parts.append("kea-dhcp4 -t /etc/kea/kea-dhcp4.conf\n")
            parts.append("systemctl status kea-dhcp4\n")
        else:
            parts.append("systemctl status <service-name>\n")
            parts.append("journalctl -u <service-name> -f\n")
        parts.append("```\n\n")
        
        # Part 5: Troubleshooting
        parts.append("## Troubleshooting\n")
        parts.append("| Issue | Cause | Resolution |\n")
        parts.append("|-------|-------|------------|\n")
        parts.append("| Service fails to start | Configuration syntax error | Run config test (e.g., `nginx -t`, `named-checkconf`) |\n")
        parts.append("| Connection refused | Firewall blocking port | Allow port in nftables/UFW |\n")
        parts.append("| Permission denied | SELinux/AppArmor or file perms | Check audit log, adjust policy |\n")
        parts.append("| Time sync not working | NTP pool unreachable | Verify firewall, try alternate pool |\n")
        parts.append("\n")
        
        # Part 6: Lab Exercise
        parts.append("## Lab Exercise\n")
        parts.append("**Objective**: Deploy and validate this service in a test environment.\n\n")
        parts.append("1. Provision a Debian 13 VM (2 vCPU, 4 GB RAM, bridged network)\n")
        parts.append("2. Follow the Procedure steps above\n")
        parts.append("3. Run all Verification commands\n")
        parts.append("4. Intentionally break the service (stop it, corrupt config) and practice recovery\n")
        parts.append("5. Document any deviations from the guide\n\n")
        
        # Part 7: References
        parts.append("## References\n")
        parts.append(f"- [Server World Original Tutorial]({tutorial.url})\n")
        parts.append("- [Debian 13 Official Documentation](https://www.debian.org/doc/)\n")
        if 'ntp' in tutorial.subcategory:
            parts.append("- [Chrony Documentation](https://chrony.tuxfamily.org/doc/)\n")
            parts.append("- [NTPsec Documentation](https://www.ntpsec.org/)\n")
        elif 'ssh' in tutorial.subcategory:
            parts.append("- [OpenSSH Manual Pages](https://man.openbsd.org/ssh.1)\n")
        elif 'dns' in tutorial.subcategory or 'bind' in tutorial.subcategory:
            parts.append("- [BIND 9 Administrator Reference Manual](https://bind9.readthedocs.io/)\n")
        elif 'dhcp' in tutorial.subcategory:
            parts.append("- [Kea DHCP Documentation](https://kea.readthedocs.io/)\n")
        parts.append("\n")
        
        return ''.join(parts)
        
    def write_tutorial(self, tutorial: Tutorial, weight: int):
        """Write a complete tutorial page"""
        # Parse content
        parsed = self.parse_tutorial_steps(tutorial.content)
        
        # Generate content
        front_matter = self.generate_front_matter(tutorial, weight)
        body = self.generate_seven_part_structure(tutorial, parsed)
        
        # Determine output path
        cat_dir = self.content_dir / f"linux/debian-13/{tutorial.category}/{tutorial.subcategory}"
        cat_dir.mkdir(parents=True, exist_ok=True)
        
        # Create filename from number and slug
        slug = re.sub(r'[^a-z0-9-]', '-', tutorial.title.lower())
        slug = re.sub(r'-+', '-', slug).strip('-')
        filename = f"{tutorial.number.zfill(2)}-{slug}.md"
        
        filepath = cat_dir / filename
        
        # Write file
        filepath.write_text(front_matter + body)
        logger.info(f"Written: {filepath}")
        
    def parse_tutorial_steps(self, content: str) -> TutorialContent:
        """Parse tutorial content into structured format"""
        steps = []
        lines = content.split('\n')
        current_step = None
        
        for line in lines:
            line_stripped = line.strip()
            
            # Step header: [1] Title
            step_match = re.match(r'\[(\d+)\]\s*(.+)', line_stripped)
            if step_match:
                if current_step:
                    steps.append(current_step)
                current_step = {
                    'number': step_match.group(1),
                    'title': step_match.group(2),
                    'commands': [],
                    'explanation': ''
                }
                continue
                
            # Commands: root@...# or $ 
            if line_stripped.startswith('root@') or line_stripped.startswith('# ') or line_stripped.startswith('$ '):
                if current_step:
                    current_step['commands'].append(line_stripped)
                    
        if current_step:
            steps.append(current_step)
            
        return TutorialContent(
            title="",
            steps=steps,
            notes=[],
            commands=[],
            configs=[],
            verification=[]
        )

async def main():
    content_dir = Path("/lab/orchidlabs-docs/content")
    
    async with ServerWorldExtractor(content_dir) as extractor:
        # Fetch index
        logger.info("Fetching Server World index...")
        index_html = await extractor.fetch(INDEX_URL)
        if not index_html:
            logger.error("Failed to fetch index")
            return
            
        # Parse all tutorials
        tutorials = extractor.parse_index(index_html)
        logger.info(f"Parsed {len(tutorials)} tutorials")
        
        # Filter to our 17 categories (skip installation)
        filtered = [t for t in tutorials if not t.category.startswith('00-')]
        logger.info(f"After filtering: {len(filtered)} tutorials")
        
        # Extract content for all tutorials (batch for rate limiting)
        logger.info("Extracting tutorial content...")
        batch_size = 5
        for i in range(0, len(filtered), batch_size):
            batch = filtered[i:i+batch_size]
            tasks = [extractor.extract_tutorial_content(t) for t in batch]
            await asyncio.gather(*tasks)
            await asyncio.sleep(1)  # Rate limiting
            
        # Save raw data
        data_file = content_dir / "serverworld_tutorials.json"
        data_file.write_text(json.dumps([t.to_dict() for t in filtered], indent=2))
        logger.info(f"Saved raw data to {data_file}")
        
    # Generate Hugo pages
    logger.info("Generating Hugo pages...")
    generator = HugoGenerator(content_dir)
    
    # Group by category/subcategory for weight assignment
    from collections import defaultdict
    grouped = defaultdict(list)
    for t in filtered:
        grouped[(t.category, t.subcategory)].append(t)
        
    for (cat, subcat), tuts in grouped.items():
        tuts.sort(key=lambda x: int(x.number) if x.number.isdigit() else 999)
        for idx, t in enumerate(tuts, 1):
            generator.write_tutorial(t, idx)
            
    logger.info("Generation complete!")

if __name__ == "__main__":
    asyncio.run(main())