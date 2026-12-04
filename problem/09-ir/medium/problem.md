# 🚨 Incident Response — Medium: "Encoded Beacon"

> 🟠 **Difficulty:** Medium · 🏷️ `chainsaw` `powershell` `base64` `sysmon`

## Scenario

Sysmon process-creation events (exported to JSON) were collected from a
compromised Windows host. Among normal activity, the attacker ran an **encoded
PowerShell** command (`-enc`). Hunt it down and decode the payload.

## Provided

- `sysmon.json` — exported Sysmon events

## Task

1. Search the artefacts for the encoded PowerShell command.
2. Pull the Base64 blob after `-enc`.
3. Decode it (PowerShell `-enc` is Base64 of UTF-16LE text).

**Flag:** the decoded payload (`NCD2026{...}`)
