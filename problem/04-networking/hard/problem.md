# 📡 Networking — Hard: "Rogue Service"

> 🔴 **Difficulty:** Hard · 🏷️ `nmap` `nc` `socat` `port-scan` `banner`

## Scenario

A compromised host is running a hidden "beacon" service on an uncommon port.
It won't show up on a default scan. Find the port, speak its handshake, and it
will hand over its payload.

## Provided

- `start-scenario.sh` — run this **inside the lab** to start the rogue service
- `handler.sh` — the service logic (used by the start script)

## Task

1. Start the scenario, then scan all ports to find the hidden service.
2. Connect to it and read the banner.
3. Send the token it asks for to receive the payload.

**Flag:** the payload the service returns (`NCD2026{...}`)
