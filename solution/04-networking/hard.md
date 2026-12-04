# Solution — 04-networking / hard

**Given to you:** `problem/04-networking/hard/` → `problem.md`, `start-scenario.sh`, `handler.sh`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/net-hard
cp problem/04-networking/hard/start-scenario.sh problem/04-networking/hard/handler.sh lab/workspace/net-hard/
```

### Step 2 — Start the lab and open TWO shells inside it

**Command (Shell A — starts the service, leave it running)**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/net-hard
bash start-scenario.sh
```

**Expected output**
```
scenario started: rogue service listening (pid 130646). Find it and talk to it.
```

**Command (Shell B — the attack shell)**
```bash
./lab/lab.sh shell
```

### Step 3 — Scan all ports to find the hidden service (nmap)

**Command**
```bash
nmap -p- -T4 127.0.0.1
```

**Expected output**
```
PORT      STATE SERVICE
31337/tcp open  Elite
```

### Step 4 — Read the banner (nc)

**Command**
```bash
nc 127.0.0.1 31337
```

**Expected output**
```
corp-beacon v2
reply with the token BEACON-ACK to receive the payload
```
(Press `Ctrl-C` to exit this interactive view.)

### Step 5 — Send the handshake token and grab the flag (nc)

**Command**
```bash
printf 'BEACON-ACK\r\n' | nc -q2 127.0.0.1 31337 | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{r0gu3_s3rv1c3_h4ndsh4k3}
```

### Step 6 — (Alternative) Same handshake with socat

**Command**
```bash
(printf 'BEACON-ACK\r\n'; sleep 1) | socat - TCP:127.0.0.1:31337 | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{r0gu3_s3rv1c3_h4ndsh4k3}
```

### Step 7 — Stop the service

Back in Shell A:
```bash
pkill -x socat
```

### Flag

```
NCD2026{r0gu3_s3rv1c3_h4ndsh4k3}
```
