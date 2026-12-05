# Solution — 06-reversing / ncd-2026-html-output ("Html Output")

**Given to you:** `problem/06-reversing/ncd-2026-html-output/` → `problem.md`,
`Html Output.zip` (unpacks to `Html Output.exe`)

The EXE prompts for a sentence, runs a transform + PBKDF2 check, and writes a
`result.html` status box ("Correct" / "Incorrect"). We reverse it to recover the
**secret_salt**, the **solution_hash** (the stored PBKDF2 target), and the
transform used on the **solution_sentence**.

**Flag format:** `NCD2026{SHA1(secret_salt + solution_hash + transformed_solution_sentence)}`

> ⚠️ **Status: partial.** The salt, target hash, and full algorithm are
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
mkdir -p lab/workspace/html && \
unzip -o problem/06-reversing/ncd-2026-html-output/"Html Output.zip" -d lab/workspace/html
file "lab/workspace/html/Html Output.exe"
```

**Expected output**
```
Html Output.exe: PE32+ executable (console) x86-64, for MS Windows ...
```

`strings` / `nm` reveal a MinGW C build with `sha256.c`, `hashify.c`,
`transform_string`, `generate_salt`, `pbkdf2_hmac_sha256`, `constant_time_equal`,
`export_scores_csv`, and an oddly-named helper `ksyhetfhkdsvbeiu`.

---

## Step 2 — `main`: the flow

**Command**
```bash
objdump -d --start-address=0x40218f --stop-address=0x4022f0 "lab/workspace/html/Html Output.exe"
```

`main` reads a line (`Enter a sentence:`), strips the newline, calls
`hashify(sentence)` which returns `"Correct"` or `"Incorrect"`, formats a
`<div class='status-box %s'>%s: %s</div>` and writes it to `result.html` via
`export_scores_csv`.

---

## Step 3 — `hashify`: salt, KDF, target

**Command**
```bash
objdump -d --start-address=0x401ebc --stop-address=0x402030 "lab/workspace/html/Html Output.exe"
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
objdump -d --start-address=0x401df8 --stop-address=0x401ebc "lab/workspace/html/Html Output.exe"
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

---

## Step 6 — `transform_string`: the entropy collapse

**Command**
```bash
objdump -d --start-address=0x401c89 --stop-address=0x401df8 "lab/workspace/html/Html Output.exe"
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

---

## Step 7 — Finding the solution_sentence (the crack)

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

---

### Notes / recovered values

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
