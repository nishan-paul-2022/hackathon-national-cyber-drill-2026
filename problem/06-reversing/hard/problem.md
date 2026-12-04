# 🔬 Reverse Engineering — Hard: "Keygen Me"

> 🔴 **Difficulty:** Hard · 🏷️ `gdb` `pwndbg` `ghidra` `dynamic-analysis` `keygen`

## Scenario

This binary builds its expected serial **at runtime** with a small routine, then
compares it to your input with a hand-rolled loop — so `strings` and `ltrace`
tell you nothing. Recover the serial (read it live with a debugger, or reverse
the routine with a decompiler), enter it, and the binary reveals the flag.

## Provided

- `crackme3` — a 64-bit ELF executable

## Task

1. Confirm there's no plaintext serial and no library compare call to sniff.
2. Recover the expected serial — either read the computed buffer at runtime
   (gdb), or decompile the builder routine (Ghidra) and compute it.
3. Enter the serial to reveal the flag.

**Flag:** what the program prints on acceptance (`NCD2026{...}`)
