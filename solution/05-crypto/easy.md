# Solution — 05-crypto / easy

**Given to you:** `problem/05-crypto/easy/` → `problem.md`, `hash.txt`, `wordlist.txt`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/05-crypto/easy/hash.txt problem/05-crypto/easy/wordlist.txt lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Identify the hash type (hashid)

**Command**
```bash
hashid "$(cat hash.txt)"
```

**Expected output**
```
Analyzing 'feb23916f4e338e40b51897d1117bd8f'
[+] MD5
[+] MD4
...
```
A 32-hex-char hash — treat it as **MD5**.

### Step 4 — Crack it with john

**Command**
```bash
john --format=raw-md5 --wordlist=wordlist.txt hash.txt
john --format=raw-md5 --show hash.txt
```

**Expected output**
```
sh4d0w_cr4ck3d   (?)
1 password hash cracked, 0 left
?:sh4d0w_cr4ck3d
```

### Step 5 — (Alternative) Crack it with hashcat

**Command**
```bash
hashcat -m 0 -a 0 hash.txt wordlist.txt
hashcat -m 0 --show hash.txt
```

**Expected output**
```
feb23916f4e338e40b51897d1117bd8f:sh4d0w_cr4ck3d
```

### Step 6 — Build the flag

Wrap the recovered password `sh4d0w_cr4ck3d` in the flag format.

### Flag

```
NCD2026{sh4d0w_cr4ck3d}
```
