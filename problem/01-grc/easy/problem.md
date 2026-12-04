# 📋 Risk / Audit / GRC — Easy: "Second Opinion"

> 🟢 **Difficulty:** Easy · 🏷️ `lynis` `audit` `hardening`

## Scenario

A junior admin ran a **Lynis** security audit on the DMZ server and handed you the
raw report. Management wants to know what Lynis flagged as an actual **warning**
(not just a suggestion).

## Provided

- `lynis-report.dat` — the Lynis report

## Task

Lynis raised a warning about **kernel log messages potentially being lost**.
Identify the Lynis **test ID** responsible for that warning.

**Flag:** `NCD2026{<TEST-ID>}`
