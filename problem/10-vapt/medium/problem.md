# 🧨 Boot2Root / VAPT — Medium: "Foothold by Injection"

> 🟠 **Difficulty:** Medium · 🏷️ `curl` `command-injection` `rce` `foothold`

## Scenario

The target exposes an "Acme DNS Tools" web app that runs `host <input>` on the
server — and it drops your input straight into a shell command. Abuse the command
injection to run your own commands and read the user flag (`user.txt`) sitting in
the app's directory.

## Provided

- `app.py` — the vulnerable web application (Flask)
- `start-target.sh` — launches it on `http://127.0.0.1:5000` and drops `user.txt`

## Task

1. Start the target and confirm the lookup feature works.
2. Inject a second command via the `host` parameter.
3. Read `user.txt`.

**Flag:** the contents of `user.txt` (`NCD2026{...}`)
