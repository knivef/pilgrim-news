#!/bin/sh
# Rebuild the worked example: Kumbh channel, anchor city Haridwar (references/anchor-cities.yaml).
# Needs pyswisseph for tithi/nakshatra (pip install pyswisseph); without it those two fields are placeholders.
# PY=/path/to/python-with-pyswisseph sh run.sh
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}
S=../../scripts
OUT=out
rm -rf "$OUT"
# Day 1: Thu 17 Dec 2026 - no temple-list festival (weekday line) + one N1 news item
$PY $S/panchang_day.py --group kumbh --date 2026-12-17 --out $OUT --published inputs/published-drik-haridwar-2026-12-17.json
mkdir -p $OUT/kumbh/2026-12-17/KUMBH-2026-N1-1217-HOLDING-AREA
cp inputs/news/KUMBH-2026-N1-1217-HOLDING-AREA.yaml $OUT/kumbh/2026-12-17/KUMBH-2026-N1-1217-HOLDING-AREA/fact-sheet.yaml
$PY $S/build_day.py $OUT/kumbh/2026-12-17 --skipped inputs/skipped-2026-12-17.json \
  --why KUMBH-2026-N1-1217-HOLDING-AREA="Tier-1 (CM Office) planning news for rail arrivals, mela starts 14 Jan"
$PY $S/fact_sheet_lint.py $OUT/kumbh/2026-12-17
# Day 2: Mon 21 Dec 2026 - temple list (Shri Mahakaleshwar) names Pradosh Vrat; times for Haridwar
$PY $S/panchang_day.py --group kumbh --date 2026-12-21 --out $OUT --published inputs/published-drik-haridwar-2026-12-21.json
$PY $S/build_day.py $OUT/kumbh/2026-12-21
$PY $S/fact_sheet_lint.py $OUT/kumbh/2026-12-21
