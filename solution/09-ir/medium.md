# Solution — 09-ir / medium

**Given to you:** `problem/09-ir/medium/` → `problem.md`, `sysmon.json`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/09-ir/medium/sysmon.json lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Hunt the encoded PowerShell with chainsaw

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

### Flag

```
NCD2026{p0w3rsh3ll_3nc0d3d_b34c0n}
```
