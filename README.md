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

---

## 5️⃣ Tools

**📋 Risk / Audit / GRC / Backup**

| Tool | Purpose |
| :--- | :--- |
| **Lynis** | System security auditing and hardening checks |
| **OpenSCAP (oscap)** | Compliance and configuration scanning |
| **rsync** | File synchronization and backups |

**🔬 Digital Forensics**

| Tool | Purpose |
| :--- | :--- |
| **The Sleuth Kit** | Command-line file system and disk image analysis |
| **Volatility 3 Framework** | Memory dump analysis and volatile artifact extraction |
| **Binwalk** | Firmware analysis and embedded file extraction |
| **Foremost** | Header/footer-based file carving and recovery |
| **TestDisk** | Partition and deleted-file recovery |
| **ewf-tools** | Handle `.E01` (EnCase) disk images |
| **bulk_extractor** | Extract emails, URLs, and artifacts from images |
| **dc3dd** | Forensic disk imaging with hashing |
| **Plaso (log2timeline)** | Super-timeline from logs and artifacts |
| **lsof** | List open files and handles for triage |
| **psmisc** | Process tools (`pstree`, `fuser`, `killall`) |

**🌐 Web**

| Tool | Purpose |
| :--- | :--- |
| **Zed Attack Proxy (ZAP)** | Web application intercepting proxy and vulnerability scanning |
| **Fuzz Faster U Fool (ffuf)** | Fast web fuzzing for directories, endpoints, and parameters |
| **sqlmap** | Automated SQL injection detection and exploitation |
| **Gobuster** | Directory, DNS, and vhost brute-force discovery |
| **Nikto** | Quick web server vulnerability scan |
| **WhatWeb** | Web stack and technology fingerprinting |
| **WPScan** | WordPress-specific vulnerability scanning |

**📡 Networking**

| Tool | Purpose |
| :--- | :--- |
| **TShark** | Terminal-based packet capture and protocol analysis |
| **tcpdump** | Command-line packet capture |
| **net-tools** | `netstat` / `ifconfig` / `route` |
| **traceroute** | Network path tracing |
| **dnsutils** | `dig` / `nslookup` DNS queries |
| **whois** | Domain and IP registration lookup |
| **arp-scan** | Local network host discovery |
| **hping3** | Custom packet crafting |
| **Scapy** | Scripted packet crafting and analysis |

**🔐 Cryptography**

| Tool | Purpose |
| :--- | :--- |
| **CyberChef** | Encoding, decoding, encryption, and data transformation |
| **John the Ripper** | Password hash cracking and auditing |
| **hashcat** | High-speed CPU/GPU password hash recovery |
| **fcrackzip** | Password cracking for ZIP archives |
| **pdfcrack** | Password recovery for PDF documents |
| **qpdf** | Decrypt / transform PDFs (e.g. strip weak RC4 encryption) |
| **pdftotext (poppler-utils)** | Extract text from PDF documents |
| **GnuPG (gpg)** | Encryption, decryption, and signature verification |
| **PyCryptodome** | Python cryptographic library for cipher implementation and attacks |
| **SymPy** | Symbolic mathematics for number theory and cryptanalysis |
| **hashid** | Identify hash types |
| **crunch** | Generate custom wordlists |
| **CeWL** | Build wordlists from a target website |
| **RsaCtfTool** | Automated attacks against weak RSA keys |

**⚙️ Reverse Engineering**

| Tool | Purpose |
| :--- | :--- |
| **Ghidra** | Software reverse engineering, disassembly, and decompilation (headless) |
| **radare2** | Command-line disassembler, debugger, and binary analysis |
| **gdb-multiarch** | Debugging for ARM/MIPS/other architectures |
| **hexedit** | Interactive hex viewing and editing |
| **UPX** | Pack / unpack executables (`upx -d`) |
| **ltrace** | Trace library calls at runtime (e.g. `strcmp` comparisons) |
| **strace** | Trace system calls at runtime |

**💥 Binary Exploit**

| Tool | Purpose |
| :--- | :--- |
| **GNU Debugger (GDB)** | Runtime debugging and binary state inspection |
| **pwndbg** | GDB plugin tailored for exploit development and heap/stack inspection |
| **pwntools** | CTF framework and exploit development library in Python |
| **socat** | Bidirectional relays, reverse shells, and remote exploit interaction |
| **checksec** | Inspect binary protections (RELRO, NX, PIE, canary) |
| **patchelf** | Retarget a binary's interpreter / libc |
| **Keystone** | Assembler engine for shellcode |
| **Unicorn** | CPU emulator for analysis/exploitation |
| **ropper** | Find ROP gadgets |
| **ROPgadget** | Find ROP gadgets (e.g. `pop rdi ; ret`) |
| **one_gadget** | Find one-shot RCE gadgets in libc |

**🕵️ OSINT**

| Tool | Purpose |
| :--- | :--- |
| **ExifTool** | Metadata reading, writing, and inspection across media and documents |
| **Sherlock** | Username hunting across social networks and public platforms |
| **theHarvester** | Harvest emails, hosts, and subdomains |
| **Recon-ng** | Modular web reconnaissance framework |
| **dnsrecon** | DNS enumeration |
| **subfinder** | Passive subdomain discovery |
| **holehe** | Find accounts registered to an email |

**🚨 Incident Response**

| Tool | Purpose |
| :--- | :--- |
| **Chainsaw** | Rapid hunting and analysis of Windows event logs (EVTX) |
| **jq** | Command-line JSON parsing, filtering, and log transformation |
| **GNU grep** | Fast pattern and regex searching across logs and files |
| **ClamAV** | Malware scanning |
| **chkrootkit** | Rootkit detection |
| **rkhunter** | Rootkit and backdoor detection |
| **auditd** | Linux audit log collection and analysis |

**🧗 Boot 2 Root / VAPT**

| Tool | Purpose |
| :--- | :--- |
| **Network Mapper (Nmap)** | Network discovery, port scanning, and service enumeration |
| **Metasploit Framework** | Penetration testing framework for exploit execution and post-exploitation |
| **Hydra** | Fast online brute-force against network login services |
| **LinPEAS** | Automated Linux local privilege escalation enumeration |
| **WinPEAS** | Windows privilege escalation enumeration (staged in `/opt/peass`) |
| **SecLists** | Collection of wordlists for fuzzing, discovery, and password cracking |
| **searchsploit (exploitdb)** | Offline exploit database search |
| **enum4linux-ng** | SMB / AD enumeration |
| **smbclient** | Access SMB shares |
| **smbmap** | Enumerate SMB share permissions |
| **Impacket** | Windows/AD protocol attack scripts (`impacket-*`) |
| **NetExec (nxc)** | Network and Active Directory exploitation |
| **onesixtyone** | SNMP enumeration |

**🧩 Misc. (Steganography)**

| Tool | Purpose |
| :--- | :--- |
| **Steghide** | Embedding and extracting hidden data in image and audio files |
| **zsteg** | LSB steganography and hidden data detection in PNG/BMP images |
| **7-Zip (7z)** | Archive extraction and inspection across many formats |
| **StegSeek** | Fast steghide passphrase cracking |
| **pngcheck** | Inspect and validate PNG chunks |
| **FFmpeg** | Audio/video extraction and manipulation |
| **SoX** | Audio analysis and spectrogram generation |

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
