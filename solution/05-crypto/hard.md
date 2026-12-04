# Solution — 05-crypto / hard

**Given to you:** `problem/05-crypto/hard/` → `problem.md`, `params.txt`

### Step 1 — Copy the provided file into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/05-crypto/hard/params.txt lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Write the common-modulus solver

**Command**
```bash
cat > solve.py <<'EOF'
from sympy import gcdex
from Crypto.Util.number import inverse, long_to_bytes

p = {}
for line in open("params.txt"):
    k, v = line.strip().split("=")
    p[k] = int(v)
n, e1, e2, c1, c2 = p["n"], p["e1"], p["e2"], p["c1"], p["c2"]

a, b, g = gcdex(e1, e2)          # a*e1 + b*e2 = g (= 1 when coprime)
a, b = int(a), int(b)
if a < 0:
    c1 = inverse(c1, n); a = -a
if b < 0:
    c2 = inverse(c2, n); b = -b
m = (pow(c1, a, n) * pow(c2, b, n)) % n
print(long_to_bytes(m).decode())
EOF
```

### Step 4 — Run it

**Command**
```bash
python3 solve.py
```

**Expected output**
```
NCD2026{c0mm0n_m0dulus_br0k3n}
```

### Flag

```
NCD2026{c0mm0n_m0dulus_br0k3n}
```
