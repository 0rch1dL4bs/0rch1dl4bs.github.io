---
title: "Interfaces, any & Reflection"
linkTitle: "02. Interfaces, any & Reflection"
weight: 20
description: "Implicit interfaces, interface composition, empty interface (any), safe type assertions and type switches, and runtime inspection with reflect."
category: "Programming"
tags:
  - "golang"
  - "interfaces"
  - "any"
  - "reflection"
---

## Implicit Interfaces

An interface defines a **behavior contract** (a set of method signatures). In Go, types satisfy an interface **implicitly**—there is no `implements` keyword. If a type implements all methods declared by the interface, it automatically satisfies it.

```go
package main

import (
	"fmt"
	"math"
)

type Shape2D interface {
	Area() float64
	Perimeter() float64
}

type Circle struct{ Radius float64 }

func (c Circle) Area() float64      { return math.Pi * c.Radius * c.Radius }
func (c Circle) Perimeter() float64 { return 2 * math.Pi * c.Radius }

type Rectangle struct{ Width, Height float64 }

func (r Rectangle) Area() float64      { return r.Width * r.Height }
func (r Rectangle) Perimeter() float64 { return 2 * (r.Width + r.Height) }

func printMetrics(name string, s Shape2D) {
	fmt.Printf("%-10s -> area=%.2f perimeter=%.2f\n", name, s.Area(), s.Perimeter())
}

func main() {
	printMetrics("Circle", Circle{Radius: 5})
	printMetrics("Rectangle", Rectangle{Width: 4, Height: 6})
}
```

### Interface Composition

Small interfaces compose into richer ones (just like `io.ReadWriter` embeds `io.Reader` and `io.Writer`):

```go
type Shape3D interface {
	Shape2D
	Volume() float64
}
```

> **Go Proverb:** *"The bigger the interface, the weaker the abstraction."* Keep interfaces focused (1–3 methods) and define them on the **consumer** side rather than the producer side.

---

## Empty Interface (`any` / `interface{}`) & Type Assertions

The empty interface `interface{}`—aliased as **`any`** since Go 1.18—matches **every** type. It is commonly used for heterogeneous JSON payloads or generic logging fields.

Always use the **comma-ok form** or a **type switch** when extracting the concrete type to avoid panics:

```go
package main

import "fmt"

func describe(v any) {
	// Type switch (safe & clean)
	switch val := v.(type) {
	case int:
		fmt.Printf("int: %d\n", val)
	case string:
		fmt.Printf("string (%d bytes): %q\n", len(val), val)
	case []string:
		fmt.Printf("string slice: %v\n", val)
	default:
		fmt.Printf("other type: %T\n", val)
	}
}

func main() {
	var raw any = "orchidlabs"

	// Safe comma-ok type assertion
	if s, ok := raw.(string); ok {
		fmt.Println("Extracted string:", s)
	}

	describe(42)
	describe("go-1.23")
	describe([]string{"linux", "cloud", "go"})
}
```

---

## Runtime Inspection with `reflect`

The `reflect` package inspects types, struct tags, and fields at runtime—this is how `encoding/json`, ORMs, and validators work under the hood:

```go
package main

import (
	"fmt"
	"reflect"
)

type User struct {
	ID    int    `json:"id" validate:"required"`
	Email string `json:"email" validate:"email"`
}

func inspectStruct(v any) {
	rv := reflect.ValueOf(v)
	rt := reflect.TypeOf(v)

	if rt.Kind() == reflect.Ptr {
		rv = rv.Elem()
		rt = rt.Elem()
	}

	for i := 0; i < rt.NumField(); i++ {
		field := rt.Field(i)
		value := rv.Field(i)
		fmt.Printf("Field=%-6s Type=%-6s Value=%-20v json=%q validate=%q\n",
			field.Name, field.Type, value.Interface(),
			field.Tag.Get("json"), field.Tag.Get("validate"))
	}
}

func main() {
	inspectStruct(User{ID: 1, Email: "dev@orchidlabs.io"})
}
```

> **Performance & Safety Note:** Prefer concrete types, interfaces, or Go generics (`[T any]`) in hot paths. Reserve `reflect` for serialization, validation libraries, and framework tooling.

---

## Practice Exercise

Define a `Checker` interface with a single method `Check() error`. Implement it for two structs: `PortChecker` (checks that `Port` is in `1..65535`) and `URLChecker` (checks that `URL` starts with `https://`). Pass both into a `runChecks(checkers []Checker)` loop.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.26–1.28) by Noval Agung Prayogo under GNU LGPL 2.1.*
