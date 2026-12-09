---
title: "Types, Pointers & Interfaces"
linkTitle: "03. Types, Pointers & Interfaces"
weight: 30
description: "Memory semantics with pointers, structs and composition, value vs pointer methods, package visibility, implicit interfaces, any, and reflection."
category: "Programming"
tags:
  - "golang"
  - "pointers"
  - "structs"
  - "interfaces"
  - "reflection"
---

## Overview

Go deliberately omits class-based inheritance. Instead, it achieves clean modularity and polymorphism through **structs**, **composition (embedding)**, **pointer vs. value receivers**, and **implicitly satisfied interfaces**.

Mastering these concepts unlocks idiomatic Go architecture—including how `io.Reader`, `io.Writer`, `http.Handler`, and `error` plug together seamlessly across the entire Go ecosystem.

This study area adapts Chapters **1.22–1.28** of *Dasar Pemrograman Golang* (Noval Agung Prayogo, GNU LGPL 2.1).

---

## Modules in This Study Area

| # | Guide | Topics Covered |
| :---: | :--- | :--- |
| **01** | [Pointers, Structs, Methods & Package Visibility](/programming/golang/03-types-pointers-and-interfaces/01-pointers-structs-and-methods/) | `&` and `*`, pass-by-value vs pointer mutation, struct composition/embedding, value vs pointer receivers, exported vs unexported identifiers |
| **02** | [Interfaces, `any` & Reflection](/programming/golang/03-types-pointers-and-interfaces/02-interfaces-any-and-reflection/) | Implicit interfaces, embedded interfaces, `any` (`interface{}`), safe type assertions & type switches, `reflect` package |
