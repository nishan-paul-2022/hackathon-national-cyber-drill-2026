# 💥 Binary Exploitation — Hard: "Return to libc"

> 🔴 **Difficulty:** Hard · 🏷️ `checksec` `ROPgadget` `patchelf` `one_gadget` `pwntools` `ret2libc`

## Scenario

The `sayfsec vault service` reads your message into a 64-byte stack buffer with
no bounds check. There's no `win()` function this time and NX is on — so you
can't just jump to a flag or run shellcode. Instead, **leak a libc address**
through the overflow, compute the libc base, and return into libc's one-shot
`execve("/bin/sh")` gadget to pop a shell. The vendor shipped their exact libc
and loader with the binary — bind the binary to them with `patchelf` so you
exploit against the libc you'll actually hit.

## Provided

- `pwn3` — a 64-bit ELF (dynamically linked, no canary, NX, no PIE)
- `libc.so.6` — the target's libc (the one `pwn3` runs against)
- `ld-linux-x86-64.so.2` — the matching dynamic loader
- `flag.txt` — the flag the shell will read (sits next to the service)

## Task

1. Check protections (`checksec`) and confirm it's a `ret2libc` situation.
2. Bind `pwn3` to the shipped libc/loader with **patchelf**.
3. Leak `puts@libc` via a `puts(puts@got)` ROP chain and compute the libc base.
4. Find the one-shot gadget (`one_gadget ./libc.so.6`), return into it, and read
   `flag.txt` from the shell.

**Flag:** the contents of `flag.txt`, read through the shell (`NCD2026{...}`)
