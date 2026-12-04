#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
COMPOSE="docker compose"

usage() {
  cat <<'EOF'
sayfsec hackathon lab

usage: ./lab.sh <command>

  build    build the kali image and pull cyberchef
  up       start the lab in the background
  shell    open a bash shell inside the kali box
  tools    list installed tools and their versions
  status   show lab containers
  wp       start and provision the WordPress target (for wpscan)
  wp-stop  stop the WordPress target
  stop     stop the lab (keeps images and workspace)
  scrap    remove containers, image, network (keeps ./workspace)
  nuke     scrap everything including ./workspace
EOF
}

cmd="${1:-}"
case "$cmd" in
  build)  $COMPOSE build && $COMPOSE pull cyberchef ;;
  up)     $COMPOSE up -d kali cyberchef ;;
  wp)     ./wp-setup.sh ;;
  wp-stop) $COMPOSE stop wordpress wp-db ;;
  shell)  $COMPOSE exec kali /bin/bash || $COMPOSE run --rm kali /bin/bash ;;
  tools)  $COMPOSE exec kali /bin/bash -lc '
            for t in tsk_recover binwalk foremost ffuf sqlmap tshark john gdb pwndbg \
                     exiftool jq nmap steghide vol sherlock pwn python3 zsteg chainsaw \
                     linpeas msfconsole zaproxy "$GHIDRA_HEADLESS"; do
              p=$(command -v "$t" 2>/dev/null || echo MISSING)
              printf "%-16s %s\n" "$t" "$p"
            done' ;;
  status) $COMPOSE ps ;;
  stop)   $COMPOSE down ;;
  scrap)  $COMPOSE down --rmi all --remove-orphans ;;
  nuke)   $COMPOSE down --rmi all --volumes --remove-orphans && rm -rf ./workspace && mkdir -p ./workspace && touch ./workspace/.gitkeep ;;
  *)      usage; exit 1 ;;
esac
