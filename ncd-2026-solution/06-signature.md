# Solutions — 06 · Digital Signatures

> **National Cyber Drill 2026** — Digital Signatures category (BGD e-GOV CIRT)
>
> **Toolkit:** `openssl` · `python3`
>
> **Lab:** unpack each archive into `lab/workspace/06-signature/<NN-challenge>/` — the source folder `ncd-2026-problem/06-signature/` holds only the packaged archives.

---

## Index

| # | Challenge | Flag |
|:-:|:--|:--|
| 1 | [Broken Chain of Trust](#1--broken-chain-of-trust) | `NCD2026{trust_the_chain_not_the_name}` |
| 2 | [The Altered Contract II: Countersigned](#2--the-altered-contract-ii-countersigned) | `NCD2026{byterange_beats_the_eye}` |

---

## 1 · Broken Chain of Trust

Seven officer certificates look official; exactly one is genuinely trustworthy
today — chains to the national root, is inside its validity window, and is not
revoked. The trap: a fake **Padma Sub CA** copies the real sub-CA's name exactly,
so you cannot trust by name, only by signature and CRL. The winning certificate's
SHA-256 fingerprint gives the AES password for `sealed_order.enc`.

### Flag
```
NCD2026{trust_the_chain_not_the_name}
```

### Step 1 — Unpack

**Command**
```bash
mkdir -p lab/workspace/06-signature/01-broken-chain-of-trust
unzip -o ncd-2026-problem/06-signature/broken-chain-of-trust.zip \
      -d lab/workspace/06-signature/01-broken-chain-of-trust
cd lab/workspace/06-signature/01-broken-chain-of-trust
ls certificates/
```

**Expected output**
```
officer_jahid.pem  officer_kamal.pem  officer_mitu.pem  officer_nasrin.pem
officer_rahim.pem  officer_shirin.pem  officer_tanvir.pem
```

`root_ca.pem` is the only trust anchor. `intermediates.pem` holds three sub-CAs —
**two share the name "Padma Sub CA"** (one real, one forged), plus a Meghna
sub-CA. `crls.pem` carries three CRLs.

### Step 2 — Verify chain + validity + revocation for every officer

`openssl verify` builds the chain by signature (so the forged Padma CA, which
only copies the DN and is not signed by the root's key, cannot anchor anything),
and `-crl_check` rejects revoked leaves.

**Command**
```bash
for c in certificates/*.pem; do
  v=$(openssl verify -crl_check -CAfile root_ca.pem \
        -untrusted intermediates.pem -CRLfile crls.pem "$c" 2>&1 | tail -1)
  printf "%-20s %s | %s\n" "$(basename "$c")" \
    "$(openssl x509 -in "$c" -noout -enddate | sed 's/notAfter=//')" "$v"
done
```

**Expected output**
```
officer_jahid.pem    Sep 30 ... 2026 GMT | verification failed   (issued by FORGED Padma Sub CA)
officer_kamal.pem    Mar  1 ... 2027 GMT | verification failed   (Meghna sub-CA not under root path)
officer_mitu.pem     Dec 31 ... 2028 GMT | verification failed   (unknown issuer: Jamuna)
officer_nasrin.pem   Dec 31 ... 2028 GMT | verification failed   (revoked)
officer_rahim.pem    Dec 31 ... 2028 GMT | verification failed   (revoked)
officer_shirin.pem   Dec 31 ... 2028 GMT | OK
officer_tanvir.pem   Mar  1 ... 2029 GMT | verification failed   (revoked)
```

Only **`officer_shirin.pem`** verifies fully.

### Step 3 — Derive the password and decrypt

Password = first 16 chars of the SHA-256 fingerprint, lowercase, no colons.

**Command**
```bash
FP=$(openssl x509 -in certificates/officer_shirin.pem -noout -fingerprint -sha256 \
     | sed 's/.*=//; s/://g' | tr 'A-F' 'a-f')
PW=${FP:0:16}
echo "$PW"
openssl enc -d -aes-256-cbc -pbkdf2 -iter 100000 -in sealed_order.enc -pass pass:"$PW"
```

**Expected output**
```
1159c9a05d31e1c9
NCD2026{trust_the_chain_not_the_name}
```

### Notes
- The forged "Padma Sub CA" has the identical subject DN to the real one, so
  name-based selection fails by design; signature-path verification is the only
  reliable test.
- `nasrin`, `rahim`, `tanvir` chain correctly but are listed in a CRL; `jahid`
  is under the forged CA; `kamal`/`mitu` are under CAs that do not chain to the
  national root.

---

## 2 · The Altered Contract II: Countersigned

The NOA PDF carries two valid signatures: the CPTU Deputy Director signed first,
the contractor's MD countersigned later. The visible contractor, value, and
"acceptance reference" were changed in later incremental updates — but the first
signature's **`/ByteRange`** fixes exactly the bytes that existed when the CPTU
officer signed. Carve that revision and read the authorization reference it
actually protected.

### Flag
```
NCD2026{byterange_beats_the_eye}
```

The reference is split: **part 1** is printed on the page of the first-signed
revision, **part 2** is in that revision's document properties (`/Subject`).

### Step 1 — Unpack and map the signatures

**Command**
```bash
mkdir -p lab/workspace/06-signature/02-altered-contract-countersigned
unzip -o ncd-2026-problem/06-signature/altered-contract-countersigned.zip \
      -d lab/workspace/06-signature/02-altered-contract-countersigned
cd lab/workspace/06-signature/02-altered-contract-countersigned
grep -aboE "/ByteRange *\[[^]]*\]" Notification_of_Award_v2.pdf
```

**Expected output**
```
10930:/ByteRange [0 3185 10929 618]
21419:/ByteRange [0 13670 21418 555]
```

Signature 1 (CPTU, first) signs bytes `0–3185` and `10929–11547` → its revision
ends at offset **11547**. Signature 2 (contractor) signs out to ~21973. Anything
the eye sees in the final file beyond offset 11547 was appended *after* the CPTU
officer signed.

### Step 2 — Carve the CPTU-signed revision and read the page

**Command**
```bash
head -c 11547 Notification_of_Award_v2.pdf > rev1_cptu_signed.pdf
python3 -I - <<'PY'
import re, zlib
d = open("rev1_cptu_signed.pdf","rb").read()
for m in re.finditer(rb'stream\r?\n', d):
    raw = d[m.end():d.find(b'endstream', m.end())]
    try: blob = zlib.decompress(raw)
    except Exception: continue
    txt = b' '.join(re.findall(rb'\(((?:[^()\\]|\\.)*)\)', blob))
    if b'reference' in txt: print(txt.decode('latin-1'))
PY
```

**Expected output (key lines)**
```
Awarded to: PADMA CONSTRUCTION LTD.  Contract value: BDT 4,85,00,000 ...
Authorization reference (part 1 of 2): NCD2026{byterange_beats_
Part 2 of 2 is recorded in this document's properties (Subject).
```

The final file instead shows **MEGHNA BUILDERS & TRADING LTD.** at **BDT
7,95,00,000** and a decoy `NCD2026{countersigned_copy_is_a_decoy}` — all added in
revisions the CPTU officer never signed.

### Step 3 — Recover part 2 from the signed revision's `/Subject`

The carved revision's trailer points at Info object `11 0 R`, whose `/Subject` is
a UTF-16BE hex string (the final file's `/Subject` was overwritten to
`Contractor acceptance copy`, a decoy).

**Command**
```bash
python3 -I - <<'PY'
import re
d = open("rev1_cptu_signed.pdf","rb").read()
m = re.search(rb'/Subject <([0-9a-fA-F]+)>', d)
print(bytes.fromhex(m.group(1).decode())[2:].decode('utf-16-be'))
PY
```

**Expected output**
```
Authorization reference part 2 of 2: the_eye}
```

### Step 4 — Assemble

Part 1 `NCD2026{byterange_beats_` + part 2 `the_eye}`:
```
NCD2026{byterange_beats_the_eye}
```

### Notes
- Both signatures genuinely verify; the forgery is content appended *after* the
  first signature via incremental updates, not a broken signature.
- The first signature's `/ByteRange` is the ground truth: `head -c <end>` carves
  precisely the revision it covers, so the page and metadata read exactly as the
  CPTU officer signed them.
