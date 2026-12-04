# 🕵️ OSINT — Medium: "Zone Transfer"

> 🟠 **Difficulty:** Medium · 🏷️ `dig` `nslookup` `host` `dnsrecon` `axfr` `dns`

## Scenario

A company runs an internal DNS server for `acme-ncd.local` — and it's
misconfigured to allow **zone transfers (AXFR)** to anyone. That dumps every
record in the zone, including an internal host that was never meant to be public.

## Provided

- `start-dns.sh` — run this **inside the lab** to start the DNS server on `127.0.0.1:53`
- `dnsserver.py` — the server (used by the start script)

## Task

1. Start the DNS server.
2. Request a zone transfer of `acme-ncd.local` from `127.0.0.1`.
3. Read the leaked records and find the flag in a TXT record.

**Flag:** the TXT record value (`NCD2026{...}`)
