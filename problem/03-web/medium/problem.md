# 🌐 Web Exploitation — Medium: "Shop Till You Dump"

> 🟠 **Difficulty:** Medium · 🏷️ `nmap` `sqlmap` `curl` `sql-injection` `union`

## Scenario

The Acme online shop looks up products by a numeric `id` — and drops that `id`
straight into a SQL query. A `secrets` table in the same database holds a flag.
Confirm the service, prove the injection, and dump the secret.

## Provided

- `app.py` — the target web application (Flask + SQLite)
- `start-site.sh` — launches it on `http://127.0.0.1:5000` inside the lab

## Task

1. Confirm the web service is up (port + banner).
2. Find and exploit the SQL injection in `/product?id=`.
3. Dump the `secrets` table and read the flag.

**Flag:** the value in `secrets.flag` (`NCD2026{...}`)
