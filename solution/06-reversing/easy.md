# Solution — 06-reversing / easy

**Given to you:** `problem/06-reversing/easy/` → `problem.md`, `crackme1`

### Step 1 — Copy the provided binary into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/06-reversing/easy/crackme1 lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
chmod +x crackme1
```

### Step 3 — Identify the file (file)

**Command**
```bash
file crackme1
```

**Expected output**
```
crackme1: ELF 64-bit LSB pie executable, x86-64, ...
```

### Step 4 — Pull readable strings and spot the password (strings)

**Command**
```bash
strings crackme1 | grep -iE 'pass|usage|denied|granted|s3sam3'
```

**Expected output**
```
op3n_s3sam3
usage: %s <password>
Access denied
Access granted. Flag: %s
```
The hardcoded password is `op3n_s3sam3`. (Note the flag itself is **not** in the
strings output — it is decoded at runtime.)

### Step 5 — Run with the password to reveal the flag

**Command**
```bash
./crackme1 op3n_s3sam3
```

**Expected output**
```
Access granted. Flag: NCD2026{str1ngs_r3v34l_s3cr3ts}
```

### Flag

```
NCD2026{str1ngs_r3v34l_s3cr3ts}
```
