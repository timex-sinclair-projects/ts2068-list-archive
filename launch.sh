#!/bin/bash
# Launch the TS2068 Archive Updater app from the terminal.
#   ./launch.sh
# Picks a python with a MODERN Tk (>= 8.6) — NOT /usr/bin/python3 (Tk 8.5.9 renders the
# dark UI invisible). Install one once with:  brew install python-tk@3.13
# Runs the app in the foreground; its log also streams to this terminal.
set -euo pipefail
cd "$(dirname "$0")"

PY=""
for cand in /opt/homebrew/bin/python3.13 /opt/homebrew/bin/python3 /usr/local/bin/python3.13; do
  [ -x "$cand" ] || continue
  if "$cand" -c 'import tkinter,sys; v=tkinter.Tcl().eval("info patchlevel"); sys.exit(0 if tuple(map(int,v.split(".")))>=(8,6) else 1)' 2>/dev/null; then
    PY="$cand"; break
  fi
done
if [ -z "$PY" ]; then
  echo "ERROR: no python with a modern Tk (>= 8.6) found." >&2
  echo "Install one:  brew install python-tk@3.13" >&2
  exit 1
fi

exec "$PY" build/updater_app.py
