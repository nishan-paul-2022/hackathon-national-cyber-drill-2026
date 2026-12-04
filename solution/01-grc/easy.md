# Solution — 01-grc / easy

**Given to you:** `problem/01-grc/easy/` → `problem.md` (run the audit live in the lab)

### Step 1 — Start the lab and open a shell inside it

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
./lab/lab.sh up
./lab/lab.sh shell
```

### Step 2 — Run the Lynis system audit

**Command**
```bash
lynis audit system --quick --no-colors
```

**Expected output (tail)**
```
  Lynis security scan details:
  Hardening index : ...
...
  Files:
  - Test and debug information      : /var/log/lynis.log
  - Report data                     : /var/log/lynis-report.dat
```
Lynis writes its machine-readable results to `/var/log/lynis-report.dat`.

### Step 3 — List every warning Lynis recorded

**Command**
```bash
grep '^warning\[\]=' /var/log/lynis-report.dat | cut -d'|' -f1-2
```

**Expected output**
```
warning[]=NETW-2705|Couldn't find 2 responsive nameservers
warning[]=LOGG-2138|klogd is not running, which could lead to missing kernel messages in log files
```
Warnings (not suggestions) are the `warning[]=` lines.

### Step 4 — Keep only the kernel-logging warning and read its test ID

**Command**
```bash
grep '^warning\[\]=' /var/log/lynis-report.dat | grep -i kernel | cut -d'|' -f1 | cut -d= -f2
```

**Expected output**
```
LOGG-2138
```
`LOGG-2138` fires because `klogd` is not running in the container, so kernel
messages could be lost — exactly the warning Management asked about.

### Flag

```
NCD2026{LOGG-2138}
```
