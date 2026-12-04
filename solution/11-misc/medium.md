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

### Step 4 — Extract the archive (reveals a PDF, not the flag)

**Command**
```bash
unzip -o -P 'sunsh1ne2026' secret.zip
file secret.pdf
```

**Expected output**
```
inflating: secret.pdf
secret.pdf: PDF document, version 1.4 (password protected)
```
Reading it now fails — it's encrypted:
```bash
pdftotext secret.pdf -
# Command Line Error: Incorrect password
```

### Step 5 — Dictionary-crack the PDF password (pdfcrack)

**Command**
```bash
pdfcrack -w wordlist.txt secret.pdf
```

**Expected output (trimmed)**
```
Security Handler: Standard
R: 2
Length: 40
found user-password: 'autumn2026'
```
`-w` runs pdfcrack in wordlist mode against the PDF's standard-security handler.

### Step 6 — Open the PDF with the recovered password and read the flag

**Command**
```bash
pdftotext -upw 'autumn2026' secret.pdf -
```

**Expected output**
```
NCD2026{pdfcr4ck_f0und_th3_p4ss}
```
(`-upw` passes the user password. You can also strip the encryption with
`qpdf --password=autumn2026 --decrypt secret.pdf clear.pdf` and read `clear.pdf`.)

### Flag

```
NCD2026{pdfcr4ck_f0und_th3_p4ss}
```
