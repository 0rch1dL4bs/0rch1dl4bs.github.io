---
title: "Collections & Functions"
linkTitle: "02. Collections & Functions"
weight: 20
description: "Mastering Go arrays, slices (backing arrays, len/cap, append, copy), maps, multi-return functions, variadic arguments, closures, and function callbacks."
category: "Programming"
tags:
  - "golang"
  - "slices"
  - "maps"
  - "functions"
  - "closures"
---

## Overview

Go's data-handling power rests on three built-in collection primitives—**arrays**, **slices**, and **maps**—paired with first-class **functions** that support multiple return values, variadic parameters, closures, and higher-order callbacks.

Understanding how slices share underlying memory and how Go uses `(value, error)` multiple return values prevents the most common bugs encountered by engineers transitioning from Python, JavaScript, or C.

This study area adapts Chapters **1.14–1.21** of *Dasar Pemrograman Golang* (Noval Agung Prayogo, GNU LGPL 2.1).

---

## Modules in This Study Area

| # | Guide | Topics Covered |
| :---: | :--- | :--- |
| **01** | [Arrays, Slices & Maps](/programming/golang/02-collections-and-functions/01-arrays-slices-and-maps/) | Fixed arrays, slice header (`ptr`, `len`, `cap`), `append`/`copy`, 3-index slicing, map operations & safe `ok` lookup |
| **02** | [Functions, Closures & Callbacks](/programming/golang/02-collections-and-functions/02-functions-closures-and-callbacks/) | Function signatures, multiple & named returns, variadic `...T`, closures & IIFE, passing functions as parameters |
