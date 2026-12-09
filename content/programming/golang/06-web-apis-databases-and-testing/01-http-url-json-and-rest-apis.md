---
title: "HTTP Servers, URL Parsing, JSON & REST APIs"
linkTitle: "01. HTTP, URL, JSON & APIs"
weight: 10
description: "Building timeout-hardened HTTP servers with Go 1.22+ net/http routing, URL parsing, encoding/json serialization, REST API endpoints, and HTTP client requests."
category: "Programming"
tags:
  - "golang"
  - "net-http"
  - "json"
  - "rest-api"
---

## URL Parsing (`net/url`)

```go
package main

import (
	"fmt"
	"net/url"
)

func main() {
	raw := "https://api.orchidlabs.io:8443/v1/nodes?env=prod&limit=25"
	u, err := url.Parse(raw)
	if err != nil {
		panic(err)
	}
	q := u.Query()
	fmt.Printf("Scheme=%s Host=%s Path=%s env=%s limit=%s\n",
		u.Scheme, u.Host, u.Path, q.Get("env"), q.Get("limit"))
}
```

---

## JSON Encoding & Decoding (`encoding/json`)

Use struct tags to control JSON field names, omit empty fields (`omitempty`), and exclude secrets (`json:"-"`):

```go
type Node struct {
	ID       string `json:"id"`
	Hostname string `json:"hostname"`
	Role     string `json:"role,omitempty"`
	APIKey   string `json:"-"` // Never serialized to JSON
}
```

---

## Production-Style JSON REST API (Go 1.22+ `net/http`)

Go 1.22 added native **HTTP method matching and path parameters (`{id}`)** directly to `http.ServeMux`—no third-party router needed for clean REST APIs:

```go
package main

import (
	"encoding/json"
	"log"
	"net/http"
	"sync"
	"time"
)

type ServiceItem struct {
	ID   string `json:"id"`
	Name string `json:"name"`
	Port int    `json:"port"`
}

type Store struct {
	mu    sync.RWMutex
	items map[string]ServiceItem
}

func (s *Store) handleList(w http.ResponseWriter, r *http.Request) {
	s.mu.RLock()
	defer s.mu.RUnlock()

	list := make([]ServiceItem, 0, len(s.items))
	for _, item := range s.items {
		list = append(list, item)
	}
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(list)
}

func (s *Store) handleGetByID(w http.ResponseWriter, r *http.Request) {
	id := r.PathValue("id") // Go 1.22+ native path parameter
	s.mu.RLock()
	item, ok := s.items[id]
	s.mu.RUnlock()

	if !ok {
		http.Error(w, `{"error":"service not found"}`, http.StatusNotFound)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(item)
}

func (s *Store) handleCreate(w http.ResponseWriter, r *http.Request) {
	// Always bound request body size to prevent memory-exhaustion DoS
	r.Body = http.MaxBytesReader(w, r.Body, 1<<20) // 1 MB limit

	var item ServiceItem
	if err := json.NewDecoder(r.Body).Decode(&item); err != nil || item.ID == "" {
		http.Error(w, `{"error":"invalid JSON payload"}`, http.StatusBadRequest)
		return
	}

	s.mu.Lock()
	s.items[item.ID] = item
	s.mu.Unlock()

	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(http.StatusCreated)
	_ = json.NewEncoder(w).Encode(item)
}

func main() {
	store := &Store{
		items: map[string]ServiceItem{
			"ssh": {ID: "ssh", Name: "OpenSSH", Port: 22},
		},
	}

	mux := http.NewServeMux()
	mux.HandleFunc("GET /api/v1/services", store.handleList)
	mux.HandleFunc("GET /api/v1/services/{id}", store.handleGetByID)
	mux.HandleFunc("POST /api/v1/services", store.handleCreate)

	// Always configure explicit timeouts (never use default http.ListenAndServe in production)
	srv := &http.Server{
		Addr:              "127.0.0.1:8080",
		Handler:           mux,
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       10 * time.Second,
		WriteTimeout:      15 * time.Second,
		IdleTimeout:       60 * time.Second,
	}

	log.Println("Listening on http://127.0.0.1:8080")
	log.Fatal(srv.ListenAndServe())
}
```

---

## Timeout-Hardened HTTP Client

Never use `http.Get(...)` in production services because `http.DefaultClient` has **no timeout** and can hang goroutines indefinitely:

```go
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"net/http"
	"time"
)

func fetchServices(ctx context.Context, endpoint string) ([]ServiceItem, error) {
	client := &http.Client{Timeout: 5 * time.Second}

	req, err := http.NewRequestWithContext(ctx, http.MethodGet, endpoint, nil)
	if err != nil {
		return nil, err
	}
	req.Header.Set("Accept", "application/json")

	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()

	if resp.StatusCode != http.StatusOK {
		return nil, fmt.Errorf("unexpected status: %s", resp.Status)
	}

	var result []ServiceItem
	if err := json.NewDecoder(resp.Body).Decode(&result); err != nil {
		return nil, err
	}
	return result, nil
}
```

---

## Practice Exercise

Extend the REST API above with a `DELETE /api/v1/services/{id}` endpoint, then test `GET`, `POST`, and `DELETE` locally using `curl`.

---

*Adapted and modernized from "Dasar Pemrograman Golang" (Chapters 1.48–1.52) by Noval Agung Prayogo under GNU LGPL 2.1.*
