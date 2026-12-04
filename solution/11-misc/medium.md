# Solution — 11-misc / medium

**Given to you:** `problem/11-misc/medium/` → `problem.md`, `secret.zip`, `wordlist.txt`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/11-misc/medium/secret.zip problem/11-misc/medium/wordlist.txt lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Dictionary-crack the ZIP password (fcrackzip)

**Command**
```bash
fcrackzip -D -u -p wordlist.txt secret.zip
```

**Expected output**
```
PASSWORD FOUND!!!!: pw == sunsh1ne2026
```
`-D` = dictionary mode, `-p` = wordlist, `-u` = verify by actually unzipping
(filters out false positives).

### Step 4 — Extract the archive with the password

**Command**
```bash
unzip -o -P 'sunsh1ne2026' secret.zip
```

**Expected output**
```
inflating: flag.txt
```

### Step 5 — Read the flag

**Command**
```bash
cat flag.txt
```

**Expected output**
```
NCD2026{z1p_cr4ck3d_0p3n}
```

### Flag

```
NCD2026{z1p_cr4ck3d_0p3n}
```
