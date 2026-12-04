# 🌐 Web Exploitation — Hard: "Brute & Bypass"

> 🔴 **Difficulty:** Hard · 🏷️ `ffuf` `hydra` `curl` `user-enum` `brute-force`

## Scenario

The Acme Ops portal has a login form that leaks whether a username exists
(it answers `Unknown user` for bad names, `Invalid password` for real ones).
Enumerate the valid account, brute-force its password, and log in to read the
ops token.

## Provided

- `app.py` — the target web application (Flask login)
- `start-site.sh` — launches it on `http://127.0.0.1:5000` inside the lab
- `users.txt` — candidate usernames
- `passwords.txt` — candidate passwords

## Task

1. Use the username oracle to find the valid account.
2. Brute-force that account's password.
3. Log in with the recovered credentials and read the ops token.

**Flag:** the ops token shown after login (`NCD2026{...}`)
