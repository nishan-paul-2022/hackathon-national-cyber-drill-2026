# Solution — 09-ir / medium

**Given to you:** `problem/09-ir/medium/` → `problem.md`, `sysmon.json`, `sysmon-host2.evtx`, `rules/suspicious_cmd.yml`

> **Part 1** (`chainsaw search` over JSON → decode → the flag) is Steps 1–5.
> **Part 2** (`chainsaw hunt` with Sigma over the EVTX) is Step 6.
> (`sysmon-host2.evtx` is a public Sysmon sample from
> `sbousseaden/EVTX-ATTACK-SAMPLES`, used here as realistic hunt data.)

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/ir
cp problem/09-ir/medium/sysmon.json problem/09-ir/medium/sysmon-host2.evtx lab/workspace/ir/
cp -r problem/09-ir/medium/rules lab/workspace/ir/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/ir
```

### Step 3 — Search the JSON for the encoded PowerShell with chainsaw

**Command**
```bash
chainsaw search -i '\-enc' sysmon.json
```

**Expected output**
```
EventID: 1
Image: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
CommandLine: powershell.exe -nop -w hidden -enc TgBDAEQAMgAwADIANgB7AHAAMAB3ADMAcgBzAGgAMwBsAGwAXwAzAG4AYwAwAGQAMwBkAF8AYgAzADQAYwAwAG4AfQA=
User: CORP\alice
UtcTime: 2026-03-10 02:16:44

[+] Found 1 hits
```

### Step 4 — Extract the Base64 blob

**Command**
```bash
ENC=$(chainsaw search -i '\-enc' sysmon.json 2>/dev/null \
      | grep -i CommandLine | grep -oE '[A-Za-z0-9+/=]{20,}')
echo "$ENC"
```

**Expected output**
```
TgBDAEQAMgAwADIANgB7AHAAMAB3ADMAcgBzAGgAMwBsAGwAXwAzAG4AYwAwAGQAMwBkAF8AYgAzADQAYwAwAG4AfQA=
```

### Step 5 — Decode it (Base64 → UTF-16LE)

**Command**
```bash
echo "$ENC" | base64 -d | iconv -f UTF-16LE
```

**Expected output**
```
NCD2026{p0w3rsh3ll_3nc0d3d_b34c0n}
```

That's the flag. Part 2 below confirms the intrusion with a Sigma hunt.

---

## Part 2 — confirm with a Sigma hunt (chainsaw hunt)

### Step 6 — Hunt the raw EVTX with the provided Sigma rule

`chainsaw hunt` applies Sigma rules to Windows event logs using chainsaw's
bundled Sigma→EVTX mapping.

**Command**
```bash
chainsaw hunt --sigma rules \
  --mapping /opt/chainsaw/mappings/sigma-event-logs-all.yml \
  sysmon-host2.evtx
```

**Expected output (tail)**
```
... Suspicious Interactive cmd.exe Shell ...
    Image:       C:\Windows\System32\cmd.exe
    ParentImage: C:\Windows\System32\svchost.exe
    User:        NT AUTHORITY\SYSTEM
...
[+] 1 Detections found on 1 documents
```
The Sigma rule fires on the `cmd.exe` spawn (parented to `svchost.exe`, running
as SYSTEM) — the attacker's hands-on-keyboard shell on host 2. This is the
`chainsaw hunt` detection path, complementing the `chainsaw search` triage in
Part 1.

### Flag

```
NCD2026{p0w3rsh3ll_3nc0d3d_b34c0n}
```
