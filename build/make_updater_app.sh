#!/bin/bash
# Build the double-clickable "TS2068 Archive Updater.app" that launches
# build/updater_app.py under a python that ships a MODERN Tk.
# Re-run this if the project moves (the launcher hardcodes the script's path).
#
# IMPORTANT: do NOT use /usr/bin/python3 — it has Apple's ancient Tk 8.5.9, which
# on modern macOS ignores widget background colors and renders the dark UI as
# light-on-white (invisible log). We use Homebrew's python3.13 + Tk 9 instead
# (install once: `brew install python-tk@3.13`).
#
#   bash build/make_updater_app.sh [dest_dir]      # default dest: project root
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$(pwd)"
DEST="${1:-$ROOT}"
APP="$DEST/TS2068 Archive Updater.app"
PYS="$ROOT/build/updater_app.py"

# Pick a python whose tkinter is Tk >= 8.6. Prefer Homebrew 3.13 (Tk 9).
PY=""
for cand in /opt/homebrew/bin/python3.13 /opt/homebrew/bin/python3 /usr/local/bin/python3.13; do
  [ -x "$cand" ] || continue
  if "$cand" -c 'import tkinter,sys; v=tkinter.Tcl().eval("info patchlevel"); sys.exit(0 if tuple(map(int,v.split(".")))>=(8,6) else 1)' 2>/dev/null; then
    PY="$cand"; break
  fi
done
if [ -z "$PY" ]; then
  echo "ERROR: no python with modern Tk (>=8.6) found." >&2
  echo "Install one:  brew install python-tk@3.13" >&2
  exit 1
fi
echo "using python: $PY"

rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS"
cat > "$APP/Contents/MacOS/run" <<EOF
#!/bin/bash
LOG="/tmp/ts2068-updater.log"
echo "[\$(date '+%F %T')] launch" >> "\$LOG"
exec "$PY" "$PYS" >> "\$LOG" 2>&1
EOF
chmod +x "$APP/Contents/MacOS/run"
cat > "$APP/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>CFBundleName</key><string>TS2068 Archive Updater</string>
  <key>CFBundleDisplayName</key><string>TS2068 Archive Updater</string>
  <key>CFBundleIdentifier</key><string>com.timexsinclair.archive.updater</string>
  <key>CFBundleVersion</key><string>1.0</string>
  <key>CFBundleShortVersionString</key><string>1.0</string>
  <key>CFBundleExecutable</key><string>run</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>LSMinimumSystemVersion</key><string>10.13</string>
  <key>NSHighResolutionCapable</key><true/>
</dict></plist>
PLIST
echo "built: $APP"
echo "double-click it (or drag to /Applications or the Dock). First run may ask to"
echo "allow access to your Documents folder — click OK."
