#!/bin/bash
# Manage the offline OSINT identity lab inside the Kali container.
#
#   start : launch the mock corp identity server (127.0.0.1:8899) and point
#           sherlock's local site list at the two in-house "corp platforms"
#           (the real system list is backed up first).
#   stop  : kill the server and restore sherlock's original site list, so the
#           tool is left exactly as it was for the next practice run.
#
# sherlock's -j/--json flag is broken in the packaged 0.16.0 build, so the
# reliable way to feed it a custom site set is to swap the file that --local
# reads. We always restore it on stop() — leave no trace.

SITES_DATA=/usr/lib/python3/dist-packages/sherlock_project/resources/data.json
BACKUP="$SITES_DATA.ncdbak"
HERE="$(cd "$(dirname "$0")" && pwd)"

case "$1" in
  start)
    pkill -f id-server.py 2>/dev/null
    python3 "$HERE/id-server.py" &
    echo "id-server started (pid $!) on 127.0.0.1:8899"
    [ -f "$BACKUP" ] || cp "$SITES_DATA" "$BACKUP"
    cp "$HERE/sherlock-sites.json" "$SITES_DATA"
    echo "sherlock site list swapped to the local mock set (original saved as .ncdbak)"
    ;;
  stop)
    pkill -f id-server.py 2>/dev/null
    if [ -f "$BACKUP" ]; then
      mv "$BACKUP" "$SITES_DATA"
      echo "sherlock site list restored; id-server stopped"
    else
      echo "id-server stopped (no sherlock backup found)"
    fi
    ;;
  *)
    echo "usage: $0 {start|stop}"
    exit 1
    ;;
esac
