#!/bin/bash
# Usage: download_nysed.sh YEAR WORK_DIR   (YEAR = 2023, 2025 or 2026; needs curl, unzip and mdbtools)
# Exports the tables build_panel.py needs to WORK_DIR/full, then deletes the large database.
set -euo pipefail
y=$1; w=$2; mkdir -p "$w/$y" "$w/full"
d=$(printf "%02d-%02d" $((y-2001)) $((y-2000)))
curl -sSf --retry 2 -o "$w/$y/s.zip" "https://data.nysed.gov/files/essa/$d/SRC$y.zip"
unzip -o -q "$w/$y/s.zip" '*.mdb' -d "$w/$y"; rm "$w/$y/s.zip"
db=$(ls "$w/$y"/*.mdb | head -1)
mdb-export "$db" "Annual EM ELA" > "$w/full/${y}_Annual_EM_ELA.csv"
mdb-export "$db" "Annual EM MATH" > "$w/full/${y}_Annual_EM_MATH.csv"
mdb-export "$db" "BOCES and N/RC" > "$w/full/${y}_BOCES_and_N_RC.csv"
mdb-export "$db" "Annual Regents Exams" > "$w/full/${y}_Annual_Regents_Exams.csv"
rm "$db"
