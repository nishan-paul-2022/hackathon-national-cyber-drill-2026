# Solution — 06-reversing / medium

**Given to you:** `problem/06-reversing/medium/` → `problem.md`, `crackme2`

### Step 1 — Copy the provided binary into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/06-reversing/medium/crackme2 lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
chmod +x crackme2
```

### Step 3 — Confirm there is no plaintext serial (strings)

**Command**
```bash
strings crackme2 | grep -i NCD2026
```

**Expected output**
```
(no output — the serial is encoded)
```

### Step 4 — Find the encoded buffer's address and size (objdump)

**Command**
```bash
objdump -t crackme2 | grep ' enc'
```

**Expected output**
```
0000000000004030 g     O .data	000000000000001b              enc
```
The buffer `enc` is at address `0x4030` and is `0x1b` = 27 bytes long.

### Step 5 — Recover the XOR key from the disassembly (objdump)

**Command**
```bash
objdump -d crackme2 | grep -i 'xor.*0x'
```

**Expected output**
```
11d5:	83 f0 3c             	xor    $0x3c,%eax
```
The decode key is `0x3c`.

### Step 6 — Dump the encoded bytes (radare2)

**Command**
```bash
r2 -q -c 'p8 27 @ 0x4030' crackme2
```

**Expected output**
```
727f780e0c0e0a47440c4e634f4808480d5f63580f5f0c580f5841
```

### Step 7 — XOR-decode the bytes with the key

**Command**
```bash
HEX=$(r2 -q -c 'p8 27 @ 0x4030' crackme2)
python3 -c "print(bytes(x^0x3c for x in bytes.fromhex('$HEX')).decode())"
```

**Expected output**
```
NCD2026{x0r_st4t1c_d3c0d3d}
```

### Step 8 — (Confirm) Feed the serial back to the binary

**Command**
```bash
echo 'NCD2026{x0r_st4t1c_d3c0d3d}' | ./crackme2
```

**Expected output**
```
Enter serial: Correct serial!
```

### Flag

```
NCD2026{x0r_st4t1c_d3c0d3d}
```
