#!/bin/sh
# Opens Notation Station in its own window (no address bar or tabs) using Chrome, Chromium, Edge or Brave.
DIR="$(cd "$(dirname "$0")" && pwd)"
URL="file://$(printf '%s' "$DIR" | sed 's/ /%20/g')/Notation%20Station.html"
for B in google-chrome google-chrome-stable chromium chromium-browser microsoft-edge brave-browser; do
  if command -v "$B" >/dev/null 2>&1; then exec "$B" --app="$URL" --window-size=1400,900; fi
done
exec xdg-open "$DIR/Notation%20Station.html"
