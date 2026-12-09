---
title: "Arrays, Slices & Maps"
linkTitle: "01. Arrays, Slices & Maps"
weight: 10
description: "Deep dive into Go fixed-size arrays, dynamic slices (length, capacity, backing array pitfalls, append, copy), and hash maps."
category: "Programming"
tags:
  - "golang"
  - "arrays"
  - "slices"
  - "maps"
---

## Arrays (Fixed Length, Value Type)

An array has a fixed size that is **part of its type** (`[3]string` and `[4]string` are distinct types). Assigning or passing an array copies every element.

```go
var ports = [3]int{22, 80, 443}
autoSized := [...]string{"ssh", "http", "https"} // Compiler counts length = 3

for i, proto := range autoSized {
	fmt.Printf("[%d] %s -> port %d\n", i, proto, ports[i])
}
```

In day-to-day Go, arrays are mostly used for fixed-size hashes (e.g., `[32]byte` for SHA-256) or IP addresses; almost everything else uses **slices**.

---

## Slices (Dynamic Views over Backing Arrays)

A slice is a lightweight 3-word header: `(pointer to backing array, length, capacity)`.

```go
package main

import "fmt"

func main() {
	// Pre-allocate length 0, capacity 4 to reduce reallocations
	hosts := make([]string, 0, 4)
	hosts = append(hosts, "web-01", "web-02", "db-01")

	fmt.Printf("hosts=%v len=%d cap=%d\n", hosts, len(hosts), cap(hosts))

	// Sub-slicing shares the SAME backing array!
	webNodes := hosts[0:2]
	webNodes[0] = "edge-01"
	fmt.Println("hosts mutated via sub-slice:", hosts) // [edge-01 web-02 db-01]
}
```

### Avoiding Shared Backing-Array Mutation

1. **Copy into an independent slice**:
   ```go
   cloned := make([]string, len(hosts))
   copy(cloned, hosts)
   ```
   *(Or in Go 1.21+: `slices.Clone(hosts)` from the standard `slices` package.)*
2. **3-index slice expression (`s[low:high:max]`)**: Caps capacity so `append` allocates a fresh backing array instead of overwriting neighboring elements:
   ```go
   safeSub := hosts[0:2:2] // len=2, cap=2
   ```

---

## Maps (Key-Value Hash Tables)

Maps store unordered key-value pairs. **Always initialize a map** with `make` or a literal before writing; writing to a `nil` map causes a runtime panic.

```go
package main

import "fmt"

func main() {
	servicePorts := map[string]int{
		"ssh":   22,
		"http":  80,
		"https": 443,
	}

	// Add or update
	servicePorts["postgres"] = 5432

	// Comma-ok idiom distinguishes "missing key" from "zero value"
	if port, ok := servicePorts["redis"]; ok {
		fmt.Println("Redis port:", port)
	} else {
		fmt.Println("Redis not configured")
	}

	// Safe delete (no-op if key does not exist)
	delete(servicePorts, "http")

	// Iteration order in Go maps is intentionally randomized
	for name, port := range servicePorts {
		fmt.Printf("%-10s -> %d\n", name, port)
	}
}
```

> **Concurrency Pitfall:** Go's built-in `map` is **not safe for concurrent writes**. When sharing a map across goroutines, protect it with `sync.RWMutex` or use `sync.Map` (covered in Study Area 04).

---

## Practice Exercise

Build a slice of `map[string]string` representing 3 servers (`name`, `ip`, `role`). Filter and print only servers where `role == "database"`, then verify that modifying a `copy` of the slice does not alter the original slice's element order.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.14–1.16) by Noval Agung Prayogo under GNU LGPL 2.1.*
