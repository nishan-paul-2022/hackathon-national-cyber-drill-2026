#!/bin/bash
# Starts a hidden "beacon" service on an uncommon TCP port inside the lab.
cd "$(dirname "$0")"
chmod +x handler.sh
socat TCP-LISTEN:31337,reuseaddr,fork EXEC:"$PWD/handler.sh" &
echo "scenario started: rogue service listening (pid $!). Find it and talk to it."
