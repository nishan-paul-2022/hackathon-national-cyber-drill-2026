# Solution — 02-forensics / adhoc ("The Autopsy Replay", NCD 2020)

**Given to you:** `problem/02-forensics/adhoc/` → `problem.md`, `suspect.E01`

The 2020 drill used Autopsy on Windows; here is the same investigation on the
CLI with ewf-tools + The Sleuth Kit + steghide.

### Step 1 — Copy the evidence into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/02-forensics/adhoc/suspect.E01 lab/workspace/
```

### Step 2 — Start the lab and open a shell

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Read the acquisition metadata (ewf-tools)

**Command**
```bash
ewfinfo suspect.E01
```

**Expected output (excerpt)**
```
Case number:   1
Examiner name: analyst
Description:   NCD2020 forensic replay
Media size:    48 MiB (50331648 bytes)
MD5:           9b0b99e4c919c3330bc923af16025e03
```

### Step 4 — Export the E01 to a raw image (ewf-tools)

**Command**
```bash
ewfexport -u -t disk -f raw suspect.E01
```

**Expected output (excerpt)**
```
Written: 48 MiB (50331648 bytes) ...
MD5 hash calculated over data:  9b0b99e4c919c3330bc923af16025e03
```
Produces `disk.raw` (a bare FAT filesystem — no partition table, so use
`-f fat` with offset 0 below).

### Step 5 — Browse the filesystem (Sleuth Kit `fls`)

**Command**
```bash
fls -r -p -f fat disk.raw
```

**Expected output (excerpt)**
```
r/r 647:  Users/Wes/Documents/japanese_text.doc
r/r 711:  Users/Wes/Mail/suspect_email.eml
r/r 774:  Users/Wes/Pictures/mountain1.bmp
r/r 776:  Users/Wes/Pictures/mountain2.bmp
r/r 777:  Users/Wes/Pictures/museum.bmp
r/r 837:  evidence/trout.exe
...  Program_Files/Yahoo/Messenger/Profiles/incisorman420/profile.dat
```

### Step 6 — Read the suspect's email (`icat`)

The leftmost number from `fls` is the inode. Dump the email:

**Command**
```bash
icat -f fat disk.raw 711
```

**Expected output (excerpt)**
```
From: John Washer <jwasher@contraband.example>
To: Wes Mantooth <incisorman420@yahoo.example>
...
P.S. the vault passphrase is the DIFFERENCE between mountain1 and mountain2.
```
Sender (Challenge-2 style): **John Washer**. The hint points at the two bitmaps.

### Step 7 — Recover the passphrase (`strings` + `diff`)

Carve both bitmaps out and diff their strings (faithful to the 2020
"strings + diff" challenge):

**Command**
```bash
icat -f fat disk.raw 774 > mountain1.bmp
icat -f fat disk.raw 776 > mountain2.bmp
strings mountain1.bmp > 1.txt
strings mountain2.bmp > 2.txt
diff 1.txt 2.txt
```

**Expected output**
```
> vault-passphrase: c0s1n3_0f_z3r0
```
Passphrase: **`c0s1n3_0f_z3r0`**.

### Step 8 — Extract the hidden flag (`steghide`)

Carve `museum.bmp` and extract with the recovered passphrase:

**Command**
```bash
icat -f fat disk.raw 777 > museum.bmp
steghide extract -sf museum.bmp -p 'c0s1n3_0f_z3r0'
cat cosine.txt
```

**Expected output**
```
wrote extracted data to "cosine.txt".
NCD2026{c0s1n3_0f_4n_4ngl3_1s_0n3}
```

### Step 9 — (Bonus) the two remaining 2020 artifacts

**Keyword search** for the email address → the file that contains it:

**Command**
```bash
for i in $(fls -r -p -f fat disk.raw | grep -oE '^[a-z]/[a-z] [0-9]+' | grep -oE '[0-9]+'); do
  icat -f fat disk.raw "$i" 2>/dev/null | grep -qa 'robin.keir@foundstone.com' && echo "inode $i matches"
done
```

**Expected output**
```
inode 837 matches
```
Inode 837 is `evidence/trout.exe`.

**Yahoo username** (profile folder name):

**Command**
```bash
fls -r -p -f fat disk.raw | grep Profiles/
```

**Expected output**
```
d/d 1094:	Program_Files/Yahoo/Messenger/Profiles/incisorman420
```
The profile folder name is the username: **`incisorman420`**.

### Flag

```
NCD2026{c0s1n3_0f_4n_4ngl3_1s_0n3}
```
