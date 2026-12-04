# 🎭 Misc / Stego — Hard: "Double Hide"

> 🔴 **Difficulty:** Hard · 🏷️ `stegseek` `steghide` `zsteg` `lsb` `stego`

## Scenario

Two layers of steganography. A JPEG hides a file with **steghide** behind a weak
passphrase — crack it with `stegseek` and a wordlist. What falls out is a PNG,
and the flag is hidden again in that PNG's **least-significant bits** — pull it
out with `zsteg`.

## Provided

- `hidden.jpg` — a steghide-stego JPEG
- `stegwords.txt` — candidate passphrases

## Task

1. Crack the steghide passphrase on `hidden.jpg` and extract the embedded file.
2. The extracted file is a PNG — scan its LSB planes.
3. Read the flag from the LSB data.

**Flag:** the LSB-hidden text in the extracted PNG (`NCD2026{...}`)
