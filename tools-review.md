# Teammate Tool List — Review

Filtered a teammate's 8-batch setup against our lab. Below: what's worth adding, and what was cut and why.

---

## ✅ To Install (new, necessary)

### Networking & Web — `apt`
| Tool | Why |
| :--- | :--- |
| `tcpdump` | CLI packet capture |
| `net-tools` | `netstat` / `ifconfig` (no iproute2 in image) |
| `traceroute` | network path tracing |
| `dnsutils` | `dig` / `nslookup` for DNS |
| `whois` | domain/IP registration lookup |
| `arp-scan` | local network host discovery |
| `hping3` | custom packet crafting |
| `python3-scapy` | scripted packet crafting/analysis |
| `nikto` | quick web server vuln scan |
| `whatweb` | web stack fingerprinting |
| `wpscan` | WordPress-specific scanning |

### Forensics — `apt`
| Tool | Why |
| :--- | :--- |
| `testdisk` | partition & deleted-file recovery |
| `ewf-tools` | handle `.E01` disk images (used in NCD 2020) |
| `bulk-extractor` | pull emails/URLs/artifacts from images |
| `dc3dd` | forensic imaging + hashing |
| `plaso` | super-timeline from logs/artifacts |
| `lsof` | open files/handles triage |
| `psmisc` | `pstree` / `fuser` / `killall` |

### VAPT — `apt`
| Tool | Why |
| :--- | :--- |
| `exploitdb` | `searchsploit` offline exploit search |
| `enum4linux-ng` | SMB/AD enumeration |
| `smbclient` | access SMB shares |
| `smbmap` | map SMB share permissions |
| `impacket-scripts` | AD/Windows attack scripts (GOAD) |
| `netexec` | network/AD exploitation (CME successor) |
| `onesixtyone` | SNMP enumeration |

### Cryptography & Stego — `apt`
| Tool | Why |
| :--- | :--- |
| `hashid` | identify hash type |
| `crunch` | generate custom wordlists |
| `cewl` | build wordlists from a target site |
| `pngcheck` | inspect PNG chunks (stego) |
| `ffmpeg` | audio/video extraction (stego) |
| `sox` | audio analysis / spectrogram (stego) |

### Reverse Engineering & Pwn — `apt`
| Tool | Why |
| :--- | :--- |
| `gdb-multiarch` | debug ARM/MIPS/other architectures |
| `patchelf` | retarget binary interpreter/libc |
| `checksec` | check binary protections |
| `hexedit` | interactive hex editing |
| `python3-keystone-engine` | assembler for shellcode |
| `python3-unicorn` | CPU emulation |
| `ropper` | find ROP gadgets |

### OSINT — `apt`
| Tool | Why |
| :--- | :--- |
| `theharvester` | emails/hosts/subdomains |
| `recon-ng` | recon framework |
| `dnsrecon` | DNS enumeration |
| `subfinder` | subdomain discovery |

### Incident Response / Blue / GRC — `apt`
| Tool | Why |
| :--- | :--- |
| `clamav` | malware scanning |
| `lynis` | system security audit (GRC) |
| `chkrootkit` | rootkit detection |
| `rkhunter` | rootkit/backdoor detection |
| `auditd` | Linux audit log analysis |
| `rsync` | backups (Backup category) |
| `openscap-scanner` | compliance scanning (GRC) |

### Non-apt
| Tool | Method | Why |
| :--- | :--- | :--- |
| `stegseek` | `.deb` (GitHub) | fast steghide passphrase cracking |
| `one_gadget` | `gem` | one-shot RCE gadgets for pwn |
| `WinPEAS` | GitHub (peass-ng) | Windows privesc enumeration |
| `RsaCtfTool` | `uv` | automated RSA attacks |
| `holehe` | `uv` | find accounts tied to an email |

---

## ❌ Removed

### Already installed
`nmap` `sqlmap` `ffuf` `gobuster` `zaproxy` `metasploit-framework` `hydra` `john` `hashcat` `exiftool` `binwalk` `foremost` `yara` `python3-yara` `volatility3` `sleuthkit` `steghide` `fcrackzip` `pdfcrack` `zsteg` `python3-pycryptodome` `ghidra` `radare2` `gdb` `python3-pwntools` `python3-capstone` `pwndbg` `sherlock` `socat` `openssl` `gnupg` `jq` `p7zip-full` `git` `curl` `wget` `vim` `build-essential` `gcc` `g++` `make` `python3` `ruby-dev` `perl` `unzip` `ca-certificates` `strace` `ltrace` `netcat-traditional` `binutils` `file` `xxd` `LinPEAS` `seclists`

### Duplicate of a tool we already have
| Removed | Covered by |
| :--- | :--- |
| `dirb`, `wfuzz`, `feroxbuster` | `ffuf` / `gobuster` |
| `medusa` | `hydra` |
| `scalpel` | `foremost` |
| `rizin` | `radare2` |
| `hash-identifier` | `hashid` |
| `fierce` | `dnsrecon` |
| `netdiscover` | `arp-scan` |
| `wapiti` | `nikto` / `zaproxy` |
| `masscan` | `nmap` |
| `amass` | `subfinder` |
| `python3-ropgadget` | `ropper` |
| `outguess` | `steghide` / `stegseek` |
| `suricata`, `zeek` | `tshark` + `chainsaw` (zeek also broken in kali-rolling) |
| `python3-pip`, `python3-venv`, `pipx` | `uv` |

### GUI only (no CLI, headless box can't use)
`autopsy` `wireshark` `burpsuite` `maltego` `cutter` `guymager` `stegosuite` `Stegsolve` `spiderfoot` `timeshift`

### Commercial or heavy separate deployment
`Nessus` `OpenVAS (gvm)` `Wazuh` `Velociraptor`
