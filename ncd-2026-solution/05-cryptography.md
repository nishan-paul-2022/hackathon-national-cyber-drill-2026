# Solutions — 05 · Cryptography

> **National Cyber Drill 2026** — Cryptography category (BGD e-GOV CIRT)
>
> **Toolkit:** `xxd` · `base64` · `python3`

**Given to you:** `ncd-2026-problem/05-cryptography/` → `problem.md`,
`peel-the-onion.zip` (unpacks to `peel-the-onion.txt`).

An encoded string pulled off a seized device. "Peel the onion" = nested encodings:
**hex → Base64 → plaintext**. Two layers, no keys, fully reversible.

**Flag format:** `NCD2026{flag}`

### Step 1 — Unpack and look

**Command**
```bash
mkdir -p lab/workspace/05-cryptography/peel-the-onion
unzip -o ncd-2026-problem/05-cryptography/peel-the-onion.zip -d lab/workspace/05-cryptography/peel-the-onion
cat lab/workspace/05-cryptography/peel-the-onion/peel-the-onion.txt
```

**Expected output**
```
52585a705a475675593255676247396a61325679494852685a79412b5069204f513051794d444932653239755a56397359586c6c636c3968644639685833527062575639
```

The payload is all `0-9a-f` → it is **ASCII hex**.

### Step 2 — Peel both layers

**Command**
```bash
python3 -c '
import base64,binascii
s=open("lab/workspace/05-cryptography/peel-the-onion/peel-the-onion.txt").read().strip()
b1=binascii.unhexlify(s)      # layer 1: hex -> bytes (a Base64 string)
b2=base64.b64decode(b1)       # layer 2: Base64 -> plaintext
print(b1.decode())
print(b2.decode())'
```

**Expected output**
```
RXZpZGVuY2UgbG9ja2VyIHRhZyA+PiBOQ0QyMDI2e29uZV9sYXllcl9hdF9hX3RpbWV9
Evidence locker tag >> NCD2026{one_layer_at_a_time}
```

Or with shell tools:

**Command**
```bash
xxd -r -p lab/workspace/05-cryptography/peel-the-onion/peel-the-onion.txt | base64 -d
```

**Expected output**
```
Evidence locker tag >> NCD2026{one_layer_at_a_time}
```

### Flag

```
NCD2026{one_layer_at_a_time}
```

---

### Notes

- **Layer 0:** ASCII hex (`52585a70...`).
- **Layer 1 (unhex):** a Base64 string `RXZpZGVuY2Ug...`.
- **Layer 2 (Base64 decode):** `Evidence locker tag >> NCD2026{one_layer_at_a_time}`.
- Despite the category name, there is no cryptography — just stacked encodings, as
  the title ("Peel the Onion") and the flag content (`one_layer_at_a_time`) hint.
