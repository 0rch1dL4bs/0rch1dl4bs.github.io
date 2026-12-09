---
title: "Defer, Error Handling, WaitGroup & Mutex"
linkTitle: "02. Defer, Errors, WaitGroup & Mutex"
weight: 20
description: "Resource cleanup with defer vs os.Exit, idiomatic error handling and panic/recover, coordinating goroutines with sync.WaitGroup, protecting shared state with sync.Mutex, and running the race detector."
category: "Programming"
tags:
  - "golang"
  - "defer"
  - "errors"
  - "waitgroup"
  - "mutex"
---

## `defer` vs. `os.Exit`

`defer` schedules a function call to execute when the surrounding function returns—executing in **LIFO (last-in, first-out)** order. Use it to close files, release locks, and cancel contexts reliably.

```go
func readConfig(path string) error {
	f, err := os.Open(path)
	if err != nil {
		return err
	}
	defer f.Close() // Guaranteed to run on every return path

	// ... read file ...
	return nil
}
```

> **Critical Gotcha:** Calling `os.Exit(1)` (or `log.Fatal(...)`) terminates the process **immediately**—deferred functions **do not run**. Keep `os.Exit` inside `main()` only, and return `error` from helper functions.

---

## Idiomatic Error Handling, `panic`, and `recover`

Go treats errors as ordinary values rather than exceptions. Wrap errors with `fmt.Errorf("...: %w", err)` to preserve error chains for `errors.Is` and `errors.As`:

```go
package main

import (
	"errors"
	"fmt"
	"strings"
)

var ErrEmptyInput = errors.New("input cannot be empty")

func validateHost(host string) error {
	if strings.TrimSpace(host) == "" {
		return fmt.Errorf("validateHost: %w", ErrEmptyInput)
	}
	return nil
}

func safeExecute(fn func()) {
	defer func() {
		if r := recover(); r != nil {
			fmt.Println("Recovered from panic:", r)
		}
	}()
	fn()
}

func main() {
	err := validateHost("   ")
	if errors.Is(err, ErrEmptyInput) {
		fmt.Println("Handled validation error:", err)
	}

	safeExecute(func() {
		panic("unexpected parser crash")
	})
	fmt.Println("Program survived panic cleanly.")
}
```

Use `panic` only for truly unrecoverable programmer bugs (e.g., invalid compiled regex in `regexp.MustCompile`), never for normal runtime failures like network timeouts or missing files.

---

## Protecting Shared State with `sync.Mutex` & `sync.WaitGroup`

When multiple goroutines write to the same variable concurrently without synchronization, a **data race** occurs, leading to silent corruption or crashes. Combine `sync.WaitGroup` (to wait for completion) with `sync.Mutex` (mutual exclusion lock):

```go
package main

import (
	"fmt"
	"sync"
)

type SafeCounter struct {
	mu    sync.Mutex
	value int
}

func (c *SafeCounter) Inc() {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.value++
}

func (c *SafeCounter) Value() int {
	c.mu.Lock()
	defer c.mu.Unlock()
	return c.value
}

func main() {
	var wg sync.WaitGroup
	counter := &SafeCounter{}

	for i := 0; i < 1000; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := 0; j < 100; j++ {
				counter.Inc()
			}
		}()
	}

	wg.Wait()
	fmt.Println("Exact total (no race):", counter.Value()) // Always 100000
}
```

### Detecting Data Races Automatically

Always test concurrent code with Go's built-in race detector:

```bash
go run -race main.go
go test -race ./...
```

---

## Practice Exercise

Remove `c.mu.Lock()` and `defer c.mu.Unlock()` from `SafeCounter`, run `go run -race main.go`, observe the race detector stack trace, then restore the mutex and confirm zero warnings.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.35–1.36, 1.56–1.57) by Noval Agung Prayogo under GNU LGPL 2.1.*
