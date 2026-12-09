---
title: "04. Bash Scripting & Automation"
linkTitle: "04. Scripting & Automation"
description: "Bash best practices, robust scripting patterns, Ansible playbooks, systemd automation, CI/CD basics, and infrastructure-as-code for Debian/Ubuntu."
weight: 4
category: "Scripting & Automation"
tags:
---

## Overview

Automation reduces toil, eliminates human error, and enables scale. This section covers **shell scripting** (the glue) and **configuration management / CI/CD** (the framework).

---

## Learning Path

### Bash Scripting Fundamentals

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 1 | [Bash Best Practices & Safety](./01-bash-best-practices.md) | `set -euo pipefail`, `shellcheck`, quoting, arrays, functions | 35 min |
| 2 | [Robust Script Patterns](./02-robust-patterns.md) | Traps, cleanup, logging, lockfiles, retries, timeouts, `getopts` | 40 min |
| 3 | [Data Processing in Bash](./03-data-processing.md) | `jq`, `awk`, `sed`, `grep -P`, CSV/JSON/YAML parsing, `mapfile` | 35 min |
| 4 | [Parallel Execution](./04-parallel-execution.md) | `xargs -P`, `GNU parallel`, coprocs, background jobs, `wait -n` | 30 min |
| 5 | [Interactive & TUI Scripts](./05-interactive-tui.md) | `select`, `read -e`, `dialog`/`whiptail`, `gum`, `fzf` integration | 30 min |

### System Automation with systemd

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 6 | [systemd Service Units](./06-systemd-services.md) | `Type=`, `ExecStartPre/Post`, `Restart=`, `WatchdogSec`, drop-ins | 35 min |
| 7 | [systemd Timers vs cron](./07-systemd-timers.md) | Monotonic vs realtime, `AccuracySec=`, `Persistent=`, calendar events | 30 min |
| 8 | [systemd Path & Socket Activation](./08-path-socket-activation.md) | `PathChanged=`, `Socket` units, `Accept=`, on-demand services | 30 min |
| 9 | [systemd-run & Transient Units](./09-systemd-run.md) | Ad-hoc services, `--scope`, `--user`, resource limits, `machinectl` | 25 min |

### Configuration Management with Ansible

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 10 | [Ansible Core Concepts](./10-ansible-core.md) | Inventory, modules, tasks, handlers, variables, facts, `ansible.cfg` | 40 min |
| 11 | [Roles & Collections](./11-ansible-roles.md) | Role structure, `meta/main.yml`, dependencies, Galaxy, `ansible-galaxy` | 40 min |
| 12 | [Ansible for Debian/Ubuntu](./12-ansible-debian-ubuntu.md) | `apt`, `apt_repository`, `debconf`, `unattended_upgrades`, `sysctl` | 45 min |
| 13 | [Ansible Vault & Secrets](./13-ansible-vault.md) | Encrypt vars/files, `vault_id`, `hashi_vault` plugin, rotation | 35 min |
| 14 | [Testing with Molecule](./14-molecule-testing.md) | `molecule.yml`, Docker driver, `converge`/`verify`, GitHub Actions | 45 min |

### Infrastructure as Code & GitOps

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 15 | [Git for Sysadmins](./15-git-sysadmin.md) | Branching, `rebase`, `cherry-pick`, signed commits, `git-crypt` | 30 min |
| 16 | [GitHub Actions for Ops](./16-github-actions-ops.md) | Workflows, `self-hosted` runners, environments, secrets, OIDC | 40 min |
| 17 | [GitLab CI for Infrastructure](./17-gitlab-ci-infra.md) | `.gitlab-ci.yml`, `rules:`, `needs:`, `trigger:`, Terraform state | 40 min |
| 18 | [Terraform Basics for Linux](./18-terraform-basics.md) | Providers, resources, state, modules, `null_resource` for scripts | 50 min |

### Observability as Code

| Order | Topic | Description | Time |
|-------|-------|-------------|------|
| 19 | [Prometheus Rule Files as Code](./19-prometheus-rules-code.md) | `PrometheusRule` CRD, recording/alerting rules, `promtool test` | 30 min |
| 20 | [Grafana Dashboards as JSON/Code](./20-grafana-dashboards-code.md) | `grafonnet`, `jsonnet`, dashboard provisioning, templating | 35 min |

---

## Script Template (Copy-Paste Starter)

```bash
#!/usr/bin/env bash
# ============================================================
# Script Name: <description>
# Author: <name>
# Version: 1.0.0
# Description: <one-liner>
# ============================================================
set -euo pipefail
IFS=$'\n\t'

# ---- Config ----
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly LOG_FILE="/var/log/$(basename "${0%.sh}").log"

# ---- Colors ----
readonly RED='\033[0;31m'
readonly GREEN='\033[0;32m'
readonly YELLOW='\033[1;33m'
readonly NC='\033[0m'

# ---- Functions ----
log()   { echo -e "${GREEN}[$(date +'%F %T')]${NC} $*" | tee -a "$LOG_FILE"; }
warn()  { echo -e "${YELLOW}[$(date +'%F %T')] WARN:${NC} $*" | tee -a "$LOG_FILE"; }
error() { echo -e "${RED}[$(date +'%F %T')] ERROR:${NC} $*" | tee -a "$LOG_FILE"; }
die()   { error "$*"; exit 1; }

usage() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]
Options:
  -h, --help     Show this help
  -v, --verbose  Verbose output
  -d, --dry-run  Show what would be done
EOF
}

# ---- Main ----
main() {
  local verbose=false dry_run=false

  while [[ $# -gt 0 ]]; do
    case $1 in
      -h|--help) usage; exit 0 ;;
      -v|--verbose) verbose=true ;;
      -d|--dry-run) dry_run=true ;;
      *) die "Unknown option: $1" ;;
    esac
    shift
  done

  # Script logic here
  log "Starting $(basename "$0")"
  # ...
  log "Completed successfully"
}

main "$@"
```

---

## Ansible Role Structure (Reference)

```
roles/
└── common/
    ├── defaults/main.yml      # Default variables (low precedence)
    ├── vars/main.yml          # Role variables (high precedence)
    ├── tasks/main.yml         # Task list
    ├── handlers/main.yml      # Handlers
    ├── templates/             # Jinja2 templates
    ├── files/                 # Static files
    ├── meta/main.yml          # Dependencies, galaxy info
    ├── library/               # Custom modules
    ├── module_utils/          # Shared module code
    └── tests/                 # Molecule tests
```

---

## Related Sections

| Section | Focus |
|---------|-------|
| [01-fundamentals](../01-fundamentals/) | Shell, processes, systemd basics |
| [02-server-labs](../02-server-labs/) | Targets to automate |
| [03-networking-security](../03-networking-security/) | Firewall rules, certs, SSH config as code |
| [05-troubleshooting-references](../05-troubleshooting-references/) | Debug scripts, Ansible failures, pipeline issues |

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*