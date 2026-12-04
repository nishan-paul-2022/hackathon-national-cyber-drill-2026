# 🛡️ National Cyber Drill 2020: Forensic Challenges Writeup

> ✍️ **Author:** Rayhan0x01 (*Rayhan0x01's Blog*)   
> 📅 **Date:** 15 December 2020   
> 🏷️ `ctf` `cyberdrill` `autopsy` `forensic` `steghide` `write-up`

---

## 📖 Overview

Two days ago, I collaborated with a few students like myself from **“The infinity bytes”**, participated in the first **National Cyber Drill 2020** organized by the Bangladesh Government's e-Government Computer Incident Response Team (**BGD e-GOV CIRT**), and secured 🥈 **2nd place against 234 teams**.

The contest had teams of cybersecurity personnel from financial and non-financial institutions, regulatory bodies, corporations, law enforcement, universities and IT organizations of Bangladesh. The challenges were mostly **blue team** oriented, which is not really my forte as I like red team challenges more.

This writeup covers the **Forensic** section, where I used **Autopsy** for the first time to find flags scattered inside an EnCase image file.

## 🧰 Setup

> 💡 The Linux version of Autopsy has fewer features than the Windows version.

1. Install the latest Autopsy for **Windows**
2. Create a new case
3. Add `hdd1.e01` as the data source

## 🗂️ Challenge Index

| # | Challenge | 🎯 Points | 🛠️ Technique |
|:-:|---|:-:|---|
| 1 | 💎 [Find the Hidden Treasury](#c1) | 50 | Keyword search |
| 2 | 🚫 [Contraband is Illegal](#c2) | 50 | Email analysis |
| 3 | 🔎 [Evidence is the Final Conclusion… Right?](#c3) | 100 | Keyword search |
| 4 | ⏻ [Shutdown is the Best Policy to Ensure Security](#c4) | 100 | User account artifacts |
| 5 | 🆔 [SID is a Unique Value… What Do You Think?](#c5) | 100 | User account artifacts |
| 6 | 🔐 [Security is the First Priority](#c6) | 100 | File system browsing |
| 7 | 🍳 [Have You Taken Your Breakfast?](#c7) | 100 | File system browsing |
| 8 | 🏔️ [Hiding Information is Important for Security](#c8) | 100 | `strings` + `diff` |
| 9 | 🏛️ [Hidden Museum](#c9) | 100 | Steganography |
| 10 | 🎤 [Let's Watch the TED Talk](#c10) | 150 | Video analysis |

**Total solved:** 10 challenges · **950 points**

---

<a id="c1"></a>

## 💎 Challenge 1: Find the Hidden Treasury

**🎯 Points:** `50`

> 📝 **Task:** Find the file with Japanese text and mention the Modified time of this file from the file.

### 🪜 Approach

1. Open **Keyword Search**
2. Search for `japanese`
3. Open the target file, `Japanese text.doc`, and read its metadata

### 🖼️ Screenshot

![Find the Hidden Treasury](../images/01-japanese-file.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Modified time:**

```text
2006-07-09 12:46:44 PDT
```

</details>

---

<a id="c2"></a>

## 🚫 Challenge 2: Contraband is Illegal

**🎯 Points:** `50`

> 📝 **Task:** What is the name of the person who was trying to sell something illegal to user WES?

### 🪜 Approach

1. WES's full name is **Wes Mantooth**
2. Open the **E-Mail Messages** section
3. Find the email where the sender is trying to sell him something

### 🖼️ Screenshot

![Contraband is Illegal](../images/02-email-john-washer.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Sender's name:**

```text
John Washer
```

</details>

---

<a id="c3"></a>

## 🔎 Challenge 3: Evidence is the Final Conclusion… Right?

**🎯 Points:** `100`

> 📝 **Task:** What is the evidence file name which contains info of email address `robin.keir@foundstone.com`?

### 🪜 Approach

1. Run a **Keyword Search** for the email address
2. It leads to a binary file

### 🖼️ Screenshot

![Evidence is the Final Conclusion… Right?](../images/03-keyword-trout.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**File name:**

```text
trout.exe
```

</details>

---

<a id="c4"></a>

## ⏻ Challenge 4: Shutdown is the Best Policy to Ensure Security

**🎯 Points:** `100`

> 📝 **Task:** Mention the OS last shutdown time by the user WES.

### 🪜 Approach

1. Open **Operating System User Account**
2. Read the **Date Accessed** field for Wes Mantooth
3. Submit the date in `DD-MON-YY` format

### 🖼️ Screenshot

![Shutdown is the Best Policy to Ensure Security](../images/04-user-accounts-accessed.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Date (screenshot shows `2008-02-12 11:12:08 PST`):**

```text
12-FEB-08
```

</details>

---

<a id="c5"></a>

## 🆔 Challenge 5: SID is a Unique Value… What Do You Think?

**🎯 Points:** `100`

> 📝 **Task:** What is the SID of the Windows user Dracula in this system?

### 🪜 Approach

1. Open **Operating System User Account**
2. Read the **User ID** field for `Dracula`

### 🖼️ Screenshot

![SID is a Unique Value… What Do You Think?](../images/05-dracula-sid.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**SID:**

```text
S-1-5-21-3166329-3263506726-1320359247-1002
```

</details>

---

<a id="c6"></a>

## 🔐 Challenge 6: Security is the First Priority

**🎯 Points:** `100`

> 📝 **Task:** What is the user name used in the Yahoo application on this system by user WES?

### 🪜 Approach

1. Browse to `\img_hdd1.E01\Program Files\Yahoo!\Messenger\Profiles\`
2. Note the profile folder name

### 🖼️ Screenshot

![Security is the First Priority](../images/06-yahoo-profile.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Username:**

```text
incisorman420
```

</details>

---

<a id="c7"></a>

## 🍳 Challenge 7: Have You Taken Your Breakfast?

**🎯 Points:** `100`

> 📝 **Task:** Is there any mention of any breakfast item in this evidence? Mention the file name from the following.

### 🪜 Approach

1. Open Wes Mantooth's **Music** directory
2. Play `pf3.wav`, a line from *Pulp Fiction* that mentions breakfast

### 🖼️ Screenshot

![Have You Taken Your Breakfast?](../images/07-wes-music.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Audio file name:**

```text
pf3.wav
```

</details>

---

<a id="c8"></a>

## 🏔️ Challenge 8: Hiding Information is Important for Security

**🎯 Points:** `100`

> 📝 **Task:** Find the difference between these mountain1 and mountain2 images.

### 🪜 Approach

1. Two near-identical bitmaps are given: `mountain1.bmp` and `mountain2.bmp`
2. Visually, the difference is just a red dot
3. Extract the strings from both and compare them with `diff`, which shows a few differing characters
4. Try candidates until one is accepted

### 💻 Commands

```bash
strings mountain1.bmp > 1.txt
strings mountain2.bmp > 2.txt
diff 1.txt 2.txt
```

### 🖼️ Screenshot

![Hiding Information is Important for Security](../images/08-strings-diff.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Flag:**

```text
eyes
```

</details>

---

<a id="c9"></a>

## 🏛️ Challenge 9: Hidden Museum

**🎯 Points:** `100`

> 📝 **Task:** Please extract hidden text from this image. The passphrase is the previous *simple forensic 001* flag.

### 🪜 Approach

1. *Simple forensic 001* was a nested ZIP with the flag `ACNESTICS` written inside an image
2. This challenge gives a new image of a museum
3. Use `ACNESTICS` as the `steghide` passphrase
4. Extract and read the embedded `cosine.txt`

### 💻 Commands

```bash
steghide --info museum.jpg
steghide extract -sf museum.jpg
cat cosine.txt
```

### 🖼️ Screenshot

![Hidden Museum](../images/09-steghide-museum.png)

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Flag:**

```text
CYBERDRILL{Cosine is an angle of 0}
```

</details>

---

<a id="c10"></a>

## 🎤 Challenge 10: Let's Watch the TED Talk

**🎯 Points:** `150`

> 📝 **Task:** Find the flag from the attached file.

### 🪜 Approach

1. The file is an MP4 of Bill Gates' TED Talk, *The next outbreak? We're not ready*
2. The flag is scattered in pieces throughout the video
3. Combine the pieces

<details>
<summary>🚩 <b>Reveal answer</b></summary>

**Flag:**

```text
{Even Though We Consider The Distance,We Are Still Connected}
```

</details>

---

## 🏁 Conclusion

There were two other Autopsy-related challenges that we **didn't solve**. Overall, this drill was a good experience: we got to enjoy blue team operations, and other challenges like incident handling and networking were also fun to solve.

🙏 Thanks to **BGD e-GOV CIRT** for organizing a great event where we could compete against teams from all sorts of institutions in Bangladesh!
