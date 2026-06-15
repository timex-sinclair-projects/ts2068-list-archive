#!/bin/bash
# Build the double-clickable "TS2068 Archive Updater.app" that launches
# build/updater_app.py under the system python (/usr/bin/python3, which has Tk).
# Re-run this if the project moves (the launcher hardcodes the script's path).
#
#   bash build/make_updater_app.sh [dest_dir]      # default dest: project root
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$(pwd)"
DEST="${1:-$ROOT}"
APP="$DEST/TS2068 Archive Updater.app"
PYS="$ROOT/build/updater_app.py"

rm -rf "$APP"
mkdir -p "$APP/Contents/MacOS"
cat > "$APP/Contents/MacOS/run" <<EOF
#!/bin/bash
LOG="/tmp/ts2068-updater.log"
echo "[\$(date '+%F %T')] launch" >> "\$LOG"
exec /usr/bin/python3 "$PYS" >> "\$LOG" 2>&1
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
