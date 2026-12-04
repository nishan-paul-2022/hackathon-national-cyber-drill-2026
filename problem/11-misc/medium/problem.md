# 🎭 Misc / Stego — Medium: "Cracked Open"

> 🟠 **Difficulty:** Medium · 🏷️ `fcrackzip` `pdfcrack` `qpdf` `pdftotext` `zip` `wordlist`

## Scenario

A password-protected ZIP was recovered, along with a short candidate wordlist.
Crack the ZIP open and you'll find a **password-protected PDF** inside — crack
that too. The flag is written on the page of the PDF. Both passwords are weak
and sitting in the wordlist.

## Provided

- `secret.zip` — a password-protected archive containing `secret.pdf`
- `wordlist.txt` — candidate passwords (for both the ZIP and the PDF)

## Task

1. Dictionary-crack the ZIP password (`fcrackzip`) and extract `secret.pdf`.
2. Dictionary-crack the PDF's user password (`pdfcrack`).
3. Open the PDF with the recovered password and read the flag (`pdftotext`).

**Flag:** the text on the PDF page (`NCD2026{...}`)
