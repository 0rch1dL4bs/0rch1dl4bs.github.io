---
title: "Programming"
weight: 95
chapter: false
icon: "code"
description: "Structured systems, backend, and security programming tracks for engineers and security practitioners covering modern Go (Golang) and Python & Applied Cryptography."
---

Welcome to the **OrchidLabs Programming Hub** — a practical, code-first technical curriculum focused on building reliable systems software, command-line utilities, concurrent network services, and production-grade APIs.

Every track in this section emphasizes **runnable code**, **standard-library mastery**, **safe concurrency**, **automated testing**, and **security-aware engineering** rather than toy snippets.

---

## Learning Tracks

{{< cards columns="3" >}}
{{< card title="Go (Golang)" icon="code" href="/programming/golang/" params=`{"accent":"sky","tags":["Go 1.22+","Concurrency","REST APIs","GNU LGPL 2.1"]}` >}}
Complete zero-to-production Go curriculum: syntax, slices & maps, interfaces, goroutines & channels, standard library, HTTP/JSON APIs, SQL/NoSQL, testing, and a concurrent CLI/API lab.
{{< /card >}}

{{< card title="Python & Applied Cryptography" icon="code" href="/programming/python/" params=`{"accent":"amber","tags":["Python 3","Cryptanalysis","RSA","CC BY-NC-SA"]}` >}}
Learn Python 3 by implementing and breaking classical ciphers (Caesar, Transposition, Affine, Substitution, Vigenère), building RSA from scratch, and bridging to modern AES-GCM cryptography.
{{< /card >}}

{{< card title="Bash & Automation" icon="terminal" href="/linux/debian-13/" params=`{"accent":"emerald","tags":["Bash","systemd","Ansible"]}` >}}
Shell scripting patterns, safe Bash (`set -euo pipefail`), systemd timers, and infrastructure automation inside the Linux track.
{{< /card >}}
{{< /cards >}}

---

## Curriculum Philosophy

```mermaid
flowchart LR
    F["01. Language Core<br/>Types · Control Flow · Functions"]
    T["02. Type System<br/>Pointers · Structs · Interfaces"]
    C["03. Concurrency<br/>Goroutines · Channels · Mutex"]
    S["04. Systems & Stdlib<br/>CLI · Files · Crypto · Regex"]
    W["05. Services & Labs<br/>HTTP/JSON · SQL · Unit Tests"]

    F --> T --> C --> S --> W
```

| Principle | How OrchidLabs Applies It |
| :--- | :--- |
| **Modern Toolchains** | All Go examples use **Go Modules (`go.mod`)**, Go 1.22+ idioms, and standard `go test -race` verification. |
| **Standard Library First** | Master built-in packages (`net/http`, `encoding/json`, `database/sql`, `sync`, `testing`, `os/exec`) before adding external dependencies. |
| **Security by Default** | Highlight real-world pitfalls: SQL injection via string concatenation, weak hashes (`SHA-1` vs `SHA-256`), command injection in `os/exec`, and data races. |
| **Open Licensing & Attribution** | All adapted open-source curricula explicitly preserve upstream licenses and author credits. |

---

## Available Modules

| Track | Scope | Level | Status |
| :--- | :--- | :--- | :--- |
| **[Go (Golang) Programming Track](/programming/golang/)** | 6 Study Areas · 13 Technical Guides · 1 Capstone Lab | Beginner → Intermediate | Available |
| **[Python & Applied Cryptography Track](/programming/python/)** | 5 Core Modules · 1 Capstone Breaker CLI Lab (CC BY-NC-SA 3.0) | Beginner → Intermediate | Available |

---

*OrchidLabs — Technical Knowledge Base.*
