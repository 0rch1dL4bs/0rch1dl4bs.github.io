---
title: "Go Installation, Modules & CLI Workflow"
linkTitle: "01. Installation & Modules"
weight: 10
description: "Why Go excels for systems and security engineering, cross-platform installation, Go Modules vs legacy GOPATH, editor setup, and essential go CLI commands."
category: "Programming"
tags:
  - "golang"
  - "installation"
  - "go-modules"
  - "cli"
---

## Why Go (Golang)?

Go (created at Google by Robert Griesemer, Rob Pike, and Ken Thompson) was designed for large-scale networked systems, cloud infrastructure, and developer productivity:

- **Single Static Binary**: Compiles directly to native machine code with no external runtime VM required—ideal for containers, Linux servers, and portable security tools.
- **Built-in Concurrency**: Lightweight **goroutines** and **channels** make concurrent networking and I/O straightforward.
- **Fast Compilation & Strict Formatting**: `gofmt` enforces one universal code style; unused imports or variables fail at compile time rather than silently rotting.
- **Rich Standard Library**: Production HTTP servers, TLS, cryptography, JSON, SQL interfaces, and unit testing ship out of the box.

---

## Installing Go

### Linux (Debian / Ubuntu / Server)

Download the official tarball from `https://go.dev/dl/` rather than relying on outdated distribution packages:

```bash
# Replace version with the latest stable release from https://go.dev/dl/
GO_VERSION="1.23.4"
wget "https://go.dev/dl/go${GO_VERSION}.linux-amd64.tar.gz"

# Remove any prior installation and extract to /usr/local/go
sudo rm -rf /usr/local/go
sudo tar -C /usr/local -xzf "go${GO_VERSION}.linux-amd64.tar.gz"

# Add Go binary paths to your shell profile (~/.bashrc or ~/.zshrc)
echo 'export PATH=$PATH:/usr/local/go/bin:$HOME/go/bin' >> ~/.bashrc
source ~/.bashrc

go version
```

### macOS

```bash
brew install go
go version
```

### Windows

1. Download the official `.msi` installer from `https://go.dev/dl/`.
2. Run the installer (default target: `C:\Program Files\Go\`).
3. Open a new PowerShell or Command Prompt and verify with `go version`.

---

## Modern Go Modules vs. Legacy `GOPATH`

Earlier Go tutorials (Go 1.7–1.10) required placing every project strictly inside `$GOPATH/src/<project>`. Since Go 1.11+ (default since Go 1.16), **Go Modules** replaced `GOPATH` workspaces:

| Aspect | Legacy `GOPATH` (Go < 1.11) | Modern Go Modules (Go 1.16+) |
| :--- | :--- | :--- |
| Project location | Must live under `$GOPATH/src/` | Anywhere on disk |
| Dependency tracking | Unversioned global `$GOPATH/src` | Reproducible `go.mod` + cryptographic `go.sum` |
| Role of `GOPATH` | Source workspace | Cache & installed CLI binaries (`$GOPATH/bin`, default `~/go/bin`) |

Initialize a new project anywhere on your machine:

```bash
mkdir -p ~/projects/go-hello
cd ~/projects/go-hello
go mod init orchidlabs.local/go-hello
```

This creates a minimal `go.mod` file:

```text
module orchidlabs.local/go-hello

go 1.23
```

---

## Editor & Tooling Setup

Recommended environments with first-class `gopls` (official Go language server) integration:

- **Visual Studio Code**: Install the official **Go** extension (`golang.go`), then run `Go: Install/Update Tools` from the Command Palette.
- **GoLand**: Full JetBrains IDE with built-in debugger (`delve`) and profiler.
- **Neovim / Vim**: Configure `gopls` via `nvim-lspconfig` plus `gofmt`/`goimports` on save.

---

## Essential `go` CLI Commands

| Command | Purpose |
| :--- | :--- |
| `go mod init <module>` | Initialize a new Go module (`go.mod`) |
| `go mod tidy` | Add missing dependencies and prune unused ones from `go.mod` / `go.sum` |
| `go run .` | Compile and run the `main` package in the current directory |
| `go build -o app .` | Compile a standalone binary named `app` |
| `GOOS=linux GOARCH=amd64 go build .` | Cross-compile for another OS/architecture without extra toolchains |
| `go test -v ./...` | Run all unit tests across the module |
| `go test -race ./...` | Run tests with the built-in concurrent **data race detector** |
| `go fmt ./...` | Format all Go files to canonical style |
| `go vet ./...` | Static analyzer that catches suspicious constructs (bad `Printf` verbs, unreachable code, lock copies) |
| `go get <pkg>@latest` | Download and add/upgrade an external module dependency |

---

## Practice Exercise

1. Create a folder `~/go-lab-01` and initialize a module named `example.com/lab01`.
2. Inspect your Go environment using `go env GOOS GOARCH GOROOT GOPATH GOMODCACHE`.
3. Cross-compile a test binary for both Linux (`amd64`) and Windows (`amd64`) and verify file types with the Linux `file` command.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.1–1.5) by Noval Agung Prayogo under GNU LGPL 2.1.*
