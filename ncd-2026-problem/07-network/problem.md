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

Ten questions trace a single intrusion end to end — from the first successful
request on the portal, through local privilege escalation and credential theft,
across to the domain controller, and out to the attacker's command-and-control.

## Challenge index

| # | Challenge | Deliverable | Flag format |
|:-:|:--|:--|:--|
| 1 | [A Crowd at the Door](#1--a-crowd-at-the-door) | Host that achieved command execution | `NCD2026{A.B.C.D}` |
| 2 | [The Forgotten Handshake](#2--the-forgotten-handshake) | Deserialized client field | `NCD2026{field_name}` |
| 3 | [Know Your Tools](#3--know-your-tools) | Scanner tool and version | `NCD2026{tool/version}` |
| 4 | [Two Doors, One House](#4--two-doors-one-house) | Staging service TCP port | `NCD2026{port}` |
| 5 | [Denied, Then Done](#5--denied-then-done) | Priv-esc binary path and version | `NCD2026{C:\path\to\file.exe_VX.XX}` |
| 6 | [Memory Has a Price](#6--memory-has-a-price) | LOLBin and its export | `NCD2026{binary.dll_Function}` |
| 7 | [Pulling the Vault](#7--pulling-the-vault) | First replicated account | `NCD2026{account}` |
| 8 | [Forging the Master Key](#8--forging-the-master-key) | NT hash of the signing account | `NCD2026{32_hex_chars}` |
| 9 | [Crossing the Hallway](#9--crossing-the-hallway) | Implant path on the DC | `NCD2026{C:\path\to\file.exe}` |
| 10 | [The Patient Whisper](#10--the-patient-whisper) | C2 callback endpoint | `NCD2026{A.B.C.D:port}` |

---

## 1 · A Crowd at the Door

The portal is under constant pressure during the capture. Many sources throw
automated, malformed, and exploit-shaped requests at it, and more than one looks
like a serious attacker. Only one of them turned that noise into something real.

> Separate the host that actually succeeded from the ones that only made
> themselves look dangerous.

| | |
|:--|:--|
| **Deliverable** | The IPv4 address of the host that genuinely achieved command execution. |
| **Flag format** | `NCD2026{A.B.C.D}` |

---

## 2 · The Forgotten Handshake

A legacy compatibility feature on the portal was left switched on. It accepts a
value from the client and quietly rebuilds it into something the server then acts
on, before the request is ever validated. The repeated server-side errors on that
endpoint are a strong hint that something is being parsed that should not be.

> Find the one client-supplied field that feeds this behaviour.

| | |
|:--|:--|
| **Deliverable** | The exact name of the client-supplied field whose value is deserialized. |
| **Flag format** | `NCD2026{field_name}` |

---

## 3 · Know Your Tools

Before anything was broken, the operator quietly mapped the hidden corners of one
application path with an automated helper. That helper announced itself more
honestly than it should have.

> Pin down exactly what it was, down to the build.

| | |
|:--|:--|
| **Deliverable** | The automated tool and its version, exactly as it identified itself on the wire. |
| **Flag format** | `NCD2026{tool/version}` |

---

## 4 · Two Doors, One House

Once inside, the operator leaned on their own machine to feed the victim. One
service handed over follow-up tooling; a separate one quietly collected the
implant's regular check-ins.

> Identify the channel whose downloads actually landed on the web server.

| | |
|:--|:--|
| **Deliverable** | The TCP port of the staging service whose file transfers succeeded on the victim. |
| **Flag format** | `NCD2026{port}` |

---

## 5 · Denied, Then Done

The operator wanted the highest local privilege on the web server and brought a
well-known abuse tool to get it.

> Recover the exact location the winning run was launched from.

| | |
|:--|:--|
| **Deliverable** | The full on-disk path of the executable that successfully returned the highest privilege, with its version. |
| **Flag format** | `NCD2026{C:\path\to\file.exe_VX.XX}` |

---

## 6 · Memory Has a Price

To harvest secrets from the web server, the operator avoided dropping an obvious
hacking tool for this step and instead abused a signed component that already
ships with Windows. It was wrapped and staged first, and you will have to unwrap
it.

> Name the trusted binary and the specific function that were used to capture the
> sensitive process.

| | |
|:--|:--|
| **Deliverable** | The living-off-the-land binary and the export/function it was driven through. |
| **Flag format** | `NCD2026{binary.dll_Function}` |

---

## 7 · Pulling the Vault

At some point the web server stops behaving like a web server and starts speaking
to the domain controller the way only a domain controller normally should.

> Identify the single account whose secrets were pulled first in that exchange.

| | |
|:--|:--|
| **Deliverable** | The directory account targeted by the first replication pull. |
| **Flag format** | `NCD2026{account}` |

---

## 8 · Forging the Master Key

The operator did not just steal access. The material needed to forge that key
never appears in the clear on the directory channel, which is encrypted. It does,
however, sit in plain sight somewhere else in the capture, because the operator
typed it into their own tooling and that instruction crossed the network
unprotected.

> Recover the secret used as the signing key for the forgery.

| | |
|:--|:--|
| **Deliverable** | The NT hash of the account whose key was used to forge tickets. |
| **Flag format** | `NCD2026{32_hex_chars}` |

---

## 9 · Crossing the Hallway

The intrusion does not stop at the web server. The implant is carried across to
the most valuable host in the building and planted there through an
administrative file share, then set to run.

> Trace where the implant was dropped on the domain controller.

| | |
|:--|:--|
| **Deliverable** | The full path the implant was written to on the domain controller. |
| **Flag format** | `NCD2026{C:\path\to\file.exe}` |

---

## 10 · The Patient Whisper

Woven through ordinary-looking web requests is a steady, disciplined conversation
between a compromised host and its handler.

> Pin down where the compromised host was quietly reporting home.

| | |
|:--|:--|
| **Deliverable** | The command-and-control callback endpoint (address and port). |
| **Flag format** | `NCD2026{A.B.C.D:port}` |
