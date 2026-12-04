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

### Step 3 — Identify the file (file + strings)

**Command**
```bash
file crackme1
strings crackme1 | grep -i upx
```

**Expected output**
```
crackme1: ELF 64-bit LSB pie executable, x86-64, ... statically linked, no section header
UPX!
...$Info: This file is packed with the UPX executable packer...
```
"No section header" + the `UPX!` marker = the binary is **UPX-packed**. A plain
`strings` reveals neither the password nor the flag.

### Step 4 — Unpack it with UPX

**Command**
```bash
upx -d crackme1 -o crackme1.unpacked
```

**Expected output**
```
Unpacked 1 file.
```

### Step 5 — Recover the password (strings, or ltrace)

**Option A — read it from the unpacked binary:**
```bash
strings crackme1.unpacked | grep -iE 'unp4ck|pass'
```
```
upx_unp4ck_me
```

**Option B — trace the comparison live with ltrace:**
```bash
echo 'wrongguess' | ltrace ./crackme1.unpacked
```
```
strcmp("wrongguess", "upx_unp4ck_me")   = 2
```
Either way the password is `upx_unp4ck_me`. (Note the flag itself is **not** in
the strings output — it's XOR-decoded at runtime only when the password matches.)

### Step 6 — Run with the password to reveal the flag

**Command**
```bash
echo 'upx_unp4ck_me' | ./crackme1.unpacked
```
(the still-packed `crackme1` runs identically)

**Expected output**
```
NCD2026{unp4ck3d_str1ngs_n_ltr4c3}
```

### Flag

```
NCD2026{unp4ck3d_str1ngs_n_ltr4c3}
```
