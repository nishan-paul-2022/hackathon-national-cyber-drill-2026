# 🧨 Boot2Root / VAPT — Easy: "Recon the Box"

> 🟢 **Difficulty:** Easy · 🏷️ `nmap` `hping3` `nc` `port-scan` `recon`

## Scenario

First phase of a penetration test: map the target. The box runs a few services,
including one on a non-standard, high port that leaks a maintenance token in its
banner. Scan all ports, confirm the odd one, and grab its banner.

## Provided

- `start-target.sh` — run this **inside the lab** to boot the target services

## Task

1. Start the target, then scan all TCP ports.
2. Confirm the non-standard port is alive.
3. Grab its service banner and read the token.

**Flag:** the token in the service banner (`NCD2026{...}`)
