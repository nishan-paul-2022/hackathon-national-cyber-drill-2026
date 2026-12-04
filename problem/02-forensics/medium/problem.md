# 🧩 Digital Forensics — Medium: "Deleted But Not Gone"

> 🟠 **Difficulty:** Medium · 🏷️ `ewf-tools` `sleuthkit` `testdisk` `dc3dd` `bulk_extractor` `E01` `undelete`

## Scenario

A suspect workstation disk was seized and acquired into an **EnCase (E01)**
evidence file. The analyst believes a sensitive file was deleted right before
seizure, and that the attacker left contact/drop-site indicators behind.

Your job: open the forensic image, verify its integrity, map the partition,
recover the deleted file, and pull the attacker's indicators of compromise.

## Provided

- `evidence.E01` — EnCase/EWF forensic image of the suspect disk

## Task

1. Read the acquisition metadata and record the stored hash.
2. Export the E01 back to a raw image and **verify** its hash matches.
3. Map the partition table and find the Linux partition's offset.
4. Recover the **deleted** file — the flag is inside it.
5. (Bonus) Extract the attacker's email + drop-site URL left on disk.

**Flag:** the contents of the recovered deleted file (`NCD2026{...}`)
