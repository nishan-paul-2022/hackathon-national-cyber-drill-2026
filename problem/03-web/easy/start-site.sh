#!/bin/bash
# Launches the target web app on http://127.0.0.1:5000 inside the lab.
cd "$(dirname "$0")"
echo "starting target on http://127.0.0.1:5000 (Ctrl-C to stop)"
exec python3 app.py
