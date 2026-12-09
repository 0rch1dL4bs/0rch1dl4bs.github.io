---
title: "Concurrency & Synchronization"
linkTitle: "04. Concurrency & Sync"
weight: 40
description: "Go concurrency primitives: goroutines, unbuffered and buffered channels, select, timeouts, defer/panic/recover, sync.WaitGroup, sync.Mutex, and race detection."
category: "Programming"
tags:
  - "golang"
  - "concurrency"
  - "goroutines"
  - "channels"
  - "mutex"
---

## Overview

Concurrency is Go's defining superpower. Rather than spawning heavy OS threads directly, Go multiplexes tens of thousands of lightweight **goroutines** onto OS threads using its built-in **M:N scheduler**, coordinating them safely via **channels** (*"Do not communicate by sharing memory; instead, share memory by communicating"*) and `sync` primitives when shared state is required.

This study area adapts Chapters **1.29–1.36** and **1.56–1.57** of *Dasar Pemrograman Golang* (Noval Agung Prayogo, GNU LGPL 2.1), adding modern `context.Context` cancellation and `-race` detector usage.

---

## Modules in This Study Area

| # | Guide | Topics Covered |
| :---: | :--- | :--- |
| **01** | [Goroutines, Channels, Select & Timeouts](/programming/golang/04-concurrency-and-synchronization/01-goroutines-and-channels/) | `go` keyword, `GOMAXPROCS`, unbuffered vs buffered channels, directional channels, `select`, `range` & `close`, `time.After` & `context.WithTimeout` |
| **02** | [Defer, Error Handling, WaitGroup & Mutex](/programming/golang/04-concurrency-and-synchronization/02-sync-waitgroup-mutex-and-errors/) | `defer` vs `os.Exit`, `error` wrapping (`%w`), `panic`/`recover`, `sync.WaitGroup`, `sync.Mutex`/`RWMutex`, Go race detector (`-race`) |
