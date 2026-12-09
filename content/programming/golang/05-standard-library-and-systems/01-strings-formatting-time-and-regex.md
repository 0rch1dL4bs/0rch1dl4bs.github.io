---
title: "Strings, Formatting, Time & Regular Expressions"
linkTitle: "01. Strings, Time & Regex"
weight: 10
description: "fmt formatting verbs, Go's reference-time layout system, timers and tickers, strconv conversions, strings package utilities, and regexp pattern matching."
category: "Programming"
tags:
  - "golang"
  - "strings"
  - "time"
  - "regexp"
  - "fmt"
---

## `fmt` Format Verbs Quick Reference

| Verb | Meaning | Example Output |
| :--- | :--- | :--- |
| `%v` / `%+v` / `%#v` | Default value / struct with field names / Go-syntax representation | `{Host:10.0.0.1 Port:22}` |
| `%T` | Exact Go type | `*main.Service` |
| `%d` / `%b` / `%x` | Base-10 / binary / lowercase hex integer | `255` / `11111111` / `ff` |
| `%f` / `%.2f` | Floating-point / 2 decimal places | `3.14` |
| `%s` / `%q` | String / double-quoted escaped string | `"hello\n"` |
| `%p` | Pointer memory address | `0xc0000140a8` |

---

## Time, Parsing, Formatting & Timers

Instead of `YYYY-MM-DD`, Go formats and parses timestamps using a single memorable reference timestamp: **`Mon Jan 2 15:04:05 MST 2006`** (01/02 03:04:05 PM '06 -0700).

```go
package main

import (
	"fmt"
	"time"
)

func main() {
	now := time.Now().UTC()
	fmt.Println("RFC3339:", now.Format(time.RFC3339))
	fmt.Println("Custom :", now.Format("2006-01-02 15:04:05"))

	parsed, err := time.Parse("2006-01-02 15:04", "2026-12-09 22:30")
	if err != nil {
		panic(err)
	}
	fmt.Println("Parsed :", parsed)

	// Periodic ticker (always defer Stop to avoid timer leaks)
	ticker := time.NewTicker(100 * time.Millisecond)
	defer ticker.Stop()

	for i := 1; i <= 3; i++ {
		<-ticker.C
		fmt.Printf("Tick #%d\n", i)
	}
}
```

---

## Data Conversion (`strconv`) & String Manipulation (`strings`)

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	port, err := strconv.Atoi("8080")
	if err != nil {
		panic(err)
	}
	portStr := strconv.Itoa(port)
	fmt.Printf("port=%d string=%q\n", port, portStr)

	line := "  ssh, http, https  "
	cleaned := strings.TrimSpace(line)
	parts := strings.Split(cleaned, ",")
	for i := range parts {
		parts[i] = strings.ToUpper(strings.TrimSpace(parts[i]))
	}
	fmt.Println("Joined:", strings.Join(parts, " | "))
	fmt.Println("Contains HTTP:", strings.Contains(cleaned, "http"))
}
```

---

## Regular Expressions (`regexp`)

Go's `regexp` engine uses **RE2**, which guarantees **linear-time $O(n)$ matching**—making Go immune to catastrophic backtracking (ReDoS) vulnerabilities common in PCRE engines.

Compile expressions once at package scope with `regexp.MustCompile` rather than inside hot loops:

```go
package main

import (
	"fmt"
	"regexp"
)

var ipv4Pattern = regexp.MustCompile(`\b(?:\d{1,3}\.){3}\d{1,3}\b`)

func main() {
	logLine := "Failed password for root from 192.168.10.45 port 54211 via 10.0.0.1"
	ips := ipv4Pattern.FindAllString(logLine, -1)
	fmt.Println("Extracted IPs:", ips)

	redacted := ipv4Pattern.ReplaceAllString(logLine, "[REDACTED_IP]")
	fmt.Println("Sanitized log:", redacted)
}
```

---

## Practice Exercise

Write a small log parser that reads an array of syslog-style lines, parses timestamps in `"2006-01-02 15:04:05"` format, extracts IPv4 addresses via `regexp`, and counts occurrences per IP in a `map[string]int`.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.37–1.42) by Noval Agung Prayogo under GNU LGPL 2.1.*
