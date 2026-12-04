# Solution — 05-crypto / medium

**Given to you:** `problem/05-crypto/medium/` → `problem.md`, `key.pub`, `cipher.txt`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/05-crypto/medium/key.pub problem/05-crypto/medium/cipher.txt lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Inspect the public key (openssl)

**Command**
```bash
openssl rsa -pubin -in key.pub -text -noout | head
```

**Expected output**
```
Public-Key: (509 bit)
Modulus:
    12:82:d0:51:...
Exponent: 65537 (0x10001)
```

### Step 4 — Break the key and decrypt with rsactftool (Fermat)

**Command**
```bash
rsactftool --publickey key.pub --attack fermat --decrypt "$(cat cipher.txt)"
```

**Expected output**
```
[*] Performing fermat attack on key.pub.
[*] Attack success with fermat method !

Decrypted data :
utf-8 : NCD2026{f3rm4t_cl0s3_pr1m3s}
STR : b'NCD2026{f3rm4t_cl0s3_pr1m3s}'
```

### Step 5 — (Optional) Recover the full private key as PEM

**Command**
```bash
rsactftool --publickey key.pub --attack fermat --private
```

**Expected output**
```
-----BEGIN RSA PRIVATE KEY-----
MIIB...
-----END RSA PRIVATE KEY-----
```
(With the private key saved to `priv.pem`, you could also decrypt with
`openssl pkeyutl -decrypt -inkey priv.pem ...` after converting the integer to bytes.)

### Flag

```
NCD2026{f3rm4t_cl0s3_pr1m3s}
```
