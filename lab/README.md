# SAYFSEC Hackathon Lab

A self-contained, CLI-only Kali toolbox for National Cyber Drill 2026.
Everything runs in Docker. The host VM stays clean — scrap or rebuild anytime.

## Quick start

```bash
cd lab
./lab.sh build      # one-time, slow (downloads Kali + tools)
./lab.sh up         # start lab in background
./lab.sh shell      # jump into the kali box
```

Your files live in `lab/workspace/` on the host and appear at `/root/workspace`
inside the box. They survive container removal.

## Commands

| Command | Action |
| :-- | :-- |
| `./lab.sh build` | Build the Kali image, pull CyberChef |
| `./lab.sh up` | Start the lab (background) |
| `./lab.sh shell` | Shell into the Kali box |
| `./lab.sh tools` | Verify every tool is installed |
| `./lab.sh status` | Show running containers |
| `./lab.sh stop` | Stop (keeps image + workspace) |
| `./lab.sh scrap` | Remove containers + image + network (keeps workspace) |
| `./lab.sh nuke` | Remove everything, workspace included |

## CyberChef

Runs as a local-only web service (not exposed publicly). From your laptop:

```bash
ssh -L 8000:127.0.0.1:8000 azureuser@<vm-ip>
```

Then open http://localhost:8000

## Tools

All 29 shortlisted tools, CLI-first:

- Forensics: Sleuth Kit (for Autopsy), Volatility 3, Binwalk, Foremost
- Web: ZAP (daemon), ffuf, sqlmap
- Networking: TShark (for Wireshark)
- Crypto: John, PyCryptodome, SymPy (CyberChef as web service)
- Reversing: Ghidra (headless), GDB, pwndbg
- Pwn: pwntools
- OSINT: ExifTool, Sherlock
- IR: Chainsaw, jq, grep
- VAPT: Nmap, Metasploit, LinPEAS, SecLists
- Stego: Steghide, zsteg

Autopsy and Wireshark are provided as their command-line engines
(Sleuth Kit and TShark) by team preference.
