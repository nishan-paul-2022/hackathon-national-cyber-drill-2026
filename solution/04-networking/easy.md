# Solution — 04-networking / easy

**Given to you:** `problem/04-networking/easy/` → `problem.md`, `capture.pcap`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/04-networking/easy/capture.pcap lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Get a quick overview of the capture (capinfos)

**Command**
```bash
capinfos -c -u capture.pcap
```

**Expected output**
```
Number of packets:   9
Capture duration:    0.002226 seconds
```

### Step 4 — Read the FTP login exchange (tshark)

**Command**
```bash
tshark -r capture.pcap -Y 'ftp.request' -T fields -e ftp.request.command -e ftp.request.arg
```

**Expected output**
```
USER	backupsvc
PASS	NCD2026{cl34rt3xt_ftp_p4ss}
SYST
QUIT
```

### Step 5 — Pull just the password (tshark)

**Command**
```bash
tshark -r capture.pcap -Y 'ftp.request.command==PASS' -T fields -e ftp.request.arg
```

**Expected output**
```
NCD2026{cl34rt3xt_ftp_p4ss}
```

### Step 6 — (Alternative) Same thing with tcpdump

**Command**
```bash
tcpdump -nn -r capture.pcap -A | grep -oE 'NCD2026\{[^}]+\}' | head -1
```

**Expected output**
```
NCD2026{cl34rt3xt_ftp_p4ss}
```

### Flag

```
NCD2026{cl34rt3xt_ftp_p4ss}
```
