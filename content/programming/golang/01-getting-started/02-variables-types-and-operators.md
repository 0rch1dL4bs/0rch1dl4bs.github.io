---
title: "Variables, Data Types, Constants & Operators"
linkTitle: "02. Variables, Types & Operators"
weight: 20
description: "First Go program, comments, variable declarations (var vs :=), primitive types, zero values, constants with iota, and arithmetic/comparison/logical operators."
category: "Programming"
tags:
  - "golang"
  - "variables"
  - "data-types"
  - "operators"
---

## First Program: Hello World

Every executable Go program belongs to `package main` and starts execution at `func main()`:

```go
package main

import "fmt"

// Single-line comment: entry point of the executable.
func main() {
	/*
	   Multi-line comment:
	   fmt.Println prints space-separated arguments followed by a newline.
	*/
	fmt.Println("Hello, OrchidLabs!", "Go version ready.")
}
```

Run it with:

```bash
go run main.go
```

> **Compiler Rule:** Unused imports and unused local variables are **compile-time errors** in Go. This keeps code clean and prevents dead code from accumulating.

---

## Variable Declarations

Go provides two primary declaration styles: explicit `var` (usable at package scope and inside functions) and short inference `:=` (usable **only inside functions**).

```go
package main

import "fmt"

// Package-level variable (must use var)
var appName = "OrchidLabs"

func main() {
	// 1. Explicit manifest typing
	var firstName string = "Ada"

	// 2. Type inference with := (preferred inside functions)
	lastName := "Lovelace"

	// 3. Multi-variable declaration
	var port, timeout int = 8080, 30
	host, tlsEnabled := "127.0.0.1", true

	// 4. Blank identifier (_) discards unwanted values intentionally
	_ = timeout

	fmt.Printf("%s — %s %s on %s:%d (TLS=%t)\n", appName, firstName, lastName, host, port, tlsEnabled)
}
```

### Zero Values

Go never leaves memory uninitialized. Any variable declared without an explicit value automatically receives its **zero value**:

| Type | Zero Value |
| :--- | :--- |
| `int`, `int64`, `uint`, `float64` | `0` |
| `bool` | `false` |
| `string` | `""` (empty string) |
| Pointers, slices, maps, channels, functions, interfaces | `nil` |

---

## Primitive Data Types

### Integers & Floating-Point Numbers

| Category | Types | Typical Use |
| :--- | :--- | :--- |
| Signed integers | `int`, `int8`, `int16`, `int32` (`rune`), `int64` | General counts (`int`), Unix timestamps (`int64`), Unicode code points (`rune`) |
| Unsigned integers | `uint`, `uint8` (`byte`), `uint16`, `uint32`, `uint64`, `uintptr` | Raw bytes (`byte`), network ports (`uint16`), bitmasks |
| Floating-point | `float32`, `float64` | Metrics, scientific math (prefer `float64`) |
| Boolean | `bool` | `true` or `false` |
| Strings | `string` | Immutable UTF-8 byte sequences |

> **No Implicit Numeric Conversion:** Go forbids mixing `int32` and `int64` or `int` and `float64` in expressions without an explicit cast (`float64(count) / total`). This eliminates an entire class of silent truncation bugs.

### Raw Strings (Backticks)

Use backticks `` ` `` for multi-line strings, regex patterns, or JSON payloads where escape characters (`\n`, `\"`) should remain literal:

```go
banner := `
  OrchidLabs Go CLI
  Config path: /etc/orchidlabs/config.yaml
`
```

---

## Constants & `iota`

Constants are evaluated at compile time and cannot be reassigned:

```go
const (
	DefaultHost = "0.0.0.0"
	DefaultPort = 8443
)

// iota auto-increments inside a const block (0, 1, 2, ...)
const (
	SeverityInfo = iota
	SeverityLow
	SeverityMedium
	SeverityHigh
	SeverityCritical
)

// Bit-shifting with iota for byte sizes
const (
	_  = iota
	KB = 1 << (10 * iota) // 1024
	MB                    // 1048576
	GB                    // 1073741824
)
```

---

## Operators

| Group | Operators | Notes |
| :--- | :--- | :--- |
| Arithmetic | `+`, `-`, `*`, `/`, `%` | Integer `/` truncates toward zero; `++` and `--` are statements only (not expressions like `x = i++`) |
| Comparison | `==`, `!=`, `<`, `<=`, `>`, `>=` | Always yields `bool` |
| Logical | `&&` (AND), `\|\|` (OR), `!` (NOT) | Short-circuit evaluated left to right |
| Bitwise | `&`, `\|`, `^`, `&^` (bit clear), `<<`, `>>` | Useful for subnet masks, flags, and binary protocols |

```go
package main

import "fmt"

func main() {
	a, b := 17, 5
	fmt.Println("Sum:", a+b, "Div:", a/b, "Mod:", a%b)

	isValidPort := 443 >= 1 && 443 <= 65535
	fmt.Println("Valid TCP port:", isValidPort)
}
```

---

## Practice Exercise

Write a small Go program that declares constants for `KB`, `MB`, and `GB` using `iota`, computes how many megabytes are in `536870912` bytes using explicit `float64` conversion, and prints the result with two decimal places (`fmt.Printf("%.2f MB\n", ...)`).

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.6–1.11) by Noval Agung Prayogo under GNU LGPL 2.1.*
