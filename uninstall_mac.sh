#!/bin/bash
# easy-switch-sync - macOS uninstaller
# Usage (Terminal):
#   curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_mac.sh | bash
PLIST="$HOME/Library/LaunchAgents/com.easyswitchsync.daemon.plist"
launchctl unload "$PLIST" 2>/dev/null || true
rm -f "$PLIST" "$HOME/easy_switch_sync.log"
rm -rf "$HOME/.easy-switch-sync"
echo "easy-switch-sync removed. Easy-Switch keys work as before (keyboard only)."
