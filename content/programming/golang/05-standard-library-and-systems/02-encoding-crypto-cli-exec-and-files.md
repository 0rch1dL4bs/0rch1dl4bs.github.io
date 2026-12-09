---
title: "Encoding, Crypto Hashing, CLI Flags, Exec & File I/O"
linkTitle: "02. Encoding, Crypto, CLI & Files"
weight: 20
description: "Base64 encoding, SHA-256 vs legacy SHA-1 hashing, CLI flags with os.Args and flag, safe command execution with os/exec, and modern Go file I/O."
category: "Programming"
tags:
  - "golang"
  - "base64"
  - "sha256"
  - "cli"
  - "os-exec"
  - "files"
---

## Base64 Encoding & Cryptographic Hashing

```go
package main

import (
	"crypto/sha256"
	"encoding/base64"
	"encoding/hex"
	"fmt"
)

func main() {
	payload := "orchidlabs:go-security"

	// Standard Base64 (use base64.RawURLEncoding for JWTs / URLs)
	encoded := base64.StdEncoding.EncodeToString([]byte(payload))
	decoded, err := base64.StdEncoding.DecodeString(encoded)
	if err != nil {
		panic(err)
	}
	fmt.Printf("Base64: %s -> %s\n", encoded, string(decoded))

	// Cryptographic integrity hash (prefer SHA-256 over broken SHA-1)
	sum := sha256.Sum256([]byte(payload))
	fmt.Printf("SHA-256: %s\n", hex.EncodeToString(sum[:]))
}
```

> **Security Modernization Note:** Older Go tutorials (including 2017 editions) demonstrated `crypto/sha1` for hashing. **SHA-1 is cryptographically broken** for collision resistance and **must never** be used for passwords or digital signatures. Use `crypto/sha256` (or `sha512`) for integrity checksums, and **`golang.org/x/crypto/argon2` or `bcrypt`** for password storage.

---

## Command-Line Arguments (`os.Args`) & Flags (`flag`)

For structured CLI tools, prefer the standard `flag` package over manual `os.Args` indexing:

```go
package main

import (
	"flag"
	"fmt"
	"time"
)

func main() {
	host := flag.String("host", "127.0.0.1", "Target hostname or IP")
	port := flag.Int("port", 8080, "Target TCP port")
	timeout := flag.Duration("timeout", 2*time.Second, "Connection timeout")
	verbose := flag.Bool("v", false, "Enable verbose output")

	flag.Parse()

	fmt.Printf("Target=%s:%d Timeout=%v Verbose=%t ExtraArgs=%v\n",
		*host, *port, *timeout, *verbose, flag.Args())
}
```

Run with built-in `--help` support automatically generated:

```bash
go run main.go -host 10.0.0.5 -port 443 -timeout 500ms -v
```

---

## Executing System Commands Safely (`os/exec`)

`os/exec` runs external binaries directly **without invoking a shell**—meaning arguments are passed safely as an `argv` array, preventing shell command injection when user input is passed as separate arguments.

```go
package main

import (
	"context"
	"fmt"
	"os/exec"
	"time"
)

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 3*time.Second)
	defer cancel()

	// Safe: arguments are discrete elements, never concatenated into "sh -c ..."
	cmd := exec.CommandContext(ctx, "uname", "-s", "-r")
	out, err := cmd.CombinedOutput()
	if err != nil {
		fmt.Printf("Command failed: %v\nOutput: %s\n", err, out)
		return
	}
	fmt.Printf("System: %s", out)
}
```

> **Security Rule:** Avoid `exec.Command("sh", "-c", userInput)` whenever possible—passing untrusted input to a shell enables OS command injection.

---

## Modern File I/O (`os` & `bufio`)

Since Go 1.16, `io/ioutil` is deprecated—use `os.WriteFile`, `os.ReadFile`, and `bufio.Scanner` for large files:

```go
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	path := "sample.txt"

	// Write with restrictive permissions (0600 for sensitive files, 0644 for normal text)
	content := "line 1: linux\nline 2: networking\nline 3: golang\n"
	if err := os.WriteFile(path, []byte(content), 0o644); err != nil {
		panic(err)
	}
	defer os.Remove(path)

	// Read entire small file
	raw, err := os.ReadFile(path)
	if err != nil {
		panic(err)
	}
	fmt.Printf("Read %d bytes\n", len(raw))

	// Stream large files line-by-line without loading everything into RAM
	f, err := os.Open(path)
	if err != nil {
		panic(err)
	}
	defer f.Close()

	scanner := bufio.NewScanner(f)
	lineNo := 1
	for scanner.Scan() {
		fmt.Printf("[%d] %s\n", lineNo, scanner.Text())
		lineNo++
	}
	if err := scanner.Err(); err != nil {
		panic(err)
	}
}
```

---

## Practice Exercise

Build a CLI utility `filehash` using `flag` (`-file <path>`) that streams a file via `io.Copy(sha256.New(), f)` so it can hash multi-gigabyte files with constant memory usage, and prints its SHA-256 hex digest.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.43–1.47) by Noval Agung Prayogo under GNU LGPL 2.1.*
