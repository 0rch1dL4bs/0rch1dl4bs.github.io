---
title: "Goroutines, Channels, Select & Timeouts"
linkTitle: "01. Goroutines & Channels"
weight: 10
description: "Launching goroutines, unbuffered and buffered channels, channel direction, multiplexing with select, range/close patterns, and timeouts."
category: "Programming"
tags:
  - "golang"
  - "goroutines"
  - "channels"
  - "select"
---

## Goroutines

A **goroutine** is a lightweight concurrent execution unit managed by the Go runtime (starting with only ~2 KB of stack space, compared to ~1–2 MB for an OS thread). Prefix any function call with `go` to launch it concurrently.

```go
package main

import (
	"fmt"
	"runtime"
	"sync"
)

func worker(id int, wg *sync.WaitGroup) {
	defer wg.Done()
	fmt.Printf("Worker %d executing concurrently\n", id)
}

func main() {
	fmt.Println("Available CPU cores:", runtime.NumCPU())

	var wg sync.WaitGroup
	for i := 1; i <= 4; i++ {
		wg.Add(1)
		go worker(i, &wg)
	}
	wg.Wait() // Never rely on time.Sleep to synchronize goroutines!
}
```

---

## Unbuffered vs. Buffered Channels

Channels provide typed, synchronized pipes between goroutines:

- **Unbuffered channel (`make(chan T)`)**: Synchronous handoff—send blocks until another goroutine receives, and vice versa.
- **Buffered channel (`make(chan T, capacity)`)**: Asynchronous up to `capacity` queued elements; send only blocks when the buffer is full.

```go
package main

import "fmt"

// Directional channel parameters prevent accidental misuse:
// chan<- string = send-only, <-chan string = receive-only
func produce(jobs chan<- string) {
	tasks := []string{"scan-dns", "check-tls", "audit-headers"}
	for _, t := range tasks {
		jobs <- t
	}
	close(jobs) // Always close from the SENDER side, never the receiver
}

func main() {
	jobs := make(chan string, 3) // Buffered channel (capacity 3)
	go produce(jobs)

	// range automatically terminates once the channel is closed and drained
	for job := range jobs {
		fmt.Println("Processing:", job)
	}
}
```

> **Channel Rules to Remember:**
> - Sending to a closed channel **panics**.
> - Closing a channel twice **panics**.
> - Receiving from a closed, empty channel immediately returns the zero value (`v, ok := <-ch` has `ok == false`).

---

## Multiplexing with `select` & Timeouts

`select` waits on multiple channel operations simultaneously and executes whichever becomes ready first—ideal for **timeouts** and **cancellation**:

```go
package main

import (
	"context"
	"fmt"
	"time"
)

func fetchMetadata(ctx context.Context, out chan<- string) {
	select {
	case <-time.After(150 * time.Millisecond):
		out <- "metadata-ok"
	case <-ctx.Done():
		// Exit cleanly to prevent goroutine leaks
		return
	}
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 500*time.Millisecond)
	defer cancel()

	ch := make(chan string, 1)
	go fetchMetadata(ctx, ch)

	select {
	case res := <-ch:
		fmt.Println("Received:", res)
	case <-ctx.Done():
		fmt.Println("Operation timed out:", ctx.Err())
	}
}
```

---

## Practice Exercise

Implement a **worker pool** of 3 goroutines reading URLs from a `jobs` channel and sending results to a `results` channel. Use `select` with a 2-second timeout so slow workers never hang the program.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.29–1.34) by Noval Agung Prayogo under GNU LGPL 2.1.*
