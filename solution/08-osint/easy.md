# Solution — 08-osint / easy

**Given to you:** `problem/08-osint/easy/` → `problem.md`, `photo.jpg`

### Step 1 — Copy the provided image into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/08-osint/easy/photo.jpg lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Dump all metadata (exiftool)

**Command**
```bash
exiftool photo.jpg
```

**Expected output**
```
Image Description   : NCD2026{m3t4d4t4_n3v3r_l13s}
Artist              : j.okafor
Copyright           : Acme Field Ops
User Comment        : posted from the field office
GPS Position        : 48 deg 51' 29.13" N, 2 deg 17' 40.90" E
```
The GPS points at Paris and the author tag leaks a username — both classic OSINT
leftovers — but the flag is in **Image Description**.

### Step 4 — Pull just the flag field (exiftool)

**Command**
```bash
exiftool -s3 -ImageDescription photo.jpg
```

**Expected output**
```
NCD2026{m3t4d4t4_n3v3r_l13s}
```

### Flag

```
NCD2026{m3t4d4t4_n3v3r_l13s}
```
