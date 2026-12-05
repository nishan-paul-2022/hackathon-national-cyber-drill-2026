<div align="center">

# 01 · Reverse Engineering

### National Cyber Drill 2026 — BGD e-GOV CIRT

![Category](https://img.shields.io/badge/category-reversing-8957e5)
![Challenges](https://img.shields.io/badge/challenges-8-blue)
![Flag](https://img.shields.io/badge/flag-NCD2026%7B...%7D-brightgreen)

*Peel apart Windows binaries, home-grown ciphers and a broken image-fixer to
recover eight hidden flags.*

</div>

---

## How to use this pack

- All artifacts live directly in this folder — `ncd-2026-problem/01-reversing/`.
- Unzip each archive into your own working area (e.g. `lab/workspace/<challenge>/`);
  do not work on the files in place.
- Most flags follow **`NCD2026{...}`**; two warm-ups use **`DRILL{...}`** — the
  format is noted under every challenge.

## Challenge index

| # | Challenge | Artifact | Flag format |
|:-:|:--|:--|:--|
| 1 | [Custom Encryption Algorithm](#1--custom-encryption-algorithm) | `CustomEncryptionAlgorithm.zip` | `NCD2026{flag}` |
| 2 | [Html Output](#2--html-output) | `Html Output.zip` | `NCD2026{SHA1(...)}` |
| 3 | [Log Analysis](#3--log-analysis) | `access_log.zip` | `NCD2026{SHA1(...)}` |
| 4 | [Scattered Image](#4--scattered-image) | `artifacts.zip` | `NCD2026{flag}` |
| 5 | [Select Certain Words](#5--select-certain-words) | `Certain Words.zip` | `NCD2026{SHA1(...)}` |
| 6 | [Suspicious Artifact](#6--suspicious-artifact) | `Scattered Image.zip` | `NCD2026{flag}` |
| 7 | [Four Breadcrumbs](#7--four-breadcrumbs) | `A0_breadcrumbs` | `DRILL{flag}` |
| 8 | [One-Eyed Mask](#8--one-eyed-mask) | `A0_5_one_eyed_mask` | `DRILL{flag}` |

---

## 1 · Custom Encryption Algorithm

> During a security assessment, your team discovers two files left behind by an
> unknown developer: **`CustomEncryptionAlgorithm.exe`** and **`key.txt`**.

The executable accepts plaintext as input and produces an encrypted hexadecimal
output. The accompanying text file contains **500 hexadecimal strings**, each
believed to be the result of encrypting a different message.

**Objective:** find out how the file can be used.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/CustomEncryptionAlgorithm.zip` |
| **Flag format** | `NCD2026{flag}` |

---

## 2 · Html Output

> The file prompts for an input. The input is converted and written out as an
> HTML file.

**Objective:** identify the **`secret_salt`**, the **`solution_hash`** and the
**`solution_sentence`**.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/Html Output.zip` |
| **Flag format** | `NCD2026{SHA1(secret_salt + solution_hash + transformed_solution_sentence)}` |

---

## 3 · Log Analysis

> We used to analyse our log file to find malicious requests. The log analyser
> was created long ago — and recently we noticed some **strange behaviour** from
> it. The analyser and `access.log` are provided.

**Objective:** identify the **secret salt** and the **malicious request** from
the provided log analyser.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/access_log.zip` |
| **Flag format** | `NCD2026{SHA1(secret_salt + malicious_request)}` |

---

## 4 · Scattered Image

> Someone scrambled an image file (**`scrambled.jpg`**). There is an executable
> (**`Scattered Image.exe`**) that can fix it — but it is **not running
> properly**. Can you un-scramble the image?

**Objective:** reverse-engineer the executable and work out how it un-scrambles
the image. The flag is written inside the recovered image.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/artifacts.zip` |
| **Flag format** | `NCD2026{flag}` |

---

## 5 · Select Certain Words

> Select certain words from a list. The executable prompts for a file location
> and uses specific words from the provided file to construct a sentence.

**Objective:** analyse the executable, identify the words it selects, determine
their correct order and reconstruct the original sentence.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/Certain Words.zip` |
| **Flag format** | `NCD2026{SHA1(line numbers in correct sequence of the sentence + the sentence)}` |
| **Example** | `NCD2026{SHA1(1999,500,325+So many books)}` |

---

## 6 · Suspicious Artifact

> A suspicious artifact was identified during an investigation. Initial
> examination suggests it contains **more than just executable instructions**.

**Objective:** investigate the executable and reconstruct the file.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/Scattered Image.zip` |
| **Flag format** | `NCD2026{flag}` |

---

## 7 · Four Breadcrumbs

> An old terminal has been recovered from an abandoned server room. Its creator
> apparently didn't trust passwords, encryption or even common sense. Somewhere
> inside its executable are **three pieces of a message**. Each piece has a
> number, but the numbers tell you *where the pieces belong* — not the order in
> which they were stored. The terminal insists that the complete message is the
> only thing that can wake it up.

**Objective:** find the three breadcrumbs and put them in the right order.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/A0_breadcrumbs` |
| **Flag format** | `DRILL{flag}` |

---

## 8 · One-Eyed Mask

> A message was found inside a machine that never learned to keep secrets
> properly. Someone covered every character with the **same invisible mask**.
> The mask never changes — it doesn't rotate, evolve or remember anything. But
> the machine's creator made one mistake: the message begins with a **familiar
> signature**.

**Objective:** recover the mask, remove it from every byte, and reveal what the
machine was hiding. *One mask. Thirty-two bytes. One secret.*

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/01-reversing/A0_5_one_eyed_mask` |
| **Flag format** | `DRILL{flag}` |
