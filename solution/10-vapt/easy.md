# Solution — 10-vapt / easy

**Given to you:** `problem/10-vapt/easy/` → `problem.md` (the target network runs in the lab)

### Step 1 — Start the recon topology and open a shell in the attack box

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
./lab/lab.sh recon      # router + two local hosts + the DMZ maintenance box
./lab/lab.sh shell
```

**Expected output (from `recon`)**
```
recon topology up: hosts on 10.13.37.0/24, maint box at 10.13.38.13 (via router 10.13.37.254)
```

### Step 2 — Find your interface on the local segment

**Command**
```bash
ip -br -4 addr | grep 10.13.37.
```

**Expected output**
```
eth1   UP   10.13.37.2/24
```
Your box is `10.13.37.2` on `eth1` (the `reconnet` segment).

### Step 3 — Discover the local hosts (arp-scan)

**Command**
```bash
arp-scan -I eth1 --localnet
```

**Expected output**
```
10.13.37.1     ...   (gateway)
10.13.37.11    ...
10.13.37.12    ...
10.13.37.254   ...   (router)
```
Four neighbours on the wire, including a router at `.254`.

### Step 4 — Banner-grab the hosts to find the trail (nc)

**Command**
```bash
for h in 11 12; do echo -n "10.13.37.$h: "; echo | nc -w2 10.13.37.$h 7000; done
```

**Expected output**
```
10.13.37.11: corp-fileshare v2 :: maintenance box moved to DMZ host 10.13.38.13 via gateway 10.13.37.254
10.13.37.12: corp-print service :: nothing to see here
```
`10.13.37.11` tells us the target: `10.13.38.13`, reachable via the router
`10.13.37.254`.

### Step 5 — Route to the DMZ and map the path (traceroute)

The DMZ (`10.13.38.0/24`) isn't directly connected — add a route through the
router, then trace it:

**Command**
```bash
ip route add 10.13.38.0/24 via 10.13.37.254
traceroute -n 10.13.38.13
```

**Expected output**
```
traceroute to 10.13.38.13 (10.13.38.13), 30 hops max
 1  10.13.37.254   0.0 ms      <- the router
 2  10.13.38.13    0.0 ms      <- the maintenance box
```
A real two-hop path: your box → router → DMZ host.

### Step 6 — Confirm the service and read the token

**Command**
```bash
hping3 -S -p 13337 -c 1 10.13.38.13          # SYN probe: flags=SA means open
nmap -sV -p 13337 10.13.38.13                # or scan it
echo | nc -w2 10.13.38.13 13337 | grep -oE 'NCD2026\{[^}]+\}'
```

**Expected output**
```
... sport=13337 flags=SA ...
NCD2026{arp_tr4c3d_th3_dmz_h0st}
```

### Step 7 — Stop the topology (optional)

```bash
./lab/lab.sh recon-stop
```

### Flag

```
NCD2026{arp_tr4c3d_th3_dmz_h0st}
```
