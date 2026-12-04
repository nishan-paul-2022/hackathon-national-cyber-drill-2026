#!/bin/bash
# NCD2026 live-IR scenario bootstrap.
# Simulates a running implant: it writes its payload to a temp file in RAM,
# opens a read handle to it, then deletes the file from disk. The process keeps
# the handle open, so the payload is gone from the filesystem but still live in
# the kernel's open-file table. Run this inside the lab, then investigate.
set -u

PAYLOAD="TkNEMjAyNntmZF9oM2xkX3QwX2QzbDN0M2RfcjNjMHYzcnl9Cg=="

run_implant() {
  cp "$(command -v sleep)" /tmp/kworkerd
  tmp="$(mktemp /dev/shm/.syscacheXXXXXX)"
  printf '%s' "$PAYLOAD" | base64 -d > "$tmp"
  exec 3< "$tmp"
  rm -f "$tmp"
  exec /tmp/kworkerd 100000
}

run_implant &
echo "scenario started: implant running as pid $! (process name 'kworkerd')"
echo "investigate the live host to recover the payload."
