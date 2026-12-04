# 💥 Binary Exploitation — Medium: "Return to Win"

> 🟠 **Difficulty:** Medium · 🏷️ `checksec` `gdb` `pwntools` `ret2win` `offset`

## Scenario

This program reads 256 bytes into a 64-byte buffer — a textbook stack overflow.
There's a `win()` function that prints the flag, but nothing ever calls it.
Overflow the saved return address so `main` returns straight into `win()`.

## Provided

- `pwn2` — a 64-bit ELF executable (no stack canary, no PIE)

## Task

1. Find the address of `win()`.
2. Find the offset from your input to the saved return address.
3. Overwrite the return address with `win()` and trigger the return.

**Flag:** what `win()` prints (`NCD2026{...}`)
