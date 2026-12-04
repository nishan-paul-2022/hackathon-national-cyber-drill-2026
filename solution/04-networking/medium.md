# Solution — 04-networking / medium

**Given to you:** `problem/04-networking/medium/` → `problem.md`, `part1.pcap`, `part2.pcap`

### Step 1 — Copy the provided files into the lab working area

**Command**
```bash
cd /home/azureuser/hackathon-national-cyber-drill-2026
cp problem/04-networking/medium/part1.pcap problem/04-networking/medium/part2.pcap lab/workspace/
```

### Step 2 — Start the lab and open a shell inside it

**Command**
```bash
./lab/lab.sh up
./lab/lab.sh shell
cd ~/workspace
```

### Step 3 — Merge the two captures into one (mergecap)

**Command**
```bash
mergecap -w merged.pcap part1.pcap part2.pcap
capinfos -c merged.pcap
```

**Expected output**
```
Number of packets:   6
```

### Step 4 — Remove the duplicate packet (editcap)

**Command**
```bash
editcap -d merged.pcap clean.pcap
capinfos -c clean.pcap
```

**Expected output**
```
6 packets seen, 1 packet skipped with duplicate window of 5 packets.
Number of packets:   5
```

### Step 5 — Pull the exfil query names in order (tshark)

**Command**
```bash
tshark -r clean.pcap -Y 'dns.flags.response==0' -T fields -e dns.qry.name
```

**Expected output**
```
JZBUIMRQGI3H.exfil.evil-ncd2026.net
WZDOONPTG6DG.exfil.evil-ncd2026.net
GFWF6YRUOMZV.exfil.evil-ncd2026.net
65DIGFZHI6K7.exfil.evil-ncd2026.net
OR3TA7I.exfil.evil-ncd2026.net
```

### Step 6 — Join the labels and Base32-decode (tshark + base32)

**Command**
```bash
B32=$(tshark -r clean.pcap -Y 'dns.flags.response==0' -T fields -e dns.qry.name \
      | sed 's/\.exfil.*//' | tr -d '\n')
echo "$B32"
PAD=$(( (8 - ${#B32} % 8) % 8 ))
printf '%s%s\n' "$B32" "$(printf '=%.0s' $(seq 1 $PAD))" | base32 -d
```

**Expected output**
```
JZBUIMRQGI3HWZDOONPTG6DGGFWF6YRUOMZV65DIGFZHI6K7OR3TA7I
NCD2026{dns_3xf1l_b4s3_th1rty_tw0}
```

### Step 7 — (Alternative) Extract and decode with scapy

**Command**
```bash
python3 -c '
from scapy.all import rdpcap, DNSQR
import base64
names=[p[DNSQR].qname.decode().split(".exfil")[0] for p in rdpcap("clean.pcap") if p.haslayer(DNSQR)]
s="".join(names); s+="="*((8-len(s)%8)%8)
print(base64.b32decode(s).decode())
'
```

**Expected output**
```
NCD2026{dns_3xf1l_b4s3_th1rty_tw0}
```

### Flag

```
NCD2026{dns_3xf1l_b4s3_th1rty_tw0}
```
