---
title: "SQL Databases, MongoDB & Unit Testing"
linkTitle: "02. SQL, MongoDB & Testing"
weight: 20
description: "Safe parameterized SQL with database/sql, official MongoDB Go driver basics, table-driven unit tests, benchmarks, and HTTP handler testing with httptest."
category: "Programming"
tags:
  - "golang"
  - "sql"
  - "mongodb"
  - "testing"
  - "benchmarks"
---

## Relational Databases (`database/sql`)

Go's `database/sql` package defines a standard database abstraction with built-in **connection pooling**. You only import a driver for your target engine (e.g., PostgreSQL via `github.com/jackc/pgx/v5/stdlib`, MySQL/MariaDB via `github.com/go-sql-driver/mysql`, or SQLite via `modernc.org/sqlite`).

```go
package main

import (
	"context"
	"database/sql"
	"fmt"
	"time"
)

type Student struct {
	ID    string
	Name  string
	Grade int
}

func queryByGrade(ctx context.Context, db *sql.DB, minGrade int) ([]Student, error) {
	// ALWAYS use parameterized placeholders (? for MySQL/SQLite, $1 for PostgreSQL)
	// Never build SQL strings with fmt.Sprintf — doing so causes SQL Injection!
	rows, err := db.QueryContext(ctx,
		"SELECT id, name, grade FROM students WHERE grade >= ? ORDER BY id", minGrade)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	var results []Student
	for rows.Next() {
		var s Student
		if err := rows.Scan(&s.ID, &s.Name, &s.Grade); err != nil {
			return nil, err
		}
		results = append(results, s)
	}
	if err := rows.Err(); err != nil {
		return nil, err
	}
	return results, nil
}

func configurePool(db *sql.DB) {
	db.SetMaxOpenConns(25)
	db.SetMaxIdleConns(10)
	db.SetConnMaxLifetime(5 * time.Minute)
	fmt.Println("Connection pool configured")
}
```

---

## NoSQL / MongoDB (Official Driver Modernization)

> **Modernization Note:** Earlier Go tutorials used the archived `gopkg.in/mgo.v2` driver. In modern Go, always use the official **`go.mongodb.org/mongo-driver/v2/mongo`** driver with `context.Context` timeouts and `bson.M` filters:

```go
package main

import (
	"context"
	"log"
	"time"

	"go.mongodb.org/mongo-driver/v2/bson"
	"go.mongodb.org/mongo-driver/v2/mongo"
	"go.mongodb.org/mongo-driver/v2/mongo/options"
)

func insertAuditEvent(uri string) error {
	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()

	client, err := mongo.Connect(options.Client().ApplyURI(uri))
	if err != nil {
		return err
	}
	defer func() { _ = client.Disconnect(context.Background()) }()

	coll := client.Database("orchidlabs").Collection("audit_events")
	_, err = coll.InsertOne(ctx, bson.M{
		"actor":     "ci-runner",
		"action":    "deploy",
		"timestamp": time.Now().UTC(),
	})
	if err != nil {
		return err
	}
	log.Println("Inserted audit event into MongoDB")
	return nil
}
```

---

## Table-Driven Unit Testing & Benchmarks (`testing`)

Go ships a full test and benchmark runner inside `go test`. Place test files alongside source code using the `*_test.go` suffix.

```go
// mathutil.go
package mathutil

func CubeVolume(side float64) float64 {
	if side < 0 {
		return 0
	}
	return side * side * side
}
```

```go
// mathutil_test.go
package mathutil

import "testing"

func TestCubeVolume(t *testing.T) {
	tests := []struct {
		name string
		side float64
		want float64
	}{
		{name: "positive integer", side: 3, want: 27},
		{name: "zero side", side: 0, want: 0},
		{name: "negative clamped to zero", side: -4, want: 0},
		{name: "fractional side", side: 0.5, want: 0.125},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			got := CubeVolume(tc.side)
			if got != tc.want {
				t.Errorf("CubeVolume(%v) = %v; want %v", tc.side, got, tc.want)
			}
		})
	}
}

func BenchmarkCubeVolume(b *testing.B) {
	for i := 0; i < b.N; i++ {
		_ = CubeVolume(4.5)
	}
}
```

### Testing HTTP Handlers Without Opening a Network Port (`net/http/httptest`)

```go
func TestHealthHandler(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/health", nil)
	rec := httptest.NewRecorder()

	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.WriteHeader(http.StatusOK)
		_, _ = w.Write([]byte(`{"status":"ok"}`))
	})

	handler.ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("status = %d; want 200", rec.Code)
	}
}
```

Run tests, coverage, race detection, and benchmarks:

```bash
go test -v -race -cover ./...
go test -bench=. -benchmem ./...
```

---

## Practice Exercise

Write table-driven unit tests for the `classifyHTTPStatus(code int) string` function from Study Area 01, then achieve 100% coverage verified via `go test -cover ./...`.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.53–1.55) by Noval Agung Prayogo under GNU LGPL 2.1.*
