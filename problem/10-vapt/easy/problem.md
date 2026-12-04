# 🧨 Boot2Root / VAPT — Easy: "Recon the Box"

> 🟢 **Difficulty:** Easy · 🏷️ `arp-scan` `traceroute` `nmap` `hping3` `nc` `recon`

## Scenario

First phase of a penetration test: map the network. Your attack box sits on a
corporate segment with a few other hosts. One of them points at a **maintenance
box that was moved into the DMZ** — a separate subnet you can only reach through
a router. Discover the local hosts, follow the trail to the DMZ box, and read
the maintenance token from its banner.

## Provided

Nothing to download — the target network runs **inside the lab**. Bring it up
with:

```bash
./lab/lab.sh recon     # starts the recon topology on labnet/reconnet/dmznet
```

Your box is on `10.13.37.0/24`. The maintenance host lives on the DMZ
(`10.13.38.0/24`) behind a router.

## Task

1. Discover the hosts on your local segment with **arp-scan**.
2. Banner-grab them (`nc`) and find the pointer to the DMZ maintenance box.
3. Add a route to the DMZ via the router and map the path with **traceroute**.
4. Confirm the service port is open (`hping3`/`nmap`) and read the banner token.

**Flag:** the token in the maintenance host's banner (`NCD2026{...}`)
