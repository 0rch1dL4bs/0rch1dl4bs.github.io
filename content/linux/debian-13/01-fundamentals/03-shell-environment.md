---
title: "Shell Environment & Editor Configuration"
linkTitle: "03. Shell Environment"
description: "Configure bash aliases, functions, prompt, history, and vim/nano editor settings system-wide and per-user on Debian 13 and Ubuntu 24.04."
weight: 3
category: "Fundamental Linux and Administration Guides"

---

## 1. Overview

A well-configured shell environment improves productivity and reduces errors. This guide covers:
- **Bash aliases & functions** (global and per-user)
- **Prompt customization** (PS1, git status, exit codes)
- **History settings** (size, deduplication, timestamps)
- **Readline / inputrc** (key bindings, completion)
- **Editor configuration** (vim, nano, $EDITOR)

---

## 2. Bash Aliases & Functions

### 2.1 Global Aliases (`/etc/profile.d/`)

Create `/etc/profile.d/aliases.sh` for login shells:

```bash
# /etc/profile.d/aliases.sh
# System-wide aliases for login shells

# Safety aliases (prompt before destructive actions)
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'

# Listing shortcuts
alias ll='ls -alF'
alias la='ls -A'
alias l='ls -CF'

# Colorized output
alias grep='grep --color=auto'
alias fgrep='fgrep --color=auto'
alias egrep='egrep --color=auto'
alias diff='diff --color=auto'
alias ip='ip --color=auto'

# Human-readable units
alias df='df -h'
alias du='du -h'
alias free='free -h'
alias lsblk='lsblk -f'

# System shortcuts
alias ports='ss -tulnp'
alias listening='ss -tulnp | grep LISTEN'
alias myip='curl -s ifconfig.me'
alias update='apt update && apt upgrade -y'

# Enable alias expansion after sudo
alias sudo='sudo '
```

Make it work for non-login interactive shells too:

```bash
# Append to /etc/bash.bashrc
cat >> /etc/bash.bashrc << 'EOF'

# Source global aliases for non-login interactive shells
if [ -f /etc/profile.d/aliases.sh ]; then
    . /etc/profile.d/aliases.sh
fi
EOF
```

### 2.2 Per-User Aliases (`~/.bash_aliases`)

Debian's default `~/.bashrc` sources `~/.bash_aliases` if it exists.

```bash
# ~/.bash_aliases
# Personal aliases (loaded after global)

# Navigation
alias ..='cd ..'
alias ...='cd ../..'
alias ....='cd ../../..'
alias ~='cd ~'
alias -- -='cd -'

# Git
alias gs='git status'
alias ga='git add'
alias gc='git commit -m'
alias gp='git push'
alias gl='git pull --rebase'
alias gd='git diff'
alias gco='git checkout'
alias gb='git branch'
alias glog='git log --oneline --graph --decorate -20'

# Docker / Podman
alias d='docker'
alias dc='docker compose'
alias dps='docker ps --format "table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}"'
alias p='podman'

# Kubernetes
alias k='kubectl'
alias kgp='kubectl get pods -A'
alias kgs='kubectl get svc -A'
alias kgn='kubectl get nodes'
alias kctx='kubectl config get-contexts'
alias kns='kubectl config set-context --current --namespace'

# Terraform / Ansible
alias tf='terraform'
alias ap='ansible-playbook'

# System admin
alias journal='journalctl -xe'
alias failed='systemctl --failed'
alias reload='systemctl daemon-reload'
alias netstat='ss -tulnp'
alias iptables='iptables -nvL --line-numbers'
```

### 2.3 Useful Functions

```bash
# ~/.bash_aliases or ~/.bashrc

# Create directory and cd into it
mkcd() { mkdir -p "$1" && cd "$1"; }

# Extract any archive
extract() {
    if [ -f "$1" ]; then
        case "$1" in
            *.tar.bz2)   tar xjf "$1"   ;;
            *.tar.gz)    tar xzf "$1"   ;;
            *.bz2)       bunzip2 "$1"   ;;
            *.rar)       unrar x "$1"   ;;
            *.gz)        gunzip "$1"    ;;
            *.tar)       tar xf "$1"    ;;
            *.tbz2)      tar xjf "$1"   ;;
            *.tgz)       tar xzf "$1"   ;;
            *.zip)       unzip "$1"     ;;
            *.Z)         uncompress "$1";;
            *.7z)        7z x "$1"      ;;
            *)           echo "'$1' cannot be extracted via extract()" ;;
        esac
    else
        echo "'$1' is not a valid file"
    fi
}

# Find process by name
psg() { ps aux | grep -v grep | grep -i "$1"; }

# Quick backup with timestamp
bak() { cp "$1" "$1.bak.$(date +%Y%m%d_%H%M%S)"; }

# Show disk usage sorted
duh() { du -h --max-depth=1 "$@" | sort -hr; }

# Weather
wttr() { curl -s "wttr.in/${1:-}"; }
```

---

## 3. Prompt Customization (PS1)

### 3.1 Informative Prompt with Git

```bash
# ~/.bashrc additions

# Colors
RESET='\[\033[0m\]'
BOLD='\[\033[1m\]'
RED='\[\033[31m\]'
GREEN='\[\033[32m\]'
YELLOW='\[\033[33m\]'
BLUE='\[\033[34m\]'
MAGENTA='\[\033[35m\]'
CYAN='\[\033[36m\]'
WHITE='\[\033[37m\]'

# Git branch in prompt
parse_git_branch() {
    git branch 2>/dev/null | sed -n '/^\*/s/^\* //p'
}

# Exit code indicator
exit_code_prompt() {
    local code=$?
    if [ $code -ne 0 ]; then
        echo -n "${RED}✗${code}${RESET} "
    fi
}

# Prompt: user@host:path (git_branch) $ 
PS1="${exit_code_prompt}${GREEN}\u@\h${RESET}:${BLUE}\w${RESET}"
PS1+='${YELLOW}$(parse_git_branch)${RESET} '
PS1+='\$ '

# For root, show # and red hostname
if [ $EUID -eq 0 ]; then
    PS1="${RED}\u@\h${RESET}:${BLUE}\w${RESET} # "
fi
```

### 3.2 Minimal Prompt (for screenshots/docs)

```bash
PS1='\u@\h:\w\$ '
```

---

## 4. History Configuration

### 4.1 Enhanced History

```bash
# ~/.bashrc

# History size
HISTSIZE=10000
HISTFILESIZE=20000

# Ignore duplicates and commands starting with space
HISTCONTROL=ignoreboth:erasedups

# Append to history file, don't overwrite
shopt -s histappend

# Save multi-line commands as one entry
shopt -s cmdhist

# Add timestamps
HISTTIMEFORMAT='%F %T '

# Sync history across terminals immediately
PROMPT_COMMAND="history -a; history -c; history -r; $PROMPT_COMMAND"
```

### 4.2 History Search Bindings

```bash
# ~/.inputrc (or bind in ~/.bashrc)

# Up/Down arrow search history by prefix
"\e[A": history-search-backward
"\e[B": history-search-forward

# Ctrl+R reverse search (default)
# Ctrl+S forward search (enable)
"\C-s": forward-search-history

# Alt+. insert last argument
# Alt+_ same
```

---

## 5. Readline / Inputrc

### 5.1 Global `/etc/inputrc` Enhancements

```bash
# /etc/inputrc additions

# Case-insensitive completion
set completion-ignore-case on

# Show all matches on ambiguous
set show-all-if-ambiguous on
set show-all-if-unmodified on

# Don't ring bell
set bell-style none

# Colored completion
set colored-stats on
set colored-completion-prefix on

# Menu completion (Tab cycles)
TAB: menu-complete
"\e[Z": menu-complete-backward  # Shift+Tab

# Better word delimiters
set completion-query-items 100
```

### 5.2 Per-User `~/.inputrc`

```bash
# ~/.inputrc
$include /etc/inputrc

# Personal additions
set editing-mode emacs
set keymap emacs

# Ctrl+Left/Right word movement
"\e[1;5C": forward-word
"\e[1;5D": backward-word

# Alt+Backspace delete word backward
"\e\C-?": backward-kill-word
```

---

## 6. Editor Configuration

### 6.1 Vim (`/etc/vim/vimrc.local` or `~/.vimrc`)

#### System-wide (`/etc/vim/vimrc.local`)

```vim
" /etc/vim/vimrc.local - System-wide vim settings (Debian)

" Basic behavior
set nocompatible
set backspace=indent,eol,start
set autoindent
set smartindent
set tabstop=4
set shiftwidth=4
set expandtab
set number
set relativenumber
set cursorline
set showcmd
set wildmenu
set wildmode=longest:full,full
set ignorecase
set smartcase
set hlsearch
set incsearch
set inccommand=split
set scrolloff=5
set sidescrolloff=5
set splitbelow
set splitright
set termguicolors
set signcolumn=yes
set updatetime=300
set timeoutlen=500
set clipboard=unnamedplus
set undofile
set undodir=/var/cache/vim/undo
set backup
set backupdir=/var/cache/vim/backup
set directory=/var/cache/vim/swap

" Create undo/backup/swap directories
silent !mkdir -p /var/cache/vim/undo /var/cache/vim/backup /var/cache/vim/swap

" Visual: highlight trailing whitespace
highlight ExtraWhitespace ctermbg=red guibg=#ff5555
match ExtraWhitespace /\s\+$/

" Filetype-specific
autocmd FileType yaml setlocal ts=2 sts=2 sw=2 expandtab
autocmd FileType python setlocal ts=4 sts=4 sw=4 expandtab
autocmd FileType go setlocal ts=4 sts=4 sw=4 noexpandtab
autocmd FileType make setlocal noexpandtab
autocmd FileType markdown setlocal spell textwidth=80

" Security: modeline disabled
set nomodeline

" Key mappings
nnoremap <leader>w :w<CR>
nnoremap <leader>q :q<CR>
nnoremap <leader>h :nohlsearch<CR>
nnoremap <C-h> <C-w>h
nnoremap <C-j> <C-w>j
nnoremap <C-k> <C-w>k
nnoremap <C-l> <C-w>l
```

#### Per-User (`~/.vimrc`)

```vim
" ~/.vimrc - Personal additions
source /etc/vim/vimrc.local

" Plugins (using native packages)
packadd! vim-fugitive
packadd! vim-gitgutter
packadd! nerdtree
packadd! fzf.vim

" Personal mappings
nnoremap <leader>e :NvimTreeToggle<CR>
nnoremap <leader>f :Files<CR>
nnoremap <leader>g :Rg<CR>
```

**Install native packages:**
```bash
mkdir -p ~/.vim/pack/plugins/start
cd ~/.vim/pack/plugins/start
git clone https://github.com/tpope/vim-fugitive.git
git clone https://github.com/airblade/vim-gitgutter.git
git clone https://github.com/preservim/nerdtree.git
git clone https://github.com/junegunn/fzf.vim.git
```

### 6.2 Nano (`/etc/nanorc` or `~/.nanorc`)

```bash
# /etc/nanorc or ~/.nanorc

# Display
set constantshow
set linenumbers
set mouse
set autoindent
set smartindent
set tabsize 4
set tabstospaces
set softwrap
set atblanks
set minibar
set zero
set titlecolor bold,white
set statuscolor bold,white
set keycolor cyan
set functioncolor green
set numbercolor yellow
set selectedcolor white,blue

# Syntax highlighting (include all)
include "/usr/share/nano/*.nanorc"

# Key bindings
bind M-] indent main
bind M-[ unindent main
bind ^Q exit main
bind ^S savefile main
bind ^X cut main
bind ^V paste main
bind ^K cut main
bind ^U uncut main
bind ^T execute main
bind ^W whereis main
bind ^\ replace main
bind ^G help main
```

### 6.3 Default Editor ($EDITOR / $VISUAL)

```bash
# /etc/profile.d/editor.sh
export EDITOR=vim
export VISUAL=vim
export SUDO_EDITOR=vim
export GIT_EDITOR=vim
```

```bash
# Per-user override in ~/.bashrc
export EDITOR=nano
export VISUAL=nano
```

**Verify:**
```bash
echo $EDITOR
update-alternatives --config editor  # System default
```

---

## 7. Verification & Testing

| Check | Command | Expected |
|-------|---------|----------|
| Global aliases load (login) | `ssh user@host 'alias ll'` | `alias ll='ls -alF'` |
| Global aliases load (non-login) | `bash -c 'alias ll'` | Works (if sourced in bash.bashrc) |
| User aliases load | `alias gs` | `alias gs='git status'` |
| History settings | `echo $HISTSIZE $HISTCONTROL` | `10000 ignoreboth:erasedups` |
| Prompt shows git branch | `cd /git/repo && echo $PS1` | Contains `parse_git_branch` |
| Vim config loads | `vim --version | grep vimrc` | Shows `/etc/vim/vimrc.local` |
| Nano config loads | `nano --version | head -1` | Shows version |
| $EDITOR set | `echo $EDITOR` | `vim` or `nano` |
| `sudo` expands aliases | `sudo ll /root` | Lists `/root` |

---

## 8. Troubleshooting / Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| Aliases not in scripts | Non-interactive shell | Use functions or full paths in scripts |
| `sudo alias` fails | No trailing space in `alias sudo='sudo '` | Add space: `alias sudo='sudo '` |
| Vim colors wrong | `$TERM` not 256color/truecolor | `export TERM=xterm-256color` or `screen-256color` |
| History not shared | `PROMPT_COMMAND` not set | Add `history -a; history -c; history -r` to PROMPT_COMMAND |
| Up/Down doesn't search | `inputrc` not sourced | Check `~/.inputrc` includes `$include /etc/inputrc` |
| `update-alternatives` editor not vim | `vim.basic` not installed | `apt install vim` |
| Nano no syntax highlight | `include` path wrong | Use `include "/usr/share/nano/*.nanorc"` |

---

## 9. Reference & Related Topics

### Key Files
- `/etc/profile` — Login shell init
- `/etc/profile.d/*.sh` — Global login scripts
- `/etc/bash.bashrc` — System-wide bash interactive
- `/etc/inputrc` — Global readline
- `/etc/vim/vimrc.local` — System vim (Debian)
- `/etc/nanorc` — System nano
- `~/.bashrc` — User bash interactive
- `~/.bash_aliases` — User aliases (sourced by default bashrc)
- `~/.inputrc` — User readline
- `~/.vimrc` — User vim
- `~/.nanorc` — User nano

### Commands
```bash
alias / unalias / type
history / fc
bind -p | grep -E '(history-search|menu-complete)'
vim --version
nano --version
update-alternatives --config editor
```

### Related Guides
- [Users & Groups](./04-users-groups-permissions.md) — New users inherit global config
- [Process Management](./06-process-management.md) — `htop`, `pidstat` aliases
- [Scripting: Bash](../04-scripting-automation/01-bash-scripting.md) — Functions, arrays, traps

---

*Last updated: 2025-08-11 | Debian 13 (Trixie) / Ubuntu 24.04 | OrchidLabs*