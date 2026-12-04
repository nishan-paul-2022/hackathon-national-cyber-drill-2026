# Solution — 02-forensics / easy

**Given to you:** `problem/02-forensics/easy/` → `problem.md`, `evidence.bin`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/02-forensics/easy/evidence.bin lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Make a clean working folder

**Command**
```bash
mkdir -p fx-easy && cd fx-easy
cp ../evidence.bin .
```

### Step 4 — Identify the blob

**Command**
```bash
file evidence.bin
```

**Expected output**
```
evidence.bin: data
```

### Step 5 — Scan for embedded file signatures

**Command**
```bash
binwalk evidence.bin
```

**Expected output**
```
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
204800        0x32000         JPEG image data, JFIF standard 1.02
```

### Step 6 — Carve the embedded JPEG out with foremost

**Command**
```bash
foremost -q -t jpg -i evidence.bin -o out
find out -name '*.jpg'
```

**Expected output**
```
out/jpg/00000400.jpg
```

### Step 7 — Read the flag from the recovered image

**Command**
```bash
strings out/jpg/00000400.jpg | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{c4rv3d_fr0m_th3_bl0b}
```

### Flag

```
NCD2026{c4rv3d_fr0m_th3_bl0b}
```
