# Solution — 11-misc / easy

**Given to you:** `problem/11-misc/easy/` → `problem.md`, `secret.txt`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/11-misc/easy/secret.txt lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Look at the string

**Command**
```bash
cat secret.txt
```

**Expected output**
```
SUZJRkNNUlFHSTNIV00zQk9BWUhDTUxCT1JQWFNORE1HTlNXTVgzREdNWlhTTTNSUFU9PT09PT0=
```
Trailing `=` padding → Base64.

### Step 4 — Peel all three layers in one pipe

**Command**
```bash
cat secret.txt | base64 -d | base32 -d | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

**Expected output**
```
NCD2026{3nc0d1ng_l4y3rs_p33l3d}
```
(`tr 'A-Za-z' 'N-ZA-Mn-za-m'` is ROT13.)

### Step 5 — (Alternative) CyberChef

Open `http://127.0.0.1:8000`, paste the string, and build the recipe
**From Base64 → From Base32 → ROT13**, or just use the **Magic** operation.

### Flag

```
NCD2026{3nc0d1ng_l4y3rs_p33l3d}
```
