# Solution — 06-reversing / hard

**Given to you:** `problem/06-reversing/hard/` → `problem.md`, `crackme3`

### Step 1 — Copy the provided binary into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/06-reversing/hard/crackme3 lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
chmod +x crackme3
```

### Step 3 — Confirm nothing leaks statically or via tracing

**Command**
```bash
strings crackme3 | grep -i NCD2026
echo 'test' | ltrace -e 'strcmp+memcmp' ./crackme3
```

**Expected output**
```
(no flag in strings; no strcmp/memcmp calls — the compare is a manual loop)
```

---

## Path A — read the serial live with gdb (fastest)

### Step 4a — Break on the serial builder, capture its buffer, read it after it runs

**Command**
```bash
gdb -q -batch \
  -ex 'break build_serial' \
  -ex 'run' \
  -ex 'set $buf = $rdi' \
  -ex 'finish' \
  -ex 'printf "SERIAL: %s\n", $buf' \
  ./crackme3 </dev/null
```

**Expected output**
```
SERIAL: DKRYFMTAHOVCJQXE
```
`build_serial` receives the output buffer in `$rdi`; we save it, let the function
finish filling it, then print it as a string.

---

## Path B — decompile the builder with Ghidra, then compute it

### Step 4b — Decompile `build_serial` with Ghidra headless

Save this script as `DecompileFns.java` in your working dir:
```java
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionManager;
import ghidra.util.task.ConsoleTaskMonitor;

public class DecompileFns extends GhidraScript {
    public void run() throws Exception {
        DecompInterface dec = new DecompInterface();
        dec.openProgram(currentProgram);
        FunctionManager fm = currentProgram.getFunctionManager();
        for (Function f : fm.getFunctions(true)) {
            String nm = f.getName();
            if (nm.equals("build_serial") || nm.equals("main")) {
                DecompileResults res = dec.decompileFunction(f, 60, new ConsoleTaskMonitor());
                println("==== " + nm + " ====");
                println(res.getDecompiledFunction().getC());
            }
        }
    }
}
```

**Command**
```bash
mkdir -p gproj
$GHIDRA_HEADLESS gproj proj1 -import crackme3 \
  -scriptPath ~/workspace -postScript DecompileFns.java -deleteProject
```

**Expected output**
```
void build_serial(long param_1)
{
  ...
  for (local_c = 0; local_c < 0x10; local_c = local_c + 1) {
    iVar1 = local_c * 7 + 3;
    *(char *)(param_1 + local_c) = (char)iVar1 + (char)(iVar1 / 0x1a) * -0x1a + 'A';
  }
  ...
}
```
That is `out[i] = (i*7 + 3) % 26 + 'A'` for 16 characters.

### Step 5b — Compute the serial from the formula

**Command**
```bash
python3 -c "print(''.join(chr(0x41 + ((i*7+3) % 26)) for i in range(16)))"
```

**Expected output**
```
DKRYFMTAHOVCJQXE
```

---

### Step 6 — Enter the serial to reveal the flag

**Command**
```bash
echo 'DKRYFMTAHOVCJQXE' | ./crackme3
```

**Expected output**
```
Enter serial: Accepted. Flag: NCD2026{dyn4m1c_s3r14l_r3v3rs3d}
```

### Flag

```
NCD2026{dyn4m1c_s3r14l_r3v3rs3d}
```
