# 🎭 Misc / Stego — Easy: "Peel the Layers"

> 🟢 **Difficulty:** Easy · 🏷️ `base64` `base32` `rot13` `cyberchef` `encoding`

## Scenario

An analyst intercepted a string that's been wrapped in several layers of
encoding. Peel them off one at a time to reveal the flag.

The layers, outermost first: **Base64 → Base32 → ROT13**.

## Provided

- `secret.txt` — the multi-encoded string

## Task

1. Base64-decode the string.
2. Base32-decode the result.
3. ROT13 the result to get readable text.

(You can also drop it into CyberChef — the lab runs it at `http://127.0.0.1:8000` —
and use its "Magic" / recipe to peel the layers.)

**Flag:** the fully decoded text (`NCD2026{...}`)
