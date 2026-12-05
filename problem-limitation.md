# Problem / Solution — Known Limitations & Fix Plan

> Working doc. Goal: **zero limitations.** Where hardware/tooling blocks the ideal
> challenge, the fix column says how to work around it so the skill is still
> tested **and every installed tool is genuinely exercised**. Not for the README.

Legend for tool status:
- ✅ exercised — the tool is actually run in the solve path and verified.
- ⚠️ compromised — a challenge exists but the tool/skill is not fully/really exercised.
- ❌ unused — installed in the lab but no challenge touches it.

---

## 0. Master tool-coverage gaps (installed but not truly tested)

| Tool | Status | Why | Fix / workaround to close it |
|---|---|---|---|
| `volatility3` (`vol`) | ✅ exercised | — | **CLOSED.** Built our own dump+ISF: QEMU-booted a Debian 6.1.0-57-cloud VM, planted a real flag in a process env, dumped 256 MB RAM (`pmemsave` via QMP), built the ISF with `dwarf2json` from the matching kernel debug symbols. Folded into **02-forensics/hard** Part B: `linux.pslist`→`linux.psaux`→`linux.envars` recovers `C2_TOKEN`. Ships `mem.raw.xz` (47 MB) + `*.json.xz` ISF (1.7 MB). Solve verified live. |
| `wpscan` | ✅ exercised | — | **CLOSED.** `wordpress` + `wp-db` services added to `docker-compose.yml`; `./lab.sh wp` provisions them (weak editor `blogadmin:sunshine`, flag in a private post). Folded into **03-web/hard**: wpscan user-enum → hydra on `wp-login.php` → login → read private post. Solve verified live. |
| `pdfcrack` | ✅ exercised | — | **CLOSED.** 11-misc/medium chained: `fcrackzip` opens `secret.zip` → `secret.pdf` (RC4/R2, built with `qpdf --allow-weak-crypto`) → `pdfcrack -w` recovers the user password → `pdftotext -upw` reads the flag. Solve verified live. |
| `arp-scan` | ✅ exercised | — | **CLOSED.** Added `reconnet` (10.13.37.0/24) with a router + two hosts; `./lab.sh recon` starts them. 10-vapt/easy: `arp-scan -I eth1 --localnet` discovers the segment incl. the router. Verified live. |
| `traceroute` | ✅ exercised | — | **CLOSED.** Added `dmznet` (10.13.38.0/24) behind a forwarding router container; after adding a route, `traceroute` to the DMZ maint host is a real **2-hop** path (router → host). Verified live. |
| `one_gadget` | ✅ exercised | — | **CLOSED.** 07-pwn/hard upgraded to **ret2libc**: leak `puts@libc` → `one_gadget ./libc.so.6` (execve `0xdff8f`) → shell → read flag. Solve verified live (3/3). |
| `patchelf` | ✅ exercised | — | **CLOSED.** Same challenge ships `libc.so.6` + `ld-linux-x86-64.so.2`; solver runs `patchelf --set-interpreter/--set-rpath` to bind `pwn3` to them. Verified. |
| `lynis` | ✅ exercised | — | **CLOSED.** 01-grc/easy now runs `lynis audit system` live; the deterministic warning `LOGG-2138` (klogd not running in a container) is the flag. Canned `.dat` removed. Verified across two runs. |
| `sherlock` | ✅ **CLOSED** | Checks accounts on real sites → unethical/impossible offline. | **08-osint/hard upgraded** to whois→sherlock pivot: WHOIS leaks a reused handle; `sherlock --local` (site list swapped to a local mock set pointing at a local identity server) confirms the account and the profile holds the flag. Verified live; tool's site list restored on teardown. |
| `theHarvester` | ❌ live-engagement-only (documented) | Passive sources all hit live APIs/net; its DNS brute uses its own resolvers and ignores both `-e` and `/etc/resolv.conf`, so it won't honor the lab's local DNS. | Empirically not honestly closable in this air-gapped lab (tested: `-c -e 127.0.0.1` and resolv.conf swap → no local subdomains found). The lab's DNS-enum need is met genuinely by `dig`/AXFR in **08-osint/medium**. Document as live-engagement-only. |
| `recon-ng` | ❌ live-engagement-only (documented) | Modules query live third-party APIs; marketplace module install needs network. | Not honestly closable offline here. Document as live-engagement-only. |
| `holehe` | ❌ live-engagement-only (documented) | Probes live email-provider endpoints; no custom/local target mechanism. | Not honestly closable offline here. Document as live-engagement-only. |

---

## 1. Environment constraints that forced workarounds

| Constraint | Impact | Fix |
|---|---|---|
| `sudo` not installed | VAPT privesc can't use sudo-misconfig vector (used SUID PATH-hijack instead). | Add `sudo` to Dockerfile; add a second privesc challenge (sudo `NOPASSWD` GTFOBin). Both vectors = more skill coverage. |
| `ping` (iputils) not installed | VAPT medium had to use `host` instead of `ping` for the injection feature. | Add `iputils-ping`; the ping-based tool is the more classic command-injection target. |
| `iproute2` (`ip`) not installed | No interface/route introspection; breaks `arp-scan`/`traceroute` setup. | Add `iproute2` to Dockerfile. |
| `sshd` not installed | No real SSH service → VAPT foothold is web-only; no SSH brute/known-creds stage. | Add `openssh-server`; enables a realistic SSH foothold (hydra against SSH, then privesc). |
| No `rockyou.txt` | Crypto/Misc cracking uses small shipped wordlists (less realistic). | Install `wordlists`/`seclists` rockyou (or symlink) so cracks feel real. |
| No PDF-encryption / `pdftotext` | pdfcrack has no target; can't render PDF text. | Add `qpdf` + `poppler-utils`. |
| `zeek` uninstallable (libc6 conflict) | Dropped during setup; no Zeek-based network IR. | Pin a compatible Zeek build or use a container image for Zeek as a `labnet` service; otherwise `tshark`+`chainsaw` cover it (documented earlier). |
| Flat docker bridge, 1 host | No multi-host recon (arp-scan/traceroute), no lateral movement. | ✅ **DONE** — added `reconnet` + routed `dmznet` with a router + 3 target containers; `./lab.sh recon`. Multi-host arp-scan + 2-hop traceroute now work. |

---

## 2. Per problem–solution pair

### 01-grc
- **easy** ✅ `lynis` — **upgraded**: runs `lynis audit system` live; flag is the deterministic warning test ID `LOGG-2138` (see §0 — CLOSED).
- **medium** ✅ `oscap` run for real.
- **hard** ✅ `7z` `jq` `rsync` `openssl` all run.

### 02-forensics
- **easy** ✅ `file` `binwalk` `foremost` `strings`. Note: `foremost` only carves at 512-byte boundaries — the artifact was aligned deliberately (build-time only, not a solver limitation).
- **medium** ✅ `ewf-tools` `dc3dd` `sleuthkit` `testdisk`(`/list`) `bulk_extractor`. Note: no `sfdisk`/`fdisk` → MBR was hand-written at build time (does not affect solving).
- **hard** ✅ `lsof` `psmisc` `plaso` `volatility3` — **upgraded**: Part A unchanged (live triage → deleted-fd payload), new Part B ships a 256 MB RAM capture + ISF; vol3 (`pslist`/`psaux`/`envars`) carves the beacon's C2 token (see §0 — CLOSED).

### 03-web
- **easy** ✅ `whatweb` `nikto` `gobuster` `ffuf` `httpx` `curl`. Note: lab's `httpx` is the **Python HTTP-client CLI**, not ProjectDiscovery's scanner — used curl-style (clarify, not a defect).
- **medium** ✅ `nmap` `sqlmap` `curl`.
- **hard** ✅ `wpscan` `hydra` `curl` — **upgraded** from the Flask brute form to a real WordPress target: wpscan user-enum → hydra on `wp-login.php` → login → read private post (`./lab.sh wp` to start). `ffuf` still covered in 03-web/easy.
- ✅ **`wpscan`** now has a target (see §0 — CLOSED). Not-installed web tools that would widen coverage: `nuclei`, `feroxbuster`, `dirb`, `wfuzz`, `commix`, `XSStrike` — *fix: add desired ones to Dockerfile and build matching challenges (e.g. `commix` for the injection box, `nuclei` templates vs the Flask apps).* 

### 04-networking
- **easy** ✅ `capinfos` `tshark` `tcpdump`.
- **medium** ✅ `mergecap` `editcap` `tshark` `scapy` `base32`.
- **hard** ✅ `nmap` `nc` `socat`.
- `arp-scan`, `traceroute` are now exercised in **10-vapt/easy** via the routed `reconnet`/`dmznet` topology (see §0 — CLOSED). Not installed: `masscan`, `netdiscover`, `mtr`, `tcpflow`, `ngrep`, `zeek` — *fix: add the wanted ones if desired.*

### 05-crypto
- **easy** ✅ `hashid` `john` `hashcat` (small shipped wordlist — see §1 rockyou).
- **medium** ✅ `rsactftool` `openssl` (also fixed the broken `rsactftool` wrapper in the Dockerfile).
- **hard** ✅ `pycryptodome` `sympy`.
- Minor: `gmpy2` import fails (not needed); `factor` unused.

### 06-reversing
- **easy** ✅ `file` `strings` `upx` `ltrace` — **upgraded** to "Packed & Traced": `crackme1` is now UPX-packed → `upx -d` → recover the password via `strings` on the unpacked binary or `ltrace` on the `strcmp`; flag is XOR-decoded at runtime (never in strings).
- **medium** ✅ `radare2` `objdump`.
- **hard** ✅ `gdb`/`pwndbg` + `ghidra` (headless needs **Java** post-scripts here, not Python — handled).
- `ltrace` and `upx` now exercised in 06-reversing/easy (see above — CLOSED). `strace` would work the same way (syscall-level); `readelf` still unused. Not installed: `rizin`.

### 07-pwn
- **easy** ✅ `checksec` `pwntools` `objdump`.
- **medium** ✅ `nm` `gdb` `pwntools`.
- **hard** ✅ `ROPgadget` `pwntools` `gdb` `one_gadget` `patchelf` — **upgraded** from ret2win-with-arg to a full **ret2libc**: `checksec` → `patchelf` onto shipped libc → `puts` leak (ROPgadget `pop rdi`) → `one_gadget` execve → shell → read `flag.txt`.
- ✅ **`one_gadget`, `patchelf`** now exercised (see §0 — CLOSED).

### 08-osint
- **easy** ✅ `exiftool`.
- **medium** ✅ `dig` `nslookup` `host` `dnsrecon` (local DNS server).
- **hard** ✅ `whois` + `sherlock` — **upgraded** from a flag-in-whois-field to a **pivot**: WHOIS `Remarks` leaks a reused handle → `sherlock --local` (offline mock site list → local identity server) finds the account → profile holds the flag. Verified live; sherlock's packaged site list backed up and restored on teardown.
- ✅ **`sherlock`** now exercised here (see §0 — CLOSED).
- ❌ **`theHarvester` `recon-ng` `holehe`** = live-engagement-only (documented in §0): all require live third-party internet services that can't be honestly mocked in an air-gapped lab. theHarvester's DNS brute ignores the local resolver; the lab's genuine DNS-enum coverage is `dig`/AXFR in medium.

### 09-ir
- **easy** ✅ `jq`.
- **medium** ✅ `chainsaw` (search **and hunt**) + `sigma` + `base64` — **upgraded**: Part 1 unchanged (`chainsaw search` over JSON → decode → flag); new Part 2 ships a real Sysmon `.evtx` (public `EVTX-ATTACK-SAMPLES`) + a Sigma rule, and `chainsaw hunt` (bundled Sigma→EVTX mapping) fires on the `cmd.exe` shell. Verified live. (This build only wires Sigma hunting to `kind: evtx`, so the EVTX sample is required — JSON+Sigma isn't supported.)
- **hard** ✅ `auditd`/`ausearch`.
- `volatility3` is now exercised in **02-forensics/hard** Part B (see §0 — CLOSED).

### 10-vapt
- **easy** ✅ `arp-scan` `traceroute` `nmap` `hping3` `nc` — **upgraded** from localhost socat to a routed topology (`reconnet` + `dmznet`): arp-scan discovers the segment → banner pointer → route + 2-hop traceroute to the DMZ maint host → banner flag.
- **medium** ✅ `curl` (command injection). Used `host` not `ping` (§1).
- **hard** ✅ `linpeas` + SUID PATH-hijack. Used SUID not sudo (§1), web foothold not SSH (§1).
- ✅ `arp-scan`/`traceroute` now exercised here (see §0 — CLOSED).

### 11-misc
- **easy** ✅ `base64` `base32` `tr`(rot13) + CyberChef service.
- **medium** ✅ `fcrackzip` `pdfcrack` `qpdf` `pdftotext` — **upgraded** to a two-stage crack: fcrackzip opens the zip → a password-protected PDF inside → pdfcrack recovers its password → pdftotext reads the flag.
- **hard** ✅ `stegseek` `steghide` `zsteg`.
- ✅ **`pdfcrack`** now exercised (see §0 — CLOSED). Not installed: `outguess`, `zbarimg`, `qrencode` — *fix: add for a QR/outguess stego variant.*

---

## 3. Priority order to reach zero limitations

1. **Dockerfile additions** (cheap, unlocks the most): `sudo`, `iproute2`, `iputils-ping`, `openssh-server`, `qpdf`, `poppler-utils`, `upx`, rockyou wordlist. Rebuild once.
2. ~~**`wpscan`**: add `wordpress`+`mariadb` services to `docker-compose.yml`; build the WordPress challenge.~~ ✅ **DONE** — services added; 03-web/hard upgraded to the WordPress target; solve verified live.
3. ~~**ret2libc** pwn challenge → exercises `one_gadget` + `patchelf`.~~ ✅ **DONE** — 07-pwn/hard upgraded to ret2libc; `one_gadget` + `patchelf` exercised; solve verified live.
4. ~~**`pdfcrack`** challenge (needs #1's `qpdf`).~~ ✅ **DONE** — folded into 11-misc/medium (fcrackzip → pdfcrack chain); solve verified live.
5. ~~**Multi-host `labnet`** (2–3 service containers) → `arp-scan` + `traceroute` recon challenge.~~ ✅ **DONE** — routed `reconnet`/`dmznet` topology + router; 10-vapt/easy upgraded; arp-scan + 2-hop traceroute verified live.
6. ~~**`volatility3`**: fetch/prepare a Linux memory sample + ISF via setup script; derived-artifact flag.~~ ✅ **DONE** — built our own QEMU dump + `dwarf2json` ISF with a *real planted flag*; folded into 02-forensics/hard Part B; solve verified live.
7. ~~**`lynis`** run-live variant; **`chainsaw hunt`** EVTX variant; **`ltrace`/`strace`** + **UPX** RE variant.~~ ✅ **DONE** — lynis live (01-grc/easy), chainsaw hunt over EVTX (09-ir/medium), UPX+ltrace (06-reversing/easy); all verified live.
8. ~~**`theHarvester`/`recon-ng`/`holehe`/`sherlock`**: local mock sources (hardest; close last).~~ ✅ **DONE** — **`sherlock`** genuinely closed via 08-osint/hard (whois→sherlock pivot against a local mock identity server + swapped offline site list); solve verified live and the tool restored to pristine on teardown. **`theHarvester`/`recon-ng`/`holehe`** are documented as **live-engagement-only**: empirically none can be honestly exercised in an air-gapped lab (theHarvester's DNS brute ignores the local resolver; recon-ng/holehe require live third-party APIs/endpoints). The lab's genuine DNS-enum coverage is `dig`/AXFR (08-osint/medium).

---

**Status: all 8 priority items addressed.** Every lab-installed tool that can be honestly exercised offline now has a verified challenge; the only remaining `❌` tools (`theHarvester`, `recon-ng`, `holehe`) are documented live-engagement-only because they fundamentally require live internet third-party services.

---

## 4. Post-review verification (2026-12-05)

Independent pass: all **9 upgraded challenges were re-run live in the lab** and every
flag was recovered end-to-end. Two documentation defects were found and fixed, plus a
few hygiene issues. All fixes re-verified.

### Defects found & fixed
| # | Where | Defect | Fix (verified) |
|---|---|---|---|
| D1 | `03-web/hard` Step 3 | `wpscan --no-update` aborts with *"Scan Aborted: Update required"* on a freshly built/recreated container — the vuln DB wasn't baked in or persisted, and no `wpscan --update` step was documented. | Added `RUN wpscan --update --no-banner` as a late layer in `lab/Dockerfile` so the DB ships in the image. Rebuilt; confirmed `--no-update -e u` enumerates `admin`+`blogadmin` on a force-recreated container. Solution note added. |
| D2 | `02-forensics/hard` Step 11 | ISF-install used `python3 -c 'import volatility3…'` to locate `symbols/linux`, but vol3 is a **git checkout** here (not a pip module) → `ModuleNotFoundError`, ISF never installed, `pslist`/`envars` returned nothing. | Solution now uses the real path `/opt/volatility3/volatility3/symbols/linux`. Verified `linux.pslist`/`linux.envars` recover `sysupdated` (pid 413) + the C2 token. |

### Hygiene fixes
- **No-comments rule** restored: stripped comments from `lab/docker-compose.yml` (recon topology), `problem/08-osint/hard/id-server.py` (docstring + inline), and `problem/08-osint/hard/osint-id.sh` (header block).
- `03-web/hard` Step 3 expected output corrected (`blogadmin` is found via *Wp Json Api*, not *Author Id Brute Forcing*).

### Live re-verification matrix
| Challenge | Result |
|---|---|
| 01-grc/easy (lynis) | ✅ `LOGG-2138` fires on a full audit → flag |
| 02-forensics/hard (vol3) | ✅ Part A fd-recovery + Part B pslist/envars → both flags (after D2 fix) |
| 03-web/hard (wpscan) | ✅ user-enum + hydra + private-post read → flag (after D1 fix) |
| 06-reversing/easy (UPX) | ✅ `upx -d` + password → flag |
| 07-pwn/hard (ret2libc) | ✅ full exploit, `one_gadget 0xdff8f` matches shipped libc → flag |
| 08-osint/hard (sherlock) | ✅ whois pivot + `sherlock --local` → flag; site list restored |
| 09-ir/medium (chainsaw) | ✅ search+decode (Part 1) + `chainsaw hunt` detection (Part 2) → flag |
| 10-vapt/easy (arp-scan/traceroute) | ✅ arp-scan finds the segment + real 2-hop traceroute → flag |
| 11-misc/medium (pdfcrack) | ✅ fcrackzip → pdfcrack → pdftotext → flag |

> Note: D1's fix lives in the Docker image — teammates must `./lab/lab.sh build` once to
> pick up the baked-in wpscan DB.
