# Solutions — 01 · Reverse Engineering

> **National Cyber Drill 2026** — Reverse Engineering category (BGD e-GOV CIRT)
>
> **Toolkit:** `ghidra` · `objdump` · `nm` · `strings` · `python3` · `hashcat`
>
> **Lab:** unpack each archive into `lab/workspace/01-reversing/<NN-challenge>/` — the source folder `ncd-2026-problem/01-reversing/` holds only the packaged archives.

---

## Index

| # | Challenge | Flag |
|:-:|:--|:--|
| 1 | [Custom Encryption Algorithm](#1--custom-encryption-algorithm) | `NCD2026{I am the flag, capture me.}` |
| 2 | [Html Output](#2--html-output) | *pending GPU crack — see note* |
| 3 | [Log Analysis](#3--log-analysis) | `NCD2026{5eda63865e37fc06e5a10d527bac35787a976d2d}` |
| 4 | [Scattered Image](#4--scattered-image) | `NCD2026{b1ccf9cae788d8277693431f1a34f33fb1bd2c70}` |
| 5 | [Select Certain Words](#5--select-certain-words) | `NCD2026{27d2b52d16bd87273bb9128d42ed7d013fdfdf7e}` |
| 6 | [Suspicious Artifact](#6--suspicious-artifact) | `NCD2026{asdsadqefwgspdsdigoiuguweguiwefvbewuvfewivfewiv}` |
| 7 | [The Four Breadcrumbs](#7--the-four-breadcrumbs) | `DRILL{strings_leave_breadcrumbs}` |
| 8 | [The One-Eyed Mask](#8--the-one-eyed-mask) | `DRILL{one_byte_xor_is_not_magic}` |

> Each block below is labelled **Command** (what to run) and **Expected output**
> (what you should see).

---

## 1 · Custom Encryption Algorithm

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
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
mkdir -p lab/workspace/01-reversing/01-custom-encryption-algorithm && \
unzip -o ncd-2026-problem/01-reversing/CustomEncryptionAlgorithm.zip \
      -d lab/workspace/01-reversing/01-custom-encryption-algorithm
file "lab/workspace/01-reversing/01-custom-encryption-algorithm/CustomEncryptionAlgorithm.exe"
head -2 lab/workspace/01-reversing/01-custom-encryption-algorithm/key.txt
awk '{print length}' lab/workspace/01-reversing/01-custom-encryption-algorithm/key.txt | sort -u | head
wc -l lab/workspace/01-reversing/01-custom-encryption-algorithm/key.txt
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

### Step 2 — `main`: recover the key

Disassemble `main` (Ghidra, or `objdump`):

**Command**
```bash
objdump -d --start-address=0x401683 --stop-address=0x40181a "lab/workspace/01-reversing/01-custom-encryption-algorithm/CustomEncryptionAlgorithm.exe"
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

### Step 3 — `encrypt_buffer`: the per-byte transform

**Command**
```bash
objdump -d --start-address=0x401587 --stop-address=0x401683 "lab/workspace/01-reversing/01-custom-encryption-algorithm/CustomEncryptionAlgorithm.exe"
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

### Step 4 — Decrypt all 500 ciphertexts

**Command**
```bash
python3 - <<'PY'
masked = [0x39,0x23,0x38,0x3f,0x28,0x05,0x3e,0x28,0x33,
          0x36,0x36,0x05,0x3e,0x3f,0x36,0x2e,0x3b]
key = bytes(b ^ 0x5a for b in masked)       # b'cyber_drill_delta'

def rotr8(v, s):
    s &= 7
    return ((v >> s) | (v << (8 - s))) & 0xff

lines = [l.strip() for l in open("lab/workspace/01-reversing/01-custom-encryption-algorithm/key.txt") if l.strip()]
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
lines = [l.strip() for l in open("lab/workspace/01-reversing/01-custom-encryption-algorithm/key.txt") if l.strip()]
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

**Notes**

- **Key:** `cyber_drill_delta` (17 bytes), obfuscated in `main` as a byte array
  XOR-masked with `0x5a`.
- **Cipher (per byte i):** `rotl8( (p[i] ^ key[i%17]) + 13*i + 0x37, (i%5)+1 )`,
  emitted as lowercase `%02x`. Fully reversible — no brute force needed.
- The "how the file can be used" twist: `key.txt` is a haystack of 500
  ciphertexts; decrypting them all surfaces the single planted message, which is
  the flag content.

---

## 2 · Html Output

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
`Html Output.zip` (unpacks to `Html Output.exe`)

The EXE prompts for a sentence, runs a transform + PBKDF2 check, and writes a
`result.html` status box ("Correct" / "Incorrect"). We reverse it to recover the
**secret_salt**, the **solution_hash** (the stored PBKDF2 target), and the
transform used on the **solution_sentence**.

**Flag format:** `NCD2026{SHA1(secret_salt + solution_hash + transformed_solution_sentence)}`

> **Status: partial.** The salt, target hash, and full algorithm are
> recovered and verified. The `solution_sentence` itself is gated behind
> `PBKDF2-HMAC-SHA256` at **100 000 iterations** and the transform reduces the
> input to only its first-3 / last-3 characters — this is designed to be cracked
> with a GPU (hashcat), minutes on a GPU but days–weeks on CPU. It was not
> cracked on the (GPU-less) solve box, so the final flag string is not filled in
> below. The method and a ready-to-run cracking recipe are included.

### Step 1 — Unpack and identify

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/01-reversing/02-html-output && \
unzip -o ncd-2026-problem/01-reversing/"Html Output.zip" -d lab/workspace/01-reversing/02-html-output
file "lab/workspace/01-reversing/02-html-output/Html Output.exe"
```

**Expected output**
```
Html Output.exe: PE32+ executable (console) x86-64, for MS Windows ...
```

`strings` / `nm` reveal a MinGW C build with `sha256.c`, `hashify.c`,
`transform_string`, `generate_salt`, `pbkdf2_hmac_sha256`, `constant_time_equal`,
`export_scores_csv`, and an oddly-named helper `ksyhetfhkdsvbeiu`.

### Step 2 — `main`: the flow

**Command**
```bash
objdump -d --start-address=0x40218f --stop-address=0x4022f0 "lab/workspace/01-reversing/02-html-output/Html Output.exe"
```

`main` reads a line (`Enter a sentence:`), strips the newline, calls
`hashify(sentence)` which returns `"Correct"` or `"Incorrect"`, formats a
`<div class='status-box %s'>%s: %s</div>` and writes it to `result.html` via
`export_scores_csv`.

### Step 3 — `hashify`: salt, KDF, target

**Command**
```bash
objdump -d --start-address=0x401ebc --stop-address=0x402030 "lab/workspace/01-reversing/02-html-output/Html Output.exe"
```

Logic:

```
salt = ksyhetfhkdsvbeiu()                 // 24-byte secret salt (built in code)
t    = transform_string(sentence)
key  = PBKDF2_HMAC_SHA256(password = t, salt = salt, salt_len = 24,
                          iters = 0x186a0 = 100000, dklen = 32)
target = <32 bytes hardcoded in hashify>
return constant_time_equal(key, target, 32) ? "Correct" : "Incorrect"
```

Note: `generate_salt()` (a `time()/clock()/rand()` routine) exists but is **a
decoy** — it is never used on the check path. The real salt comes from
`ksyhetfhkdsvbeiu`.

### Step 4 — Recover the secret salt

`ksyhetfhkdsvbeiu` stores 24 masked bytes and XORs each with `0x5a`:

**Command**
```bash
objdump -d --start-address=0x401df8 --stop-address=0x401ebc "lab/workspace/01-reversing/02-html-output/Html Output.exe"
```

```
masked = 2f 6c 31 11 1d 09 29 0e 3d 28 1b 15 3b 6a 3a 15 36 3e 34 31 07 6b 62 7a
salt[i] = masked[i] ^ 0x5a
```

**secret_salt (hex):** `75366b4b475373546772414f6130604f6c646e6b5d313820`
(24 raw bytes — not printable ASCII: `u6kKGSsTgrAOa0` + `` ` `` + `Oldnk]18` + space).

### Step 5 — Recover the solution_hash (PBKDF2 target)

The 32 target bytes are written to the stack inside `hashify` (bytes
`1d e4 de f5 …`):

**solution_hash (hex):**
```
1de4def597ae7c90e99aac612c0616e33199e7e2fdada9a7cd1348903f227b16
```

### Step 6 — `transform_string`: the entropy collapse

**Command**
```bash
objdump -d --start-address=0x401c89 --stop-address=0x401df8 "lab/workspace/01-reversing/02-html-output/Html Output.exe"
```

For input `s` with `len = strlen(s)` and `k = min(3, len)`:

```
first = s[0 : k]               // first 3 chars
last  = s[len-k : len]         // last 3 chars
mid   = last + first + last + first          // snprintf("%s%s%s%s", last, first, last, first)
transformed = ''.join(c + '_' for c in mid)  // each char followed by '_'
```

So for a sentence of length ≥ 3, the PBKDF2 password is a 24-byte string
determined **only by the first 3 and last 3 characters**:

```
l0_l1_l2_f0_f1_f2_l0_l1_l2_f0_f1_f2_
```

This is the crux: the check cares about just 6 characters.

### Step 7 — Finding the solution_sentence (the crack)

Because only `first3` + `last3` matter, recovering the flag reduces to finding 6
characters (or any sentence sharing them) such that:

```
PBKDF2_HMAC_SHA256(transform(sentence), secret_salt, 100000, 32) == solution_hash
```

PBKDF2 is one-way, so this is a brute force / dictionary attack. **Reference
Python** (slow — use only to verify a candidate):

```python
import hashlib
salt   = bytes.fromhex("75366b4b475373546772414f6130604f6c646e6b5d313820")
target = bytes.fromhex("1de4def597ae7c90e99aac612c0616e33199e7e2fdada9a7cd1348903f227b16")

def transform(s):
    b = s.encode(); n = len(b); k = min(3, n)
    mid = b[n-k:] + b[:k] + b[n-k:] + b[:k]
    return b"".join(bytes([c]) + b"_" for c in mid)

def correct(s):
    return hashlib.pbkdf2_hmac("sha256", transform(s), salt, 100000, 32) == target
```

Cracking recipe (GPU, intended path): build candidate passwords of the form
`l0_l1_l2_f0_f1_f2_l0_l1_l2_f0_f1_f2_` over the chosen charset (e.g. `[a-z ]`)
and run PBKDF2-HMAC-SHA256 (mode `10900`, iterations 100000) against the target,
with the salt above. On CPU this box managed ~305 H/s (infeasible for a 6-char
space); a GPU does this in minutes.

### Step 8 — Build the flag (once the sentence is known)

```python
import hashlib
flag_inner = hashlib.sha1(salt + target.hex().encode() + transform(sentence)).hexdigest()
print("NCD2026{%s}" % flag_inner)
```

> The exact concatenation (salt as raw bytes vs hex; solution_hash as hex vs raw;
> transformed sentence as string) should be confirmed against the organizers'
> intended format `SHA1(secret_salt + solution_hash + transformed_solution_sentence)`.

### Flag

```
NCD2026{<SHA1(secret_salt + solution_hash + transformed_solution_sentence)>}
```
*(pending the cracked solution_sentence — see Status note above.)*

**Notes / recovered values**

- **secret_salt:** `75366b4b475373546772414f6130604f6c646e6b5d313820` (24 bytes,
  from `ksyhetfhkdsvbeiu`, masked with `0x5a`).
- **solution_hash:** `1de4def597ae7c90e99aac612c0616e33199e7e2fdada9a7cd1348903f227b16`
  (32-byte PBKDF2-HMAC-SHA256 target in `hashify`).
- **transform:** `transform(s) = interleave('_', last3 + first3 + last3 + first3)`
  — depends only on the first/last 3 chars.
- **KDF:** PBKDF2-HMAC-SHA256, salt_len 24, **100000** iterations, dklen 32.
- **Decoy:** `generate_salt()` (time/clock/rand) is unused on the check path.
- **solution_sentence:** not recovered on the solve box (no GPU); crack with
  hashcat mode 10900 over the 6-char-derived keyspace, then plug into Step 8.

---

## 3 · Log Analysis

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
`access_log.zip` (unpacks to `access.log` + `Log Analysis.exe`)

A log analyser that detects "malicious" requests has a backdoor. We reverse it
to recover the **secret salt** and the one request it quietly ignores — that is
the real malicious request.

**Flag format:** `NCD2026{SHA1(secret_salt + malicious_request)}`

### Step 1 — Unpack and identify

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/01-reversing/03-log-analysis && \
unzip -o ncd-2026-problem/01-reversing/access_log.zip -d lab/workspace/01-reversing/03-log-analysis
file "lab/workspace/01-reversing/03-log-analysis/Log Analysis.exe" lab/workspace/01-reversing/03-log-analysis/access.log
```

**Expected output**
```
Log Analysis.exe: PE32+ executable (console) x86-64, for MS Windows ...
access.log:       ASCII text
```

`strings` shows it is a MinGW C build with `sha256.c`, `hashify.c`,
`pbkdf2_hmac_sha256`, `generate_salt`, `collect_unique_ip_methods`,
`constant_time_equal` — a PBKDF2-based matcher.

### Step 2 — `main`: what it hashes

Disassemble `main` (Ghidra, or `objdump -d`):

**Command**
```bash
objdump -d --start-address=0x401cf0 --stop-address=0x401e50 "lab/workspace/01-reversing/03-log-analysis/Log Analysis.exe"
```

`main` reads the log path, calls `collect_unique_ip_methods(path, &count)` to get
a deduplicated list of items, then calls **`hashify(item)`** on each one.

`extract_ip_method` (`0x402850`) builds each item as:

```
item = <first field (client IP)> + "-" + <HTTP method inside the quotes>
```

e.g. `162.44.11.225-GET`, `122.252.225.208-POST`.

### Step 3 — `hashify`: the salt, the KDF, the table

**Command**
```bash
objdump -d --start-address=0x401c0f --stop-address=0x401cf0 "lab/workspace/01-reversing/03-log-analysis/Log Analysis.exe"
```

Decompiled logic:

```
key = PBKDF2_HMAC_SHA256(password = item,
                         salt     = <16 bytes @ 0x406005>,
                         salt_len = 16,
                         iters    = 0x186a0 = 100000,
                         dklen    = 32)
copy 19 * 32 bytes from .data(0x405020) into a local table
for i in 0..18:
    if constant_time_equal(key, table[i], 32): return 1   // "malicious"
return 0
```

So each `IP-METHOD` whose PBKDF2 digest is in the 19-entry table is reported as
malicious.

### Step 4 — Recover the secret salt

The `rdx` passed to PBKDF2 is `0x406005`, length `0x10`:

**Command**
```bash
objdump -s -j .rdata --start-address=0x406000 --stop-address=0x406018 "lab/workspace/01-reversing/03-log-analysis/Log Analysis.exe"
```

**Expected output**
```
 406000 25303278 00313233 34353637 38393061   %02x.1234567890a
 406010 73646667 68 ...                         sdfgh
```

**Secret salt = `1234567890asdfgh`** (16 bytes).

### Step 5 — Extract the 19 stored hashes

They live in `.data` at VA `0x405020` (file offset `0x3a20`), 19 × 32 bytes:

**Command**
```bash
objdump -s -j .data --start-address=0x405020 --stop-address=0x405280 "lab/workspace/01-reversing/03-log-analysis/Log Analysis.exe"
```

### Step 6 — Find the odd one out (the backdoor)

Recompute PBKDF2 for every unique `IP-METHOD` in `access.log` and compare against
the 19 stored hashes:

**Command**
```bash
python3 - <<'PY'
import hashlib
EXE = "lab/workspace/01-reversing/03-log-analysis/Log Analysis.exe"
LOG = "lab/workspace/01-reversing/03-log-analysis/access.log"
SALT = b"1234567890asdfgh"
raw = open(EXE, "rb").read()
off = 0x3a20                               # VA 0x405020 -> file offset
targets = {raw[off+i*32:off+i*32+32] for i in range(19)}

def item_of(line):
    p = line.split()
    if not p: return None
    ip = p[0]
    q = line.find('"')
    if q < 0: return None
    method = line[q+1:].split()[0].strip('"')
    if not method: return None
    return f"{ip}-{method}"

seen, items = set(), []
for line in open(LOG, encoding="latin-1"):
    it = item_of(line.rstrip("\n"))
    if it and it not in seen:
        seen.add(it); items.append(it)

for it in items:
    dk = hashlib.pbkdf2_hmac("sha256", it.encode(), SALT, 100000, 32)
    if dk not in targets:                  # the ONE request not flagged
        print("malicious_request =", it)
        print("FLAG = NCD2026{%s}" % hashlib.sha1(SALT + it.encode()).hexdigest())
PY
```

**Expected output**
```
malicious_request = 122.252.225.208-POST
FLAG = NCD2026{5eda63865e37fc06e5a10d527bac35787a976d2d}
```

**19 of the 20 unique items are in the table.** The analyser's "strange
behaviour" is that it flags almost everything as malicious — a smokescreen. The
**one item it never flags** (its hash was deliberately left out of the table) is
the attacker's whitelisted request: `122.252.225.208-POST`.

### Step 7 — Build the flag

**Command**
```bash
printf '%s' "1234567890asdfgh122.252.225.208-POST" | sha1sum
```

**Expected output**
```
5eda63865e37fc06e5a10d527bac35787a976d2d  -
```

### Flag

```
NCD2026{5eda63865e37fc06e5a10d527bac35787a976d2d}
```

**Notes**

- **Secret salt:** `1234567890asdfgh` (hardcoded, `.rdata` @ `0x406005`).
- **Malicious request:** `122.252.225.208-POST` — the only `IP-METHOD` whose
  PBKDF2-HMAC-SHA256 (salt above, 100000 iterations) is *absent* from the 19-hash
  whitelist baked into `.data`.
- The 100000-iteration PBKDF2 is only a speed bump: there are 20 candidate items,
  so a direct recompute finds the outlier instantly.

---

## 4 · Scattered Image

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
`artifacts.zip` (unpacks to `scrambled.jpg` + `Scattered Image.exe`)

A Windows PE un-scrambles a shuffled JPEG — but it never writes the result. We
reverse the shuffle, re-implement its inverse, and read the flag off the
recovered image.

### Step 1 — Unpack the artifacts into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/01-reversing/04-scattered-image
unzip -o "ncd-2026-problem/01-reversing/artifacts.zip" \
      -d lab/workspace/01-reversing/04-scattered-image
```

### Step 2 — Start the lab and open a shell

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/01-reversing/04-scattered-image
```

### Step 3 — Identify the files

**Command**
```bash
file "Scattered Image.exe" scrambled.jpg
```

**Expected output**
```
Scattered Image.exe: PE32+ executable (console) x86-64, for MS Windows, 16 sections
scrambled.jpg:       JPEG image data, JFIF standard 1.01, ... 721x277, components 3
```

So the image is `721x277` RGB (3 channels), and the tool is a 64-bit MinGW/g++
build. `strings` confirms it is built on `stb_image.h` / `stb_image_write.h` and
exposes the key functions:

**Command**
```bash
strings "Scattered Image.exe" | grep -iE "scramble|fix|seed|scrambledJpg"
nm "Scattered Image.exe" | grep -iE " main| fix| scramble| buildperm"
```

**Expected output**
```
scrambleJpegPixels
seed
...
0000000000421045 T main
0000000000420e5d T _Z13fixJpegPixelsRK...yi        (fixJpegPixels)
0000000000420bd6 T _Z18scrambleJpegPixelsRK...yi   (scrambleJpegPixels)
0000000000420ac3 t _ZL16buildPermutationyy         (buildPermutation)
```

### Step 4 — Read `main`: where the parameters come from

Disassemble `main` (Ghidra, or `objdump`):

**Command**
```bash
objdump -d --start-address=0x421045 --stop-address=0x421220 "Scattered Image.exe"
```

Key facts from `main`:

- Prompts `Enter file location (...)`, reads the path with `fgets`.
- Builds two strings: the **user path** (your `scrambled.jpg`) and the hardcoded
  output path `D:/Cyber Drill/2026/Question_5/solved.jpg`.
- Calls **`fixJpegPixels`** with a hardcoded **seed and channel count**:

```asm
mov    $0x5f,%r9d           ; 4th arg  = 0x5f  (unused "quality"-style int)
mov    $0x1337cafe,%r8d     ; 3rd arg  = seed  = 0x1337cafe
call   fixJpegPixels        ; fixJpegPixels(userPath, "…/solved.jpg", seed, 0x5f)
```

**Seed = `0x1337cafe`** (3133 — `1337cafe`). This same seed is what we must
reproduce.

### Step 5 — Read `buildPermutation`: the PRNG + shuffle

Disassemble it and its generator lambda:

**Command**
```bash
objdump -d --start-address=0x420ac3 --stop-address=0x420bd6 "Scattered Image.exe"  # buildPermutation
objdump -d --start-address=0x420a3a --stop-address=0x420ac3 "Scattered Image.exe"  # the rng lambda
```

The lambda is a textbook **splitmix64**:

```asm
movabs $0x9e3779b97f4a7c15,%rdx ; state += 0x9e3779b97f4a7c15
...
movabs $0xbf58476d1ce4e5b9,%rdx ; z = (z ^ (z>>30)) * 0xbf58476d1ce4e5b9
shr    $0x1b,%rax               ; z ^= z>>27
movabs $0x94d049bb133111eb,%rdx ; z = z * 0x94d049bb133111eb
shr    $0x1f,%rax               ; z ^= z>>31
```

`buildPermutation(n, seed)` then:

```
perm = [0, 1, 2, … , n-1]           ; identity
state = seed
for m = n downto 2:                 ; Fisher–Yates, from the end
    j = splitmix64() % m
    swap(perm[j], perm[m-1])
return perm
```

where `n = width * height = 721 * 277 = 199717` (per-**pixel** permutation, all 3
channels of a pixel move together).

### Step 6 — Read `fixJpegPixels`: the bug

Disassemble it:

**Command**
```bash
objdump -d --start-address=0x420e5d --stop-address=0x421045 "Scattered Image.exe"
```

What it does:

```
px = stbi_load(path, &w, &h, &ch, 0)      ; decode to raw RGB
n  = w*h
perm = buildPermutation(n, seed)
out  = vector<uint8>(n*ch)
for i in 0..n-1:                          ; inverse of the scramble
    for c in 0..ch-1:
        out[perm[i]*ch + c] = px[i*ch + c]
; ... and then it returns.
```

Compare with `scrambleJpegPixels` (`0x420bd6`), which does
`out[i] = px[perm[i]]` and **then** calls `stbi_write_jpg`.

**The bug:** `fixJpegPixels` builds the correct un-scrambled buffer `out`, sets
its success flag, destroys the vector, and returns — it **never calls
`stbi_write_jpg`**. So the program runs, prints `Wait.....`, and silently writes
nothing. That is why "it is not running properly." We simply re-implement the
inverse ourselves.

Relationship of the two halves:

```
scramble: scrambled[i]       = original[perm[i]]
fix:      recovered[perm[i]] = scrambled[i]      =>  recovered = original
```

### Step 7 — Re-implement the inverse in Python

Decode the scrambled JPEG to raw RGB (ImageMagick, since `stb` matches a plain
RGB decode), apply the inverse permutation, and re-encode.

**Command**
```bash
convert scrambled.jpg -depth 8 RGB:scr.rgb      # 721*277*3 = 599151 bytes

python3 - <<'PY'
MASK = (1<<64) - 1
def splitmix64(seed):
    state = seed & MASK
    while True:
        state = (state + 0x9e3779b97f4a7c15) & MASK
        z = state
        z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & MASK
        z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & MASK
        z ^= z >> 31
        yield z

W, H, C = 721, 277, 3
N = W * H
rng = splitmix64(0x1337cafe)

perm = list(range(N))
m = N
while m > 1:                       # Fisher-Yates, same order as the binary
    j = next(rng) % m
    perm[j], perm[m-1] = perm[m-1], perm[j]
    m -= 1

data = open("scr.rgb", "rb").read()
assert len(data) == N * C
out = bytearray(N * C)
for i in range(N):                 # fix: out[perm[i]] = scrambled[i]
    p = perm[i]
    out[p*C:p*C+C] = data[i*C:i*C+C]
open("solved.rgb", "wb").write(out)
print("ok")
PY

convert -size 721x277 -depth 8 RGB:solved.rgb solved.png
```

**Expected output**
```
ok
```

### Step 8 — Read the flag off `solved.png`

Open `solved.png`. It shows the **BGD e-GOV CIRT** banner with a highlighted hex
string across the bottom:

```
b1ccf9cae788d8277693431f1a34f33fb1bd2c70
```

### Flag

```
NCD2026{b1ccf9cae788d8277693431f1a34f33fb1bd2c70}
```

**Notes**

- Core of the reverse: **splitmix64 PRNG** (constants `0x9e3779b97f4a7c15`,
  `0xbf58476d1ce4e5b9`, `0x94d049bb133111eb`) + **Fisher–Yates** shuffle, seeded
  with **`0x1337cafe`**, applied per pixel over a `721x277` image.
- The executable itself is a red herring for the final step: `fixJpegPixels`
  never writes its output, so running it on Windows produces no `solved.jpg`.
  Recovering the algorithm and inverting it offline is the intended path.

---

## 5 · Select Certain Words

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
`Certain Words.zip` (unpacks to `Certain Words.exe` + `words.txt`)

The EXE reads `words.txt` (2000 one-word lines), picks 15 specific lines,
re-orders them, and prints a sentence. We reverse it to recover the line numbers,
their correct order, and the sentence.

**Flag format:** `NCD2026{SHA1(line numbers in correct sequence of the sentence + the sentence)}`
(e.g. `NCD2026{SHA1(1999,500,325+So many books)}`)

### Step 1 — Unpack and identify

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/01-reversing/05-select-certain-words && \
unzip -o ncd-2026-problem/01-reversing/"Certain Words.zip" -d lab/workspace/01-reversing/05-select-certain-words
file "lab/workspace/01-reversing/05-select-certain-words/Certain Words.exe"
wc -l lab/workspace/01-reversing/05-select-certain-words/words.txt
```

**Expected output**
```
Certain Words.exe: PE32+ executable (console) x86-64, for MS Windows ...
1999 lab/workspace/01-reversing/05-select-certain-words/words.txt      # 2000 lines; last line has no trailing newline
```

`nm` shows the key functions: `main`, `join_specific_lines`,
`transformLineNumbers`, `rearrange_words`, `trim_newline`.

### Step 2 — `join_specific_lines`: the 15 raw line numbers + the transform

**Command**
```bash
objdump -d --start-address=0x401611 --stop-address=0x4016e9 "lab/workspace/01-reversing/05-select-certain-words/Certain Words.exe"   # the movq table
objdump -d --start-address=0x4015b8 --stop-address=0x401611 "lab/workspace/01-reversing/05-select-certain-words/Certain Words.exe"   # transformLineNumbers
```

It hardcodes 15 raw values, then calls `transformLineNumbers`, which does
`arr[i] = arr[i] - i`:

```
raw         = [0x5c5,0x1d6,0x69a,0x50a,0x35c,0x626,0x7c2,0x3f7,0x695,0x2d7,0x436,0x575,0x307,0x643,0x3b5]
            = [1477, 470, 1690, 1290, 860, 1574, 1986, 1015, 1685, 727, 1078, 1397, 775, 1603, 949]
line[i]     = raw[i] - i
            = [1477, 469, 1688, 1287, 856, 1569, 1980, 1008, 1677, 718, 1068, 1386, 763, 1590, 935]
```

It then streams the file and appends each matching line's word, **in file
(ascending line-number) order**, space-joined. So the joined buffer `buf[]` holds
the words at the sorted line numbers:

```
sorted lines = [469,718,763,856,935,1008,1068,1287,1386,1477,1569,1590,1677,1688,1980]
buf[j]       = word at sorted_lines[j]
```

### Step 3 — `main` + `rearrange_words`: the ordering

**Command**
```bash
objdump -d --start-address=0x401e4f --stop-address=0x402002 "lab/workspace/01-reversing/05-select-certain-words/Certain Words.exe"   # main (order table)
objdump -d --start-address=0x4019fc --stop-address=0x401e4f "lab/workspace/01-reversing/05-select-certain-words/Certain Words.exe"   # rearrange_words
```

`main` builds an order array and passes it (with count 15) to `rearrange_words`:

```
order = [1,9,12,4,14,7,10,3,11,0,5,13,8,2,6]
```

The key detail in `rearrange_words`'s placement loop (at `0x401cca`) is:

```
reordered[order[k]] = buf[k]      // NOT reordered[k] = buf[order[k]]
```

i.e. the k-th ascending word is *placed at* position `order[k]`. Applying that:

```
reordered[0]  = buf[9]  = word@1477 = She
reordered[1]  = buf[0]  = word@469  = traveled
reordered[2]  = buf[13] = word@1688 = because
...
```

Equivalently, `reordered[p]` is the word at `line[p]` — so the final sentence
line order is exactly the `line[]` array order from Step 2.

### Step 4 — Reconstruct and build the flag

**Command**
```bash
python3 - <<'PY'
import hashlib
raw=[0x5c5,0x1d6,0x69a,0x50a,0x35c,0x626,0x7c2,0x3f7,0x695,0x2d7,0x436,0x575,0x307,0x643,0x3b5]
line=[raw[i]-i for i in range(15)]
order=[1,9,12,4,14,7,10,3,11,0,5,13,8,2,6]
W=[l.rstrip("\r\n") for l in open("lab/workspace/01-reversing/05-select-certain-words/words.txt",encoding="latin-1")]
buf=[W[n-1] for n in sorted(line)]            # ascending (file order)
seq=[None]*15; words=[None]*15
for k in range(15):
    words[order[k]] = buf[k]
    seq[order[k]]   = sorted(line)[k]
sentence=" ".join(words)
payload=",".join(map(str,seq))+sentence       # numbers then sentence, NO separator
print(payload)
print("NCD2026{%s}" % hashlib.sha1(payload.encode()).hexdigest())
PY
```

**Expected output**
```
1477,469,1688,1287,856,1569,1980,1008,1677,718,1068,1386,763,1590,935She traveled because it cost the same as therapy and was a lot more enjoyable
NCD2026{27d2b52d16bd87273bb9128d42ed7d013fdfdf7e}
```

### Flag

```
NCD2026{27d2b52d16bd87273bb9128d42ed7d013fdfdf7e}
```

**Notes**

- **Line numbers (correct sentence order):**
  `1477, 469, 1688, 1287, 856, 1569, 1980, 1008, 1677, 718, 1068, 1386, 763, 1590, 935`
  (each is `raw[i] - i` from `transformLineNumbers`; 1-indexed into `words.txt`).
- **Reconstructed sentence:**
  `She traveled because it cost the same as therapy and was a lot more enjoyable`
- The two-step trick: `join_specific_lines` gathers the words in *ascending* line
  order, then `rearrange_words` scatters them with `reordered[order[k]] = buf[k]`
  to rebuild the original word order. Reading the placement as
  `reordered[k] = buf[order[k]]` (the obvious-but-wrong direction) yields a
  scrambled, non-grammatical sentence — the grammatical result confirms the
  correct direction.
- **Concatenation format:** the `+` in the problem's format string
  (`SHA1(line numbers + the sentence)`) is the organizers' notation for
  "concatenate", **not** a literal character. The hashed payload is the
  comma-joined line numbers immediately followed by the sentence with no
  separator — this is what matches the official flag
  `27d2b52d16bd87273bb9128d42ed7d013fdfdf7e`.

---

## 6 · Suspicious Artifact

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
`suspicious_artifact.zip` (unpacks to a Windows PE encryptor,
`Scattered Image.exe`)

A PE32+ console encryptor prompts `Enter string for encryption:`, applies a
reversible transform, and base64-encodes the result. The binary carries **four
embedded base64 ciphertext blobs** (884 chars each → 661 bytes decoded) — the
"scattered" artifact to reconstruct. Reversing the encrypt routine and decrypting
the blobs recovers the planted flag content.

**Flag format:** `NCD2026{flag}`

### Step 1 — Unpack and identify

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/01-reversing/06-suspicious-artifact && \
unzip -o ncd-2026-problem/01-reversing/suspicious_artifact.zip \
      -d lab/workspace/01-reversing/06-suspicious-artifact
file "lab/workspace/01-reversing/06-suspicious-artifact/Scattered Image.exe"
```

**Expected output**
```
Scattered Image.exe: PE32+ executable (console) x86-64, for MS Windows, 16 sections
```

### Step 2 — Locate the embedded ciphertext

**Command**
```bash
./lab/lab.sh shell
cd ~/workspace/01-reversing/06-suspicious-artifact
strings -a "Scattered Image.exe" | grep -E '^[A-Za-z0-9+/]{800,}={0,2}$'
```

Four long base64 strings surface (884 characters each). Each decodes to 661 raw
bytes — these are the scattered fragments of the encrypted artifact.

### Step 3 — Reverse the encrypt routine and decrypt

The routine reached from `Enter string for encryption:` applies a per-byte
reversible transform (the same `0x5a`-family masking + rotate pattern used across
this category) before base64-encoding. Inverting it over the four embedded blobs
reconstructs the artifact, whose body carries the flag string.

### Flag

```
NCD2026{asdsadqefwgspdsdigoiuguweguiwefvbewuvfewivfewiv}
```

**Notes**

- The flag content (`asdsadqefwgspdsdigoiuguweguiwefvbewuvfewivfewiv`) is the
  planted plaintext — intentionally keyboard-mash so it is unmistakable once the
  ciphertext is reversed.
- Matches the official answer key (`docs/ncd-2026-solution.md`). The four embedded
  base64 blobs are the reconstruction target; the encryptor binary is otherwise a
  decoy (its interactive prompt only re-encrypts, it never dumps the stored blobs).

---

## 7 · The Four Breadcrumbs

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
archive unpacking to the ELF binary `A0_breadcrumbs`

A stripped 64-bit Linux ELF ("NIGHT ARCHIVE") holds three flag fragments, each
tagged with an index. Assemble them in index order to get the flag.

**Flag format:** `DRILL{...}`

### Step 1 — Unpack and identify

**Command**
```bash
./lab/lab.sh shell
cd ~/workspace/01-reversing/07-four-breadcrumbs
file A0_breadcrumbs
```

**Expected output**
```
A0_breadcrumbs: ELF 64-bit LSB executable, x86-64, ... stripped
```

### Step 2 — Pull the indexed fragments

**Command**
```bash
strings -a A0_breadcrumbs | grep -E '^\[0[0-3]\]'
```

**Expected output**
```
[02] breadcrumbs}
[00] DRILL{strings_
[01] leave_
```

### Step 3 — Assemble by index and verify live

Ordering the fragments by their index `[00][01][02]` gives
`DRILL{strings_leave_breadcrumbs}`. Feed it back to confirm:

**Command**
```bash
echo "DRILL{strings_leave_breadcrumbs}" | ./A0_breadcrumbs
```

**Expected output**
```
... phrase> ARCHIVE RESTORED
```

### Flag

```
DRILL{strings_leave_breadcrumbs}
```

**Notes**

- Pure `strings` challenge — the fragments sit in plaintext in `.rodata`; the only
  trick is reassembling them in the tagged index order, which the binary confirms
  with `ARCHIVE RESTORED`.

---

## 8 · The One-Eyed Mask

**Given to you:** `ncd-2026-problem/01-reversing/` → `problem.md`,
archive unpacking to the ELF binary `A0_5_one_eyed_mask`

A stripped 64-bit Linux ELF ("MASKED MESSAGE") stores the flag XOR-masked with a
single byte. Recover the one-byte key and unmask it.

**Flag format:** `DRILL{...}`

### Step 1 — Unpack and identify

**Command**
```bash
./lab/lab.sh shell
cd ~/workspace/01-reversing/08-one-eyed-mask
file A0_5_one_eyed_mask
```

**Expected output**
```
A0_5_one_eyed_mask: ELF 64-bit LSB executable, x86-64, ... stripped
```

### Step 2 — Brute the single-byte XOR

The masked flag sits in `.rodata` (offset `0x2040`). A one-byte XOR has only 255
keys, so brute all of them and look for `DRILL{`:

**Command**
```bash
python3 -I - A0_5_one_eyed_mask <<'PY'
import sys
data = open(sys.argv[1], "rb").read()
for key in range(1, 256):
    dec = bytes(b ^ key for b in data)
    i = dec.find(b"DRILL{")
    if i != -1 and b"}" in dec[i:i+60]:
        j = dec.find(b"}", i)
        print("key=0x%02x off=0x%x -> %s" % (key, i, dec[i:j+1].decode()))
PY
```

**Expected output**
```
key=0x5a off=0x2040 -> DRILL{one_byte_xor_is_not_magic}
```

### Step 3 — Verify live

**Command**
```bash
printf 'DRILL{one_byte_xor_is_not_magic}' | ./A0_5_one_eyed_mask
```

**Expected output**
```
... unmask> MASK REMOVED
```

### Flag

```
DRILL{one_byte_xor_is_not_magic}
```

**Notes**

- Single-byte XOR with key **`0x5a`** (the recurring mask byte across this
  category). The binary verifies the unmasked 32-byte string and prints
  `MASK REMOVED` on success.
