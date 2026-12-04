# Solution — 09-ir / hard

**Given to you:** `problem/09-ir/hard/` → `problem.md`, `audit.log`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/09-ir/hard/audit.log lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Show that a plain grep misses the command

**Command**
```bash
grep -i NCD2026 audit.log
```

**Expected output**
```
(no output — the command argument is hex-encoded)
```

### Step 4 — List EXECVE events, interpreted, with ausearch

**Command**
```bash
ausearch -if audit.log -m EXECVE -i
```

**Expected output**
```
type=EXECVE msg=audit(...:401) : argc=3 a0=curl a1=-s a2=http://10.66.6.6/beacon
type=SYSCALL ... comm=curl exe=/usr/bin/curl ...
type=EXECVE msg=audit(...:402) : argc=3 a0=/bin/bash a1=-c a2=echo NCD2026{4ud1t_tr41l_r3c0nstruct3d}
type=SYSCALL ... comm=bash exe=/usr/bin/bash ...
```
The `-i` flag makes `ausearch` decode the hex-encoded argument, revealing the
attacker's `bash -c` command.

### Step 5 — Pull just the flag

**Command**
```bash
ausearch -if audit.log -m EXECVE -i 2>/dev/null | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{4ud1t_tr41l_r3c0nstruct3d}
```

### Flag

```
NCD2026{4ud1t_tr41l_r3c0nstruct3d}
```
