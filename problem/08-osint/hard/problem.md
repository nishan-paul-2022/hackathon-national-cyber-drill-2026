# 🕵️ OSINT — Hard: "Registrar Leak"

> 🔴 **Difficulty:** Hard · 🏷️ `whois` `registration` `osint`

## Scenario

Domain registration records (WHOIS) often leak more than they should — org
names, contact emails, and free-text remarks. A WHOIS server for
`acme-ncd.example` is reachable in the lab. Query it and read the record
carefully; a flag is buried in one of its fields.

## Provided

- `start-whois.sh` — run this **inside the lab** to start the WHOIS server on `127.0.0.1:43`
- `whois-handler.sh` — the record it serves (used by the start script)

## Task

1. Start the WHOIS server.
2. Query `acme-ncd.example` with the WHOIS client, pointing it at `127.0.0.1`.
3. Read every field and find the flag.

**Flag:** the value hidden in the WHOIS record (`NCD2026{...}`)
