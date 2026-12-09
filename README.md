<div align="center">
  <img src="images/logo-brand.svg" width="120" alt="National Cyber Drill 2026" />
</div>

# National Cyber Drill 2026 — Team `SAYFSEC`

Official workspace and writeup repository for **Team SAYFSEC** competing in the **National Cyber Drill 2026**, organized by the **ICT Division**, **Bangladesh Computer Council (BCC)**, and **BGD e-GOV CIRT**.

---

<div align="center">

### 🏆 Preliminary Round — Standing

**Place `39` of 91 teams** · **Score `5000`** · Organization: **University of Dhaka**

<img src="images/ranking.png" width="820" alt="Team SAYFSEC — Place 39, Score 5000" />

</div>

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

**11 categories** — the icon and name, and in plain words what each one asks of you.

| # | Category | The Mission |
| :---: | :--- | :--- |
| `01` | 📋 **Risk / Audit / GRC** | Audit a server, prove it follows the rules, keep the backups safe. |
| `02` | 🔬 **Digital Forensics** | Dig through disks, logs & memory to recover what was deleted or hidden. |
| `03` | 🌐 **Web** | Break into a vulnerable website the way a real attacker would. |
| `04` | 📡 **Networking** | Read captured traffic to find what crossed the wire. |
| `05` | 🔐 **Cryptography** | Crack the weak encryption and reveal the hidden message. |
| `06` | ⚙️ **Reverse Engineering** | Take a program apart to find the secret inside it. |
| `07` | 💥 **Binary Exploit** | Abuse a buggy program's memory to hijack and control it. |
| `08` | 🕵️ **OSINT** | Track someone down using only the clues they left in public. |
| `09` | 🚨 **Incident Response** | Investigate a hacked machine and rebuild the attack story. |
| `10` | 🧗 **Boot2Root / VAPT** | Find a way in, then climb from user to full root. |
| `11` | 🧩 **Misc / Stego** | Spot the messages hidden inside images, files & archives. |

---

## 4️⃣ Problems

| Set | Contents |
| :--- | :--- |
| 🧪 **[Practice](docs/problem.md)** | Easy/Medium/Hard + write-ups & flags · [`problem/`](problem) · [`solution/`](solution) |
| 🏆 **[NCD 2026](docs/ncd-2026.md)** | Released challenge set & solutions · [`ncd-2026-problem/`](ncd-2026-problem) |
| 📦 **[Artifacts](https://drive.google.com/drive/folders/1NB8trdIUwxOBtgAGfhj7OGwPfxLR85Zd?usp=sharing)** | Large files (images, PCAPs, binaries) on Google Drive |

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
