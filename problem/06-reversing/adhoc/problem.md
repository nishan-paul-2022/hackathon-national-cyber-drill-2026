# 🔬 Reverse Engineering — Ad-hoc: "Up To Date" (NCD 2021 Replay)

> 🟠 **Difficulty:** Medium · 🏷️ `ghidra` `gdb` `strcmp` `xor` `rol` `python` `elf`
>
> 🏆 A lab-compatible reproduction of the **Reverse Engineering** category from
> **National Cyber Drill 2021** (BGD e-GOV CIRT). Original writeup: Irfanul
> Montasir. Rebuilt here as CLI crackmes with a single `NCD2026{...}` flag.

## Scenario

Two ELF 64-bit crackmes, each straight out of the 2021 drill. Neither hands you
the flag in plain `strings` — you have to actually reverse them. Each binary
yields **one half** of the flag; combine them.

## Provided

- `breakme.out` — **Part 1.** Asks for a passcode, compares it with `strcmp`,
  and on success prints the flag **head**. Recover the passcode statically in
  **Ghidra**, or dynamically by breaking on `strcmp` in **GDB**.
- `transform.out` — **Part 2.** Reads a secret, runs it through a reversible
  transform (XOR with a rotating key, then a 3-bit left-rotate) and compares the
  result against a hardcoded byte array. The *correct secret is the flag tail* —
  extract the key + encoded bytes and invert the pipeline in **Python**.

## Task

1. **Part 1:** find `breakme.out`'s passcode (Ghidra static read, or
   `gdb → break strcmp → x/s $rsi`), run it, and read the flag head.
2. **Part 2:** pull `transform.out`'s `key[]` and `encoded[]` out of the binary,
   write the inverse (ROR 3, then XOR) to recover the flag tail, and confirm it
   by feeding it back (`Access granted.`).
3. Concatenate head + tail.

**Flag:** head (from Part 1) + tail (from Part 2) → `NCD2026{...}`
