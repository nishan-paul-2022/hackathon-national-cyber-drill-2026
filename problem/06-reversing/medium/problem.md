# 🔬 Reverse Engineering — Medium: "XOR Locked"

> 🟠 **Difficulty:** Medium · 🏷️ `radare2` `objdump` `xor` `static-analysis`

## Scenario

This binary asks for a serial. The expected serial isn't stored as plaintext —
it's kept **XOR-encoded** in the binary's data and decoded at runtime for the
comparison. `strings` finds nothing. Pull the encoded bytes, recover the key
from the disassembly, and decode the serial yourself.

## Provided

- `crackme2` — a 64-bit ELF executable

## Task

1. Locate the encoded data buffer and dump its bytes.
2. Find the single-byte XOR key in the disassembly.
3. Decode the bytes to recover the serial (which is the flag).
4. (Confirm) Feed the serial back to the binary.

**Flag:** the recovered serial (`NCD2026{...}`)
