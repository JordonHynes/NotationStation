#!/bin/bash
# Opens Notation Station in its own window (no address bar or tabs) using Chrome, Edge, Brave, Vivaldi or Chromium.
DIR="$(cd "$(dirname "$0")" && pwd)"
URL="file://${DIR// /%20}/Notation%20Station.html"
for APP in "Google Chrome" "Microsoft Edge" "Brave Browser" "Vivaldi" "Chromium"; do
  if open -Ra "$APP" 2>/dev/null; then
    open -na "$APP" --args --app="$URL" --window-size=1400,900
    exit 0
  fi
done
# No Chrome-type browser: open in the default browser (Safari can't open a page without its address bar)
open "$DIR/Notation%20Station.html"
