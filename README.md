# 🛡️ National Cyber Drill 2026 — Team SAYFSEC

Official workspace and writeup repository for **Team SAYFSEC** competing in the **National Cyber Drill 2026**, organized by the **ICT Division**, **Bangladesh Computer Council (BCC)**, and **BGD e-GOV CIRT**.

---

## 📅 Event Schedule

| Round | Date |
| :--- | :--- |
| **Preliminary Round** | 05 December 2026 |
| **Final Round** | 19 December 2026 |

---

## 👥 Team Members — SAYFSEC

| Name | Email |
| :--- | :--- |
| **Jahid Hasan Sojib** | [jsajeeb12@gmail.com](mailto:jsajeeb12@gmail.com) |
| **Ovishek Pal** | [palovishek@gmail.com](mailto:palovishek@gmail.com) |
| **Nishan Paul** | [engineerfortoday@gmail.com](mailto:engineerfortoday@gmail.com) |
| **Sanjana Islam** | [sanjanaislam0307@gmail.com](mailto:sanjanaislam0307@gmail.com) |

---

## 🎯 Challenge Categories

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

## 🧰 Tools

| # | Tool | Category | Purpose |
| :---: | :--- | :--- | :--- |
| **1** | **The Sleuth Kit** | Digital Forensics | Command-line file system and disk image analysis |
| **2** | **Volatility 3 Framework** | Digital Forensics | Memory dump analysis and volatile artifact extraction |
| **3** | **Binwalk** | Digital Forensics / Misc. | Firmware analysis and embedded file extraction |
| **4** | **Foremost** | Digital Forensics | Header/footer-based file carving and recovery |
| **5** | **Zed Attack Proxy (ZAP)** | Web | Web application intercepting proxy and vulnerability scanning |
| **6** | **Fuzz Faster U Fool (ffuf)** | Web | Fast web fuzzing for directories, endpoints, and parameters |
| **7** | **sqlmap** | Web | Automated SQL injection detection and exploitation |
| **8** | **Gobuster** | Web | Directory, DNS, and vhost brute-force discovery |
| **9** | **TShark** | Networking | Terminal-based packet capture and protocol analysis |
| **10** | **CyberChef** | Cryptography / Misc. | Encoding, decoding, encryption, and data transformation |
| **11** | **John the Ripper** | Cryptography | Password hash cracking and auditing |
| **12** | **hashcat** | Cryptography | High-speed CPU/GPU password hash recovery |
| **13** | **fcrackzip** | Cryptography | Password cracking for ZIP archives |
| **14** | **pdfcrack** | Cryptography | Password recovery for PDF documents |
| **15** | **GnuPG (gpg)** | Cryptography | Encryption, decryption, and signature verification |
| **16** | **PyCryptodome** | Cryptography | Python cryptographic library for cipher implementation and attacks |
| **17** | **SymPy** | Cryptography | Symbolic mathematics for number theory and cryptanalysis |
| **18** | **Ghidra** | Reverse Engineering | Software reverse engineering, disassembly, and decompilation (headless) |
| **19** | **radare2** | Reverse Engineering | Command-line disassembler, debugger, and binary analysis |
| **20** | **GNU Debugger (GDB)** | Reverse Engineering / Binary Exploit | Runtime debugging and binary state inspection |
| **21** | **pwndbg** | Binary Exploit | GDB plugin tailored for exploit development and heap/stack inspection |
| **22** | **pwntools** | Binary Exploit | CTF framework and exploit development library in Python |
| **23** | **socat** | Binary Exploit / Networking | Bidirectional relays, reverse shells, and remote exploit interaction |
| **24** | **ExifTool** | OSINT / Misc. | Metadata reading, writing, and inspection across media and documents |
| **25** | **Sherlock** | OSINT | Username hunting across social networks and public platforms |
| **26** | **Chainsaw** | Incident Response | Rapid hunting and analysis of Windows event logs (EVTX) |
| **27** | **jq** | Incident Response | Command-line JSON parsing, filtering, and log transformation |
| **28** | **GNU grep** | Incident Response | Fast pattern and regex searching across logs and files |
| **29** | **Network Mapper (Nmap)** | Boot 2 Root / VAPT | Network discovery, port scanning, and service enumeration |
| **30** | **Metasploit Framework** | Boot 2 Root / VAPT | Penetration testing framework for exploit execution and post-exploitation |
| **31** | **Hydra** | Boot 2 Root / VAPT | Fast online brute-force against network login services |
| **32** | **Linux Privilege Escalation Awesome Script (LinPEAS)** | Boot 2 Root / VAPT | Automated Linux local privilege escalation enumeration |
| **33** | **SecLists** | Web / Boot 2 Root / VAPT | Collection of wordlists for fuzzing, discovery, and password cracking |
| **34** | **Steghide** | Misc. (Steganography) | Embedding and extracting hidden data in image and audio files |
| **35** | **zsteg** | Misc. (Steganography) | LSB steganography and hidden data detection in PNG/BMP images |
| **36** | **7-Zip (7z)** | Misc. | Archive extraction and inspection across many formats |

---

## 🐳 Lab Environment

CLI-first Kali toolbox in Docker — 36 tools in one image, host stays clean.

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

### 📂 Working with files

Host `lab/workspace/` ↔ container `/root/workspace`.

```bash
cp evidence.E01 mem.raw capture.pcap lab/workspace/   # host: stage files
./lab/lab.sh shell && cd ~/workspace                  # enter + go to them
mmls evidence.E01                                     # disk image
vol -f mem.raw windows.pslist                         # memory dump
tshark -r capture.pcap                                # pcap
binwalk -e firmware.bin                               # carve
steghide extract -sf image.jpg                        # stego
```

### 🐍 Python

```bash
uv pip install --system <pkg>
uv venv env --system-site-packages        # inherits pwntools, pycryptodome…
```

### 🧪 CyberChef

```bash
ssh -L 8000:127.0.0.1:8000 azureuser@<vm-ip>    # → http://localhost:8000
```

---

## 🔗 Resources

**📝 Writeups**

- [National Cyber Drill 2020 — Forensic Challenges (rayhan0x01)](https://rayhan0x01.github.io/ctf/2020/12/15/national-cyberdrill-2020-forensic-challenges.html)
- [National Cyber Drill 2021 — Reverse Engineering (robinx0)](https://robinx0.github.io/blogs/ctf-writeups/national-cyberdrill-2021-reverse/)

**🧩 Practice Platforms**

- [CyberTalents](https://cybertalents.com/dashboard)
- [TryHackMe](https://tryhackme.com/dashboard)
- [Hack The Box](https://profile.hackthebox.com/dashboard)
- [DeepHat AI](https://app.deephat.ai/)
