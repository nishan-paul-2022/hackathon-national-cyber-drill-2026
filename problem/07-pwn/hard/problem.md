# 💥 Binary Exploitation — Hard: "Pop the Argument"

> 🔴 **Difficulty:** Hard · 🏷️ `checksec` `ROPgadget` `pwntools` `rop` `pop-rdi`

## Scenario

Same overflow as before — but this time `win()` only prints the flag if it's
called with the right argument (`code == 0xdeadbeef`). On x86-64 the first
argument goes in `rdi`, so jumping straight to `win()` isn't enough. Build a
small ROP chain: pop the magic value into `rdi`, then call `win()`.

## Provided

- `pwn3` — a 64-bit ELF executable (no stack canary, no PIE)

## Task

1. Find a `pop rdi ; ret` gadget and a bare `ret` gadget.
2. Find the address of `win()` and the offset to the return address.
3. Chain: `pop rdi ; ret` → `0xdeadbeef` → `ret` (alignment) → `win`.

**Flag:** what `win()` prints with the correct code (`NCD2026{...}`)
