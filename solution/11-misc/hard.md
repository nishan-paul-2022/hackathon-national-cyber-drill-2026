# Solution — 11-misc / hard

**Given to you:** `problem/11-misc/hard/` → `problem.md`, `hidden.jpg`, `stegwords.txt`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/11-misc/hard/hidden.jpg problem/11-misc/hard/stegwords.txt lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Crack the steghide passphrase and extract (stegseek)

**Command**
```bash
stegseek --crack hidden.jpg stegwords.txt
```

**Expected output**
```
[i] Found passphrase: "bluef0x"
[i] Original filename: "inner.png".
[i] Extracting to "hidden.jpg.out".
```
The embedded file is written to `hidden.jpg.out` (it's the `inner.png`).

### Step 4 — Confirm what fell out (file)

**Command**
```bash
file hidden.jpg.out
```

**Expected output**
```
hidden.jpg.out: PNG image data, 64 x 32, 8-bit/color RGB, non-interlaced
```

### Step 5 — Pull the LSB-hidden flag from the PNG (zsteg)

**Command**
```bash
zsteg hidden.jpg.out | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
NCD2026{st3g0_lsb_1n_th3_p1x3ls}
```
(The relevant plane is `b1,rgb,lsb,xy` — 1 bit, all channels, LSB, row-major.)

### Flag

```
NCD2026{st3g0_lsb_1n_th3_p1x3ls}
```
