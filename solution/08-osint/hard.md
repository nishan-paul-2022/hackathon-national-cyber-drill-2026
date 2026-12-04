# Solution — 08-osint / hard

**Given to you:** `problem/08-osint/hard/` → `problem.md`, `start-whois.sh`,
`whois-handler.sh`, `id-server.py`, `sherlock-sites.json`, `osint-id.sh`

The flag is **not** in the WHOIS record this time. WHOIS leaks a reused
**username**; you pivot on it with **sherlock** to find the account, then read
the profile. Both "corp platforms" are stood up locally so sherlock runs fully
offline.

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/osint-whois
cp problem/08-osint/hard/{start-whois.sh,whois-handler.sh,id-server.py,sherlock-sites.json,osint-id.sh} \
   lab/workspace/osint-whois/
```

### Step 2 — Start the lab and open TWO shells inside it

**Command (Shell A — starts the servers, leave it running)**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/osint-whois
chmod +x *.sh
bash start-whois.sh          # WHOIS server on 127.0.0.1:43
bash osint-id.sh start       # corp identity server + offline sherlock site list
```

**Expected output**
```
WHOIS server started (pid 132595) on 127.0.0.1:43
id-server started (pid 132610) on 127.0.0.1:8899
sherlock site list swapped to the local mock set (original saved as .ncdbak)
```

> `osint-id.sh start` backs up sherlock's packaged site list and swaps in
> `sherlock-sites.json` (which points the two "corp platforms" at the local
> `id-server.py`). `sherlock -j` is broken in the packaged 0.16.0 build, so the
> reliable way to use a custom list is the file that `--local` reads. Step 6
> restores it.

**Command (Shell B — the recon shell)**
```bash
./lab/lab.sh shell
```

### Step 3 — Query the WHOIS record and pull the leaked handle

**Command**
```bash
whois -h 127.0.0.1 acme-ncd.example
```

**Expected output (tail)**
```
Name Server: NS2.ACME-NCD.EXAMPLE
DNSSEC: unsigned
Remarks: ops maintained by sysadmin — same handle "acme_sysadmin" on every corp platform
>>> Last update of WHOIS database: 2026-12-04T20:00:00Z <<<
```

Pull just the handle:
```bash
whois -h 127.0.0.1 acme-ncd.example | grep -i remarks | grep -oE 'acme_[a-z]+'
```
```
acme_sysadmin
```

### Step 4 — Hunt the handle with sherlock

`--local` makes sherlock read the (now swapped) site list instead of the live
internet.

**Command**
```bash
sherlock --local acme_sysadmin --print-found --no-txt
```

**Expected output**
```
[*] Checking username acme_sysadmin on:

[+] AcmeConnect: http://127.0.0.1:8899/user/acme_sysadmin
[+] AcmeDevBlog: http://127.0.0.1:8899/blog/acme_sysadmin
```

sherlock confirms the account exists on both in-house platforms.

### Step 5 — Read the profile to get the flag

**Command**
```bash
curl -s http://127.0.0.1:8899/user/acme_sysadmin | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{sh3rl0ck_f0und_th3_h4ndl3}
```

### Step 6 — Stop the servers and restore the tool (leave no trace)

Back in Shell A:
```bash
bash osint-id.sh stop        # restores sherlock's original site list, kills id-server
pkill -x socat               # stops the WHOIS server
```

**Expected output**
```
sherlock site list restored; id-server stopped
```

### Flag

```
NCD2026{sh3rl0ck_f0und_th3_h4ndl3}
```
