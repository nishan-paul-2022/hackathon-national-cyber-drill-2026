# 🔐 Cryptography — Easy: "Hash Harvest"

> 🟢 **Difficulty:** Easy · 🏷️ `hashid` `john` `hashcat` `md5` `wordlist`

## Scenario

A single password hash was pulled from a dump, along with a short candidate
wordlist. Identify the hash type and crack it.

## Provided

- `hash.txt` — the captured hash
- `wordlist.txt` — candidate passwords

## Task

1. Identify what kind of hash it is.
2. Crack it against the wordlist.
3. Wrap the recovered password in the flag format.

**Flag:** `NCD2026{<cracked password>}`
