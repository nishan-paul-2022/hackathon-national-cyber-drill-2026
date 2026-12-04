#!/bin/bash
# Starts the lab's local authoritative DNS server for acme-ncd.local on 127.0.0.1:53.
cd "$(dirname "$0")"
python3 dnsserver.py 53 &
echo "DNS server started (pid $!) on 127.0.0.1:53 for zone acme-ncd.local"
