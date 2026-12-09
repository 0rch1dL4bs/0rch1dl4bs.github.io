---
title: "Getting Started & Language Basics"
linkTitle: "01. Getting Started"
weight: 10
description: "Go installation, Go Modules vs legacy GOPATH, CLI workflow, variables, data types, constants, operators, conditionals, and loops."
category: "Programming"
tags:
  - "golang"
  - "go-modules"
  - "basics"
  - "syntax"
---

## Overview

Study Area 01 establishes your local Go engineering environment and builds fluency in Go's core syntax. Unlike sprawling languages with dozens of redundant constructs, Go intentionally keeps its grammar compact (only **25 reserved keywords**) so codebases remain readable across teams and years.

This study area adapts Chapters **1.1–1.13** of *Dasar Pemrograman Golang* (Noval Agung Prayogo, GNU LGPL 2.1) and updates workspace setup to modern **Go Modules (`go.mod`)**.

---

## Learning Objectives

By completing this study area, you will be able to:

1. Install and verify a modern Go toolchain on Linux, macOS, or Windows and initialize projects with `go mod init`.
2. Use essential Go CLI commands (`go run`, `go build`, `go test`, `go fmt`, `go vet`, `go mod tidy`).
3. Declare typed, inferred, and multi-value variables, constants, and zero values without compiler errors.
4. Write idiomatic conditional branches (`if`, `switch`) and loops (`for`, `for range`, labeled `break`/`continue`).

---

## Modules in This Study Area

| # | Guide | Topics Covered |
| :---: | :--- | :--- |
| **01** | [Go Installation, Modules & CLI Workflow](/programming/golang/01-getting-started/01-go-installation-and-modules/) | Go architecture, installation, Go Modules vs legacy `GOPATH`, editors, essential `go` CLI commands |
| **02** | [Variables, Data Types, Constants & Operators](/programming/golang/01-getting-started/02-variables-types-and-operators/) | `Hello World`, comments, `var` vs `:=`, numeric/bool/string types, zero values, constants, `iota`, operators |
| **03** | [Control Flow & Loops](/programming/golang/01-getting-started/03-control-flow-and-loops/) | `if`/`else` with init statements, `switch`/`fallthrough`, `for` variants, `range`, labels |
