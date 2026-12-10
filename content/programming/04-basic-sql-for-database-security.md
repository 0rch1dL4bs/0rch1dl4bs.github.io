---
title: "Basic SQL for Database Security"
linkTitle: "04. Basic SQL"
weight: 40
description: "Learn relational database fundamentals, core SQL CRUD statements, and how parameterized queries in Python sqlite3 prevent SQL injection risks."
level: "Beginner"
tags:
  - sql
  - sqlite
  - databases
  - sqli-prevention
  - python
  - security
  - beginner
---

## Introduction

### What You Will Learn

- Core relational database concepts: **tables**, **rows**, **columns**, and **primary keys**.
- How to read and modify records using the five foundational SQL statements: `SELECT`, `WHERE`, `INSERT`, `UPDATE`, and `DELETE`.
- Why building SQL queries with string concatenation creates **SQL Injection (SQLi)** risk, and how **parameterized queries** (using `?` placeholders in Python `sqlite3`) eliminate that risk cleanly.

### Why It Matters

Almost every modern application—user directories, ticket trackers, inventory systems, and web portals—stores critical data in a database. Understanding basic SQL lets IT and security beginners inspect records, verify what queries actually do, and immediately spot the single most important database coding rule: **never concatenate untrusted user input directly into a SQL string**.

### Prerequisites

- Completion of [01. Python Fundamentals for Security Automation](/programming/01-python-fundamentals-for-security-automation/).
- Python 3 installed locally (Python includes the `sqlite3` module out of the box—no external database server required).

---

## Fundamentals

### Relational Database Building Blocks

A **relational database** organizes data into structured **tables**, much like well-defined spreadsheets:

- **Table**: A collection of related records (for example, `devices` or `users`).
- **Column (Field)**: A named attribute with a specific data type, such as `INTEGER` (whole numbers) or `TEXT` (strings).
- **Row (Record)**: One complete entry in the table (for example, a single server `web-01`).
- **Primary Key (`PRIMARY KEY`)**: A column whose value uniquely identifies every row in the table (such as `id`). No two rows can share the same primary key.

Example `devices` table:

| `id` (PRIMARY KEY) | `hostname` (`TEXT`) | `owner` (`TEXT`) | `status` (`TEXT`) |
|---|---|---|---|
| `1` | `web-01` | `alice` | `active` |
| `2` | `db-01` | `bob` | `active` |
| `3` | `backup-01` | `carol` | `maintenance` |

### Core SQL Statements (CRUD)

SQL (**Structured Query Language**) uses four core operations—often abbreviated **CRUD** (Create, Read, Update, Delete)—plus `WHERE` to target specific rows:

- **`INSERT`** — Adds new rows into a table.
- **`SELECT`** (with **`WHERE`**) — Reads columns from rows that match a condition.
- **`UPDATE`** (with **`WHERE`**) — Changes existing column values on matching rows.
- **`DELETE`** (with **`WHERE`**) — Removes matching rows from a table.

> **Safety tip:** Always double-check your `WHERE` clause before running `UPDATE` or `DELETE`. Omitting `WHERE` updates or deletes *every* row in the table!

---

## Core Concepts

### Why String Concatenation Creates SQL Injection Risk vs. Parameterized Queries

SQL injection happens when an application mixes **SQL command syntax** and **untrusted user data** into the same text string before sending it to the database engine. **Parameterized queries** (also called prepared statements) solve this by keeping the SQL structure completely separate from the user's input values.

```mermaid
flowchart TD
    Input["User Input\n(e.g., username from form)"] --> Path{"How Is the Query Built?"}
    Path -->|"String Concatenation\n(Unsafe)"| Unsafe["Query Text Altered Directly\nQuotes and SQL keywords parsed as code\n(SQL Injection Risk)"]
    Path -->|"Parameterized Query\n(WHERE username = ?)"| Safe["SQL Structure Compiled First\nInput Bound Strictly as Data\n(Safe Default)"]
```

### Core SQL Statement Reference

| Operation | SQL Statement | Example |
|---|---|---|
| Create table | `CREATE TABLE` | `CREATE TABLE devices (id INTEGER PRIMARY KEY, hostname TEXT NOT NULL);` |
| Insert row | `INSERT INTO ... VALUES` | `INSERT INTO devices (hostname, owner, status) VALUES (?, ?, ?);` |
| Read rows | `SELECT ... FROM ... WHERE` | `SELECT id, hostname FROM devices WHERE status = ?;` |
| Modify rows | `UPDATE ... SET ... WHERE` | `UPDATE devices SET status = ? WHERE hostname = ?;` |
| Remove rows | `DELETE FROM ... WHERE` | `DELETE FROM devices WHERE hostname = ?;` |

### Comparing Unsafe String Concatenation vs. Safe Parameterized Queries

| Aspect | Unsafe String Concatenation | Safe Parameterized Query (`?`) |
|---|---|---|
| Python pattern | `f"SELECT * FROM users WHERE username = '{user}'"` *(never do this)* | `conn.execute("SELECT * FROM users WHERE username = ?", (user,))` |
| How the database sees input | Merged directly into SQL syntax before parsing | Sent separately as a literal data value |
| Special characters (`'`, `;`, `--`) | Can break out of quotes and change query logic | Treated harmlessly as ordinary characters inside the string |
| Security posture | Vulnerable to SQL Injection (SQLi) | Primary defense recommended by OWASP |

---

## Practical Examples

Both examples use Python 3's built-in `sqlite3` module with an in-memory database (`":memory:"`), so they run cleanly anywhere without creating leftover files or installing a database server.

### Example 1: Creating a Table and Running Core CRUD Statements

Save as `inventory_crud.py`:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE devices (
        id INTEGER PRIMARY KEY,
        hostname TEXT NOT NULL,
        owner TEXT NOT NULL,
        status TEXT NOT NULL
    )
""")

cur.executemany(
    "INSERT INTO devices (hostname, owner, status) VALUES (?, ?, ?)",
    [
        ("web-01", "alice", "active"),
        ("db-01", "bob", "active"),
        ("backup-01", "carol", "maintenance"),
    ],
)
conn.commit()

print("Active devices:")
for row in cur.execute(
    "SELECT id, hostname, owner FROM devices WHERE status = ?",
    ("active",),
):
    print(f"  #{row[0]} | {row[1]:10} | owner={row[2]}")

cur.execute(
    "UPDATE devices SET status = ? WHERE hostname = ?",
    ("active", "backup-01"),
)
cur.execute(
    "DELETE FROM devices WHERE hostname = ?",
    ("web-01",),
)
conn.commit()

print("After UPDATE and DELETE:")
for row in cur.execute(
    "SELECT id, hostname, owner, status FROM devices ORDER BY id"
):
    print(f"  #{row[0]} | {row[1]:10} | owner={row[2]:6} | status={row[3]}")

conn.close()
```

Run the script:

```bash
python3 inventory_crud.py
```

**Expected Output:**

```text
Active devices:
  #1 | web-01     | owner=alice
  #2 | db-01      | owner=bob
After UPDATE and DELETE:
  #2 | db-01      | owner=bob    | status=active
  #3 | backup-01  | owner=carol  | status=active
```

Notice that a single-value parameter tuple in Python requires a trailing comma—for example, `("active",)`—so Python recognizes it as a tuple rather than a plain string in parentheses.

---

### Example 2: Safe Parameterized Queries Protect Against Unexpected Input

Suppose a login or user-lookup function searches a `users` table by `username`. If someone passes a string containing quotes and SQL logic—such as `' OR '1'='1`—an unsafe string-concatenated query (`"SELECT ... WHERE username = '" + username + "'"`) would be rewritten into a condition that matches *every* row in the table.

With a **parameterized query** using `?`, SQLite looks strictly for a literal username equal to `' OR '1'='1`. Since no such user exists, it safely returns an empty list `[]`.

Save as `safe_lookup.py`:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        role TEXT NOT NULL
    )
""")
conn.executemany(
    "INSERT INTO users (username, role) VALUES (?, ?)",
    [
        ("alice", "analyst"),
        ("bob", "admin"),
        ("carol", "auditor"),
    ],
)
conn.commit()


def lookup_user_safe(connection: sqlite3.Connection, username: str) -> list[tuple]:
    query = "SELECT id, username, role FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchall()


print("Normal lookup ('alice'):", lookup_user_safe(conn, "alice"))

untrusted_input = "' OR '1'='1"
print("Untrusted lookup (\"' OR '1'='1\"):", lookup_user_safe(conn, untrusted_input))

conn.close()
```

Run the script:

```bash
python3 safe_lookup.py
```

**Expected Output:**

```text
Normal lookup ('alice'): [(1, 'alice', 'analyst')]
Untrusted lookup ("' OR '1'='1"): []
```

By always using `?` placeholders in SQLite (or the equivalent driver placeholder such as `%s` in PostgreSQL/MySQL libraries), you keep SQL structure and user data strictly separated.

---

## Knowledge Check

1. What is the role of a `PRIMARY KEY` column in a relational database table?
<details>
<summary>Show Answer</summary>
A <code>PRIMARY KEY</code> uniquely identifies each row in a table so no two rows can share the same key value, making lookups, updates, and relationships between tables unambiguous and reliable.
</details>

2. What happens if you run `UPDATE devices SET status = 'retired';` without a `WHERE` clause?
<details>
<summary>Show Answer</summary>
Without a <code>WHERE</code> clause to filter which rows match, SQL applies the update to <em>every row</em> in the <code>devices</code> table.
</details>

3. Why does a parameterized query with `?` prevent SQL injection even when user input contains single quotes or SQL keywords?
<details>
<summary>Show Answer</summary>
The database engine parses and compiles the SQL command structure first with the <code>?</code> placeholder, then binds the user-supplied value strictly as literal data. Quotes or SQL keywords inside the value are never interpreted as executable SQL syntax.
</details>

4. In Python's `sqlite3`, why must you write `("alice",)` with a trailing comma when passing a single parameter?
<details>
<summary>Show Answer</summary>
<code>execute()</code> expects a sequence (such as a tuple) of parameter values. In Python, <code>("alice")</code> is just a plain string in parentheses, whereas <code>("alice",)</code> is a one-element tuple.
</details>

---

## Further Reading

- [SQLite Official Documentation](https://www.sqlite.org/docs.html) — Complete SQL syntax and architecture guide for SQLite.
- [Python `sqlite3` Module Documentation](https://docs.python.org/3/library/sqlite3.html) — Official Python guide to safe parameterized queries and transactions.
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) — Defensive best practices for preventing SQL injection across languages and databases.
- **Continue Learning:** Return to the [Programming Overview](/programming/), apply these foundations in [Cybersecurity](/cybersecurity/), or explore the next domain: [OT / ICS](/ot-ics/).
