# Solution — 09-ir / easy

**Given to you:** `problem/09-ir/easy/` → `problem.md`, `access.log`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/09-ir/easy/access.log lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Count requests per IP to find the scanner (jq)

**Command**
```bash
jq -r '.ip' access.log | sort | uniq -c | sort -rn
```

**Expected output**
```
      5 10.66.6.6
      1 10.0.0.9
      1 10.0.0.8
      1 10.0.0.5
```
`10.66.6.6` made far more requests than anyone else — the scanner.

### Step 4 — Find the successful attack against an admin path (jq)

**Command**
```bash
jq -c 'select(.status==200 and (.path|test("admin")))' access.log
```

**Expected output**
```
{"ip":"10.66.6.6","ts":"2026-03-10T02:12:40Z","method":"POST","path":"/admin/upload","status":200,"ua":"NCD2026{l0g_4n4lys1s_c4ught_1t}"}
```

### Step 5 — Pull the User-Agent (the flag)

**Command**
```bash
jq -r 'select(.status==200 and (.path|test("admin"))) | .ua' access.log
```

**Expected output**
```
NCD2026{l0g_4n4lys1s_c4ught_1t}
```

### Flag

```
NCD2026{l0g_4n4lys1s_c4ught_1t}
```
