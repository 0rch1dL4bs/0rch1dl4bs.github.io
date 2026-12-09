---
title: "Web APIs, Databases & Testing"
linkTitle: "06. Web, Databases & Testing"
weight: 60
description: "Building production HTTP servers and clients with net/http, URL parsing, encoding/json, parameterized SQL and MongoDB access, unit tests and benchmarks, plus a capstone Go lab."
category: "Programming"
tags:
  - "golang"
  - "http"
  - "json"
  - "sql"
  - "testing"
  - "lab"
---

## Overview

Go's `net/http`, `encoding/json`, `database/sql`, and `testing` packages allow you to build fast, concurrent backend services and verifiable APIs with minimal external dependencies.

This study area adapts Chapters **1.48–1.55** of *Dasar Pemrograman Golang* (Noval Agung Prayogo, GNU LGPL 2.1), upgraded to Go 1.22+ enhanced `http.ServeMux` method/path routing, explicit HTTP server/client timeouts, parameterized SQL queries (preventing SQL injection), the official MongoDB Go driver, and table-driven `testing` + benchmarks—culminating in a hands-on capstone lab.

---

## Modules in This Study Area

| # | Guide | Topics Covered |
| :---: | :--- | :--- |
| **01** | [HTTP Servers, URL Parsing, JSON & REST APIs](/programming/golang/06-web-apis-databases-and-testing/01-http-url-json-and-rest-apis/) | `net/http` with Go 1.22+ routing, `net/url`, `encoding/json` struct tags, JSON REST API, timeout-hardened HTTP client |
| **02** | [SQL Databases, MongoDB & Unit Testing](/programming/golang/06-web-apis-databases-and-testing/02-sql-nosql-and-unit-testing/) | `database/sql` connection pooling & prepared queries, official `mongo-driver`, table-driven `testing.T`, benchmarks (`testing.B`), `httptest` |
| **03** | [Hands-On Lab: Concurrent Health-Checker CLI & JSON API](/programming/golang/06-web-apis-databases-and-testing/03-hands-on-lab-concurrent-cli-and-api/) | Capstone project integrating Go Modules, worker-pool goroutines, timeouts, `net/http` JSON API, and `go test -race` |
