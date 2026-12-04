# 🧩 Digital Forensics — Hard: "Live Beacon"

> 🔴 **Difficulty:** Hard · 🏷️ `lsof` `psmisc` `pstree` `plaso` `live-IR` `deleted-fd`

## Scenario

You have shell access to a **live** compromised host. An implant is running
right now. It dropped its payload to disk, opened it, then **deleted the file** —
so the payload is gone from the filesystem but the process still holds it open.

You also recovered the host's `auth.log`. Build a timeline to see how the
attacker got in, then recover the implant's payload from the running process.

## Provided

- `start-scenario.sh` — run this **inside the lab** to spin up the live implant
- `auth.log` — authentication log captured from the host

## Task

1. Start the scenario, then find the suspicious process in the process tree.
2. Identify the **deleted file** the process is still holding open.
3. Recover the payload through the process's open file descriptor — that's the flag.
4. (Investigation) Build a timeline from `auth.log`: when did the attacker log in,
   and what persistence command did they run?

**Flag:** the recovered payload (`NCD2026{...}`)
