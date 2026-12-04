# Solution — 02-forensics / hard

**Given to you:** `problem/02-forensics/hard/` → `problem.md`, `start-scenario.sh`, `auth.log`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/logs
cp problem/02-forensics/hard/start-scenario.sh lab/workspace/
cp problem/02-forensics/hard/auth.log lab/workspace/logs/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Start the live scenario

**Command**
```bash
bash start-scenario.sh
```

**Expected output**
```
scenario started: implant running as pid 112326 (process name 'kworkerd')
investigate the live host to recover the payload.
```

### Step 4 — Find the suspicious process in the tree (psmisc)

**Command**
```bash
pstree -ap | grep -i kworkerd
```

**Expected output**
```
  |-kworkerd,112326 100000
```
A `kworkerd` with a command line and no children is not a real kernel worker.

### Step 5 — Capture the PID into a variable

**Command**
```bash
PID=$(pgrep -x kworkerd | head -1)
echo "$PID"
```

**Expected output**
```
112326
```

### Step 6 — Find the deleted file it still holds open (lsof)

**Command**
```bash
lsof -p "$PID" | grep -i deleted
```

**Expected output**
```
kworkerd 112326 root   3r   REG   0,74   37   19 /dev/shm/.syscacheSBkNhG (deleted)
```
The payload file was unlinked from disk, but file descriptor **3** is still open.

### Step 7 — Recover the payload through the open descriptor

**Command**
```bash
cat /proc/"$PID"/fd/3
```

**Expected output**
```
NCD2026{fd_h3ld_t0_d3l3t3d_r3c0v3ry}
```

### Step 8 — Build the intrusion timeline from auth.log (plaso)

**Command**
```bash
plaso-log2timeline --quiet --status_view none --storage_file timeline.plaso logs
plaso-psort -q -o dynamic -w timeline.csv timeline.plaso
grep -iE 'Accepted|implant NCD2026' timeline.csv
```

**Expected output**
```
2026-03-10T02:14:12.000000+00:00,...,Successful login of user: root from 10.66.6.6:44141 ...
2026-03-10T02:16:03.000000+00:00,...,[cron  pid: 2240] (root) CMD (/root/.implant NCD2026_persist)
```
First access: **02:14:12 UTC** (root via SSH from 10.66.6.6). Persistence: a cron
job running `/root/.implant`.

### Step 9 — Tidy up (stop the implant)

**Command**
```bash
pkill -x kworkerd
```

### Flag

```
NCD2026{fd_h3ld_t0_d3l3t3d_r3c0v3ry}
```
