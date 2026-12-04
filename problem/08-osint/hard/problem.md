# 🕵️ OSINT — Hard: "Registrar Leak → Handle Hunt"

> 🔴 **Difficulty:** Hard · 🏷️ `whois` `sherlock` `username-enum` `pivot` `osint`

## Scenario

Domain registration records (WHOIS) often leak more than they should — org
names, contact emails, and free-text remarks. A WHOIS server for
`acme-ncd.example` is reachable in the lab. One of its fields doesn't contain a
flag directly — it leaks the **username** the sysadmin reuses "on every corp
platform."

That's your pivot. Feed the handle to **sherlock** to find which platforms the
account exists on, then read the profile it turns up. The lab is offline, so the
two in-house "corp platforms" are stood up locally and sherlock is pointed at
them instead of the public internet.

## Provided

- `start-whois.sh` + `whois-handler.sh` — the WHOIS server (127.0.0.1:43)
- `id-server.py` — the local corp identity/profile platform (127.0.0.1:8899)
- `sherlock-sites.json` — the offline site list sherlock will check
- `osint-id.sh` — `start`/`stop` the identity server and swap sherlock's site
  list in/out (it restores the original on `stop`)

## Task

1. Start both servers.
2. Query the WHOIS record and pull out the leaked **handle**.
3. Run **sherlock** against that handle (using the provided offline site list)
   to find where the account exists.
4. Open the profile sherlock reports and read the flag.

**Flag:** the value on the account's profile (`NCD2026{...}`)
