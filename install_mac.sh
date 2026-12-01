#!/bin/bash
# easy-switch-sync - macOS installer
# Usage (Terminal):
#   curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_mac.sh | bash
set -e
BASE='https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main'
DIR="$HOME/.easy-switch-sync"
LABEL="com.easyswitchsync.daemon"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found. Run 'xcode-select --install' (or install Python from python.org) and try again."
  exit 1
fi

mkdir -p "$DIR"
python3 -m venv "$DIR/venv"
"$DIR/venv/bin/pip" install --quiet --disable-pip-version-check --upgrade hidapi
for f in easyswitch.py easyswitch_daemon.py; do
  curl -fsSL "$BASE/$f" -o "$DIR/$f"
done

launchctl unload "$PLIST" 2>/dev/null || true
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array>
    <string>$DIR/venv/bin/python3</string><string>$DIR/easyswitch_daemon.py</string>
  </array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>10</integer>
  <key>ProcessType</key><string>Background</string>
  <key>StandardErrorPath</key><string>$DIR/stderr.log</string>
</dict></plist>
EOF

echo ""
echo "Devices found on this computer:"
"$DIR/venv/bin/python3" "$DIR/easyswitch.py" list || true
launchctl load "$PLIST"
sleep 3
if grep -q "ERROR" "$HOME/easy_switch_sync.log" 2>/dev/null; then
  echo ""
  grep "ERROR" "$HOME/easy_switch_sync.log" | tail -1
fi
echo ""
echo "Installed. Press Easy-Switch 1/2/3 on your keyboard - the mouse now follows."
echo "Log file: ~/easy_switch_sync.log"
echo ""
echo "If no device was listed: System Settings > Privacy & Security > Input Monitoring,"
echo "add $DIR/venv/bin/python3 (Cmd+Shift+G to type the path), then run:"
echo "  launchctl kickstart -k gui/\$(id -u)/$LABEL"
