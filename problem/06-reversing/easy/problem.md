# 🔬 Reverse Engineering — Easy: "Packed & Traced"

> 🟢 **Difficulty:** Easy · 🏷️ `file` `upx` `strings` `ltrace` `elf` `crackme`

## Scenario

A small Linux binary wants a password, but it's been **UPX-packed** so `strings`
shows you nothing useful. Unpack it, recover the password (read it from the
unpacked binary, or watch the comparison live with `ltrace`), then feed it back
to reveal the flag — which the program only builds at runtime.

## Provided

- `crackme1` — a 64-bit ELF executable (packed)

## Task

1. Identify the file and notice it's packed (`file`, `strings` → the UPX stub).
2. Unpack it with **UPX**.
3. Recover the password — from the unpacked binary's `strings`, or by tracing the
   `strcmp` with **ltrace**.
4. Run the binary with the password to reveal the flag.

**Flag:** what the program prints on success (`NCD2026{...}`)
