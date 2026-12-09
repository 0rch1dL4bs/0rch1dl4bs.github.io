---
title: "Go (Golang) Programming Track"
linkTitle: "Go (Golang)"
weight: 10
chapter: false
description: "Complete modern Go (Golang) curriculum adapted from Dasar Pemrograman Golang (GNU LGPL 2.1): fundamentals, collections, interfaces, goroutines, channels, standard library, REST APIs, SQL/NoSQL, and unit testing."
category: "Programming"
tags:
  - "programming"
  - "golang"
  - "go"
  - "concurrency"
  - "backend"
---

Welcome to the **OrchidLabs Go (Golang) Programming Track** — a complete, hands-on learning path taking you from your first `go mod init` to writing race-free concurrent CLI tools, JSON REST APIs, database-backed services, and benchmarked unit tests.

Go was created at Google by Robert Griesemer, Rob Pike, and Ken Thompson (announced 2009) to combine the **compilation speed and runtime efficiency of C** with **memory safety, garbage collection, clean readability, and first-class concurrency**. Today it powers core infrastructure across cloud, DevOps, and security engineering (Docker, Kubernetes, Terraform, Prometheus, Hugo, ffuf, Nuclei).

> **Open-Source Attribution & License Notice (GNU LGPL 2.1):**
> The syllabus and instructional progression of this Go track are adapted and modernized in English from the open-source e-book ***Dasar Pemrograman Golang*** by **Noval Agung Prayogo**, distributed under the **GNU Lesser General Public License v2.1 (GNU LGPL 2.1)**. All examples have been updated from Go 1.7 (`GOPATH`) to modern **Go 1.22+ (`go.mod` / Go Modules)** with updated security and concurrency best practices. In accordance with GNU LGPL 2.1, this adapted Go documentation retains attribution to the original author and remains freely shareable under the same license terms.

---

## Learning Architecture

```mermaid
flowchart TD
    S1["01. Getting Started<br/>Install · Go Modules · Variables · Loops"]
    S2["02. Collections & Functions<br/>Arrays · Slices · Maps · Closures · Callbacks"]
    S3["03. Types, Pointers & Interfaces<br/>Pointers · Structs · Methods · Interfaces · Reflect"]
    S4["04. Concurrency & Sync<br/>Goroutines · Channels · Select · WaitGroup · Mutex"]
    S5["05. Standard Library & Systems<br/>Strings · Time · Regex · Base64 · Hash · CLI · Exec · Files"]
    S6["06. Web APIs, Databases & Testing<br/>net/http · JSON · SQL · MongoDB · go test · Capstone Lab"]

    S1 --> S2 --> S3 --> S4 --> S5 --> S6
```

---

## Study Areas (Full 58-Topic Syllabus Mapped)

| # | Study Area | Core Topics Covered | Level |
| :---: | :--- | :--- | :--- |
| **01** | [Getting Started & Language Basics](/programming/golang/01-getting-started/) | Go overview, installation, Go Modules vs legacy `GOPATH`, `go` CLI, `Hello World`, variables, types, constants, operators, `if`/`switch`, `for`/`range` | Beginner |
| **02** | [Collections & Functions](/programming/golang/02-collections-and-functions/) | Arrays, slice internals (`len`/`cap`/`append`/`copy`), maps, functions, multiple returns, variadic functions, closures, function callbacks | Beginner |
| **03** | [Types, Pointers & Interfaces](/programming/golang/03-types-pointers-and-interfaces/) | Pointers, structs & embedding, value vs pointer methods, exported/unexported visibility, interfaces, `any` (`interface{}`), reflection (`reflect`) | Beginner → Intermediate |
| **04** | [Concurrency & Synchronization](/programming/golang/04-concurrency-and-synchronization/) | Goroutines, unbuffered & buffered channels, `select`, `range` & `close`, timeouts, `defer`/`os.Exit`, `error`/`panic`/`recover`, `sync.WaitGroup`, `sync.Mutex`, race detector | Intermediate |
| **05** | [Standard Library & Systems](/programming/golang/05-standard-library-and-systems/) | `fmt` layout verbs, `time` parsing & timers, `strconv`, `strings`, `regexp`, Base64, hashing (`SHA-1` vs `SHA-256`), `os.Args`/`flag`, `os/exec`, file I/O | Intermediate |
| **06** | [Web APIs, Databases & Testing](/programming/golang/06-web-apis-databases-and-testing/) | `net/http` servers & clients, `net/url`, `encoding/json`, JSON REST APIs, `database/sql`, MongoDB, `testing` & benchmarks, **Capstone Lab** | Intermediate |

---

## Prerequisites

- A Linux, macOS, or Windows workstation with terminal access.
- Go **1.22 or newer** installed (`go version`).
- Any code editor with Go language support (VS Code with the official `golang.go` extension, GoLand, or Neovim with `gopls`).

---

## Quick Verification

Verify your local Go toolchain before starting Study Area 01:

```bash
go version
go env GOPATH GOMODCACHE
```

---

*Adapted from "Dasar Pemrograman Golang" by Noval Agung Prayogo under GNU LGPL 2.1 — modernized for OrchidLabs.*
