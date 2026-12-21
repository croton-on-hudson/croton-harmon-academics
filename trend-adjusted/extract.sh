#!/usr/bin/env bash
# Reproduce the raw extracts used by build_data.py.
# Needs: curl, unzip, mdbtools (apt-get install mdbtools). Downloads ~1.9 GB of zips, ~7 GB unzipped.
set -euo pipefail
WORK=${1:-./nysed_download}; OUT=${2:-./data}
mkdir -p "$WORK" "$OUT/raw_extracts" "$OUT/full_extracts"
# NYSED School Report Card databases (each holds the named school year plus the prior year)
for y in 2022 2023 2024 2025 2026; do
  d=$(printf "%02d-%02d" $((y-2001)) $((y-2000)))
  mkdir -p "$WORK/$y"; curl -sSf -o "$WORK/$y/SRC$y.zip" "https://data.nysed.gov/files/essa/$d/SRC$y.zip"
  (cd "$WORK/$y" && unzip -o -q "SRC$y.zip" '*.mdb')
  for t in "Annual EM ELA" "Annual EM MATH" "Annual Regents Exams"; do
    f=$(echo "$t" | tr ' ' '_')
    mdb-export "$WORK/$y"/*.mdb "$t" > "$OUT/full_extracts/${y}_$f.csv"
    # Croton-Harmon (BEDS 660202030000 district, ...0001 CET, ...0002 PVC, ...0003 CHHS) and statewide (111111111111)
    awk -F, 'NR==1 || /660202030|111111111111/' "$OUT/full_extracts/${y}_$f.csv" > "$OUT/raw_extracts/${y}_$f.csv"
  done
  mdb-export "$WORK/$y"/*.mdb "BOCES and N/RC" > "$OUT/full_extracts/${y}_BOCES_and_N_RC.csv"
done
# 2018-19 grades 3-8 researcher file (pre-COVID baseline)
mkdir -p "$WORK/2019"; curl -sSf -o "$WORK/2019/3-8-2018-19.zip" "https://data.nysed.gov/files/assessment/18-19/3-8-2018-19.zip"
(cd "$WORK/2019" && unzip -o -q 3-8-2018-19.zip '*.mdb')
mdb-export "$WORK/2019"/*.mdb 3-8_ELA_AND_MATH_REPORT_2019 > "$OUT/full_extracts/2019_3-8.csv"
awk -F, 'NR==1 || /660202030|"000000000000"/' "$OUT/full_extracts/2019_3-8.csv" > "$OUT/raw_extracts/2019_3-8.csv"
sha256sum "$WORK"/*/*.mdb > "$OUT/source_checksums.txt"
