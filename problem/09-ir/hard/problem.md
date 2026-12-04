# 🚨 Incident Response — Hard: "Audit Trail"

> 🔴 **Difficulty:** Hard · 🏷️ `auditd` `ausearch` `execve` `linux-audit`

## Scenario

A Linux host had the Linux Audit framework (`auditd`) running with an `exec`
watch. After the breach you recovered its `audit.log`. The attacker's commands
are recorded as `EXECVE` events — but any argument with special characters is
stored **hex-encoded**, so it won't jump out on a plain `grep`. Reconstruct the
attacker's commands with `ausearch` and read what they ran.

## Provided

- `audit.log` — a Linux Audit log capture

## Task

1. Parse the log and list the `EXECVE` (command execution) events.
2. Have `ausearch` interpret/decode the records (hex args → readable text).
3. Read the attacker's `bash -c` command — it contains the flag.

**Flag:** the decoded command's payload (`NCD2026{...}`)
