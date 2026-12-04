# Solution — 10-vapt / easy

**Given to you:** `problem/10-vapt/easy/` → `problem.md`, `start-target.sh`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/vapt
cp problem/10-vapt/easy/start-target.sh lab/workspace/vapt/
```

### Step 2 — Start the lab and open TWO shells inside it

**Command (Shell A — boots the target, leave it running)**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/vapt
bash start-target.sh
```

**Expected output**
```
target services started (ports 2121, 8080, 13337)
```

**Command (Shell B — the attack shell)**
```bash
./lab/lab.sh shell
```

### Step 3 — Scan all TCP ports (nmap)

**Command**
```bash
nmap -p- -T4 127.0.0.1
```

**Expected output**
```
PORT      STATE SERVICE
2121/tcp  open  ccproxy-ftp
8080/tcp  open  http-proxy
13337/tcp open  unknown
```

### Step 4 — Confirm the odd port is alive (hping3)

**Command**
```bash
hping3 -S -p 13337 -c 2 127.0.0.1
```

**Expected output**
```
len=44 ip=127.0.0.1 ... sport=13337 flags=SA ...
```
`flags=SA` (SYN-ACK) means the port is open.

### Step 5 — Grab the service banner (nmap -sV or nc)

**Command**
```bash
nmap -sV -p 13337 127.0.0.1 | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{r3c0n_f0und_th3_p0rt}
```
(Or just `echo | nc 127.0.0.1 13337` to read the banner directly.)

### Step 6 — Stop the target

Back in Shell A:
```bash
pkill -x socat
```

### Flag

```
NCD2026{r3c0n_f0und_th3_p0rt}
```
