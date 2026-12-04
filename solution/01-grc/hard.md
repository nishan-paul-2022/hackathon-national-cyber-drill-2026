# Solution — 01-grc / hard

**Given to you:** `problem/01-grc/hard/` → `problem.md`, `backup.7z`

### Step 1 — Copy the provided archive into the lab working area

```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/01-grc/hard/backup.7z lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Extract the archive into a clean folder

```bash
mkdir -p grc-hard && cd grc-hard
7z x ../backup.7z
```

### Step 4 — Read the backup policy to learn the cipher

```bash
jq . policy.json
jq -r .backup.cipher policy.json
```
```
aes-256-cbc
```

### Step 5 — Compare backup vs restore by checksum to find the tampered file

```bash
rsync -rinc backup/ restore/
```
```
>fcsT...... config.ini
```

### Step 6 — Recover the passphrase from the tampered file

```bash
grep backup_key backup/config.ini
```
```
backup_key=R3dGr1d_B4ckup_2026
```

### Step 7 — Decrypt the secret with that passphrase

```bash
openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:R3dGr1d_B4ckup_2026 -in secret.enc
```
```
NCD2026{b4ckup_1ntegr1ty_br0k3n}
```

### Flag

```
NCD2026{b4ckup_1ntegr1ty_br0k3n}
```
