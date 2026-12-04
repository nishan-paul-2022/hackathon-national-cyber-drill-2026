# Solution — 01-grc / medium

**Given to you:** `problem/01-grc/medium/` → `problem.md`, `policy.oval.xml`, `target-httpd.conf`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/01-grc/medium/policy.oval.xml problem/01-grc/medium/target-httpd.conf lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Place the target where the OVAL policy expects it

**Command**
```bash
cp target-httpd.conf /root/httpd.conf
```

### Step 4 — Evaluate the OVAL policy with OpenSCAP

**Command**
```bash
oscap oval eval --results res.xml policy.oval.xml
```

**Expected output**
```
Definition oval:ncd:def:3: false
Definition oval:ncd:def:2: false
Definition oval:ncd:def:1: true
Evaluation done.
```

### Step 5 — (optional) Generate the human-readable report

**Command**
```bash
oscap oval generate report res.xml > report.html
```

### Step 6 — Read the title of the only TRUE definition (`def:1`)

**Command**
```bash
grep 'id="oval:ncd:def:1"' policy.oval.xml | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{sc4p_b4nner_d1sclosure}
```

### Flag

```
NCD2026{sc4p_b4nner_d1sclosure}
```
