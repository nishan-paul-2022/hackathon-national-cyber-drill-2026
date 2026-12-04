# 💥 Binary Exploitation — Easy: "Overwrite the Guard"

> 🟢 **Difficulty:** Easy · 🏷️ `checksec` `overflow` `pwntools` `stack`

## Scenario

A program reads your name into a 32-byte buffer with `scanf("%s", ...)` — no
length limit. Right next to that buffer sits an `authed` flag that starts at `0`.
Overflow the buffer to flip `authed`, and the program prints the flag.

## Provided

- `pwn1` — a 64-bit ELF executable (no stack canary, no PIE)

## Task

1. Check the binary's protections.
2. Find how many bytes it takes to reach the `authed` variable.
3. Send that many bytes plus a non-zero byte to set `authed`.

**Flag:** what the program prints once authorized (`NCD2026{...}`)
