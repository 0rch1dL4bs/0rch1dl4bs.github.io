---
title: "Standard Library & Systems Programming"
linkTitle: "05. Standard Library & Systems"
weight: 50
description: "Practical mastery of Go's standard library: fmt verbs, time & timers, strconv, strings, regexp, Base64, cryptographic hashing, CLI flags, os/exec, and file I/O."
category: "Programming"
tags:
  - "golang"
  - "stdlib"
  - "cli"
  - "crypto"
  - "files"
---

## Overview

Go's standard library eliminates the need for third-party dependencies in most systems, automation, and security scripting tasks. You can parse logs with `regexp`, compute cryptographic digests with `crypto/sha256`, build flag-driven CLIs with `flag`, invoke system utilities safely with `os/exec`, and manage files with `os`—all from the core distribution.

This study area adapts Chapters **1.37–1.47** of *Dasar Pemrograman Golang* (Noval Agung Prayogo, GNU LGPL 2.1), modernized to replace deprecated `ioutil` helpers with `os` equivalents and upgrade hashing examples to `SHA-256`.

---

## Modules in This Study Area

| # | Guide | Topics Covered |
| :---: | :--- | :--- |
| **01** | [Strings, Formatting, Time & Regular Expressions](/programming/golang/05-standard-library-and-systems/01-strings-formatting-time-and-regex/) | `fmt` format verbs, `time` layout `2006-01-02 15:04:05`, timers & tickers, `strconv`, `strings`, `regexp` |
| **02** | [Encoding, Crypto Hashing, CLI Flags, Exec & File I/O](/programming/golang/05-standard-library-and-systems/02-encoding-crypto-cli-exec-and-files/) | `encoding/base64`, `crypto/sha256` (vs legacy `sha1`), `os.Args` & `flag`, safe `os/exec`, `os.ReadFile`/`WriteFile`/streaming I/O |
