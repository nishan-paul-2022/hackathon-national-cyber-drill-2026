# 🛡️ National Cyber Drill 2026 — Team `SAYFSEC`

Official workspace and writeup repository for **Team SAYFSEC** competing in the **National Cyber Drill 2026**, organized by the **ICT Division**, **Bangladesh Computer Council (BCC)**, and **BGD e-GOV CIRT**.

---

## 1️⃣ Event Schedule

| Round | Date |
| :--- | :--- |
| **Preliminary Round** | 05 December 2026 |
| **Final Round** | 19 December 2026 |

---

## 2️⃣ Team Members

| Name | Email |
| :--- | :--- |
| **Jahid Hasan Sojib** | [jsajeeb12@gmail.com](mailto:jsajeeb12@gmail.com) |
| **Ovishek Pal** | [palovishek@gmail.com](mailto:palovishek@gmail.com) |
| **Nishan Paul** | [engineerfortoday@gmail.com](mailto:engineerfortoday@gmail.com) |
| **Sanjana Islam** | [sanjanaislam0307@gmail.com](mailto:sanjanaislam0307@gmail.com) |

---

## 3️⃣ Challenge Categories

The drill covers the following **11** categories:

| # | Category | Focus Areas |
| :---: | :--- | :--- |
| **1** | 📋 **Risk, Audit, GRC, Backup** | Governance, Risk & Compliance, security auditing, policy & backup assessment |
| **2** | 🔬 **Digital Forensics** | Disk, memory, file carving, artifact & log forensics |
| **3** | 🌐 **Web** | Web application vulnerabilities, OWASP Top 10, API & authentication exploitation |
| **4** | 📡 **Networking** | PCAP analysis, protocol inspection, traffic reconstruction & network defense |
| **5** | 🔐 **Cryptography** | Classical/modern ciphers, hashing, RSA/AES weaknesses & cryptanalysis |
| **6** | ⚙️ **Reverse Engineering** | Binary analysis, decompilation, obfuscation & control-flow inspection |
| **7** | 💥 **Binary Exploit** | Memory corruption, buffer overflows, ROP & binary exploitation (Pwn) |
| **8** | 🕵️ **OSINT** | Open-Source Intelligence, geolocation, footprinting & public data correlation |
| **9** | 🚨 **Incident Response** | Threat detection, triage, containment, eradication & timeline reconstruction |
| **10** | 🧗 **Boot 2 Root / VAPT** | Vulnerability Assessment & Penetration Testing, enumeration & privilege escalation |
| **11** | 🧩 **Misc. (Steganography)** | Steganography, hidden payloads, metadata extraction & miscellaneous puzzles |

---

## 4️⃣ Problems

One challenge set per category — here's what each one asks you to do, in plain words:

| # | Category | What you have to do |
| :---: | :--- | :--- |
| **1** | 📋 **Risk, Audit, GRC, Backup** | Audit a server, prove it follows the rules, and keep the backups safe. |
| **2** | 🔬 **Digital Forensics** | Dig through disks, logs, and memory to recover what was deleted or hidden. |
| **3** | 🌐 **Web** | Break into a vulnerable website the way a real attacker would. |
| **4** | 📡 **Networking** | Read captured traffic to find out what was sent across the wire. |
| **5** | 🔐 **Cryptography** | Crack the weak encryption and reveal the hidden message. |
| **6** | ⚙️ **Reverse Engineering** | Take a program apart to find the secret it's hiding inside. |
| **7** | 💥 **Binary Exploit** | Abuse a buggy program's memory to hijack and control it. |
| **8** | 🕵️ **OSINT** | Track someone down using only the clues they left in public. |
| **9** | 🚨 **Incident Response** | Investigate a hacked machine and rebuild the story of the attack. |
| **10** | 🧗 **Boot 2 Root / VAPT** | Find a way in, then climb from a normal user up to full root. |
| **11** | 🧩 **Misc. (Steganography)** | Spot the messages hidden inside images, files, and archives. |

**Problem sets:**

- 🧪 [Practice Problem & Solution Set](docs/problem.md) — Easy/Medium/Hard tiers per category, with write-ups and flags, under [`problem/`](problem) & [`solution/`](solution)
- 🏆 [NCD 2026 — Problems & Solutions](docs/ncd-2026.md) — the released challenge set, under [`ncd-2026-problem/`](ncd-2026-problem)

**📦 Artifacts:** large challenge files (disk images, packet captures, binaries, archives) are hosted on Google Drive — **[download here](https://drive.google.com/drive/folders/1NB8trdIUwxOBtgAGfhj7OGwPfxLR85Zd?usp=sharing)**.

---

## 5️⃣ Tools

The full per-category toolkit staged in the lab lives in **[docs/tools.md](docs/tools.md)** — 96 tools across all 11 categories, each with its purpose.

---

## 6️⃣ Lab Environment

CLI-first Kali toolbox in Docker — 96 tools in one image, host stays clean.

### 🎮 Control (from repo root)

| Command | Action |
| :--- | :--- |
| `./lab/lab.sh build` | Build image + pull CyberChef (one-time) |
| `./lab/lab.sh up` | Start |
| `./lab/lab.sh shell` | Enter the box |
| `./lab/lab.sh tools` | Verify tools |
| `./lab/lab.sh status` | Running containers |
| `./lab/lab.sh stop` | Stop |
| `./lab/lab.sh scrap` | Remove image + containers, keep files |
| `./lab/lab.sh nuke` | Remove everything |

## 7️⃣ Resources

**📝 Writeups**

- [National Cyber Drill 2020 — Forensic Challenges (rayhan0x01)](https://rayhan0x01.github.io/ctf/2020/12/15/national-cyberdrill-2020-forensic-challenges.html)
- [National Cyber Drill 2021 — Reverse Engineering (robinx0)](https://robinx0.github.io/blogs/ctf-writeups/national-cyberdrill-2021-reverse/)

**🧩 Practice Platforms**

- [CyberTalents](https://cybertalents.com/dashboard)
- [TryHackMe](https://tryhackme.com/dashboard)
- [Hack The Box](https://profile.hackthebox.com/dashboard)
- [DeepHat AI](https://app.deephat.ai/)
