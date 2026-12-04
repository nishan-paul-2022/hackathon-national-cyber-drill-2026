# Solution — 01-grc / easy

**Given to you:** `problem/01-grc/easy/` → `problem.md`, `lynis-report.dat`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/01-grc/easy/lynis-report.dat lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
```

### Step 3 — Go to the mounted working directory

**Command**
```bash
cd ~/workspace
```

### Step 4 — List every warning Lynis recorded

**Command**
```bash
grep '^warning\[\]=' lynis-report.dat
```

**Expected output**
```
warning[]=NETW-2705|Couldn't find 2 responsive nameservers|-|-|
warning[]=LOGG-2138|klogd is not running, which could lead to missing kernel messages in log files|-|-|
```

### Step 5 — Keep only the kernel-logging warning

**Command**
```bash
grep '^warning\[\]=' lynis-report.dat | grep -i kernel
```

**Expected output**
```
warning[]=LOGG-2138|klogd is not running, which could lead to missing kernel messages in log files|-|-|
```

### Step 6 — Extract the test ID

**Command**
```bash
grep '^warning\[\]=' lynis-report.dat | grep -i kernel | cut -d'|' -f1 | cut -d= -f2
```

**Expected output**
```
LOGG-2138
```

### Flag

```
NCD2026{LOGG-2138}
```
