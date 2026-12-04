# 🔬 Reverse Engineering — Easy: "Strings Attached"

> 🟢 **Difficulty:** Easy · 🏷️ `file` `strings` `elf` `crackme`

## Scenario

A small Linux binary wants a password. Get the password out of the binary, feed
it back, and it reveals the flag.

## Provided

- `crackme1` — a 64-bit ELF executable

## Task

1. Identify the file.
2. Pull readable strings out of it and spot the password.
3. Run the binary with the password to reveal the flag.

**Flag:** what the program prints on success (`NCD2026{...}`)
