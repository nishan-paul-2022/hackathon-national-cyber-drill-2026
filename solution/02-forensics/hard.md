# Solution — 02-forensics / hard

**Given to you:** `problem/02-forensics/hard/` → `problem.md`, `start-scenario.sh`, `auth.log`, `mem.raw.xz`, `debian-6.1.0-57-cloud-amd64.json.xz`

> This challenge has two parts: **Part A** (live triage → Flag 1) below, then
> **Part B** (memory forensics with Volatility 3 → Flag 2) at the end.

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

### Flag 1 (Part A)

```
NCD2026{fd_h3ld_t0_d3l3t3d_r3c0v3ry}
```

---

## Part B — memory forensics with Volatility 3

The responder's RAM capture is `mem.raw.xz`, with its matching symbol table
`debian-6.1.0-57-cloud-amd64.json.xz`.

### Step 10 — Copy the memory artifacts into the lab and decompress the image

**Command**
```bash
cp problem/02-forensics/hard/mem.raw.xz \
   problem/02-forensics/hard/debian-6.1.0-57-cloud-amd64.json.xz \
   lab/workspace/mem/      # (mkdir -p lab/workspace/mem first)
./lab/lab.sh shell
cd ~/workspace/mem
xz -dk mem.raw.xz          # -> mem.raw (256 MiB); keep the .xz
```

### Step 11 — Install the ISF so Volatility 3 can match the kernel

Volatility 3 finds Linux symbol tables under its `symbols/linux/` directory. In
this lab vol3 is a git checkout at `/opt/volatility3`, so that directory is
`/opt/volatility3/volatility3/symbols/linux`. Drop the provided ISF there (vol3
reads `.json.xz` directly — no need to unpack):

**Command**
```bash
SYM=/opt/volatility3/volatility3/symbols/linux
mkdir -p "$SYM"
cp debian-6.1.0-57-cloud-amd64.json.xz "$SYM"/
```

### Step 12 — Confirm the kernel banner matches

**Command**
```bash
vol -f mem.raw banners.Banners
```

**Expected output**
```
... Linux version 6.1.0-57-cloud-amd64 ... Debian 6.1.192-3 (2026-11-26)
```
A matching banner means the ISF lines up with the captured kernel.

### Step 13 — List processes and spot the beacon (linux.pslist)

**Command**
```bash
vol -f mem.raw linux.pslist
```

**Expected output (trimmed)**
```
PID   PPID  COMM          UID
...
413   1     sysupdated    0
```
`sysupdated` — a root process parented to init, masquerading as a system updater.
That's the implant's beacon.

### Step 14 — Inspect its command line (linux.psaux)

**Command**
```bash
vol -f mem.raw linux.psaux | grep -i sysupdated
```

**Expected output**
```
413   1   sysupdated   /usr/local/bin/sysupdated 2147483
```

### Step 15 — Dump its environment and read the C2 token (linux.envars)

**Command**
```bash
vol -f mem.raw linux.envars | grep -iE 'sysupdated|C2_TOKEN'
```

**Expected output**
```
413   1   sysupdated   C2_TOKEN   NCD2026{v0l3_c4rv3d_th3_c2_t0k3n}
```
The beacon kept its C2 token in an environment variable — recovered straight
from RAM.

### Flag 2 (Part B)

```
NCD2026{v0l3_c4rv3d_th3_c2_t0k3n}
```
