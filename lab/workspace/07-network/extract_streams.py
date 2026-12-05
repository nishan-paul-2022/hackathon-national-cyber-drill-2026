import subprocess, sys, collections
PCAP = "/root/problem/07-network/IIS_Traffic_NCD.pcapng"
ports = sys.argv[1:] or ["8080", "8081", "8000"]
dfilter = " || ".join(f"tcp.port=={p}" for p in ports)
out = subprocess.run(
    ["tshark","-r",PCAP,"-Y",f"({dfilter}) && tcp.len>0","-T","fields",
     "-e","tcp.stream","-e","tcp.srcport","-e","tcp.dstport","-e","tcp.payload"],
    capture_output=True, text=True)
streams = collections.OrderedDict(); meta = {}
for line in out.stdout.splitlines():
    parts = line.split("\t")
    if len(parts) < 4: continue
    st, sp, dp, payload = parts
    if not payload: continue
    try: data = bytes.fromhex(payload.replace(":",""))
    except ValueError: continue
    streams.setdefault(st, []).append(data); meta.setdefault(st,(sp,dp))
for st, pkts in streams.items():
    sp, dp = meta[st]; txt = b"".join(pkts)
    path = f"/root/workspace/07-network/stream_{sp}_{dp}_{st}.txt"
    open(path,"w").write(txt.decode("latin-1"))
    print(f"stream {st} {sp}->{dp} bytes {len(txt)} {path}")
