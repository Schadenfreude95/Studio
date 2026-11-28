#!/bin/bash
PLIST="$HOME/Library/LaunchAgents/it.sistemapresentazioni.attivita.plist"
launchctl unload "$PLIST" 2>/dev/null || true
rm -f "$PLIST"
echo "OK attività rimossa"
