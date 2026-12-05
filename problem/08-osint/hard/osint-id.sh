#!/bin/bash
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
