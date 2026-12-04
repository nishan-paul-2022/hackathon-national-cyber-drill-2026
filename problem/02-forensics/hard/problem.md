# 🧩 Digital Forensics — Hard: "Live Beacon"

> 🔴 **Difficulty:** Hard · 🏷️ `lsof` `psmisc` `pstree` `plaso` `volatility3` `live-IR` `deleted-fd` `memory`

## Scenario

You have shell access to a **live** compromised host. An implant is running
right now. It dropped its payload to disk, opened it, then **deleted the file** —
so the payload is gone from the filesystem but the process still holds it open.

You also recovered the host's `auth.log`, **and** a responder grabbed a full
**RAM capture** of the box while the implant's beacon was running. Build a
timeline to see how the attacker got in, recover the implant's payload from the
running process, then carve the beacon's **C2 token** straight out of the memory
image with Volatility 3.

## Provided

- `start-scenario.sh` — run this **inside the lab** to spin up the live implant
- `auth.log` — authentication log captured from the host
- `mem.raw.xz` — xz-compressed physical RAM capture of the compromised host
- `debian-6.1.0-57-cloud-amd64.json.xz` — the matching Volatility 3 symbol table (ISF)

## Task

### Part A — live triage (on-disk payload)
1. Start the scenario, then find the suspicious process in the process tree.
2. Identify the **deleted file** the process is still holding open.
3. Recover the payload through the process's open file descriptor — **Flag 1**.
4. (Investigation) Build a timeline from `auth.log`: when did the attacker log in,
   and what persistence command did they run?

### Part B — memory forensics (C2 token)
5. Load the ISF, list the processes in the RAM capture with Volatility 3, and spot
   the implant's beacon (a process masquerading under a system-ish name).
6. Dump that process's environment and read the **C2 token** — **Flag 2**.

**Flag 1:** the recovered deleted payload (`NCD2026{...}`)
**Flag 2:** the C2 token hidden in the beacon's memory (`NCD2026{...}`)
