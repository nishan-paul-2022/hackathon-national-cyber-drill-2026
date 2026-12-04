# 🚨 Incident Response — Medium: "Encoded Beacon"

> 🟠 **Difficulty:** Medium · 🏷️ `chainsaw` `sigma` `powershell` `base64` `sysmon` `evtx`

## Scenario

Sysmon telemetry was collected from a compromised Windows estate. On one host the
events were exported to **JSON**; among normal activity the attacker ran an
**encoded PowerShell** command (`-enc`). On a second host you have the raw
**Sysmon `.evtx`** — hunt it with a **Sigma** rule to confirm the attacker's
hands-on-keyboard shell.

## Provided

- `sysmon.json` — exported Sysmon events (host 1)
- `sysmon-host2.evtx` — raw Sysmon event log (host 2)
- `rules/suspicious_cmd.yml` — a Sigma rule for `chainsaw hunt`

## Task

### Part 1 — the encoded beacon (the flag)
1. Search the JSON artefacts for the encoded PowerShell command (`chainsaw search`).
2. Pull the Base64 blob after `-enc`.
3. Decode it (PowerShell `-enc` is Base64 of UTF-16LE text) → **flag**.

### Part 2 — confirm with a Sigma hunt
4. Run `chainsaw hunt` with the provided Sigma rule over `sysmon-host2.evtx`
   (using chainsaw's bundled Sigma mapping) and confirm which process it flags.

**Flag:** the decoded payload from Part 1 (`NCD2026{...}`)
