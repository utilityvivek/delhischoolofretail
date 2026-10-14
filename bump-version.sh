#!/bin/bash
# =========================================================
# bump-version.sh
# Bumps the cache-bust ?v=... query string on all CSS and JS
# imports across every HTML file in this folder.
#
# Run this BEFORE you upload to DirectAdmin.
# Usage:
#   ./bump-version.sh
# =========================================================

set -e

cd "$(dirname "$0")"

NEW_VERSION="$(date +%Y%m%d)-$(date +%H%M%S)"

echo "Bumping cache version to: ${NEW_VERSION}"

# Replace any existing ?v=... on style.css, firebase.js, util.js
# Pattern: matches ?v=ANYTHING up to the closing quote/apostrophe
for FILE in *.html; do
  [ -f "$FILE" ] || continue

  # CSS
  sed -i -E "s|(assets/style\.css)\?v=[^\"]*|\1?v=${NEW_VERSION}|g" "$FILE"
  sed -i -E "s|(assets/style\.css)\"|\1?v=${NEW_VERSION}\"|g; s|\?v=${NEW_VERSION}\?v=${NEW_VERSION}|?v=${NEW_VERSION}|g" "$FILE"

  # JS modules (firebase.js, util.js)
  sed -i -E "s|(\./js/firebase\.js)\?v=[^']*|\1?v=${NEW_VERSION}|g" "$FILE"
  sed -i -E "s|(\./js/firebase\.js)'|\1?v=${NEW_VERSION}'|g; s|\?v=${NEW_VERSION}\?v=${NEW_VERSION}|?v=${NEW_VERSION}|g" "$FILE"

  sed -i -E "s|(\./js/util\.js)\?v=[^']*|\1?v=${NEW_VERSION}|g" "$FILE"
  sed -i -E "s|(\./js/util\.js)'|\1?v=${NEW_VERSION}'|g; s|\?v=${NEW_VERSION}\?v=${NEW_VERSION}|?v=${NEW_VERSION}|g" "$FILE"
done

echo "Done. Sample lines from index.html:"
grep -E "style\.css|\./js/" index.html | head -4
