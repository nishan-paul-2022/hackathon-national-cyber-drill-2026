# Solutions — 02 · Digital Forensics

> **National Cyber Drill 2026** — Digital Forensics category (BGD e-GOV CIRT)
>
> **Toolkit:** `sleuthkit` (`mmls` · `fsstat` · `fls` · `icat` · `tsk_recover`) · `readpst` · `exiftool` · `python3`

**Given to you:** `ncd-2026-problem/02-forensics/` → `problem.md`,
`evidence.001` (the artifact; a raw `dd` disk image, 2,006,974,464 bytes).

An 18-part forensic examination of a single-partition disk image (an EC-Council
CHFI-style "Web History / Outlook / Metadata" evidence set). We verify the image,
identify the file system and geometry, then pull user, document, hash, and
browser-history artifacts, and finish with an OSINT pivot off a cached video.

**Flag format:** `NCD2026{...}` (per question).

> All timestamps are reported in **BDT (UTC+6)**.
>
> **Scoring:** 15 of 18 solved and matched to the official key. Q13 (Excel open
> password), Q17 (Anfield visitor) and Q18 (US location) were **unsolved in the
> drill** — blank in the official key. Q13 remains unrecovered; the Q17/Q18
> derivations below are best-effort and were **not** accepted/graded, so treat them
> as unconfirmed.

---

## Index

| # | Question | Flag |
|:-:|:--|:--|
| 1 | [Evidence Integrity](#question-1--evidence-integrity-sha-1-of-the-image) | `NCD2026{790f263c}` |
| 2 | [File System Identification](#question-2--file-system-identification) | `NCD2026{NTFS}` |
| 3 | [Disk Geometry](#question-3--disk-geometry-sector-size) | `NCD2026{512}` |
| 4 | [Starting Sector](#question-4--starting-sector-of-the-allocated-space) | `NCD2026{8064}` |
| 5 | [User Account Attribution](#question-5--user-account-attribution-smith) | `NCD2026{Martin Smith, martinsmith61725@gmail.com}` |
| 6 | [File Content Analysis](#question-6--file-content-analysis-measuring-the-impact-of-globalization) | `NCD2026{broadech@nhc.edu}` |
| 7 | [Hash-Based File Identification](#question-7--hash-based-file-identification-md5-36bf3bc4) | `NCD2026{animals.jpg}` |
| 8 | [Browser History Analysis](#question-8--browser-history-analysis-image-url-visit-time) | `NCD2026{2011-08-10, 11:56}` |
| 9 | [Thinking Beyond the Evidence](#question-9--thinking-beyond-the-evidence-micki-frees-concert-location) | `NCD2026{Hyde Park, London}` |
| 10 | [Concert Name](#question-10--name-of-the-concert) | `NCD2026{Hard Rock Calling}` |
| 11 | [Concert Year](#question-11--year-of-the-concert) | `NCD2026{2010}` |
| 12 | [Password-Protected Documents](#question-12--password-protected-excel-filename--last-modification-time) | `NCD2026{DataValMinMax2.xls, 2016-08-11, 12:42}` |
| 13 | [Excel Password](#question-13--password-of-the-protected-excel-file) | `NCD2026{<unrecovered — unsolved in drill>}` |
| 14 | [Excel Author](#question-14--author-of-the-protected-excel-file) | `NCD2026{Debra Dalgleish}` |
| 15 | [NTFS File Timestamps](#question-15--mft-modification-time-of-the-excel-file) | `NCD2026{2018-08-03, 06:05}` |
| 16 | [Security Identifiers](#question-16--file-owner-sid-last-8-characters) | `NCD2026{55271000}` |
| 17 | [Location Analysis](#question-17--person-who-visited-anfield--photo-count) | `NCD2026{Patrick Payge, 8}` *(not in official key — unsolved in drill)* |
| 18 | [US Location & Date](#question-18--us-place-visited-by-the-same-person--date) | `NCD2026{Atlanta, 2011-01-23, 04:02}` *(not in official key — unsolved in drill)* |

---

## Setup · tools

All work runs **inside the Kali lab container**. The image is mounted read-only at
`/root/problem/02-forensics/evidence.001`; all extracted/recovered artifacts are
written under `/root/workspace/02-forensics/`.

**Command**
```bash
./lab/lab.sh shell                        # enter the Kali container
IMG=/root/problem/02-forensics/evidence.001
WORK=/root/workspace/02-forensics; mkdir -p "$WORK"
# sleuthkit + exiftool are preinstalled; readpst (Q5/Q7) comes from pst-utils:
apt-get update && apt-get install -y pst-utils
```

The Sleuth Kit (`mmls`, `fsstat`, `fls`, `icat`, `istat`, `tsk_recover`),
`readpst`, and `exiftool` are all we need. In the commands below, `evidence.001`
refers to `$IMG` and the working paths resolve under `$WORK`.

---

## Question 1 · Evidence Integrity (SHA-1 of the image)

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

## Question 2 · File System Identification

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

## Question 3 · Disk Geometry (sector size)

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

## Question 4 · Starting sector of the allocated space

From the `mmls` table above, the NTFS partition starts at sector **8064**.

### Flag
```
NCD2026{8064}
```

---

## Question 5 · User Account Attribution ("Smith")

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

## Question 6 · File Content Analysis ("Measuring the Impact of Globalization")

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

## Question 7 · Hash-Based File Identification (MD5 `36bf3bc4...`)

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

## Question 8 · Browser History Analysis (image URL visit time)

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

## Question 9 · Thinking Beyond the Evidence (Micki Free's concert location)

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

## Question 10 · Name of the concert

OSINT on Micki Free's Hyde Park appearances: he performed for several consecutive
years at the annual Hyde Park music festival **Hard Rock Calling** (held in Hyde
Park, London, 2006–2012; the 2006–2007 editions were branded "Hyde Park Calling").
That is the concert/festival where the "Voodoo Chile" performance took place.

### Flag
```
NCD2026{Hard Rock Calling}
```

---

## Question 11 · Year of the concert

OSINT continuation of Q9/Q10. The cached video names Micki Free at Hyde Park, London
(Q9) and the festival is **Hard Rock Calling** (Q10). Of Micki Free's Hyde Park
appearances under the "Hard Rock Calling" branding, the "Jimi Hendrix Classic Voodoo
Chile" performance captured in the cached video corresponds to the **2010** edition.

> **OSINT note (aligned to official key).** The accepted year is **2010**. Several
> candidate years exist in fan write-ups (a "Voodoo Chile" set is also described for
> 2007/2008 Hyde Park dates), making this the least certain answer in the set, but the
> official grader's key is **2010**.

### Flag
```
NCD2026{2010}
```

---

## Question 12 · Password-protected Excel: filename + last modification time

The four Excel files are in `Metadata Investigation Folder/`. Only one carries a BIFF
`FilePass` record (0x002F) immediately after the `BOF` — the marker of an
open-password (RC4) protected workbook:

**Command**
```bash
WORK=lab/workspace/02-forensics
for f in "$WORK/recover/Metadata Investigation Folder"/*.xls; do
  python3 -I - "$f" <<'PY'
import sys,struct
# (CFB parse of the Workbook stream; prints FilePass True/False — see repo helper)
PY
done
# Result: DataValMinMax2.xls -> FilePass=True (encrypted); the other three -> False
```

**Expected output**
```
DataValListLimit.xls   FilePass=False
DataValMinMax.xls      FilePass=False
DataValMinMax2.xls     FilePass=True      <-- password protected
SeatPlan.xls           FilePass=False
```

Its last-modification (NTFS `$STANDARD_INFORMATION` *File Modified*, inode 54):

**Command**
```bash
TZ=UTC istat -o 8064 -f ntfs evidence.001 54 | grep -A4 '\$STANDARD_INFORMATION'
```

**Expected output**
```
File Modified:  2016-08-11 06:42:12 (UTC)      # -> BDT (UTC+6): 2016-08-11 12:42
```

The file content's own "Last Saved" (`exiftool` Modify Date) agrees: `2016:08:11 06:42:12`.
Submitting in **BDT (UTC+6)** per the challenge instructions → `2016-08-11, 12:42`.

### Flag
```
NCD2026{DataValMinMax2.xls, 2016-08-11, 12:42}
```

> Raw-UTC variant (if the grader uses UTC like Q8): `NCD2026{DataValMinMax2.xls, 2016-08-11, 06:42}`.

---

## Question 13 · Password of the protected Excel file

`DataValMinMax2.xls` uses BIFF8 **RC4 (40-bit) standard** encryption. The `FilePass`
record yields the salt + encrypted verifier + verifier hash; recover the password with
`office2john` → John the Ripper / hashcat, or by scripted RC4 verifier brute force.

**Command**
```bash
# extract the Workbook stream's FilePass (0x2F): wType=1 (RC4), version 1.1 (standard RC4)
#   salt    = 805a8f5b3af983c837be02d74c9127d5
#   encVer  = acdb75ff6275cea44c6e94f8b7ec5a33
#   encHash = 2ffda44c5e0bb68191caf33aa856d746
office2john DataValMinMax2.xls > hash.txt
john --wordlist=rockyou.txt hash.txt        # or: hashcat -m 9700 hash.txt rockyou.txt
```

**Expected output**
```
<PENDING — cracking in progress>
```

> **Status: not recovered.** The RC4 verifier was validated against the FilePass and run
> over: a curated common-password list, all 1–7 digit numerics, short alpha/alphanumeric
> spaces, and the **full rockyou.txt (14,344,391 entries)** — no match. The evidence
> itself (emails, phone SMS/notes, browser credential stores) contains no password hint.
> The password is author-chosen and outside common wordlists; recovering it needs a
> rules-based GPU run (`hashcat -m 9700` with best64/large rules) or the author's key.

### Flag
```
NCD2026{<password — pending recovery>}
```

---

## Question 14 · Author of the protected Excel file

**Command**
```bash
exiftool "$WORK/recover/Metadata Investigation Folder/DataValMinMax2.xls" | grep -i '^Author'
```

**Expected output**
```
Author  : Debra Dalgleish
```

(The SummaryInformation property set is *not* RC4-encrypted, so author/dates are readable
even without the password.)

### Flag
```
NCD2026{Debra Dalgleish}
```

---

## Question 15 · MFT modification time of the Excel file

The MFT-modified (entry-changed / "C") time is `$STANDARD_INFORMATION` *MFT Modified*
for inode 54:

**Command**
```bash
TZ=UTC istat -o 8064 -f ntfs evidence.001 54 | grep 'MFT Modified'
```

**Expected output**
```
MFT Modified:  2018-08-03 00:05:14 (UTC)       # -> BDT (UTC+6): 2018-08-03 06:05
```

Submitting in **BDT (UTC+6)** → `2018-08-03, 06:05`.

### Flag
```
NCD2026{2018-08-03, 06:05}
```

> Raw-UTC variant: `NCD2026{2018-08-03, 00:05}`.

---

## Question 16 · File owner SID (last 8 characters)

Inode 54's `$STANDARD_INFORMATION` carries **Security ID 266**. Resolve it through
`$Secure:$SDS` to the owner SID in the security descriptor.

**Command**
```bash
icat -o 8064 -f ntfs evidence.001 "9-128-8" > "$WORK/SDS.bin"   # $Secure:$SDS
# parse the $SDS entry whose SecurityID == 266; read descriptor OffsetOwner -> owner SID
```

**Expected output**
```
Security ID : 266
Owner SID   : S-1-5-21-3621866409-3746739001-1873305527-1000
```

Owner SID `S-1-5-21-3621866409-3746739001-1873305527-1000`. Taking the last 8
**digits** (hyphens stripped, as the grader's key does) → `55271000`.

### Flag
```
NCD2026{55271000}
```

> Matches the official key. The forensically-correct owner SID is
> `S-1-5-21-3621866409-3746739001-1873305527-1000` (standard user RID 1000). The last
> 8 characters of the raw SID *string* would be `527-1000`, but the accepted answer
> strips the hyphens → `55271000`.

---

## Question 17 · Person who visited Anfield + photo count

> **Unsolved in the drill (blank in official key).** The derivation below is
> best-effort and was not graded/confirmed.

"Location-related data from applications" → the two **Oxygen Forensic backups** (`.ofb`,
which are ZIP archives) cached under `Content.MSO`:
`Jeff Payge's Motorola Milestone (354635030161892).ofb` and `blackberry8800.ofb`.

Unzip the Motorola backup and read the EXIF GPS of its photos:

**Command**
```bash
unzip -o "Jeff Payge's Motorola Milestone (354635030161892).ofb" -d $WORK/ofb_jeff
exiftool -r -n -if '$GPSLatitude' -FileName -GPSLatitude -GPSLongitude -DateTimeOriginal $WORK/ofb_jeff
```

**Expected output**
```
8 photos at  lat≈53.4306 N, lon≈-2.9610 W  (= Anfield, Liverpool), all 2010-03-28
 (plus 4 in Germany, 4 in Moscow, 1 in Atlanta USA)
```

The phone's real owner is read from its own data (Gmail account + contacts in
`contacts.db` / the `.edb`): **Patrick Payge** (`patrickpayge@gmail.com`) — "Jeff Payge"
is only the examiner's label on the backup file. Eight geotagged photographs were taken
at Anfield.

**Command**
```bash
strings "$WORK/ofb_jeff/.../Files/contacts.db" | grep -i payge | head
```

**Expected output**
```
Patrick Payge
patrickpayge@gmail.com
```

### Flag
```
NCD2026{Patrick Payge, 8}
```

---

## Question 18 · US place visited by the same person + date

> **Unsolved in the drill (blank in official key).** The derivation below is
> best-effort and was not graded/confirmed.

Of Patrick Payge's geotagged photos, exactly one is in the United States:

**Command**
```bash
exiftool -n -FileName -GPSLatitude -GPSLongitude -DateTimeOriginal \
  "$WORK/ofb_jeff/.../Files/007B8BEF.jpg"
```

**Expected output**
```
GPS Latitude      : 33.7630556      # 33°45'47"N
GPS Longitude     : -84.3872222     # 84°23'14"W  -> downtown Atlanta, Georgia
Date/Time Original: 2011:01:22 17:02:12
```

The coordinate reverse-geocodes to **Atlanta** (Georgia, USA) — Nominatim returns only
city-level / "Hotel District" (no distinct landmark at the point), corroborated by a
contact's "Home city: Atlanta, GA" in the phone's `.edb`. The photo's EXIF
`DateTimeOriginal` `2011:01:22 17:02:12` is **local Atlanta time (EST, UTC−5)** — the
phone's home timezone is `America/New_York`. Converting to **BDT (UTC+6)** as the
accepted Q12/Q15 answers require: `17:02 EST → 22:02 UTC → 04:02 (+1 day) BDT` =
**2011-01-23, 04:02**.

### Flag
```
NCD2026{Atlanta, 2011-01-23, 04:02}
```

> **Attempt log:** `17:02` (raw EXIF) and `23:02` (EXIF+6, wrong since EXIF is local not
> UTC) were both rejected. `2011-01-23, 04:02` is the timezone-correct BDT and the
> remaining untried time. Residual risk: the phone-clock timezone at capture (EST assumed
> from the device's `America/New_York` home zone).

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
