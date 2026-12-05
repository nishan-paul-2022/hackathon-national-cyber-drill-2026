# 🧩 Digital Forensics — Ad-hoc: "The Autopsy Replay" (NCD 2020)

> 🟠 **Difficulty:** Medium · 🏷️ `ewf-tools` `sleuthkit` `fls` `icat` `strings` `diff` `steghide` `E01`
>
> 🥈 A lab-compatible reproduction of the **Forensic** category from **National
> Cyber Drill 2020** (BGD e-GOV CIRT). Original writeup: Rayhan0x01. The 2020
> drill was solved in Autopsy on Windows — here the same evidence techniques
> (filesystem browsing, keyword/email analysis, `strings`+`diff`, steghide) are
> reproduced on our **CLI Kali** lab against a single EnCase image.

## Scenario

A suspect workstation disk was seized and acquired into an **EnCase (E01)**
evidence file, `suspect.E01`. Investigators need you to walk the filesystem,
read the suspect's mail, and follow the trail to a hidden vault — the flag is
steganographically hidden in one of the pictures, and its passphrase is buried
in the evidence itself.

## Provided

- `suspect.E01` — EnCase/EWF forensic image of the suspect disk

## Task

1. Read the acquisition metadata (`ewfinfo`) and export the image to raw
   (`ewfexport`).
2. Browse the filesystem with The Sleuth Kit (`fls -r`, `icat`).
3. Read the suspect's email — note the sender and the hint about the **vault
   passphrase**.
4. The passphrase is the **difference** between `mountain1.bmp` and
   `mountain2.bmp` — recover it with `strings` + `diff`.
5. Carve out `museum.bmp` and `steghide extract` the hidden file with that
   passphrase. The flag is inside.

*(Bonus, faithful to the original: a keyword search for
`robin.keir@foundstone.com` names a file; the Yahoo Messenger profile folder
leaks the suspect's username.)*

**Flag:** the text hidden in `museum.bmp` (`NCD2026{...}`)
