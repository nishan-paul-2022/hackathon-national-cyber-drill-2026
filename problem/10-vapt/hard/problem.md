# 🧨 Boot2Root / VAPT — Hard: "Root via SUID"

> 🔴 **Difficulty:** Hard · 🏷️ `linpeas` `suid` `path-hijack` `privesc`

## Scenario

You've landed on the box as the low-privilege user `analyst`. The user flag is
yours — now get root. An admin left a custom **SUID-root** helper (`logcheck`)
that calls `cat` **without an absolute path**. Hijack `PATH` so your own `cat`
runs as root, and read `/root/root.txt`.

## Provided

- `setup.sh` — run this **as root inside the lab** to build the scenario
  (creates the `analyst` user, the SUID binary, and `/root/root.txt`)

## Task

1. Run `setup.sh`, then become `analyst` (`su analyst`).
2. Enumerate for privilege-escalation vectors (linpeas) and spot the odd SUID binary.
3. See that it runs `cat` without a full path; hijack `PATH` with your own `cat`.
4. Run the SUID binary to read the root flag.

**Flag:** the contents of `/root/root.txt` (`NCD2026{...}`)
