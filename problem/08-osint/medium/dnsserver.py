import socket
import struct
import threading
import dns.message
import dns.rrset
import dns.rdatatype
import dns.flags

import sys
ZONE = "acme-ncd.local."
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 53

RECORDS = [
    f"{ZONE} 300 IN SOA ns1.{ZONE} admin.{ZONE} 2026120401 3600 600 86400 300",
    f"{ZONE} 300 IN NS ns1.{ZONE}",
    f"ns1.{ZONE} 300 IN A 127.0.0.1",
    f"www.{ZONE} 300 IN A 10.10.10.10",
    f"mail.{ZONE} 300 IN A 10.10.10.25",
    f"vpn.{ZONE} 300 IN A 10.10.10.30",
    f"dev.{ZONE} 300 IN A 10.10.10.66",
    f'flag.{ZONE} 300 IN TXT "NCD2026{{z0n3_tr4nsf3r_l34k}}"',
]


def rrset(line):
    name = line.split()[0]
    return dns.rrset.from_text_list(name, 300, "IN", line.split(None, 4)[3],
                                    [line.split(None, 4)[4]])


def build_simple(line):
    parts = line.split(None, 4)
    return dns.rrset.from_text(parts[0], int(parts[1]), parts[2], parts[3], parts[4])


ALL = [build_simple(l) for l in RECORDS]
SOA = ALL[0]


def answer_query(req):
    resp = dns.message.make_response(req)
    q = req.question[0]
    qname = q.name.to_text()
    qtype = dns.rdatatype.to_text(q.rdtype)
    if qtype == "AXFR":
        resp.answer.append(SOA)
        for rr in ALL[1:]:
            resp.answer.append(rr)
        resp.answer.append(SOA)
        return resp
    for rr in ALL:
        if rr.name.to_text() == qname and dns.rdatatype.to_text(rr.rdtype) == qtype:
            resp.answer.append(rr)
    return resp


def udp_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", PORT))
    while True:
        data, addr = s.recvfrom(4096)
        try:
            req = dns.message.from_wire(data)
            s.sendto(answer_query(req).to_wire(), addr)
        except Exception:
            pass


def tcp_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", PORT))
    s.listen(5)
    while True:
        conn, addr = s.accept()
        try:
            ln = struct.unpack("!H", conn.recv(2))[0]
            data = conn.recv(ln)
            req = dns.message.from_wire(data)
            wire = answer_query(req).to_wire()
            conn.sendall(struct.pack("!H", len(wire)) + wire)
        except Exception:
            pass
        finally:
            conn.close()


if __name__ == "__main__":
    threading.Thread(target=udp_server, daemon=True).start()
    print(f"DNS server on 127.0.0.1:{PORT} for {ZONE}")
    tcp_server()
