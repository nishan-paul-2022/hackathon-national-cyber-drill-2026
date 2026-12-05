# Solution — ncd-2026-scattered-image ("Scattered Image")

**Given to you:** `ncd-2026-problem/01-reversing/scattered-image/` → `problem.md`,
`artifacts.zip` (unpacks to `scrambled.jpg` + `Scattered Image.exe`)

A Windows PE un-scrambles a shuffled JPEG — but it never writes the result. We
reverse the shuffle, re-implement its inverse, and read the flag off the
recovered image.

### Step 1 — Unpack the artifacts into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
mkdir -p lab/workspace/scattered-image
unzip -o "ncd-2026-problem/01-reversing/scattered-image/artifacts.zip" \
      -d lab/workspace/scattered-image
```

### Step 2 — Start the lab and open a shell

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace/scattered-image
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

---

## Step 4 — Read `main`: where the parameters come from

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

---

## Step 5 — Read `buildPermutation`: the PRNG + shuffle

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

---

## Step 6 — Read `fixJpegPixels`: the bug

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

---

## Step 7 — Re-implement the inverse in Python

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

---

### Notes

- Core of the reverse: **splitmix64 PRNG** (constants `0x9e3779b97f4a7c15`,
  `0xbf58476d1ce4e5b9`, `0x94d049bb133111eb`) + **Fisher–Yates** shuffle, seeded
  with **`0x1337cafe`**, applied per pixel over a `721x277` image.
- The executable itself is a red herring for the final step: `fixJpegPixels`
  never writes its output, so running it on Windows produces no `solved.jpg`.
  Recovering the algorithm and inverting it offline is the intended path.
