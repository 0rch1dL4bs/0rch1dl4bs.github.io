---
title: "Hands-On Lab: Concurrent Health-Checker CLI & JSON API"
linkTitle: "03. Lab: Concurrent Checker & API"
weight: 30
description: "Capstone Go laboratory combining Go Modules, worker-pool goroutines, channels, context timeouts, net/http JSON API, and race-free unit testing."
category: "Programming"
tags:
  - "golang"
  - "lab"
  - "concurrency"
  - "rest-api"
  - "testing"
---

## Lab Objective

Build a self-contained, zero-dependency Go application called **`netprobe`** that ties together all six Go Study Areas:

1. **Go Modules** (`go.mod`) and structured package layout.
2. **Concurrency**: bounded worker-pool goroutines + channels + `context.WithTimeout` + `sync.WaitGroup`.
3. **Standard Library**: `net.Dialer` TCP probing, `flag`, `encoding/json`, and `net/http`.
4. **Verification**: table-driven `testing` + `httptest` + `go test -race`.

> **Local-First Scope:** Test only against `127.0.0.1` or hosts inside your own OrchidLabs laboratory network.

---

## Step 1 — Initialize the Module

```bash
mkdir -p ~/go-labs/netprobe
cd ~/go-labs/netprobe
go mod init orchidlabs.local/netprobe
```

---

## Step 2 — Implement the Concurrent TCP Prober (`probe.go`)

```go
package main

import (
	"context"
	"net"
	"sync"
	"time"
)

type ProbeResult struct {
	Target    string `json:"target"`
	Open      bool   `json:"open"`
	LatencyMS int64  `json:"latency_ms"`
	Error     string `json:"error,omitempty"`
}

func ProbeTCP(ctx context.Context, target string, timeout time.Duration) ProbeResult {
	start := time.Now()
	dialer := net.Dialer{Timeout: timeout}

	conn, err := dialer.DialContext(ctx, "tcp", target)
	latency := time.Since(start).Milliseconds()

	if err != nil {
		return ProbeResult{
			Target:    target,
			Open:      false,
			LatencyMS: latency,
			Error:     err.Error(),
		}
	}
	_ = conn.Close()
	return ProbeResult{
		Target:    target,
		Open:      true,
		LatencyMS: latency,
	}
}

func ProbeAll(ctx context.Context, targets []string, workers int, timeout time.Duration) []ProbeResult {
	if workers < 1 {
		workers = 1
	}

	jobs := make(chan string, len(targets))
	results := make(chan ProbeResult, len(targets))

	var wg sync.WaitGroup
	for i := 0; i < workers; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for target := range jobs {
				results <- ProbeTCP(ctx, target, timeout)
			}
		}()
	}

	for _, t := range targets {
		jobs <- t
	}
	close(jobs)

	wg.Wait()
	close(results)

	out := make([]ProbeResult, 0, len(targets))
	for r := range results {
		out = append(out, r)
	}
	return out
}
```

---

## Step 3 — Add CLI & JSON API Entrypoint (`main.go`)

```go
package main

import (
	"context"
	"encoding/json"
	"flag"
	"fmt"
	"log"
	"net/http"
	"strings"
	"time"
)

func main() {
	targetsFlag := flag.String("targets", "127.0.0.1:22,127.0.0.1:8080", "Comma-separated host:port list")
	workers := flag.Int("workers", 4, "Concurrent worker count")
	timeout := flag.Duration("timeout", 500*time.Millisecond, "Per-target TCP dial timeout")
	serveAddr := flag.String("serve", "", "Optional HTTP listen address (e.g. 127.0.0.1:8090)")
	flag.Parse()

	targets := parseTargets(*targetsFlag)

	if *serveAddr != "" {
		mux := http.NewServeMux()
		mux.HandleFunc("GET /api/v1/probe", func(w http.ResponseWriter, r *http.Request) {
			reqTargets := targets
			if q := r.URL.Query().Get("targets"); q != "" {
				reqTargets = parseTargets(q)
			}
			ctx, cancel := context.WithTimeout(r.Context(), 5*time.Second)
			defer cancel()

			res := ProbeAll(ctx, reqTargets, *workers, *timeout)
			w.Header().Set("Content-Type", "application/json")
			_ = json.NewEncoder(w).Encode(res)
		})

		srv := &http.Server{
			Addr:              *serveAddr,
			Handler:           mux,
			ReadHeaderTimeout: 5 * time.Second,
		}
		log.Printf("Serving JSON probe API on http://%s/api/v1/probe\n", *serveAddr)
		log.Fatal(srv.ListenAndServe())
	}

	ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancel()

	res := ProbeAll(ctx, targets, *workers, *timeout)
	enc, _ := json.MarshalIndent(res, "", "  ")
	fmt.Println(string(enc))
}

func parseTargets(raw string) []string {
	var out []string
	for _, part := range strings.Split(raw, ",") {
		if t := strings.TrimSpace(part); t != "" {
			out = append(out, t)
		}
	}
	return out
}
```

---

## Step 4 — Write Race-Checked Unit Tests (`probe_test.go`)

```go
package main

import (
	"context"
	"net"
	"testing"
	"time"
)

func TestProbeAllLocalListener(t *testing.T) {
	// Start an ephemeral local TCP listener for deterministic testing
	ln, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		t.Fatalf("failed to start local listener: %v", err)
	}
	defer ln.Close()

	go func() {
		for {
			conn, err := ln.Accept()
			if err != nil {
				return
			}
			_ = conn.Close()
		}
	}()

	ctx, cancel := context.WithTimeout(context.Background(), 3*time.Second)
	defer cancel()

	targets := []string{ln.Addr().String(), "127.0.0.1:1"}
	results := ProbeAll(ctx, targets, 2, 300*time.Millisecond)

	if len(results) != 2 {
		t.Fatalf("got %d results; want 2", len(results))
	}

	foundOpen := false
	for _, r := range results {
		if r.Target == ln.Addr().String() && r.Open {
			foundOpen = true
		}
	}
	if !foundOpen {
		t.Errorf("expected local listener %s to report open=true", ln.Addr().String())
	}
}
```

---

## Step 5 — Verify, Test & Build

```bash
# 1. Static analysis
go vet ./...

# 2. Unit tests with concurrent race detector
go test -v -race -cover ./...

# 3. Run in CLI mode
go run . -targets "127.0.0.1:22,127.0.0.1:8080" -workers 4

# 4. Run in HTTP JSON API mode
go run . -serve 127.0.0.1:8090
# In another terminal:
curl -s "http://127.0.0.1:8090/api/v1/probe?targets=127.0.0.1:8090,127.0.0.1:1" | jq .

# 5. Build a static production binary
CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o netprobe .
```

---

## Completion Checklist

- [ ] `go vet ./...` exits with zero warnings.
- [ ] `go test -v -race -cover ./...` passes with zero race conditions.
- [ ] CLI prints indented JSON for both open and closed local ports.
- [ ] HTTP API returns `application/json` on `GET /api/v1/probe`.

---

*Capstone Lab created for the OrchidLabs Go (Golang) Track, complementing the GNU LGPL 2.1 adapted syllabus of "Dasar Pemrograman Golang" by Noval Agung Prayogo.*
