# 🚨 Incident Response — Easy: "Who Broke In?"

> 🟢 **Difficulty:** Easy · 🏷️ `jq` `log-analysis` `access-log`

## Scenario

A web server's JSON access log was handed to you after a suspected breach. One
source IP scanned for hidden paths (lots of 404s) and then landed a successful
request against an admin endpoint. The log entry for that successful attack
carries the flag in its User-Agent field.

## Provided

- `access.log` — one JSON object per line (ip, ts, method, path, status, ua)

## Task

1. Count requests per IP to spot the scanner.
2. Find the successful (`status 200`) request against an `admin` path.
3. Read that entry's User-Agent.

**Flag:** the User-Agent of the successful attack (`NCD2026{...}`)
