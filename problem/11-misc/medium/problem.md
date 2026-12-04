# 🎭 Misc / Stego — Medium: "Cracked Open"

> 🟠 **Difficulty:** Medium · 🏷️ `fcrackzip` `zip` `wordlist` `password-crack`

## Scenario

A password-protected ZIP was recovered, along with a short candidate wordlist.
The password is weak and in the list — crack it, open the archive, and read the flag.

## Provided

- `secret.zip` — a password-protected archive containing `flag.txt`
- `wordlist.txt` — candidate passwords

## Task

1. Dictionary-crack the ZIP password.
2. Extract the archive with the recovered password.
3. Read `flag.txt`.

**Flag:** the contents of `flag.txt` (`NCD2026{...}`)
