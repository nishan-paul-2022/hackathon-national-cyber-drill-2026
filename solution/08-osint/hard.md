# Solution — 08-osint / hard

**Given to you:** `problem/08-osint/hard/` → `problem.md`, `start-whois.sh`, `whois-handler.sh`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/osint-whois
cp problem/08-osint/hard/start-whois.sh problem/08-osint/hard/whois-handler.sh lab/workspace/osint-whois/
```

### Step 2 — Start the lab and open TWO shells inside it

**Command (Shell A — starts the WHOIS server, leave it running)**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/osint-whois
bash start-whois.sh
```

**Expected output**
```
WHOIS server started (pid 132595) on 127.0.0.1:43
```

**Command (Shell B — the recon shell)**
```bash
./lab/lab.sh shell
```

### Step 3 — Query the WHOIS record (whois)

**Command**
```bash
whois -h 127.0.0.1 acme-ncd.example
```

**Expected output**
```
Domain Name: ACME-NCD.EXAMPLE
Registrar: Acme Registrar LLC
Registrant Organization: Acme Field Ops
Registrant Email: ops@acme-ncd.example
...
Remarks: NCD2026{wh0_1s_h1d1ng_h3r3}
>>> Last update of WHOIS database: 2026-12-04T20:00:00Z <<<
```

### Step 4 — Pull just the flag field

**Command**
```bash
whois -h 127.0.0.1 acme-ncd.example | grep -i remarks | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{wh0_1s_h1d1ng_h3r3}
```

### Step 5 — Stop the server

Back in Shell A:
```bash
pkill -x socat
```

### Flag

```
NCD2026{wh0_1s_h1d1ng_h3r3}
```
