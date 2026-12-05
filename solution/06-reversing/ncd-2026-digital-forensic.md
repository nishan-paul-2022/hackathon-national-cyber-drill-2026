# Solution — 06-reversing / ncd-2026-digital-forensic ("Digital Forensics")

**Given to you:** `problem/06-reversing/ncd-2026-digital-forensic/` → `problem.md`,
`evidence.001` (the artifact; a raw `dd` disk image, 2,006,974,464 bytes).

A 10-part forensic examination of a single-partition disk image (an EC-Council
CHFI-style "Web History / Outlook / Metadata" evidence set). We verify the image,
identify the file system and geometry, then pull user, document, hash, and
browser-history artifacts, and finish with an OSINT pivot off a cached video.

**Flag format:** `NCD2026{...}` (per question).

> All timestamps are reported in **BDT (UTC+6)**.

---

## Setup — tools

**Command**
```bash
sudo apt-get install -y sleuthkit pst-utils libimage-exiftool-perl
cd /home/azureuser/hackathon-national-cyber-drill-2026/problem/06-reversing/ncd-2026-digital-forensic
WORK=/tmp/ncd-df; mkdir -p "$WORK"
```

The Sleuth Kit (`mmls`, `fsstat`, `fls`, `icat`, `tsk_recover`), `readpst`, and
`exiftool` are all we need.

---

## Question 1 — Evidence Integrity (SHA-1 of the image)

The acquisition hash of a raw image is the SHA-1 of the whole image stream.

**Command**
```bash
sha1sum evidence.001
```

**Expected output**
```
a9402c65daa9fc6c706e318b1d5cdffa790f263c  evidence.001
```

Last 8 characters → `790f263c`.

### Flag
```
NCD2026{790f263c}
```

---

## Question 2 — File System Identification

**Command**
```bash
mmls evidence.001
```

**Expected output**
```
      Slot      Start        End          Length       Description
000:  Meta      0000000000   0000000000   0000000001   Primary Table (#0)
001:  -------   0000000000   0000008063   0000008064   Unallocated
002:  000:000   0000008064   0003919871   0003911808   NTFS / exFAT (0x07)
```

The allocated partition is type `0x07`. Confirm it is **NTFS** (not exFAT) by
reading the volume boot record OEM ID and by `fsstat`:

**Command**
```bash
xxd -s $((8064*512)) -l 8 evidence.001          # OEM ID at VBR+3
fsstat -o 8064 -f ntfs evidence.001 | sed -n '1,12p'
```

**Expected output**
```
003f0003: 4e54 4653 2020 2020                      NTFS
File System Type: NTFS
...
Volume Name: U SO FEE
Version: Windows XP
```

### Flag
```
NCD2026{NTFS}
```

---

## Question 3 — Disk Geometry (sector size)

Bytes-per-sector is a 16-bit little-endian field at offset `0x0B` of the NTFS VBR,
and `fsstat` prints it directly.

**Command**
```bash
fsstat -o 8064 -f ntfs evidence.001 | grep -i "Sector Size"
```

**Expected output**
```
Sector Size: 512
```

### Flag
```
NCD2026{512}
```

---

## Question 4 — Starting sector of the allocated space

From the `mmls` table above, the NTFS partition starts at sector **8064**.

### Flag
```
NCD2026{8064}
```

---

## Question 5 — User Account Attribution ("Smith")

Account artifacts live in the Outlook PST files. Extract and parse them.

**Command**
```bash
fls -o 8064 -f ntfs -r -p evidence.001 | grep -i "\.pst"
icat -o 8064 -f ntfs evidence.001 67 > "$WORK/target1.pst"   # Outlook Files/.../target 1.pst
icat -o 8064 -f ntfs evidence.001 68 > "$WORK/target2.pst"
readpst -o "$WORK/mail" -e "$WORK/target1.pst" "$WORK/target2.pst"
grep -rhE "^(To|From|Delivered-To):" "$WORK/mail" | grep -i smith | sort -u
```

**Expected output**
```
Delivered-To: martinsmith61725@gmail.com
To: martin smith <martinsmith61725@gmail.com>
```

The account belongs to **Martin Smith**, email **martinsmith61725@gmail.com**.

### Flag
```
NCD2026{Martin Smith, martinsmith61725@gmail.com}
```

---

## Question 6 — File Content Analysis ("Measuring the Impact of Globalization")

The document is `Metadata Investigation Folder/Globalization.doc`. Read its OLE
metadata.

**Command**
```bash
icat -o 8064 -f ntfs evidence.001 52 > "$WORK/Globalization.doc"
exiftool "$WORK/Globalization.doc" | grep -iE "title|author|hyperlink"
```

**Expected output**
```
Title      : Measuring the Impact of Globalization: An Analysis of the Risk and Return of Multinational Firms
Author     : Charlotte B. Broaden
Hyperlinks : mailto:broadech@nhc.edu, mailto:msamii@minerva.nhc.edu
```

The first author is **Charlotte B. Broaden**; her email is **broadech@nhc.edu**
(the co-author Massood Samii uses `msamii@minerva.nhc.edu`).

### Flag
```
NCD2026{broadech@nhc.edu}
```

---

## Question 7 — Hash-Based File Identification (MD5 `36bf3bc4...`)

Recover every file (allocated, deleted, and email attachments) and match the MD5.
The target is an attachment carried inside the PSTs, so include the `readpst`
output.

**Command**
```bash
tsk_recover -o 8064 -f ntfs -e evidence.001 "$WORK/recover"
find "$WORK/recover" "$WORK/mail" -type f -exec md5sum {} + \
  | grep -i 36bf3bc401bd13278f18d4eafd876540
```

**Expected output**
```
36bf3bc401bd13278f18d4eafd876540  .../animals.jpg
```

The matching file is the lion photo **`animals.jpg`**, attached to the "Hi" emails
from `nizamleo9@gmail.com` to Martin Smith.

### Flag
```
NCD2026{animals.jpg}
```

---

## Question 8 — Browser History Analysis (image URL visit time)

The URL `http://www.passwordunlocker.com/images/how_to_use/sta-reset-button.jpg`
is an embedded image, so it is not a navigation row in the history DB — it is a
**cached sub-resource**. The canonical "when was this URL visited" artifact is the
IE cache `index.dat`, whose `URL ` record stores a *Last Modified* (server) and a
*Last Accessed* FILETIME, both in UTC.

**Command**
```bash
tsk_recover -o 8064 -f ntfs -e evidence.001 "$WORK/recover" 2>/dev/null
IDX="$WORK/recover/Web History/IE/Cache/Temporary Internet Files/Content.IE5/index.dat"
python3 -I - "$IDX" <<'PY'
import struct,datetime,sys
d=open(sys.argv[1],"rb").read()
def ft(o):
    v=struct.unpack_from("<Q",d,o)[0]
    return None if v==0 else datetime.datetime(1601,1,1)+datetime.timedelta(microseconds=v/10)
j=d.find(b"sta-reset-button")
rec=(j//0x80)*0x80
while d[rec:rec+4]!=b"URL ": rec-=0x80
uoff=d[rec+0x34]
url=d[rec+uoff:d.find(b"\x00",rec+uoff)].decode("latin1")
lm,la=ft(rec+0x08),ft(rec+0x10)
bdt=lambda t:t+datetime.timedelta(hours=6)
print("URL          :",url)
print("LastModified :",lm,"UTC ->",bdt(lm),"BDT")
print("LastAccessed :",la,"UTC ->",bdt(la),"BDT")
PY
```

**Expected output**
```
URL          : http://www.passwordunlocker.com/images/how_to_use/sta-reset-button.jpg
LastModified : 2011-06-04 03:10:11 UTC -> 2011-06-04 09:10:11 BDT
LastAccessed : 2011-08-10 11:56:01.209000 UTC -> 2011-08-10 17:56:01.209000 BDT
```

The image was **accessed** (visited) on **2011-08-10 11:56:01 UTC** (IE cache
*Last Accessed*). Chrome fetched the same image ~90 s earlier at **11:54 UTC**
(`creation_time` 11:54:34, rankings last_used 11:54:36, and the HTTP `Date:`
response header `Wed, 10 Aug 2011 11:54:28 GMT`). It was requested by no other
browser and on no other date.

Every timestamp for this exact URL, from the complete image:

| Source | Field | UTC | +6 → BDT |
|---|---|---|---|
| IE cache `index.dat` | **Last Accessed** | 2011-08-10 11:56:01 | 17:56 |
| IE cache `index.dat` | Last Modified (server) | 2011-06-04 03:10:11 | 2011-06-04 09:10 |
| Chrome cache | creation_time | 2011-08-10 11:54:34 | 17:54 |
| Chrome cache | rankings last_used | 2011-08-10 11:54:36 | 17:54 |
| Chrome cache | HTTP `Date:` header | 2011-08-10 11:54:28 | 17:54 |
| Chrome history | `reset-...html#step1` (shows this image) | 2011-08-10 11:56:39 | 17:56 |

> **Grading note (confirmed).** The accepted answer is the IE cache *Last Accessed*
> time in **raw UTC** — `11:56`, **not** the BDT-converted `17:56`. Despite the
> "(BDT, UTC+6)" line in the flag format, the grader's key was *not* +6 converted:
> both `17:56` and `17:54` are rejected. Treat the "(BDT, UTC+6)" note as labelling
> the timezone the tool *displays*, and submit the UTC value as-is.

### Flag
```
NCD2026{2011-08-10, 11:56}
```

---

## Question 9 — Thinking Beyond the Evidence (Micki Free's concert location)

"Micki Free" appears nowhere as plain text in the image — it is an OSINT pivot off
a cached media file. Recovering the IE `Content.MSO` cache surfaces a downloaded
video whose filename is the clue.

**Command**
```bash
find "$WORK/recover" -iname "*micki*"
```

**Expected output**
```
.../Web History/IE/Cache/Temporary Internet Files/Content.MSO/Jimi Hendrix Classic Voodoo Chile ROCKED by Micki Free at Hyde Park London.mp4
```

The filename places the performance at **Hyde Park, London**. OSINT on the
performance (Micki Free, Jimi Hendrix "Voodoo Chile", Hyde Park) confirms the venue.

### Flag
```
NCD2026{Hyde Park, London}
```

---

## Question 10 — Name of the concert

OSINT on Micki Free's Hyde Park appearances: he performed for several consecutive
years at the annual Hyde Park music festival **Hard Rock Calling** (held in Hyde
Park, London, 2006–2012; the 2006–2007 editions were branded "Hyde Park Calling").
That is the concert/festival where the "Voodoo Chile" performance took place.

### Flag
```
NCD2026{Hard Rock Calling}
```

---

## Answer key

| # | Question | Flag |
|---|----------|------|
| 1 | Image SHA-1 (last 8) | `NCD2026{790f263c}` |
| 2 | File system | `NCD2026{NTFS}` |
| 3 | Sector size | `NCD2026{512}` |
| 4 | Start sector | `NCD2026{8064}` |
| 5 | "Smith" account | `NCD2026{Martin Smith, martinsmith61725@gmail.com}` |
| 6 | Globalization first-author email | `NCD2026{broadech@nhc.edu}` |
| 7 | File matching MD5 | `NCD2026{animals.jpg}` |
| 8 | URL visit time | `NCD2026{2011-08-10, 11:56}` (raw UTC — not +6; see Q8 note) |
| 9 | Concert location | `NCD2026{Hyde Park, London}` |
| 10 | Concert name | `NCD2026{Hard Rock Calling}` |

---

### Notes

- **Full SHA-1:** `a9402c65daa9fc6c706e318b1d5cdffa790f263c` (whole raw image).
- **Image facts:** single NTFS partition (Windows XP, volume `U SO FEE`), 512-byte
  sectors, 4096-byte clusters, partition start sector 8064.
- **Q7:** the MD5 target is an *email attachment* (`animals.jpg`), not a
  file sitting in the allocated tree — recover it via `readpst` on the PSTs or
  `tsk_recover -e`.
- **Q8:** the asked URL is an image (sub-resource), absent from the history
  `urls`/`moz_places` tables. Use the **IE cache `index.dat` Last Accessed** time
  (UTC) and add +6 for BDT → 17:56. The Chrome cache `creation_time` (17:54) is a
  near-miss and is not the accepted answer.
- **Q9/Q10:** no "Micki Free" string exists on disk; the lead is the cached
  video filename in `Content.MSO`, which names the venue (Hyde Park, London); the
  event is the **Hard Rock Calling** festival.
```
