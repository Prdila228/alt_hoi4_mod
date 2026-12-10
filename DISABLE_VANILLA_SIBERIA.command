#!/bin/bash
cd "$(dirname "$0")" || exit 1
python3 ./DISABLE_VANILLA_SIBERIA.py "$@"
printf "\nPress Return to close. "
read -r _
