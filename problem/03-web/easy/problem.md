# 🌐 Web Exploitation — Easy: "Hidden Admin"

> 🟢 **Difficulty:** Easy · 🏷️ `whatweb` `nikto` `gobuster` `ffuf` `httpx` `curl` `recon`

## Scenario

Acme Corp left an internal portal exposed. The homepage looks empty, but an
**admin console** is sitting on an unlinked path — and it leaks a maintenance
token. Fingerprint the stack, brute-force the hidden directories, and read the token.

## Provided

- `app.py` — the target web application (Flask)
- `start-site.sh` — launches it on `http://127.0.0.1:5000` inside the lab

## Task

1. Start the target, then fingerprint the web stack.
2. Brute-force directories to find the hidden admin path.
3. Request it and read the maintenance token.

**Flag:** the maintenance token (`NCD2026{...}`)
