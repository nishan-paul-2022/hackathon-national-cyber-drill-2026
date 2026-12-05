# 07 · Network

> **National Cyber Drill 2026** — Network category (BGD e-GOV CIRT)

---

## About this challenge

> Nexus Dynamics runs an internal staff portal (NexusPortal) on a Windows web
> server next to the Windows domain. Traffic was recorded on two internal
> servers. Use only the packets.

| | |
|:--|:--|
| **Artifact — IIS** | `ncd-2026-problem/07-network/IIS_Traffic_NCD.pcapng` |
| **Artifact — AD** | `ncd-2026-problem/07-network/AD_Traffic_NCD.pcapng` |

## Challenge index

| # | Challenge | Flag format |
|:-:|:--|:--|
| 1 | [A Crowd at the Door](#1--a-crowd-at-the-door) | `NCD2026{32_hex_chars}` |
| 2 | [Challenge 2](#2--challenge-2) | `NCD2026{C:\path\to\file.exe}` |
| 3 | [The Patient Whisper](#3--the-patient-whisper) | `NCD2026{A.B.C.D:port}` |

---

## 1 · A Crowd at the Door

> The operator did not just steal access. The material needed to forge that key
> never appears in the clear on the directory channel, which is encrypted. It
> does, however, sit in plain sight somewhere else in the capture, because the
> operator typed it into their own tooling and that instruction crossed the
> network unprotected. Recover the secret used as the signing key for the forgery.

| | |
|:--|:--|
| **Deliverable** | The NT hash of the account whose key was used to forge tickets. |
| **Flag format** | `NCD2026{32_hex_chars}` |

---

## 2 · Challenge 2

> The intrusion does not stop at the web server. The implant is carried across to
> the most valuable host in the building and planted there through an
> administrative file share, then set to run.

| | |
|:--|:--|
| **Deliverable** | The full path the implant was written to on the domain controller. |
| **Flag format** | `NCD2026{C:\path\to\file.exe}` |

---

## 3 · The Patient Whisper

> Woven through ordinary-looking web requests is a steady, disciplined
> conversation between a compromised host and its handler. Pin down where the
> compromised host was quietly reporting home.

| | |
|:--|:--|
| **Deliverable** | The command-and-control callback endpoint (address and port). |
| **Flag format** | `NCD2026{A.B.C.D:port}` |
