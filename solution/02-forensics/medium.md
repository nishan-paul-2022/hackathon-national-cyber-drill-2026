# Solution — 02-forensics / medium

**Given to you:** `problem/02-forensics/medium/` → `problem.md`, `evidence.E01`

### Step 1 — Copy the provided image into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/02-forensics/medium/evidence.E01 lab/workspace/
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
mkdir -p fx-medium && cd fx-medium
cp ../evidence.E01 .
```

### Step 4 — Read the acquisition metadata and stored hash (ewf-tools)

**Command**
```bash
ewfinfo evidence.E01
```

**Expected output**
```
Acquiry information
	Case number:		CASE-NCD
	Evidence number:	02-forensics
...
Digest hash information
	MD5:			ed243328d1d438daa375ba69e03a305c
```

### Step 5 — Export the E01 back to a raw image (ewf-tools)

**Command**
```bash
ewfexport -u -t disk -f raw evidence.E01
ls -l disk.raw
```

**Expected output**
```
-rw-r--r-- 1 root root 44040192 ... disk.raw
```

### Step 6 — Verify the raw image hash matches (dc3dd)

**Command**
```bash
dc3dd if=disk.raw hash=md5 of=/dev/null
```

**Expected output**
```
   ed243328d1d438daa375ba69e03a305c (md5)
```
This matches the MD5 from Step 4 — the export is intact.

### Step 7 — Map the partition table (sleuthkit)

**Command**
```bash
mmls disk.raw
```

**Expected output**
```
      Slot      Start        End          Length       Description
002:  000:000   0000002048   0000083967   0000081920   Linux (0x83)
```
The Linux partition starts at sector **2048**.

### Step 8 — Confirm the partition with testdisk (testdisk)

**Command**
```bash
testdisk /list disk.raw
```

**Expected output**
```
 1 P Linux                    0  32 33     5  57 52      81920
     ext2 blocksize=1024 Large_file Sparse_SB
```

### Step 9 — List deleted files in the partition (sleuthkit)

**Command**
```bash
fls -o 2048 -rd disk.raw
```

**Expected output**
```
r/r * 13:	flag.txt
```
The `*` marks it deleted; its inode is **13**.

### Step 10 — Recover the deleted file's contents (sleuthkit)

**Command**
```bash
icat -o 2048 disk.raw 13
```

**Expected output**
```
NCD2026{d3l3t3d_but_n0t_g0n3}
```

### Step 11 — (Bonus) Pull the attacker's indicators (bulk_extractor)

**Command**
```bash
bulk_extractor -o be_out disk.raw
grep -v '^#' be_out/email.txt
grep -v '^#' be_out/url.txt
```

**Expected output**
```
attacker@evil-ncd2026.net
http://stash.evil-ncd2026.net/loot
```

### Flag

```
NCD2026{d3l3t3d_but_n0t_g0n3}
```
