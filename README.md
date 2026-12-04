# National Cyber Drill 2026 — Team SAYFSEC

Official workspace and writeup repository for **Team SAYFSEC** competing in the **National Cyber Drill 2026**, organized by the **ICT Division**, **Bangladesh Computer Council (BCC)**, and **BGD e-GOV CIRT**.

---

## Event Schedule

| Round | Date |
| :--- | :--- |
| **Preliminary Round** | 05 December 2026 |
| **Final Round** | 19 December 2026 |

---

## Team Members — SAYFSEC

| Name | Email |
| :--- | :--- |
| **Jahid Hasan Sojib** | [jsajeeb12@gmail.com](mailto:jsajeeb12@gmail.com) |
| **Ovishek Pal** | [palovishek@gmail.com](mailto:palovishek@gmail.com) |
| **Nishan Paul** | [engineerfortoday@gmail.com](mailto:engineerfortoday@gmail.com) |
| **Sanjana Islam** | [sanjanaislam0307@gmail.com](mailto:sanjanaislam0307@gmail.com) |

---

## Challenge Categories

The drill covers the following **11** categories:

| # | Category | Focus Areas |
| :---: | :--- | :--- |
| **1** | **Risk, Audit, GRC, Backup** | Governance, Risk & Compliance, security auditing, policy & backup assessment |
| **2** | **Digital Forensics** | Disk, memory, file carving, artifact & log forensics |
| **3** | **Web** | Web application vulnerabilities, OWASP Top 10, API & authentication exploitation |
| **4** | **Networking** | PCAP analysis, protocol inspection, traffic reconstruction & network defense |
| **5** | **Cryptography** | Classical/modern ciphers, hashing, RSA/AES weaknesses & cryptanalysis |
| **6** | **Reverse Engineering** | Binary analysis, decompilation, obfuscation & control-flow inspection |
| **7** | **Binary Exploit** | Memory corruption, buffer overflows, ROP & binary exploitation (Pwn) |
| **8** | **OSINT** | Open-Source Intelligence, geolocation, footprinting & public data correlation |
| **9** | **Incident Response** | Threat detection, triage, containment, eradication & timeline reconstruction |
| **10** | **Boot 2 Root / VAPT** | Vulnerability Assessment & Penetration Testing, enumeration & privilege escalation |
| **11** | **Misc. (Steganography)** | Steganography, hidden payloads, metadata extraction & miscellaneous puzzles |

---

## Tools

| # | Tool | Category | Purpose |
| :---: | :--- | :--- | :--- |
| **1** | **Autopsy Digital Forensics Platform** | Digital Forensics | GUI-based disk image and digital forensics investigation |
| **2** | **The Sleuth Kit** | Digital Forensics | Command-line file system and disk image analysis |
| **3** | **Volatility 3 Framework** | Digital Forensics | Memory dump analysis and volatile artifact extraction |
| **4** | **Binwalk** | Digital Forensics / Misc. | Firmware analysis and embedded file extraction |
| **5** | **Foremost** | Digital Forensics | Header/footer-based file carving and recovery |
| **6** | **Zed Attack Proxy (ZAP)** | Web | Web application intercepting proxy and vulnerability scanning |
| **7** | **Fuzz Faster U Fool (ffuf)** | Web | Fast web fuzzing for directories, endpoints, and parameters |
| **8** | **sqlmap** | Web | Automated SQL injection detection and exploitation |
| **9** | **Wireshark** | Networking | Interactive network packet capture and protocol analysis |
| **10** | **TShark** | Networking | Terminal-based packet capture and filtering |
| **11** | **CyberChef** | Cryptography / Misc. | Encoding, decoding, encryption, and data transformation |
| **12** | **John the Ripper** | Cryptography | Password hash cracking and auditing |
| **13** | **PyCryptodome** | Cryptography | Python cryptographic library for cipher implementation and attacks |
| **14** | **SymPy** | Cryptography | Symbolic mathematics for number theory and cryptanalysis |
| **15** | **Ghidra** | Reverse Engineering | Software reverse engineering, disassembly, and decompilation |
| **16** | **GNU Debugger (GDB)** | Reverse Engineering / Binary Exploit | Runtime debugging and binary state inspection |
| **17** | **pwndbg** | Binary Exploit | GDB plugin tailored for exploit development and heap/stack inspection |
| **18** | **pwntools** | Binary Exploit | CTF framework and exploit development library in Python |
| **19** | **ExifTool** | OSINT / Misc. | Metadata reading, writing, and inspection across media and documents |
| **20** | **Sherlock** | OSINT | Username hunting across social networks and public platforms |
| **21** | **Chainsaw** | Incident Response | Rapid hunting and analysis of Windows event logs (EVTX) |
| **22** | **jq** | Incident Response | Command-line JSON parsing, filtering, and log transformation |
| **23** | **GNU grep** | Incident Response | Fast pattern and regex searching across logs and files |
| **24** | **Network Mapper (Nmap)** | Boot 2 Root / VAPT | Network discovery, port scanning, and service enumeration |
| **25** | **Metasploit Framework** | Boot 2 Root / VAPT | Penetration testing framework for exploit execution and post-exploitation |
| **26** | **Linux Privilege Escalation Awesome Script (LinPEAS)** | Boot 2 Root / VAPT | Automated Linux local privilege escalation enumeration |
| **27** | **Steghide** | Misc. (Steganography) | Embedding and extracting hidden data in image and audio files |
| **28** | **zsteg** | Misc. (Steganography) | LSB steganography and hidden data detection in PNG/BMP images |
| **29** | **SecLists** | Web / Boot 2 Root / VAPT | Collection of wordlists for fuzzing, discovery, and password cracking |

---

## Lab Environment

A self-contained, **CLI-first Kali toolbox** in Docker. All 29 tools live inside one
image — the host VM stays clean, so the whole lab can be scrapped or rebuilt anytime.

### Quick Start

```bash
cd lab
./lab.sh build      # one-time: build the Kali image + pull CyberChef
./lab.sh up         # start the lab
./lab.sh shell      # drop into the box
```

Work inside `lab/workspace/` (host) → appears at `/root/workspace` (container).
Your files survive container removal.

### Commands

| Command | Action |
| :--- | :--- |
| `./lab.sh build` | Build image, pull CyberChef |
| `./lab.sh up` | Start lab (background) |
| `./lab.sh shell` | Shell into the Kali box |
| `./lab.sh tools` | Verify every tool is installed |
| `./lab.sh status` | Show running containers |
| `./lab.sh stop` | Stop (keeps image + workspace) |
| `./lab.sh scrap` | Remove image + containers (keeps workspace) |
| `./lab.sh nuke` | Remove everything, workspace included |

### Python Packages — use `uv`

`uv` replaces `pip` and `venv` entirely (no `pip` installed by design):

```bash
uv pip install --system <pkg>                 # system-wide
uv venv env --system-site-packages            # venv that also sees pwntools, pycryptodome…
uvx <tool>                                     # run a tool one-off
```

### CyberChef

Runs as a local-only web service. From your laptop:

```bash
ssh -L 8000:127.0.0.1:8000 azureuser@<vm-ip>   # then open http://localhost:8000
```

> **Notes** · *Autopsy* and *Wireshark* are provided as their CLI engines (Sleuth Kit, TShark)
> by team preference. · The lab network runs at **MTU 1400** so `uv`/pip can reach PyPI from
> inside containers on this VM.

---

## Resources

- [National Cyber Drill 2020 — Forensic Challenges Writeup (rayhan0x01)](https://rayhan0x01.github.io/ctf/2020/12/15/national-cyberdrill-2020-forensic-challenges.html)
- [CyberTalents](https://cybertalents.com/dashboard)
- [TryHackMe](https://tryhackme.com/dashboard)
- [Hack The Box](https://profile.hackthebox.com/dashboard)
- [DeepHat AI](https://app.deephat.ai/)

---

## YouTube Resources

### Videos
- [Video 1](https://youtu.be/G15ETpNzRaE?si=VaViNmdAl8sgK0jo)
- [Video 2](https://youtu.be/3sFntaTlKlk?si=ng7IiHshlV_VJjRL)
- [Video 3](https://youtu.be/ULAJ-4zno_Y?si=bozczWp8O7rvGeAn)
- [Video 4](https://youtu.be/NxG7TOpxWg4?si=i6cHUlig0RP020vW)
- [Video 5](https://youtu.be/Z3iCIPIEemE?si=d9OFAJS1bAGGrL-C)
- [Video 6](https://youtu.be/pjJ-vunyxw0?si=j8FTMpuJ_ujz2Nsq)

### Playlists
- [Playlist 1](https://youtube.com/playlist?list=PLMsMWuRY2Rx7WMBAq9NbRqvNQugkpPNQe&si=OpM6tx3FXOVjSMNT)
- [Playlist 2](https://youtube.com/playlist?list=PLMsMWuRY2Rx701hz2qNKYhDoX1uFwqAYR&si=lGrHup-iU8oFW0tL)



