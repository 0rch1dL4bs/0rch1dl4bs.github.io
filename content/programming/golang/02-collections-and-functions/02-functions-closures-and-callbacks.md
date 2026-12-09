---
title: "Functions, Closures & Callbacks"
linkTitle: "02. Functions, Closures & Callbacks"
weight: 20
description: "Go function definitions, multiple return values, variadic parameters, closures, immediately invoked functions, and passing functions as callbacks."
category: "Programming"
tags:
  - "golang"
  - "functions"
  - "variadic"
  - "closures"
  - "callbacks"
---

## Functions & Multiple Return Values

Go functions natively return multiple values—the foundation of Go's explicit `(result, error)` pattern:

```go
package main

import (
	"errors"
	"fmt"
	"math"
)

// Multiple return values with explicit error handling
func circleMetrics(diameter float64) (area float64, circumference float64, err error) {
	if diameter <= 0 {
		return 0, 0, errors.New("diameter must be positive")
	}
	radius := diameter / 2
	area = math.Pi * math.Pow(radius, 2)
	circumference = math.Pi * diameter
	return area, circumference, nil
}

func main() {
	area, circ, err := circleMetrics(10)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	fmt.Printf("Area: %.2f | Circumference: %.2f\n", area, circ)
}
```

> **Best Practice:** Use named return values sparingly (primarily for documentation or when modifying an error in `defer`), and prefer explicit `return a, b, nil` over naked `return` statements for readability.

---

## Variadic Functions (`...T`)

A variadic parameter accepts zero or more arguments of the same type and behaves as a slice inside the function body:

```go
func average(values ...float64) float64 {
	if len(values) == 0 {
		return 0
	}
	var sum float64
	for _, v := range values {
		sum += v
	}
	return sum / float64(len(values))
}

func main() {
	fmt.Println(average(10, 20, 30))

	// Expand an existing slice with ...
	latencies := []float64{12.4, 18.1, 9.7}
	fmt.Printf("Avg latency: %.2f ms\n", average(latencies...))
}
```

---

## Closures (Anonymous Functions Capturing State)

Functions are first-class values in Go. A **closure** captures variables from its enclosing lexical scope and preserves them across calls:

```go
package main

import "fmt"

// Function returning a stateful closure
func newCounter(start int) func() int {
	n := start
	return func() int {
		n++
		return n
	}
}

func main() {
	nextID := newCounter(100)
	fmt.Println(nextID()) // 101
	fmt.Println(nextID()) // 102

	// Immediately-Invoked Function Expression (IIFE)
	minVal, maxVal := func(nums []int) (int, int) {
		min, max := nums[0], nums[0]
		for _, v := range nums[1:] {
			if v < min {
				min = v
			}
			if v > max {
				max = v
			}
		}
		return min, max
	}([]int{42, 7, 19, 88, 3})

	fmt.Printf("min=%d max=%d\n", minVal, maxVal)
}
```

---

## Functions as Parameters (Callbacks & Custom Function Types)

Define a named function type to keep higher-order signatures clean and readable:

```go
package main

import (
	"fmt"
	"strings"
)

type FilterFunc func(string) bool

func filterStrings(items []string, predicate FilterFunc) []string {
	var result []string
	for _, item := range items {
		if predicate(item) {
			result = append(result, item)
		}
	}
	return result
}

func main() {
	domains := []string{"api.orchidlabs.io", "dev.local", "auth.orchidlabs.io", "test.internal"}

	prodOnly := filterStrings(domains, func(d string) bool {
		return strings.HasSuffix(d, ".orchidlabs.io")
	})

	fmt.Println("Production domains:", prodOnly)
}
```

---

## Practice Exercise

Write a variadic `filterPorts(predicate func(int) bool, ports ...int) []int` function and test it with two closures: one that keeps privileged ports (`<= 1024`) and another that keeps ephemeral ports (`>= 49152`).

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.17–1.21) by Noval Agung Prayogo under GNU LGPL 2.1.*
