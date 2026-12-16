#!/bin/sh
# Render every card of this bundle with Prismcast's whatsapp-pilgrim style (needs Chrome).
# Cards stay SAMPLE (watermark + QR stamp) until pilgrim-check approves the bundle.
set -e
PRISMCAST_DIR="${PRISMCAST_DIR:-/Users/kvn/.t3/projects/hedgehog/skills/prismcast}"
HERE="$(cd "$(dirname "$0")" && pwd)"
python3 "$PRISMCAST_DIR/styles/whatsapp-pilgrim/make_samples.py" --content "$HERE/cards/content.json" --out "$HERE/cards"
