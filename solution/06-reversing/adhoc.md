# Solution — 06-reversing / adhoc ("Up To Date", NCD 2021 replay)

**Given to you:** `problem/06-reversing/adhoc/` → `problem.md`, `breakme.out`,
`transform.out`

Two crackmes, each giving half of one flag.

### Step 1 — Copy the binaries into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/06-reversing/adhoc/breakme.out problem/06-reversing/adhoc/transform.out lab/workspace/
```

### Step 2 — Start the lab and open a shell

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
chmod +x breakme.out transform.out
```

---

## Part 1 — `breakme.out` (strcmp passcode → flag head)

### Step 3 — Confirm the behavior

**Command**
```bash
file breakme.out
echo 'test' | ./breakme.out
```

**Expected output**
```
breakme.out: ELF 64-bit LSB executable, x86-64 ...
Enter the passcode: Wrong! Try again.
```

A plain `strings breakme.out | grep str1ngs` shows **nothing** — the flag head
is XOR-built at runtime, so you must recover the passcode.

### Step 4 — Recover the passcode

**Option A — dynamic (GDB, the 2021 "break strcmp" trick):**

**Command**
```bash
echo 'guess' | gdb -q -batch \
  -ex 'break strcmp' -ex run \
  -ex 'printf "expected = %s\n", (char*)$rsi' breakme.out
```

**Expected output**
```
Enter the passcode: 
Breakpoint 1, __strcmp_avx2 ()
expected = up_t0_d4t3_2021
```
`$rsi` (the second `strcmp` argument) is the expected passcode. (`x/s $rsi`
works too.)

**Option B — static (Ghidra):** load `breakme.out`, open `main` in the
decompiler. The passcode is written one byte at a time into a local `pass[]`
buffer (`pass[0]='u'; pass[1]='p'; …`) — read it straight off: `up_t0_d4t3_2021`.

### Step 5 — Run with the passcode to get the flag head

**Command**
```bash
echo 'up_t0_d4t3_2021' | ./breakme.out
```

**Expected output**
```
Enter the passcode: Correct! Flag part 1: NCD2026{str1ngs_gdb_
```

**Flag head:** `NCD2026{str1ngs_gdb_`

---

## Part 2 — `transform.out` (XOR + ROL3 → flag tail)

### Step 6 — Understand the transform

In Ghidra, `main` reads the secret and, for each byte `i`:
```
b = input[i]
b ^= key[i % 5]          # XOR with rotating 5-byte key
b = (b << 3) | (b >> 5)  # ROL 3
compare b against encoded[i]
```
So the check is `ROL3(input ^ key) == encoded`. Every step is reversible, so the
correct input is `ROR3(encoded) ^ key`.

### Step 7 — Extract `key[]` and `encoded[]` from the binary

Both arrays live in `.rodata`. In Ghidra read them off the listing, or with
radare2:

**Command**
```bash
rabin2 -z transform.out        # confirm nothing useful in plain strings
r2 -q -c 'iz~[2]' transform.out  # (arrays are raw bytes, not ASCII — read in Ghidra)
```
The values (as compiled in this build):
```
key     = [0x13, 0x37, 0xA5, 0x5C, 0x2E]
encoded = [235,67,238,99,226,98,42,172,129,139,211,202,158,123,226,3,146,198]
```

### Step 8 — Invert the pipeline in Python

**Command**
```bash
python3 - <<'PY'
key     = [0x13,0x37,0xA5,0x5C,0x2E]
encoded = [235,67,238,99,226,98,42,172,129,139,211,202,158,123,226,3,146,198]
tail = ""
for i, e in enumerate(encoded):
    b = ((e >> 3) | (e << 5)) & 0xFF   # ROR 3  (undo ROL 3)
    b ^= key[i % len(key)]             # undo XOR
    tail += chr(b)
print(tail)
PY
```

**Expected output**
```
n_x0r_r0l_inv3rse}
```

### Step 9 — Confirm by feeding it back

**Command**
```bash
echo 'n_x0r_r0l_inv3rse}' | ./transform.out
```

**Expected output**
```
Enter the secret: Access granted.
```

**Flag tail:** `n_x0r_r0l_inv3rse}`

---

### Step 10 — Combine

```
head  NCD2026{str1ngs_gdb_
tail  n_x0r_r0l_inv3rse}
```

### Flag

```
NCD2026{str1ngs_gdb_n_x0r_r0l_inv3rse}
```
