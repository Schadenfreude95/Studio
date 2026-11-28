#!/bin/bash
# Installa l'attività programmata su Mac (launchd, utente corrente).
# Uso: bash base/script/pianificazione/installa_mac.sh
set -e
RADICE="$(cd "$(dirname "$0")/../../.." && pwd)"
PY="$(command -v python3)"
CLAUDE_BIN="$(command -v claude || true)"
INTERVALLO=$(python3 -c "import json,sys;sys.path.insert(0,'$RADICE/base/script');from comuni import config;print(config()['pianificazione']['intervallo_controllo_minuti']*60)")
PLIST="$HOME/Library/LaunchAgents/it.sistemapresentazioni.attivita.plist"
mkdir -p "$HOME/Library/LaunchAgents" "$RADICE/appreso/storico/log"
cat > "$PLIST" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>it.sistemapresentazioni.attivita</string>
  <key>ProgramArguments</key><array>
    <string>$PY</string><string>$RADICE/base/script/pianificazione/esegui_attivita.py</string><string>--controlla</string>
  </array>
  <key>WorkingDirectory</key><string>$RADICE</string>
  <key>StartInterval</key><integer>$INTERVALLO</integer>
  <key>RunAtLoad</key><true/>
  <key>EnvironmentVariables</key><dict>
    <key>PATH</key><string>$(dirname "$CLAUDE_BIN"):/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin</string>
  </dict>
  <key>StandardOutPath</key><string>$RADICE/appreso/storico/log/launchd.log</string>
  <key>StandardErrorPath</key><string>$RADICE/appreso/storico/log/launchd.log</string>
</dict></plist>
PL
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
echo "OK attività installata: $PLIST (controllo ogni $((INTERVALLO/60)) minuti e all'accesso)"
echo "claude: ${CLAUDE_BIN:-NON TROVATO}"
