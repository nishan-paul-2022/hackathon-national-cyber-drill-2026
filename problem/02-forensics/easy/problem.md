# 🧩 Digital Forensics — Easy: "Carved From The Blob"

> 🟢 **Difficulty:** Easy · 🏷️ `file` `binwalk` `foremost` `strings` `carving`

## Scenario

A responder pulled a raw blob off a wiped drive. `file` just calls it `data` —
but something is hidden inside. An image is buried in the random noise, and the
flag is written inside that image.

## Provided

- `evidence.bin` — a raw binary blob

## Task

1. Identify what the blob is (or isn't) and scan it for embedded file signatures.
2. Carve the embedded image out of the blob.
3. Read the flag from the recovered image.

**Flag:** `NCD2026{...}`
