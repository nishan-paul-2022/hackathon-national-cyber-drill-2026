# Solution — 06-reversing / ncd-2026-select-certain-words ("Certain Words")

**Given to you:** `problem/06-reversing/ncd-2026-select-certain-words/` → `problem.md`,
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
mkdir -p lab/workspace/cw && \
unzip -o problem/06-reversing/ncd-2026-select-certain-words/"Certain Words.zip" -d lab/workspace/cw
file "lab/workspace/cw/Certain Words.exe"
wc -l lab/workspace/cw/words.txt
```

**Expected output**
```
Certain Words.exe: PE32+ executable (console) x86-64, for MS Windows ...
1999 lab/workspace/cw/words.txt      # 2000 lines; last line has no trailing newline
```

`nm` shows the key functions: `main`, `join_specific_lines`,
`transformLineNumbers`, `rearrange_words`, `trim_newline`.

---

## Step 2 — `join_specific_lines`: the 15 raw line numbers + the transform

**Command**
```bash
objdump -d --start-address=0x401611 --stop-address=0x4016e9 "lab/workspace/cw/Certain Words.exe"   # the movq table
objdump -d --start-address=0x4015b8 --stop-address=0x401611 "lab/workspace/cw/Certain Words.exe"   # transformLineNumbers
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

---

## Step 3 — `main` + `rearrange_words`: the ordering

**Command**
```bash
objdump -d --start-address=0x401e4f --stop-address=0x402002 "lab/workspace/cw/Certain Words.exe"   # main (order table)
objdump -d --start-address=0x4019fc --stop-address=0x401e4f "lab/workspace/cw/Certain Words.exe"   # rearrange_words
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

---

## Step 4 — Reconstruct and build the flag

**Command**
```bash
python3 - <<'PY'
import hashlib
raw=[0x5c5,0x1d6,0x69a,0x50a,0x35c,0x626,0x7c2,0x3f7,0x695,0x2d7,0x436,0x575,0x307,0x643,0x3b5]
line=[raw[i]-i for i in range(15)]
order=[1,9,12,4,14,7,10,3,11,0,5,13,8,2,6]
W=[l.rstrip("\r\n") for l in open("lab/workspace/cw/words.txt",encoding="latin-1")]
buf=[W[n-1] for n in sorted(line)]            # ascending (file order)
seq=[None]*15; words=[None]*15
for k in range(15):
    words[order[k]] = buf[k]
    seq[order[k]]   = sorted(line)[k]
sentence=" ".join(words)
payload=",".join(map(str,seq))+"+"+sentence
print(payload)
print("NCD2026{%s}" % hashlib.sha1(payload.encode()).hexdigest())
PY
```

**Expected output**
```
1477,469,1688,1287,856,1569,1980,1008,1677,718,1068,1386,763,1590,935+She traveled because it cost the same as therapy and was a lot more enjoyable
NCD2026{902b03a0c737deee7ebbcb77cd2d3faadd6493c3}
```

### Flag

```
NCD2026{902b03a0c737deee7ebbcb77cd2d3faadd6493c3}
```

---

### Notes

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
