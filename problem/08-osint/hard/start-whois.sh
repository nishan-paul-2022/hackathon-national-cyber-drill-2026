#!/bin/bash
# Starts a local WHOIS server on 127.0.0.1:43 inside the lab.
cd "$(dirname "$0")"
chmod +x whois-handler.sh
socat TCP-LISTEN:43,reuseaddr,fork EXEC:"$PWD/whois-handler.sh" &
echo "WHOIS server started (pid $!) on 127.0.0.1:43"
