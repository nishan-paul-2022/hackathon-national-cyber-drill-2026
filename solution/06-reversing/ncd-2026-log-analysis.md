# Solution — 06-reversing / ncd-2026-log-analysis ("Log Analysis")

**Given to you:** `problem/06-reversing/ncd-2026-log-analysis/` → `problem.md`,
`access_log.zip` (unpacks to `access.log` + `Log Analysis.exe`)

A log analyser that detects "malicious" requests has a backdoor. We reverse it
to recover the **secret salt** and the one request it quietly ignores — that is
the real malicious request.

**Flag format:** `NCD2026{SHA1(secret_salt + malicious_request)}`

### Step 1 — Unpack and identify

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/log && \
unzip -o problem/06-reversing/ncd-2026-log-analysis/access_log.zip -d lab/workspace/log
file "lab/workspace/log/Log Analysis.exe" lab/workspace/log/access.log
```

**Expected output**
```
Log Analysis.exe: PE32+ executable (console) x86-64, for MS Windows ...
access.log:       ASCII text
```

`strings` shows it is a MinGW C build with `sha256.c`, `hashify.c`,
`pbkdf2_hmac_sha256`, `generate_salt`, `collect_unique_ip_methods`,
`constant_time_equal` — a PBKDF2-based matcher.

---

## Step 2 — `main`: what it hashes

Disassemble `main` (Ghidra, or `objdump -d`):

**Command**
```bash
objdump -d --start-address=0x401cf0 --stop-address=0x401e50 "lab/workspace/log/Log Analysis.exe"
```

`main` reads the log path, calls `collect_unique_ip_methods(path, &count)` to get
a deduplicated list of items, then calls **`hashify(item)`** on each one.

`extract_ip_method` (`0x402850`) builds each item as:

```
item = <first field (client IP)> + "-" + <HTTP method inside the quotes>
```

e.g. `162.44.11.225-GET`, `122.252.225.208-POST`.

---

## Step 3 — `hashify`: the salt, the KDF, the table

**Command**
```bash
objdump -d --start-address=0x401c0f --stop-address=0x401cf0 "lab/workspace/log/Log Analysis.exe"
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
objdump -s -j .rdata --start-address=0x406000 --stop-address=0x406018 "lab/workspace/log/Log Analysis.exe"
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
objdump -s -j .data --start-address=0x405020 --stop-address=0x405280 "lab/workspace/log/Log Analysis.exe"
```

---

## Step 6 — Find the odd one out (the backdoor)

Recompute PBKDF2 for every unique `IP-METHOD` in `access.log` and compare against
the 19 stored hashes:

**Command**
```bash
python3 - <<'PY'
import hashlib
EXE = "lab/workspace/log/Log Analysis.exe"
LOG = "lab/workspace/log/access.log"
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

---

### Notes

- **Secret salt:** `1234567890asdfgh` (hardcoded, `.rdata` @ `0x406005`).
- **Malicious request:** `122.252.225.208-POST` — the only `IP-METHOD` whose
  PBKDF2-HMAC-SHA256 (salt above, 100000 iterations) is *absent* from the 19-hash
  whitelist baked into `.data`.
- The 100000-iteration PBKDF2 is only a speed bump: there are 20 candidate items,
  so a direct recompute finds the outlier instantly.
