#!/bin/bash
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo 'Python 3 is required. Install it or use the base mod with the built-in vanilla references.'
else
  python3 ./IMPORT_VANILLA_SOVIET_ART.py "$@"
fi
printf '\nPress Return to close. '
read -r _
