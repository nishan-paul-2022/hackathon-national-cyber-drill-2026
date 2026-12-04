#!/bin/bash
# Boots the vulnerable Acme Net Tools web app on 127.0.0.1:5000 inside the lab.
cd "$(dirname "$0")"
echo 'NCD2026{c0mm4nd_1nj3ct10n_f00th0ld}' > user.txt
echo "starting target on http://127.0.0.1:5000 (Ctrl-C to stop)"
exec python3 app.py
