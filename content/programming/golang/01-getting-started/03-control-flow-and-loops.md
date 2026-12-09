---
title: "Control Flow & Loops"
linkTitle: "03. Control Flow & Loops"
weight: 30
description: "Conditionals with if/else init statements, expressive switch blocks, all four Go for-loop forms, range iteration, and labeled break/continue."
category: "Programming"
tags:
  - "golang"
  - "control-flow"
  - "switch"
  - "loops"
---

## Conditional Branching: `if / else if / else`

Go does not require parentheses around conditions, but **curly braces `{}` are mandatory** even for single-line bodies.

### Scoped Temporary Variable in `if`

A hallmark Go idiom is declaring a scoped variable directly inside the `if` header—limiting its lifetime strictly to the conditional block:

```go
package main

import "fmt"

func main() {
	score := 84.5

	if percent := score / 100.0; percent >= 0.90 {
		fmt.Printf("%.1f%% — Excellent\n", percent*100)
	} else if percent >= 0.70 {
		fmt.Printf("%.1f%% — Pass\n", percent*100)
	} else {
		fmt.Printf("%.1f%% — Needs Review\n", percent*100)
	}
	// percent is out of scope here
}
```

---

## Expressive `switch` Statements

Go's `switch` is safer and cleaner than C/Java:
- **No implicit fallthrough**: Execution automatically stops at the end of a matching `case` (no `break` needed).
- **Multiple values per case**: Separate comma-delimited matches cleanly.
- **Expressionless `switch`**: Works as a readable replacement for long `if / else if` chains.

```go
package main

import "fmt"

func classifyHTTPStatus(code int) string {
	switch {
	case code >= 200 && code < 300:
		return "2xx Success"
	case code >= 300 && code < 400:
		return "3xx Redirection"
	case code == 401, code == 403:
		return "Auth / Access Denied"
	case code >= 400 && code < 500:
		return "4xx Client Error"
	case code >= 500:
		return "5xx Server Error"
	default:
		return "Other"
	}
}

func main() {
	for _, code := range []int{200, 301, 403, 404, 502} {
		fmt.Printf("%d -> %s\n", code, classifyHTTPStatus(code))
	}
}
```

If you explicitly want execution to continue into the immediately following `case`, use the `fallthrough` keyword (rarely needed in idiomatic Go).

---

## Loops: One Keyword (`for`) for Every Pattern

Go has **no `while` or `do-while` keywords**. A single `for` construct covers every looping pattern:

```go
package main

import "fmt"

func main() {
	// 1. Classic 3-component loop
	for i := 0; i < 3; i++ {
		fmt.Println("classic:", i)
	}

	// 2. While-style condition-only loop
	n := 1
	for n < 8 {
		n *= 2
	}
	fmt.Println("power of two:", n)

	// 3. Infinite loop with explicit break
	attempts := 0
	for {
		attempts++
		if attempts >= 3 {
			break
		}
	}

	// 4. Go 1.22+ integer range loop
	for i := range 3 {
		fmt.Println("range int:", i)
	}
}
```

---

## `break`, `continue`, and Labeled Loops

When breaking out of **nested loops**, attach a label to the outer `for` so `break` exits both loops cleanly without boolean flag variables:

```go
package main

import "fmt"

func main() {
outerLoop:
	for row := 0; row < 5; row++ {
		for col := 0; col < 5; col++ {
			if row == 2 && col == 3 {
				fmt.Printf("Target reached at (%d, %d); exiting outer loop\n", row, col)
				break outerLoop
			}
		}
	}
}
```

---

## Practice Exercise

Write a program that iterates over TCP ports `1` through `1024`, skips ports that are not multiples of `20` using `continue`, and classifies well-known ports (`22`, `80`, `443`) using a `switch` statement.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.12–1.13) by Noval Agung Prayogo under GNU LGPL 2.1.*
