#!/bin/bash
cd "$(dirname "$0")" || exit 1
python3 ./INSTALL_SEREBRENNIKOV_PORTRAIT.py "$@"
result=$?
printf '\nPress Return to close. '
read -r _
exit "$result"
