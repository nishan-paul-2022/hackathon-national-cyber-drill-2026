# Solution — 06-reversing / ncd-2026-custom-encryption ("Custom Encryption Algorithm")

**Given to you:** `problem/06-reversing/ncd-2026-custom-encryption/` → `problem.md`,
`CustomEncryptionAlgorithm.zip` (unpacks to `CustomEncryptionAlgorithm.exe` +
`key.txt`)

The EXE encrypts a plaintext argument to hex. `key.txt` holds 500 hex strings,
each an encrypted message. We reverse the cipher (it is fully reversible), decrypt
all 500, and one of them is the flag.

**Flag format:** `NCD2026{flag}`

### Step 1 — Unpack and look

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/enc && \
unzip -o problem/06-reversing/ncd-2026-custom-encryption/CustomEncryptionAlgorithm.zip \
      -d lab/workspace/enc
file "lab/workspace/enc/CustomEncryptionAlgorithm.exe"
head -2 lab/workspace/enc/key.txt
awk '{print length}' lab/workspace/enc/key.txt | sort -u | head
wc -l lab/workspace/enc/key.txt
```

**Expected output**
```
CustomEncryptionAlgorithm.exe: PE32+ executable (console) x86-64, for MS Windows ...
88118a66ce5372c43af67f04f6ce1e3280f0b2c898896c87ed11
8a8963d711634e750b560aafb6be402a5869f2c68e2d846a6e19
52                      # every line is 52 hex chars = 26 bytes
499                     # 499 newlines => 500 lines (no trailing newline)
```

`strings` confirms a MinGW C build with `main.c`, `encrypt_buffer`, `masked_key`,
`rotl8`, `Usage: %s <plaintext>`.

---

## Step 2 — `main`: recover the key

Disassemble `main` (Ghidra, or `objdump`):

**Command**
```bash
objdump -d --start-address=0x401683 --stop-address=0x40181a "lab/workspace/enc/CustomEncryptionAlgorithm.exe"
```

`main` stores a 17-byte `masked_key` on the stack and XORs every byte with `0x5a`
to get the real key:

```
masked = 39 23 38 3f 28 05 3e 28 33 36 36 05 3e 3f 36 2e 3b   (17 bytes)
key[i] = masked[i] ^ 0x5a
```

Decoding: `0x39^0x5a='c'`, `0x23^0x5a='y'`, … →

**Key = `cyber_drill_delta`** (17 bytes).

It then calls `encrypt_buffer(plaintext, len, key, key_len=17, out_hex)`.

---

## Step 3 — `encrypt_buffer`: the per-byte transform

**Command**
```bash
objdump -d --start-address=0x401587 --stop-address=0x401683 "lab/workspace/enc/CustomEncryptionAlgorithm.exe"
```

For each byte index `i`:

```
t = plaintext[i] XOR key[i % 17]
t = (t + 13*i + 0x37) & 0xFF
t = rotl8(t, (i % 5) + 1)        ; 8-bit left rotate
sprintf(out + 2*i, "%02x", t)
```

Every operation is invertible, so decryption is:

```
t = rotr8(hexbyte, (i % 5) + 1)
t = (t - 13*i - 0x37) & 0xFF
plaintext[i] = t XOR key[i % 17]
```

---

## Step 4 — Decrypt all 500 ciphertexts

**Command**
```bash
python3 - <<'PY'
masked = [0x39,0x23,0x38,0x3f,0x28,0x05,0x3e,0x28,0x33,
          0x36,0x36,0x05,0x3e,0x3f,0x36,0x2e,0x3b]
key = bytes(b ^ 0x5a for b in masked)       # b'cyber_drill_delta'

def rotr8(v, s):
    s &= 7
    return ((v >> s) | (v << (8 - s))) & 0xff

lines = [l.strip() for l in open("lab/workspace/enc/key.txt") if l.strip()]
for idx, h in enumerate(lines):
    out = bytearray()
    for i, c in enumerate(bytes.fromhex(h)):
        t = rotr8(c, (i % 5) + 1)
        t = (t - 13*i - 0x37) & 0xff
        out.append(t ^ key[i % 17])
    s = out.decode("latin-1")
    if s.isprintable() and (" " in s and any(w in s.lower() for w in ("flag","the","am"))):
        print(idx, repr(s))     # the only meaningful line stands out
PY
```

**Expected output**
```
327 'I am the flag, capture me.'
```

All other 499 lines decrypt to random-looking strings. Line **327** (0-indexed;
line 328 in the file) is the only readable message.

### Step 5 — Confirm by re-encrypting

**Command**
```bash
python3 - <<'PY'
masked = [0x39,0x23,0x38,0x3f,0x28,0x05,0x3e,0x28,0x33,
          0x36,0x36,0x05,0x3e,0x3f,0x36,0x2e,0x3b]
key = bytes(b ^ 0x5a for b in masked)
def rotl8(v, s):
    s &= 7
    return ((v << s) | (v >> (8 - s))) & 0xff
def enc(pt):
    out = []
    for i, ch in enumerate(pt.encode()):
        t = ch ^ key[i % 17]
        t = (t + 13*i + 0x37) & 0xff
        out.append(rotl8(t, (i % 5) + 1))
    return bytes(out).hex()
lines = [l.strip() for l in open("lab/workspace/enc/key.txt") if l.strip()]
print("match:", enc("I am the flag, capture me.") == lines[327])
PY
```

**Expected output**
```
match: True
```

### Flag

```
NCD2026{I am the flag, capture me.}
```

---

### Notes

- **Key:** `cyber_drill_delta` (17 bytes), obfuscated in `main` as a byte array
  XOR-masked with `0x5a`.
- **Cipher (per byte i):** `rotl8( (p[i] ^ key[i%17]) + 13*i + 0x37, (i%5)+1 )`,
  emitted as lowercase `%02x`. Fully reversible — no brute force needed.
- The "how the file can be used" twist: `key.txt` is a haystack of 500
  ciphertexts; decrypting them all surfaces the single planted message, which is
  the flag content.
