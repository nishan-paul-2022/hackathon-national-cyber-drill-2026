# Solution — 01-grc / hard

**Given to you:** `problem/01-grc/hard/` → `problem.md`, `backup.7z`

### Step 1 — Copy the provided archive into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/01-grc/hard/backup.7z lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Extract the archive into a clean folder

**Command**
```bash
mkdir -p grc-hard && cd grc-hard
7z x ../backup.7z
```

### Step 4 — Read the backup policy to learn the cipher

**Command**
```bash
jq -r .backup.cipher policy.json
```

**Expected output**
```
aes-256-cbc
```

### Step 5 — Compare backup vs restore by checksum to find the tampered file

**Command**
```bash
rsync -rinc backup/ restore/
```

**Expected output**
```
>fcsT...... config.ini
```

### Step 6 — Recover the passphrase from the tampered file

**Command**
```bash
grep backup_key backup/config.ini
```

**Expected output**
```
backup_key=R3dGr1d_B4ckup_2026
```

### Step 7 — Decrypt the secret with that passphrase

**Command**
```bash
openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:R3dGr1d_B4ckup_2026 -in secret.enc
```

**Expected output**
```
NCD2026{b4ckup_1ntegr1ty_br0k3n}
```

### Flag

```
NCD2026{b4ckup_1ntegr1ty_br0k3n}
```
