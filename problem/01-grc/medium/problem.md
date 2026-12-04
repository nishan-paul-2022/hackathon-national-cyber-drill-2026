# 📋 Risk / Audit / GRC — Medium: "Compliance Check"

> 🟠 **Difficulty:** Medium · 🏷️ `openscap` `oscap` `oval` `compliance`

## Scenario

Part of a web server's Apache config was pulled for a compliance review. Run the
provided **OVAL** policy against it with **OpenSCAP**. Three vulnerability
definitions are defined — but only the one that actually **evaluates TRUE** against
the config carries the real flag (the other two are decoys).

## Provided

- `policy.oval.xml` — OVAL compliance policy
- `target-httpd.conf` — the Apache config excerpt to audit

## Task

Evaluate the policy, find the definition that is **true**, and read its title.

**Flag:** the title of the TRUE definition (`NCD2026{...}`)
