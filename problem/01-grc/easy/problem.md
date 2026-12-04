# 📋 Risk / Audit / GRC — Easy: "Second Opinion"

> 🟢 **Difficulty:** Easy · 🏷️ `lynis` `audit` `hardening`

## Scenario

Management wants a hardening audit of the DMZ box. Run a **Lynis** system audit
yourself, then report what Lynis flagged as an actual **warning** (not just a
suggestion). One of the warnings is about **kernel log messages potentially
being lost**.

## Provided

Nothing to download — run the audit **inside the lab** on the Kali box itself:

```bash
./lab/lab.sh shell
lynis audit system --quick
```

## Task

1. Run `lynis audit system` and let it finish.
2. From the report, list the **warnings** it recorded.
3. Find the warning about kernel log messages being lost and read its Lynis
   **test ID**.

**Flag:** `NCD2026{<TEST-ID>}`
