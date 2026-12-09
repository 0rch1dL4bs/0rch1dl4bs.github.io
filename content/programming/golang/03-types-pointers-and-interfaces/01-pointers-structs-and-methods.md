---
title: "Pointers, Structs, Methods & Package Visibility"
linkTitle: "01. Pointers, Structs & Methods"
weight: 10
description: "Understanding Go pointers (& and *), struct definitions and embedding, value vs pointer method receivers, and exported/unexported package visibility rules."
category: "Programming"
tags:
  - "golang"
  - "pointers"
  - "structs"
  - "methods"
---

## Pointers (`&` Address-Of, `*` Dereference)

Everything in Go is passed **by value** (copied). A pointer holds the memory address of a value so functions can mutate the original state or avoid copying large structs. Unlike C, Go has **no pointer arithmetic**, preventing out-of-bounds memory corruption.

```go
package main

import "fmt"

func increment(n *int) {
	if n == nil {
		return // Always guard against nil pointer dereference
	}
	*n = *n + 1
}

func main() {
	count := 10
	ptr := &count

	fmt.Printf("value=%d address=%p\n", *ptr, ptr)
	increment(&count)
	fmt.Println("after increment:", count) // 11
}
```

---

## Structs & Composition (Embedding)

Structs group typed fields together. Go favors **composition over inheritance** by embedding one struct inside another:

```go
package main

import "fmt"

type NetworkEndpoint struct {
	Host string
	Port int
}

// Service embeds NetworkEndpoint — its fields are promoted directly
type Service struct {
	Name string
	TLS  bool
	NetworkEndpoint
}

func main() {
	svc := Service{
		Name: "orchid-api",
		TLS:  true,
		NetworkEndpoint: NetworkEndpoint{
			Host: "10.0.1.25",
			Port: 8443,
		},
	}

	// Promoted field access
	fmt.Printf("%s listening on %s:%d (TLS=%t)\n", svc.Name, svc.Host, svc.Port, svc.TLS)
}
```

---

## Methods: Value Receiver vs. Pointer Receiver

Methods are functions with a **receiver** argument bound to a type:

```go
// Value receiver: works on a copy (cannot mutate caller's struct)
func (s Service) Address() string {
	return fmt.Sprintf("%s:%d", s.Host, s.Port)
}

// Pointer receiver: mutates the original struct in place
func (s *Service) EnableTLS(port int) {
	s.TLS = true
	s.Port = port
}
```

| Choose **Pointer Receiver (`*T`)** When... | Choose **Value Receiver (`T`)** When... |
| :--- | :--- |
| The method mutates the receiver's fields | The type is small & immutable (e.g., `time.Time`, coordinates) |
| The struct is large or contains a `sync.Mutex` (must never be copied!) | Concurrency safety benefits from value copying |
| Other methods on `T` already use pointer receivers (consistency) | The method only reads fields |

---

## Package Visibility (Exported vs. Unexported)

Go has **no `public`, `private`, or `protected` keywords**. Visibility is controlled purely by the **first letter's capitalization**:

| Identifier | Visibility | Example |
| :--- | :--- | :--- |
| Starts with **Uppercase** | **Exported** (accessible from other packages) | `type Server struct`, `Host string`, `func NewServer()` |
| Starts with **lowercase** | **Unexported** (package-private only) | `type config struct`, `apiKey string`, `func parseToken()` |

```go
package auth

type Token struct {
	Subject string // Exported: visible to callers & encoding/json
	secret  string // Unexported: hidden inside package auth
}

func NewToken(subject, secret string) *Token {
	return &Token{Subject: subject, secret: secret}
}
```

> **Security Tip:** Keep sensitive fields (passwords, private keys, tokens) unexported or tagged with `` `json:"-"` `` so they are never accidentally serialized into API responses or logs.

---

## Practice Exercise

Create a `Server` struct with `Hostname`, `IP`, and `Status` fields. Implement a value-receiver method `Summary() string` and a pointer-receiver method `SetStatus(newStatus string)`. Verify that calling `SetStatus("maintenance")` updates the struct in `main()`.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.22–1.25) by Noval Agung Prayogo under GNU LGPL 2.1.*
